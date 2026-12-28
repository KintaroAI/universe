// Old-probe distances, optionally returning the instantaneous growth coefficients.
#pragma once
#include "../u001/measure.cuh"
#include "contacts.cuh"
#include "rate.hpp"

namespace universe {
inline Totals measure(const Network &net, const std::vector<int> &probes,
               Accelerator *gpu, bool rates) {
    auto g=net.snapshot(markers,probes);
    std::vector<int> labels;
    auto ptr=rates ? &labels : nullptr;
    auto rows=gpu ? gpu->run(g,g.markers,ptr) : reference(g,g.markers,ptr);
    int64_t sum=0;
    for (int i=0; i<markers; ++i) {
        auto row=rows.data()+i*width(markers);
        if (row[markers]<0 || row[i]!=0) throw std::logic_error("invalid root");
        for (int j=i+1; j<markers; ++j) {
            if (row[j]<0 || row[j]!=rows[j*width(markers)+i])
                throw std::logic_error("asymmetric distance");
            sum+=row[j];
        }
    }
    if (!rates) return {sum,0,0};
    Totals result=rate_totals(g,labels);
    if (result.D!=sum) throw std::logic_error("distance sum mismatch");
    return result;
}
}  // namespace universe
