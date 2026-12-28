// Receive a small graph and compare single-pair and all-pairs coefficients.
#include "rate.hpp"
#include <iostream>
#include <iomanip>

using namespace universe;
int main(int argc, char **argv) {
    bool inverse=argc==2 && std::string(argv[1])=="inverse";
    int n,m;
    std::cout<<std::setprecision(17);
    while (std::cin>>n>>m) {
        std::vector<std::vector<int>> adj(n);
        for (int i=0; i<m; ++i) {
            int a,b;
            std::cin>>a>>b;
            adj[a].push_back(b);
            adj[b].push_back(a);
        }
        Snapshot g;
        g.offsets.push_back(0);
        for (auto &a : adj) {
            g.neighbors.insert(g.neighbors.end(),a.begin(),a.end());
            g.offsets.push_back(int(g.neighbors.size()));
        }
        Search bfs(n);
        auto weights=direction_weights(g);
        auto evaluate=[&]() {
            std::vector<int> labels;
            for (int v : g.markers) {
                bfs.run(g,v);
                labels.insert(labels.end(),bfs.distance.begin(),bfs.distance.end());
            }
            auto t=rate_totals(g,labels,inverse ? &weights : nullptr);
            std::cout<<t.D<<" "<<t.M<<" "<<t.S;
            if (inverse) std::cout<<" "<<t.twice_union<<" "<<t.twice_common<<" "
                                  <<t.negative<<" "<<std::accumulate(weights.begin(),weights.end(),0)/2;
            std::cout<<'\n';
        };
        for (int a=0; a<n; ++a)
            for (int b=a+1; b<n; ++b) {
                g.markers={a,b};
                evaluate();
            }
        g.markers.resize(n);
        std::iota(g.markers.begin(),g.markers.end(),0);
        g.markers.push_back(0); // Include coincident markers and repeated pairs.
        evaluate();
    }
}
