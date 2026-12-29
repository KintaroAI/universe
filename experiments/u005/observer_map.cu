// U-005a.26. Count shortest odd returns across all launch sites. The
// CPU uses both parity copies, the GPU uses ordinary distance layers.
#include "../u001/device_queue.cuh"
#include "parallel_probes.hpp"
#include <fstream>
#include <optional>
#include <climits>

using U64=unsigned long long;
using returns::Length;

struct Signed {
    std::vector<int> ids,offset,edge;
    explicit Signed(const Network &g,const Bit &a) : ids(g.live_ids()) {
        std::vector<int> index(g.births(),-1);
        for (int i=0;i<int(ids.size());++i) index[ids[i]]=i;
        for (int u : ids) {
            offset.push_back(int(edge.size()));
            g.visit_neighbors(u,[&](int v){
                edge.push_back(2*index[v]+int(a.sign(u,v)));
            });
        }
        offset.push_back(int(edge.size()));
    }
    int size() const {return int(ids.size());}
};

static std::vector<Length> serial(const Signed &g) {
    const int n=g.size();
    std::vector<Length> out(n);
    std::vector<int> d(2*n),q(2*n);
    std::vector<returns::Count> ways(2*n);
    for (int h=0;h<n;++h) {
        std::fill(d.begin(),d.end(),-1);
        int front=0,tail=1;
        q[0]=2*h;d[2*h]=0;ways[2*h]=1;
        while (front<tail) {
            int u=q[front++];
            if (u==2*h+1) {out[h]={d[u],ways[u]};break;}
            // Use reverse adjacency order compared to the GPU.
            for (int i=g.offset[u/2+1]-1;i>=g.offset[u/2];--i) {
                int v=g.edge[i]^(u&1);
                if (d[v]<0) {
                    d[v]=d[u]+1;
                    q[tail++]=v;
                    ways[v]=0;
                }
                if (d[v]==d[u]+1) returns::add(ways[v],ways[u]);
            }
        }
        assert(out[h].l>=4);
    }
    return out;
}

__device__ static void bump(U64 *a,U64 b,int *error) {
    if (b && atomicAdd(a,b)>ULLONG_MAX-b) atomicExch(error,1);
}

__device__ static void product(U64 *p,U64 a,U64 b,int *error) {
    if (!a || !b) return;
    if (__umul64hi(a,b)) atomicExch(error,1);
    else bump(p,a*b,error);
}

__global__ static void layers(int n,int base,const int *offset,const int *edge,
                              int *distance,int *order,U64 *count,int *length,
                              U64 *answer,int *error) {
    int i=blockIdx.x,root=base+i,tid=threadIdx.x;
    int *d=distance+size_t(i)*n,*q=order+size_t(i)*n;
    U64 *ways=count+size_t(i)*2*n;
    __shared__ int tail;
    __shared__ U64 even,odd;
    if (tid==0) {
        d[root]=0;q[0]=root;tail=1;
        ways[2*root]=1;
        even=odd=0;
    }
    __syncthreads();
    int first=0,end=1,depth=0;
    while (first<end) {
        for (int j=first+tid;j<end;j+=blockDim.x) {
            int u=q[j];
            U64 p=ways[2*u],r=ways[2*u+1];
            product(&even,p,r,error);
            for (int k=offset[u];k<offset[u+1];++k) {
                int w=edge[k],v=w>>1;
                int old=atomicCAS(d+v,-1,depth+1);
                if (old<0) q[atomicAdd(&tail,1)]=v;
                if (old<0 || old==depth+1) {
                    bump(ways+w,p,error);
                    bump(ways+(w^1),r,error);
                } else if (old==depth) {
                    product(&odd,p,ways[w^1],error);
                    product(&odd,r,ways[w],error);
                }
            }
        }
        __syncthreads();
        if (even || odd) {
            if (tid==0) {
                if (even>ULLONG_MAX/2) atomicExch(error,1);
                length[i]=2*depth+(even?0:1);
                answer[i]=even?2*even:odd;
            }
            return;
        }
        first=end;end=tail;++depth;
        // No clearing needed. Reaching the next level implies zero
        // contributions from all levels seen so far.
        __syncthreads();
    }
    if (tid==0) atomicExch(error,2);
}

