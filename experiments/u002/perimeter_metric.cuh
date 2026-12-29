#pragma once
#include "../u001/measure.cuh"
#include "perimeter.hpp"

namespace perimeter {
struct Spread {
    int diameter=0;
    int64_t total=0;
    void measure(const Snapshot &g,const Circuit &c,Accelerator *gpu) {
        int k=int(c.size());
        if (size_t(k)*g.size()>450000000) throw std::runtime_error("large distance batch");
        auto rows=gpu?gpu->run(g,c):reference(g,c);
        for (int i=0;i<k;++i) {
            assert(rows[i*width(k)+k]>0);
            for (int j=0;j<i;++j) {
                int d=rows[i*width(k)+j];
                assert(d>0 && d==rows[j*width(k)+i]);
                diameter=std::max(diameter,d);
                total+=d;
            }
        }
    }
};
} // namespace perimeter
