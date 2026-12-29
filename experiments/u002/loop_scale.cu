// U-002a.08. Closed-walk measurements, with independent CPU and GPU
// breadth-first searches. Retain only nonzero rows on the device.
#include "../u001/device_queue.cuh"
#include "holes.hpp"
#include <fstream>
using namespace loops;
using Word = unsigned long long;

struct Row {Word bits;int length;};
struct Answer {
    std::array<Row,64> pivots{};
    int diameter=0;
    int64_t pairs=0;
    void add(Row incoming) {
        while (incoming.bits) {
            int bit=__builtin_ctzll(incoming.bits);
            auto &p=pivots[bit];
            if (!p.bits) {p=incoming;return;}
            if (p.length>incoming.length) std::swap(incoming,p);
            incoming.bits^=p.bits;
        }
    }
};

struct Graph {
    std::vector<int> offset,adj;
    std::vector<Word> bits;
    int size() const {return int(offset.size())-1;}

    template<size_t W>
    Graph(const Network &g,const Observer<W> &o) {
        if (o.dimension()>64) throw std::logic_error("more than 64 current bits");
        auto ids=g.live_ids();
        std::vector<int> index(g.births(),-1);
        for (int i=0;i<int(ids.size());++i) index[ids[i]]=i;
        std::vector<Word> units(o.free);
        int next=0;
        for (int j=0;j<o.free;++j)
            if (o.equations.pivots[j].none()) units[j]=1ULL<<next++;
        assert(next==o.dimension());
        for (int v : ids) {
            offset.push_back(int(adj.size()));
            g.visit_neighbors(v,[&](int x) {
                auto a=o.read(v,x);
                Word label=0;
                for (int j=0;a.any();++j) if (a[j]) {
                    if (units[j]) {label^=units[j];a.reset(j);}
                    else a^=o.equations.pivots[j];
                }
                adj.push_back(index[x]);
                bits.push_back(label);
            });
        }
        offset.push_back(int(adj.size()));
    }
};

static Answer cpu(const Graph &g) {
    Answer result;
    int n=g.size();
    std::vector<int> d(n),queue(n);
    std::vector<Word> value(n);
    for (int root=0;root<n;++root) {
        std::fill(d.begin(),d.end(),-1);
        value[root]=0;d[root]=0;queue[0]=root;
        int end=1;
        for (int i=0;i<end;++i) {
            int u=queue[i];
            result.pairs+=d[u];
            result.diameter=std::max(result.diameter,d[u]);
            for (int j=g.offset[u];j<g.offset[u+1];++j) {
                int v=g.adj[j];
                if (d[v]<0) {
                    d[v]=d[u]+1;
                    value[v]=value[u]^g.bits[j];
                    queue[end++]=v;
                } else {
                    result.add({value[u]^g.bits[j]^value[v],d[u]+1+d[v]});
                }
            }
        }
        assert(end==n);
    }
    return result;
}

__global__ static void walks(int n,int base,const int *offset,const int *adj,const Word *bits,
                             int *dist,int *order,Word *sums,int *totals,
                             int *used,Row *rows,int cap) {
    int tid=threadIdx.x,i=blockIdx.x,root=base+i;
    int *d=dist+size_t(i)*n,*q=order+size_t(i)*n;
    auto *a=sums+size_t(i)*n;
    __shared__ int tail;
    if (tid==0) {
        tail=1;
        d[root]=0;q[0]=root;a[root]=0;
        totals[2*i]=0;
    }
    __syncthreads();
    int first=0,end=1,depth=0;
    while (end<n && end>first) {
        ++depth;
        for (int j=first+tid;j<end;j+=blockDim.x) {
            int v=q[j];
            for (int e=offset[v];e<offset[v+1];++e) {
                int u=adj[e];
                if (atomicCAS(d+u,-1,depth)==-1) {
                    a[u]=a[v]^bits[e];
                    q[atomicAdd(&tail,1)]=u;
                }
            }
        }
        __syncthreads();
        first=end;end=tail;
        __syncthreads();
    }
    if (tid==0) totals[2*i+1]=end==n ? depth : -1;
    int total=0;
    for (int v=tid;v<n;v+=blockDim.x) {
        total+=d[v];
        for (int j=offset[v];j<offset[v+1];++j) {
            int u=adj[j];
            if (u<=v) continue;
            Word label=a[v]^bits[j]^a[u];
            if (!label) continue;
            int k=atomicAdd(used,1);
            if (k<cap) rows[k]={label,d[v]+1+d[u]};
        }
    }
    atomicAdd(totals+2*i,total);
}