static std::vector<Length> gpu_lengths(const Signed &g) {
    static std::mutex lock;
    std::lock_guard<std::mutex> hold(lock);
    static Buffer offset,edge,d,q,count,l,answer,error;
    constexpr int batch=1024;
    int n=g.size();
    size_t work=size_t(std::min(batch,n))*n;
    offset.upload(g.offset);edge.upload(g.edge);
    d.reserve(work);q.reserve(work);count.reserve(4*work);
    l.reserve(batch);answer.reserve(2*batch);error.reserve(1);
    checked(cudaMemset(error.device,0,sizeof(int)));
    std::vector<Length> out(n);
    std::vector<int> distances(batch);
    std::vector<U64> ways(batch);
    for (int base=0;base<n;base+=batch) {
        int m=std::min(batch,n-base);
        size_t used=size_t(m)*n;
        checked(cudaMemset(d.device,0xff,sizeof(int)*used));
        checked(cudaMemset(count.device,0,sizeof(U64)*2*used));
        layers<<<m,128>>>(n,base,offset.device,edge.device,d.device,q.device,
                          reinterpret_cast<U64*>(count.device),l.device,
                          reinterpret_cast<U64*>(answer.device),error.device);
        checked(cudaGetLastError());
        checked(cudaMemcpy(distances.data(),l.device,sizeof(int)*m,cudaMemcpyDeviceToHost));
        checked(cudaMemcpy(ways.data(),answer.device,sizeof(U64)*m,cudaMemcpyDeviceToHost));
        for (int i=0;i<m;++i) out[base+i]={distances[i],ways[i]};
    }
    int state=0;
    checked(cudaMemcpy(&state,error.device,sizeof(int),cudaMemcpyDeviceToHost));
    if (state!=0) throw std::runtime_error(state==1?"count overflow":"no odd return");
    return out;
}

static void measure(returns::World &w,unsigned id,int age,Accelerator *device,std::ostream &data) {
    const int n=w.s.net.size(),home=w.a.home;
    Signed g(w.s.net,w.a);
    auto length=device?gpu_lengths(g):serial(g);
    int best=2*n;
    for (auto t:length) {
        assert(t.l>=4 && t.paths && !(t.paths%2));
        best=std::min(t.l,best);
    }
    std::vector<int> dist(n,-1),q;
    for (int i=0;i<n;++i) if (length[i].l==best) {q.push_back(i);dist[i]=0;}
    assert(int(q.size())>=best);
    for (int k=0;k<int(q.size());++k) {
        int u=q[k];
        for (int j=g.offset[u];j<g.offset[u+1];++j) {
            int v=g.edge[j]/2;
            if (dist[v]<0) {dist[v]=dist[u]+1;q.push_back(v);}
        }
    }
    assert(int(q.size())==n);
    returns::Parallel x(w.s.net);
    returns::Replay direct(w.s.net,w.a,x,id);
    assert(x.roots==g.ids);
    while (w.s.net.size()<4*n && w.s.attempts-w.placed<32*n) {
        Event e=w.f.step(w.s,false);
        if (!e.split) e.y=w.f.erased_share;
        if (w.a.live) {
            x.change(w.a,e,w.f.other);
            direct.change(w.s.net,w.a,x,e,w.f.other);
        }
        w.a.step(w.s.net,e,w.f.other);
    }
    if (w.s.net.size()!=4*n) throw std::runtime_error("missed observer deadline");
    w.s.check();
    for (int i=0;i<n;++i) {
        int h=g.ids[i];
        auto t=length[i];
        assert(t.l<=best+2*dist[i]);
        auto left=t.paths;
        for (int j=g.offset[i];j<g.offset[i+1];++j) {
            auto other=length[g.edge[j]>>1];
            assert(other.l+2>=t.l);
            if (other.l+2==t.l) {
                assert(left>=other.paths);
                left-=other.paths;
            }
        }
        assert(left%2==0);
        int read=0;
        if (w.a.live) {
            read=x.read(i);
            assert(w.s.net.degree(x.follow(h))>0);
            if (h==home) assert(x.follow(h)==w.a.home);
        }
        data<<age<<','<<h<<','<<int(h==home)<<','<<int(h>w.origin)<<','
            <<g.offset[i+1]-g.offset[i]<<','<<t.l<<','<<t.paths<<','<<dist[i]<<','
            <<left<<','<<read<<','<<int(w.s.net.degree(h)>0)<<'\n';
    }
}

static void run(unsigned id,int power,const fs::path &path,Accelerator *device) {
    if (power>14) throw std::invalid_argument("use 12 or 14");
    std::ofstream data(path/"sites.csv"),summary(path/"history.csv");
    data<<"age,id,home,new,degree,L,W,d,J,read,same\n";
    summary<<"id,age,n,start,live,end,steps,merges,redraws\n";
    returns::World w(id);
    for (int age=1;age<=(1<<(power-6));age*=4) {
        int n=w.s.net.size(),start=w.s.attempts;
        bool live=w.a.live;
        assert(n==age*w.n);
        if (live) measure(w,id,age,device,data); else w.grow(age*4);
        summary<<id<<','<<age<<','<<n<<','<<start<<','<<int(live)<<','<<int(w.a.live)
               <<','<<w.s.attempts<<','<<w.s.merges<<','<<w.s.redraws<<'\n';
    }
    data.close();summary.close();
    if (!data || !summary) throw std::runtime_error("observation write failed");
}

int main(int argc,char **argv) {return run_queue(argc,argv,run);}
