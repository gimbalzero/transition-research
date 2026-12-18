// C++ kernels of the optional fast backend of turbmom.flow3d_rans (backend="cpp"). Built by
// src/turbmom/flow3d_fast.py (or tools/build_flow3d_fast.py) with g++ -O3 -fopenmp into a per-user cache; loaded with
// ctypes. Every kernel is a pure function of its inputs, pointwise or per (x, z) column, so the results do not depend
// on the number of threads. They reproduce the Python path of flow3d_rans to round-off (not bit for bit): the column
// solve is the same linear system solved by Gaussian elimination with partial pivoting (as LAPACK gesv), after the
// fixed rows are eliminated exactly; the stress models are the formulas of rolls.b_model.
#include <cmath>
#include <cstdint>
#include <cstring>
#include <vector>
#include <algorithm>
#ifdef _OPENMP
#include <omp.h>
#endif

extern "C" {

int f3f_version() { return 3; }

// LU with partial pivoting of the n x n row-major matrix a (leading dimension ld), in place; piv[k] = pivot row.
// Blocked right-looking: panels of width NB factored unblocked, then a row-panel triangular solve and a
// matrix-matrix update of the trailing block (the same arithmetic as the unblocked algorithm, reordered).
static int lu_factor(double* a, int n, int ld, int* piv) {
#ifndef F3F_NB
#define F3F_NB 8
#endif
    const int NB = F3F_NB;
    for (int k0 = 0; k0 < n; k0 += NB) {
        const int kb = std::min(NB, n - k0);
        const int k1 = k0 + kb;
        // panel factorisation on columns k0..k1-1 (rows k0..n-1); row swaps applied to whole rows
        for (int k = k0; k < k1; ++k) {
            int p = k; double amax = std::fabs(a[(size_t)k * ld + k]);
            for (int i = k + 1; i < n; ++i) {
                double v = std::fabs(a[(size_t)i * ld + k]);
                if (v > amax) { amax = v; p = i; }
            }
            piv[k] = p;
            if (amax == 0.0) return k + 1;
            if (p != k) {
                double* rk = a + (size_t)k * ld; double* rp = a + (size_t)p * ld;
                for (int j = 0; j < n; ++j) std::swap(rk[j], rp[j]);
            }
            const double inv = 1.0 / a[(size_t)k * ld + k];
            const double* rk = a + (size_t)k * ld;
            for (int i = k + 1; i < n; ++i) {
                double* ri = a + (size_t)i * ld;
                const double l = ri[k] * inv;
                ri[k] = l;
                for (int j = k + 1; j < k1; ++j) ri[j] -= l * rk[j];
            }
        }
        if (k1 >= n) break;
        // U12 = L11^-1 A12 (rows k0..k1-1, columns k1..n-1)
        for (int k = k0; k < k1; ++k) {
            const double* rk = a + (size_t)k * ld;
            for (int i = k + 1; i < k1; ++i) {
                double* ri = a + (size_t)i * ld;
                const double l = ri[k];
                for (int j = k1; j < n; ++j) ri[j] -= l * rk[j];
            }
        }
        // A22 -= L21 U12
        for (int i = k1; i < n; ++i) {
            double* ri = a + (size_t)i * ld;
            int k = k0;
            for (; k + 7 < k1; k += 8) {
                const double* u0 = a + (size_t)k * ld;
                const double l0 = ri[k], l1 = ri[k + 1], l2 = ri[k + 2], l3 = ri[k + 3];
                const double l4 = ri[k + 4], l5 = ri[k + 5], l6 = ri[k + 6], l7 = ri[k + 7];
                const double *u1 = u0 + ld, *u2 = u1 + ld, *u3 = u2 + ld, *u4 = u3 + ld, *u5 = u4 + ld,
                             *u6 = u5 + ld, *u7 = u6 + ld;
                for (int j = k1; j < n; ++j)
                    ri[j] -= ((l0 * u0[j] + l1 * u1[j]) + (l2 * u2[j] + l3 * u3[j])) +
                             ((l4 * u4[j] + l5 * u5[j]) + (l6 * u6[j] + l7 * u7[j]));
            }
            for (; k + 3 < k1; k += 4) {
                const double l0 = ri[k], l1 = ri[k + 1], l2 = ri[k + 2], l3 = ri[k + 3];
                const double* u0 = a + (size_t)k * ld; const double* u1 = u0 + ld;
                const double* u2 = u1 + ld; const double* u3 = u2 + ld;
                for (int j = k1; j < n; ++j) ri[j] -= l0 * u0[j] + l1 * u1[j] + l2 * u2[j] + l3 * u3[j];
            }
            for (; k < k1; ++k) {
                const double l = ri[k]; const double* u = a + (size_t)k * ld;
                for (int j = k1; j < n; ++j) ri[j] -= l * u[j];
            }
        }
    }
    return 0;
}

static void lu_solve(const double* a, int n, int ld, const int* piv, double* b) {
    for (int k = 0; k < n; ++k) if (piv[k] != k) std::swap(b[k], b[piv[k]]);
    for (int i = 1; i < n; ++i) {
        const double* ri = a + (size_t)i * ld; double s = b[i];
        for (int j = 0; j < i; ++j) s -= ri[j] * b[j];
        b[i] = s;
    }
    for (int i = n - 1; i >= 0; --i) {
        const double* ri = a + (size_t)i * ld; double s = b[i];
        for (int j = i + 1; j < n; ++j) s -= ri[j] * b[j];
        b[i] = s / ri[i];
    }
}

// Solve (diag(d) - diag(g) D2 - diag(e1) D1) f = r per column, rows `rows` replaced by f = vals.
// d, g, e1, r, out: (ny, C) row-major. D1, D2: (ny, ny) row-major. The fixed unknowns are eliminated exactly
// (moved to the right-hand side) and the remaining (ny - nrows) system is solved by LU with partial pivoting.
// Returns 0, or 1 + the first singular column.
int f3f_columns(int ny, int C, const double* D1, const double* D2, const double* d, const double* g,
                const double* e1, const double* r, int nrows, const int* rows, const double* vals, double* out,
                int nthreads) {
    std::vector<int> isfix(ny, -1);
    for (int q = 0; q < nrows; ++q) isfix[rows[q]] = q;
    std::vector<int> fr;                                   // free (dynamic) nodes
    for (int i = 0; i < ny; ++i) if (isfix[i] < 0) fr.push_back(i);
    const int n = (int)fr.size();
    int bad = 0;
#ifdef _OPENMP
    if (nthreads < 1) nthreads = 1;
#pragma omp parallel num_threads(nthreads)
#endif
    {
        std::vector<double> M((size_t)n * n), b(n);
        std::vector<int> piv(n);
#ifdef _OPENMP
#pragma omp for schedule(static)
#endif
        for (int c = 0; c < C; ++c) {
            for (int ii = 0; ii < n; ++ii) {
                const int i = fr[ii];
                const double gi = g[(size_t)i * C + c], ei = e1[(size_t)i * C + c];
                const double* d1 = D1 + (size_t)i * ny; const double* d2 = D2 + (size_t)i * ny;
                double* Mi = M.data() + (size_t)ii * n;
                for (int jj = 0; jj < n; ++jj) { const int j = fr[jj]; Mi[jj] = -(gi * d2[j] + ei * d1[j]); }
                Mi[ii] += d[(size_t)i * C + c];
                double s = r[(size_t)i * C + c];
                for (int q = 0; q < nrows; ++q) {
                    const int j = rows[q];
                    s -= -(gi * d2[j] + ei * d1[j]) * vals[q];
                }
                b[ii] = s;
            }
            if (lu_factor(M.data(), n, n, piv.data()) != 0) {
#ifdef _OPENMP
#pragma omp critical
#endif
                { if (bad == 0 || c + 1 < bad) bad = c + 1; }
                continue;
            }
            lu_solve(M.data(), n, n, piv.data(), b.data());
            for (int ii = 0; ii < n; ++ii) out[(size_t)fr[ii] * C + c] = b[ii];
            for (int q = 0; q < nrows; ++q) out[(size_t)rows[q] * C + c] = vals[q];
        }
    }
    return bad;
}

// Stress model (rolls.b_model) and the derived pointwise quantities of flow3d_rans.kw_terms.
// model: 0 boussinesq, 1 qcr (coefficient cq, floor qf), 2 rdt2. A: (n, 3, 3), om, k: (n).
// Outputs (any may be null): R (n, 3, 3) = 2 k (b + I/3), b (n, 3, 3), bA = b:A, pc = -2 (b + I/3):A, P = -R:A.
int f3f_stress(int64_t n, int model, double cq, double qf, const double* A, const double* om, const double* k,
               double* R, double* bo, double* bA, double* pc, double* P, int nthreads) {
    if (model < 0 || model > 2) return 1;
#ifdef _OPENMP
    if (nthreads < 1) nthreads = 1;
#pragma omp parallel for schedule(static) num_threads(nthreads)
#endif
    for (int64_t p = 0; p < n; ++p) {
        const double* a = A + 9 * p;
        double S[9], W[9], b[9];
        for (int i = 0; i < 3; ++i)
            for (int j = 0; j < 3; ++j) {
                S[3 * i + j] = 0.5 * (a[3 * i + j] + a[3 * j + i]);
                W[3 * i + j] = 0.5 * (a[3 * i + j] - a[3 * j + i]);
            }
        const double o = om[p];
        for (int q = 0; q < 9; ++q) b[q] = -S[q] / o;
        if (model == 1) {
            double s2 = 0.0;
            for (int q = 0; q < 9; ++q) s2 += a[q] * a[q];
            const double nA = std::sqrt(s2 + qf * qf);
            double O[9], bB[9];
            for (int q = 0; q < 9; ++q) { O[q] = 2.0 * W[q] / nA; bB[q] = b[q]; }
            for (int i = 0; i < 3; ++i)
                for (int j = 0; j < 3; ++j) {
                    double x = 0.0, y = 0.0;
                    for (int l = 0; l < 3; ++l) { x += O[3 * i + l] * bB[3 * l + j]; y += bB[3 * i + l] * O[3 * l + j]; }
                    b[3 * i + j] = bB[3 * i + j] - cq * (x - y);
                }
        } else if (model == 2) {
            double SS[9], SW[9], WS[9];
            for (int i = 0; i < 3; ++i)
                for (int j = 0; j < 3; ++j) {
                    double x = 0.0, y = 0.0, z = 0.0;
                    for (int l = 0; l < 3; ++l) {
                        x += S[3 * i + l] * S[3 * l + j];
                        y += S[3 * i + l] * W[3 * l + j];
                        z += W[3 * i + l] * S[3 * l + j];
                    }
                    SS[3 * i + j] = x; SW[3 * i + j] = y; WS[3 * i + j] = z;
                }
            const double tr = (SS[0] + SS[4] + SS[8]) / 3.0;
            SS[0] -= tr; SS[4] -= tr; SS[8] -= tr;
            const double o2 = o * o;
            for (int q = 0; q < 9; ++q) b[q] = b[q] - (75.0 / 28.0) * SS[q] / o2 - (15.0 / 8.0) * (SW[q] - WS[q]) / o2;
        }
        const double kk = k[p];
        double sba = 0.0, sa = 0.0, sr = 0.0;
        for (int q = 0; q < 9; ++q) {
            const double bi = b[q] + ((q == 0 || q == 4 || q == 8) ? 1.0 / 3.0 : 0.0);
            const double ri = 2.0 * kk * bi;
            if (R) R[9 * p + q] = ri;
            if (bo) bo[9 * p + q] = b[q];
            sba += b[q] * a[q];
            sa += bi * a[q];
            sr += ri * a[q];
        }
        if (bA) bA[p] = sba;
        if (pc) pc[p] = -2.0 * sa;
        if (P) P[p] = -sr;
    }
    return 0;
}

}  // extern "C"
