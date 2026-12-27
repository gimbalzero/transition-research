// Products of the vector partner sum at the points (pair_sum.vector_sum). Pure function of its inputs; no fast-math.
// c: 9 fields C_ij (row-major i, j); g: 18 fields g_a,(lc), (lc) in the order 11 22 33 12 13 23; out: 36 gains, then 18 losses.
//   gain[ma, nb] = C_mn C_ab + C_mb C_an          loss[ma, e] = 2 sum_l (C_ml g_a,le + C_al g_m,le)
#include <algorithm>
static const int SI[6] = {0, 1, 2, 0, 0, 1}, SJ[6] = {0, 1, 2, 1, 2, 2}, ID[3][3] = {{0, 3, 4}, {3, 1, 5}, {4, 5, 2}};
template <class T> static void run(const T* const* c, const T* const* g, T* const* out, long n) {
    const long B = 512;
    for (long s = 0; s < n; s += B) {
        const long m_ = std::min(B, n - s);
        for (int p = 0; p < 6; p++) {
            const int m = SI[p], a = SJ[p];
            for (int q = 0; q < 6; q++) {
                const int k = SI[q], b = SJ[q];
                const T *x = c[3 * m + k] + s, *y = c[3 * a + b] + s, *u = c[3 * m + b] + s, *v = c[3 * a + k] + s;
                T* __restrict o = out[6 * p + q] + s;
                for (long i = 0; i < m_; i++) o[i] = x[i] * y[i] + u[i] * v[i];
            }
            for (int e = 0; e < 3; e++) {
                const T *c0 = c[3 * m] + s, *c1 = c[3 * m + 1] + s, *c2 = c[3 * m + 2] + s, *d0 = c[3 * a] + s, *d1 = c[3 * a + 1] + s, *d2 = c[3 * a + 2] + s;
                const T *g0 = g[6 * a + ID[0][e]] + s, *g1 = g[6 * a + ID[1][e]] + s, *g2 = g[6 * a + ID[2][e]] + s;
                const T *h0 = g[6 * m + ID[0][e]] + s, *h1 = g[6 * m + ID[1][e]] + s, *h2 = g[6 * m + ID[2][e]] + s;
                T* __restrict o = out[36 + 3 * p + e] + s;
                for (long i = 0; i < m_; i++)
                    o[i] = 2 * (c0[i] * g0[i] + c1[i] * g1[i] + c2[i] * g2[i] + d0[i] * h0[i] + d1[i] * h1[i] + d2[i] * h2[i]);
            }
        }
    }
}
extern "C" {
void products_f(const float* const* c, const float* const* g, float* const* o, long n) { run(c, g, o, n); }
void products_d(const double* const* c, const double* const* g, double* const* o, long n) { run(c, g, o, n); }
}
