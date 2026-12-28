// U-002a.04. Preserve all three initial hazards in a within-graph match.
#include "tracks.hpp"
#include "../u001/balanced.hpp"
#include <fstream>
#include <iostream>
#include <sstream>
#include <type_traits>

using namespace patterns;
constexpr int detection=8192, quota=32;

template<class State>
int follow(State &s, std::vector<Track> &tracks, bool damaged) {
    auto &g=s.net;
    int target=detection*(damaged ? 4 : 64);
    int interventions=damaged ? int(tracks.size()) : 0;
    follow_tracks(g, tracks, damaged, detection, [&]() {
        if (s.attempts>=8*target) throw std::runtime_error("arrival cap");
        return s.step();
    }, [&]() {
        // Subdivision preserves both old degrees. Only the inserted
        // degree-two site needs to be added to the uniform index.
        if constexpr (std::is_same_v<State,UniformMoves>)
            s.choices.update(g.births()-1,2);
    });
    assert(g.size()==target && 1+g.splits-s.merges==target && g.births()==g.splits+1);
    int accepted=g.splits-interventions+s.merges;
    if constexpr (std::is_same_v<State,UniformMoves>) {
        assert(accepted==s.attempts);
        int64_t total=0;
        for (int v : g.live_ids()) total+=Choices::weight(g.degree(v));
        assert(total==s.choices.total());
    } else {
        assert(s.attempts==accepted+s.empty+s.rejected);
    }
    return accepted;
}

struct Output {
    std::string outcomes, ledger;
};

template<class State>
Output test(State &s, unsigned id, bool scout) {
    auto &g=s.net;
    while (g.size()<detection) {
        if (s.attempts>=8*detection*64) throw std::runtime_error("detection cap");
        s.step();
    }
    s.check();
    Sample sample=select_pairs(g,id,quota,true);
    std::ostringstream rows, log;
    int prefix=s.attempts, accepted=g.splits+s.merges;
    log << id << ',' << sample.isolated << ',' << sample.supported << ',' << sample.other
        << ',' << sample.pairs.size() << ',' << prefix << ',' << accepted;
    if (scout) return {"",log.str()+"\n"};
    if (sample.pairs.empty()) throw std::runtime_error("no disjoint matches");
    std::vector<Track> tracks;
    std::vector<Triple> degrees;
    for (const auto &pair : sample.pairs) {
        Triple d, a=pair.supported, b=pair.isolated;
        assert(triangle(g,a) && triangle(g,b));
        for (int i=0;i<3;++i) {
            d[i]=g.degree(a[i]);
            assert(d[i]==g.degree(b[i]) && (i==2 || d[i]>=4));
            for (int j=0;j<3;++j) if (i!=j)
                assert(g.inverse_eligible(a[i],a[j])==g.inverse_eligible(b[i],b[j]));
        }
        degrees.push_back(d);
        tracks.emplace_back(a);
        tracks.emplace_back(b);
    }
    auto damaged=tracks;
    {
        State copy=s;
        int changes=follow(copy,damaged,true);
        log << ',' << copy.attempts-prefix << ',' << changes-accepted;
    }
    int changes=follow(s,tracks,false);
    s.check();
    log << ',' << s.attempts-prefix << ',' << changes-accepted << '\n';

    Random labels{66,id,11};
    for (size_t i=0;i<degrees.size();++i) {
        int swap=labels.draw(2);
        for (int j=0;j<2;++j) {
            auto &t=tracks[2*i+j], &d=damaged[2*i+j];
            rows << id << ',' << i << ',' << (1-j) << ',' << swap;
            for (int k : degrees[i]) rows << ',' << k;
            for (int h=0;h<3;++h) rows << ',' << t.fixed[h] << ',' << t.moving[h];
            rows << ',' << t.turnover << ',' << (t.live && t.turnover)
                 << ',' << d.healed << ',' << !d.live << '\n';
        }
    }
    return {rows.str(),log.str()};
}

int main(int argc,char **argv) {
    if (argc!=6) {
        std::cerr<<"usage: inverse_support inverse|matched|uniform FIRST END_EXCLUSIVE scout|test PREFIX\n";
        return 2;
    }
    std::string arm=argv[1], mode=argv[4], prefix=argv[5];
    int first=std::stoi(argv[2]), last=std::stoi(argv[3]);
    bool scout=mode=="scout";
    if ((!scout && mode!="test") || first<0 || first>=last ||
        (arm!="inverse" && arm!="matched" && arm!="uniform")) return 2;
    std::ofstream log(prefix+"-counts.csv"), rows;
    log<<"id,isolated,supported,other,pairs,prefix,accepted";
    if (!scout) {
        log<<",damage,damage_accepted,natural,natural_accepted";
        rows.open(prefix+".csv");
        rows<<"id,pair,support,swap,d0,d1,d2,fixed4,alive4,fixed16,alive16,fixed64,alive64,"
              "turnover,renewed64,repair,coalescence\n";
    }
    log<<'\n';
    #pragma omp parallel for ordered schedule(dynamic)
    for (int id=first;id<last;++id) {
        Output result;
        if (arm=="inverse") { Process s(Arm::Inverse,id); result=test(s,id,scout); }
        if (arm=="matched") { Matched s(id); result=test(s,id,scout); }
        if (arm=="uniform") { UniformMoves s(id); result=test(s,id,scout); }
        #pragma omp ordered
        {
            log<<result.ledger<<std::flush;
            if (!scout) rows<<result.outcomes<<std::flush;
        }
    }
    return !log || (!scout && !rows);
}