static Answer device(const Graph &g) {
    // One caller per device. Each batch has disjoint source rows.
    static std::mutex mutex;
    std::lock_guard<std::mutex> guard(mutex);
    static Buffer offset,adj,bits,d,q,values,metrics,used,rows;
    constexpr int batch=1024,cap=1<<20;
    int n=g.size();
    assert(n<=32768);
    offset.upload(g.offset);adj.upload(g.adj);
    bits.reserve(2*g.bits.size());
    checked(cudaMemcpy(bits.device,g.bits.data(),sizeof(Word)*g.bits.size(),cudaMemcpyHostToDevice));
    size_t maxWork=size_t(std::min(n,batch))*n;
    d.reserve(maxWork);q.reserve(maxWork);values.reserve(2*maxWork);
    metrics.reserve(2*batch);used.reserve(1);rows.reserve(cap*sizeof(Row)/sizeof(int));
    Answer result;
    std::vector<Row> records;
    std::vector<int> totals(2*batch);
    int stride=batch;
    for (int base=0;base<n;) {
        int k=std::min(n-base,stride);
        checked(cudaMemset(used.device,0,sizeof(int)));
        checked(cudaMemset(d.device,0xff,sizeof(int)*size_t(n)*k));
        walks<<<k,128>>>(n,base,offset.device,adj.device,reinterpret_cast<Word*>(bits.device),
                          d.device,q.device,reinterpret_cast<Word*>(values.device),metrics.device,
                          used.device,reinterpret_cast<Row*>(rows.device),cap);
        checked(cudaGetLastError());
        int count=0;
        checked(cudaMemcpy(&count,used.device,sizeof(int),cudaMemcpyDeviceToHost));
        if (count>cap) {
            if (stride<=1) throw std::runtime_error("one source overflows");
            stride/=2; // repeat this whole batch before committing any counts
            continue;
        }
        records.resize(count);
        if (count) checked(cudaMemcpy(records.data(),rows.device,sizeof(Row)*count,cudaMemcpyDeviceToHost));
        for (auto row : records) result.add(row);
        checked(cudaMemcpy(totals.data(),metrics.device,2*k*sizeof(int),cudaMemcpyDeviceToHost));
        for (int i=0;i<k;++i) {
            if (totals[2*i+1]<0) throw std::logic_error("disconnected");
            result.diameter=std::max(result.diameter,totals[2*i+1]);
            result.pairs+=totals[2*i];
        }
        base+=k;
    }
    return result;
}

template<size_t W>
static void track(unsigned id,int power,const fs::path &path,Accelerator *gpu,
                  UniformMoves &s,FaceFilter &f) {
    auto &g=s.net;
    Observer<W> o(g);
    std::ofstream out(path/"profile.csv");
    out<<"id,age,n,steps,merges,redraws,diameter,sum,rank,lengths...\n";
    int limit=63*(1<<(power-6));
    for (int age=1;age*63<=limit;age*=4) {
        while (g.size()<age*63 && s.attempts<8*limit) {
            auto e=f.step(s,false);
            if (!e.split) e.y=f.erased_share;
            o.update(g,e,f.other);
        }
        if (g.size()!=age*63) throw std::runtime_error("size cap");
        s.check();
        auto check=o.measure(g,std::vector<char>(g.births()),true);
        Graph snapshot(g,o);
        Answer result=gpu ? device(snapshot) : cpu(snapshot);
        std::vector<int> lengths;
        for (auto &p : result.pivots) if (p.bits) lengths.push_back(p.length);
        std::sort(lengths.begin(),lengths.end());
        assert(int(lengths.size())==o.dimension() && check.all==o.dimension());
        auto count=[&](int k){return std::upper_bound(lengths.begin(),lengths.end(),k)-lengths.begin();};
        assert(count(4)==check.short4 && count(8)==check.short8);
        out<<id<<','<<age<<','<<g.size()<<','<<s.attempts<<','<<s.merges<<','<<s.redraws<<','
           <<result.diameter<<','<<result.pairs<<','<<o.dimension();
        for (int n : lengths) {
            assert(n>=4 && n<=2*result.diameter+1);
            out<<','<<n;
        }
        out<<'\n';
    }
    out.close();
    if (!out) throw std::runtime_error("profile write failed");
}

static void trial(unsigned id,int power,const fs::path &path,Accelerator *gpu) {
    if (power>14) throw std::invalid_argument("power must be 12 or 14");
    UniformMoves s(id);
    FaceFilter f(id);
    while (s.net.size()<63 && s.attempts<504) f.step(s,false);
    if (s.net.size()<63) throw std::runtime_error("missed placement");
    if (s.net.edges()-62<=64) track<64>(id,power,path,gpu,s,f);
    else track<1953>(id,power,path,gpu,s,f);
}

int main(int argc,char **argv) {return run_queue(argc,argv,trial);}
