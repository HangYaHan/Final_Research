#pragma once

#include <cmath>
#include "r3_oled_model.h"

namespace r3_envelope {
using namespace r3_model;

// Solve the passive subproblem of nonnegative least squares by Cholesky.
inline bool solvePassive(const bool* passive, const double* rhs, double* trial) {
    static double lower[coefficients][coefficients];
    int indices[coefficients];
    int count = 0;
    for (int i = 0; i < coefficients; ++i) {
        trial[i] = 0;
        if (passive[i]) indices[count++] = i;
    }
    double z[coefficients];
    for (int i = 0; i < count; ++i) {
        for (int j = 0; j <= i; ++j) {
            double entry = gram[indices[i]][indices[j]];
            for (int k = 0; k < j; ++k) entry -= lower[i][k] * lower[j][k];
            if (i == j) {
                if (entry <= 0) return false;
                lower[i][i] = std::sqrt(entry);
            } else {
                lower[i][j] = entry / lower[j][j];
            }
        }
        double value = rhs[indices[i]];
        for (int j = 0; j < i; ++j) value -= lower[i][j] * z[j];
        z[i] = value / lower[i][i];
    }
    for (int i = count - 1; i >= 0; --i) {
        double value = z[i];
        for (int j = i + 1; j < count; ++j) value -= lower[j][i] * trial[indices[j]];
        trial[indices[i]] = value / lower[i][i];
    }
    return true;
}

inline bool fit(const uint16_t* counts, float* spectrum, uint16_t* peak_nm) {
    uint16_t max_count = 0;
    for (int j = 0; j < channels; ++j) {
        if (counts[channel_index[j]] > max_count) max_count = counts[channel_index[j]];
    }
    if (max_count == 0) return false;

    double rhs[coefficients] = {};
    double c[coefficients] = {};
    double trial[coefficients];
    bool passive[coefficients] = {};
    for (int i = 0; i < coefficients; ++i) {
        for (int j = 0; j < channels; ++j) {
            rhs[i] += channel_projection[i][j] * double(counts[channel_index[j]]) / max_count;
        }
    }
    constexpr double tolerance = 1e-8;
    const int max_steps = 4 * coefficients;
    int steps = 0;
    while (true) {
        int enter = -1;
        double best = tolerance;
        for (int i = 0; i < coefficients; ++i) {
            if (passive[i]) continue;
            double gradient = rhs[i];
            for (int j = 0; j < coefficients; ++j) gradient -= gram[i][j] * c[j];
            if (gradient > best) {
                best = gradient;
                enter = i;
            }
        }
        if (enter < 0) break;
        passive[enter] = true;
        while (true) {
            if (++steps > max_steps || !solvePassive(passive, rhs, trial)) return false;
            double step = 1;
            for (int i = 0; i < coefficients; ++i) {
                if (passive[i] && trial[i] <= 0) {
                    const double candidate = c[i] <= 0 ? 0 : c[i] / (c[i] - trial[i]);
                    if (candidate < step) step = candidate;
                }
            }
            if (step >= 1) {
                for (int i = 0; i < coefficients; ++i) c[i] = trial[i];
                break;
            }
            for (int i = 0; i < coefficients; ++i) {
                c[i] += step * (trial[i] - c[i]);
                if (passive[i] && c[i] <= tolerance) {
                    c[i] = 0;
                    passive[i] = false;
                }
            }
        }
    }

    float peak = 0;
    for (int i = 0; i < wavelengths; ++i) {
        double value = 0;
        for (int j = 0; j < coefficients; ++j) value += output_basis[i][j] * c[j];
        spectrum[i] = float(value);
        if (spectrum[i] > peak) {
            peak = spectrum[i];
            *peak_nm = 400 + i;
        }
    }
    if (!(peak > 0)) return false;
    for (int i = 0; i < wavelengths; ++i) spectrum[i] /= peak;
    return true;
}
}  // namespace r3_envelope
