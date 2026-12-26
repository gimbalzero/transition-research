// Kernels of the plane-channel simulation turbmom.chdns (built by chdns.py with g++ -O3 -march=native -fopenmp, loaded
// with ctypes, never committed).  Page: reports/turbmom_ops/push/truth-library/howto.md.
//
// Arrays, all C order, complex numbers as pairs of doubles:
//   coefficients a[nv][nz][nx], b[ne][nz][nx]     v = sum_j a_j psi_j(y),  eta = du/dz - dw/dx = sum_j b_j chi_j(y)
//   profiles     f[3][nq][nz][nx]                 Fourier amplitudes at the nq Gauss points, components x, y, z
//   nx = Kx + 1 (kx >= 0), nz = 2 Kz + 1 (0..Kz, -Kz..-1).  The mean (kx = kz = 0) sits in the profiles, not in a, b.
// Every kernel gives the same bits for any number of threads.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstring>
#include <vector>
#include <omp.h>

typedef double v8 __attribute__((vector_size(64), aligned(8), may_alias));
typedef int64_t I;

// ---------------------------------------------------------------- small matrix product  C[ni][w] = M[ni][nj] A[nj][w]
template <int R>
static inline void kern(I nj, I w, const double* M, const double* A, double* C) {
    for (I c = 0; c < w; c += 32) {
        v8 s[R][4];
        for (int r = 0; r < R; ++r) for (int k = 0; k < 4; ++k) s[r][k] = v8{};
        for (I j = 0; j < nj; ++j) {
            const v8* a = (const v8*)(A + j * w + c);
            const v8 a0 = a[0], a1 = a[1], a2 = a[2], a3 = a[3];
#pragma GCC unroll 6
            for (int r = 0; r < R; ++r) {
                const double m = M[r * nj + j];
                s[r][0] += m * a0; s[r][1] += m * a1; s[r][2] += m * a2; s[r][3] += m * a3;
            }
        }
        for (int r = 0; r < R; ++r) { v8* o = (v8*)(C + r * w + c); for (int k = 0; k < 4; ++k) o[k] = s[r][k]; }
    }
}
static void gemm(I ni, I nj, I w, const double* M, const double* A, double* C) {      // w a multiple of 32
    I i = 0;
    for (; i + 6 <= ni; i += 6) kern<6>(nj, w, M + i * nj, A, C + i * w);
    for (; i < ni; ++i) kern<1>(nj, w, M + i * nj, A, C + i * w);
}

// ---------------------------------------------------------------- Fourier transform of m columns, split re / im, any 2^a 3^b 5^c
struct Fft {
    I n = 0;
    struct St { int r; I n, s; std::vector<double> c, d; };
    std::vector<St> st;
    explicit Fft(I n_) : n(n_) {
        I l = n, s = 1;
        while (l > 1) {
            int r = l % 4 == 0 ? 4 : l % 2 == 0 ? 2 : l % 3 == 0 ? 3 : l % 5 == 0 ? 5 : 0;
            if (!r) { st.clear(); n = 0; return; }
            St t{r, l, s, {}, {}};
            for (I p = 0; p < l / r; ++p) for (int j = 1; j < r; ++j) {
                const long double a = -2.0L * M_PIl * (long double)((p * j) % l) / l;
                t.c.push_back((double)cosl(a)); t.d.push_back((double)sinl(a));
            }
            st.push_back(t); l /= r; s *= r;
        }
    }
    // forward exp(-i...), unnormalised; swap re and im for the inverse.  Returns true if the result is in (yr, yi).
    bool run(I m, double* xr, double* xi, double* yr, double* yi) const {
        bool flip = false;
        for (const St& t : st) { stage(t, m, xr, xi, yr, yi); std::swap(xr, yr); std::swap(xi, yi); flip = !flip; }
        return flip;
    }
    static void stage(const St& t, I m, const double* __restrict xr, const double* __restrict xi,
                      double* __restrict yr, double* __restrict yi) {
        const int r = t.r; const I q = t.n / r, L = t.s * m;
        for (I p = 0; p < q; ++p) {
            const double *c = &t.c[p * (r - 1)], *d = &t.d[p * (r - 1)];
            const double* ar[5]; const double* ai[5]; double* br[5]; double* bi[5];
            for (int k = 0; k < r; ++k) {
                ar[k] = xr + L * (p + k * q); ai[k] = xi + L * (p + k * q);
                br[k] = yr + L * (r * p + k); bi[k] = yi + L * (r * p + k);
            }
#define OUT(j, R_, I_) { const double R = R_, Q = I_; br[j][i] = R * c[j - 1] - Q * d[j - 1]; bi[j][i] = R * d[j - 1] + Q * c[j - 1]; }
            if (r == 4) {
#pragma omp simd
                for (I i = 0; i < L; ++i) {
                    const double s0 = ar[0][i] + ar[2][i], s1 = ar[0][i] - ar[2][i], s2 = ar[1][i] + ar[3][i], s3 = ar[1][i] - ar[3][i];
                    const double t0 = ai[0][i] + ai[2][i], t1 = ai[0][i] - ai[2][i], t2 = ai[1][i] + ai[3][i], t3 = ai[1][i] - ai[3][i];
                    br[0][i] = s0 + s2; bi[0][i] = t0 + t2;
                    OUT(1, s1 + t3, t1 - s3) OUT(2, s0 - s2, t0 - t2) OUT(3, s1 - t3, t1 + s3)
                }
            } else if (r == 2) {
#pragma omp simd
                for (I i = 0; i < L; ++i) {
                    const double u = ar[0][i] - ar[1][i], v = ai[0][i] - ai[1][i];
                    br[0][i] = ar[0][i] + ar[1][i]; bi[0][i] = ai[0][i] + ai[1][i];
                    OUT(1, u, v)
                }
            } else if (r == 3) {
                const double h = 0.86602540378443864676;
#pragma omp simd
                for (I i = 0; i < L; ++i) {
                    const double sr = ar[1][i] + ar[2][i], si = ai[1][i] + ai[2][i], dr = h * (ar[1][i] - ar[2][i]), di = h * (ai[1][i] - ai[2][i]);
                    const double mr = ar[0][i] - 0.5 * sr, mi = ai[0][i] - 0.5 * si;
                    br[0][i] = ar[0][i] + sr; bi[0][i] = ai[0][i] + si;
                    OUT(1, mr + di, mi - dr) OUT(2, mr - di, mi + dr)
                }
            } else {
                const double c1 = 0.30901699437494742410, c2 = -0.80901699437494742410, s1 = 0.95105651629515357212, s2 = 0.58778525229247312917;
#pragma omp simd
                for (I i = 0; i < L; ++i) {
                    const double a1 = ar[1][i] + ar[4][i], a2 = ar[2][i] + ar[3][i], b1 = ar[1][i] - ar[4][i], b2 = ar[2][i] - ar[3][i];
                    const double e1 = ai[1][i] + ai[4][i], e2 = ai[2][i] + ai[3][i], f1 = ai[1][i] - ai[4][i], f2 = ai[2][i] - ai[3][i];
                    br[0][i] = ar[0][i] + a1 + a2; bi[0][i] = ai[0][i] + e1 + e2;
                    const double p1 = ar[0][i] + c1 * a1 + c2 * a2, q1 = ai[0][i] + c1 * e1 + c2 * e2, p2 = ar[0][i] + c2 * a1 + c1 * a2, q2 = ai[0][i] + c2 * e1 + c1 * e2;
                    const double g1 = s1 * b1 + s2 * b2, h1 = s1 * f1 + s2 * f2, g2 = s2 * b1 - s1 * b2, h2 = s2 * f1 - s1 * f2;
                    OUT(1, p1 + h1, q1 - g1) OUT(2, p2 + h2, q2 - g2) OUT(3, p2 - h2, q2 + g2) OUT(4, p1 - h1, q1 + g1)
                }
            }
#undef OUT
        }
    }
};

struct Plan {
    I nx, nz, nq, Mx, Mz;
    Fft fx, fz;
    Plan(I a, I b, I c, I d, I e) : nx(a), nz(b), nq(c), Mx(d), Mz(e), fx(d), fz(e) {}
};
static const I P = 8;                                   // pairs of z lines transformed together in x

struct Work {                                           // buffers of one thread
    std::vector<double> z, x;
    Work(const Plan& p) : z(4 * p.Mz * p.nx), x(4 * p.Mx * P) {}
};
// one plane, z direction: amplitudes h[nz][nx] (complex) -> split arrays o[2][Mz][nx]
static void z_back(const Plan& p, Work& w, const double* h, double* o) {
    const I n = p.Mz * p.nx, Kz = (p.nz - 1) / 2;
    double *r = w.z.data(), *i = r + n, *r2 = i + n, *i2 = r2 + n;
    std::memset(r, 0, 2 * n * sizeof(double));
    for (I l = 0; l < p.nz; ++l) {
        const I L = l <= Kz ? l : l + p.Mz - p.nz;
        for (I m = 0; m < p.nx; ++m) { r[L * p.nx + m] = h[2 * (l * p.nx + m)]; i[L * p.nx + m] = h[2 * (l * p.nx + m) + 1]; }
    }
    const bool f = p.fz.run(p.nx, i, r, i2, r2);
    std::memcpy(o, f ? r2 : r, n * sizeof(double)); std::memcpy(o + n, f ? i2 : i, n * sizeof(double));
}
static void z_forw(const Plan& p, Work& w, const double* s, double* h) {      // also divides by Mx Mz
    const I n = p.Mz * p.nx, Kz = (p.nz - 1) / 2;
    double *r = w.z.data(), *i = r + n, *r2 = i + n, *i2 = r2 + n;
    std::memcpy(r, s, 2 * n * sizeof(double));
    if (p.fz.run(p.nx, r, i, r2, i2)) { r = r2; i = i2; }
    const double c = 1.0 / (double)(p.Mx * p.Mz);
    for (I l = 0; l < p.nz; ++l) {
        const I L = l <= Kz ? l : l + p.Mz - p.nz;
        for (I m = 0; m < p.nx; ++m) { h[2 * (l * p.nx + m)] = c * r[L * p.nx + m]; h[2 * (l * p.nx + m) + 1] = c * i[L * p.nx + m]; }
    }
}
// 2P lines z0 .. z0+2P-1, x direction: split s[2][Mz][nx] -> real g[Mx][2P] (columns 0..P-1 lines z0+c, P.. lines z0+P+c)
static void x_back(const Plan& p, Work& w, const double* s, I z0, double* g) {
    const I n = p.Mz * p.nx, N = p.Mx * P;
    double *r = w.x.data(), *i = r + N, *r2 = i + N, *i2 = r2 + N;
    std::memset(r, 0, 2 * N * sizeof(double));
    for (I c = 0; c < P; ++c) {
        const double *ar = s + (z0 + c) * p.nx, *ai = ar + n, *br = ar + P * p.nx, *bi = br + n;
        r[c] = ar[0]; i[c] = br[0];                                                      // kx = 0 is real after z
        for (I m = 1; m < p.nx; ++m) {
            r[m * P + c] = ar[m] - bi[m]; i[m * P + c] = ai[m] + br[m];
            r[(p.Mx - m) * P + c] = ar[m] + bi[m]; i[(p.Mx - m) * P + c] = br[m] - ai[m];
        }
    }
    if (p.fx.run(P, i, r, i2, r2)) { r = r2; i = i2; }
    for (I x = 0; x < p.Mx; ++x) for (I c = 0; c < P; ++c) { g[x * 2 * P + c] = r[x * P + c]; g[x * 2 * P + P + c] = i[x * P + c]; }
}
static void x_forw(const Plan& p, Work& w, const double* g, I z0, double* s) {
    const I n = p.Mz * p.nx, N = p.Mx * P;
    double *r = w.x.data(), *i = r + N, *r2 = i + N, *i2 = r2 + N;
    for (I x = 0; x < p.Mx; ++x) for (I c = 0; c < P; ++c) { r[x * P + c] = g[x * 2 * P + c]; i[x * P + c] = g[x * 2 * P + P + c]; }
    if (p.fx.run(P, r, i, r2, i2)) { r = r2; i = i2; }
    for (I c = 0; c < P; ++c) {
        double *ar = s + (z0 + c) * p.nx, *ai = ar + n, *br = ar + P * p.nx, *bi = br + n;
        ar[0] = r[c]; ai[0] = 0; br[0] = i[c]; bi[0] = 0;
        for (I m = 1; m < p.nx; ++m) {
            const double zr = r[m * P + c], zi = i[m * P + c], yr = r[(p.Mx - m) * P + c], yi = i[(p.Mx - m) * P + c];
            ar[m] = 0.5 * (zr + yr); ai[m] = 0.5 * (zi - yi); br[m] = 0.5 * (zi + yi); bi[m] = 0.5 * (yr - zr);
        }
    }
}

static const I SMALL = 20000;                            // below this many amplitudes one thread is quicker

extern "C" {

int chdns_version() { return 1; }

void* chdns_plan(I nx, I nz, I nq, I Mx, I Mz) {
    Plan* p = new Plan(nx, nz, nq, Mx, Mz);
    if (!p->fx.n || !p->fz.n || Mz % (2 * P) || Mx < 3 * nx - 2 || Mz < (3 * nz - 1) / 2) { delete p; return nullptr; }
    return p;
}
void chdns_free(void* p) { delete (Plan*)p; }

// one field, amplitudes [nq][nz][nx] <-> values [nq][Mz][Mx]
void chdns_to_physical(void* pl, const double* h, double* f) {
    const Plan& p = *(Plan*)pl;
#pragma omp parallel if (p.nq * p.nz * p.nx > SMALL)
    {
        Work w(p); std::vector<double> s(2 * p.Mz * p.nx), g(p.Mx * 2 * P);
#pragma omp for schedule(static)
        for (I q = 0; q < p.nq; ++q) {
            z_back(p, w, h + 2 * q * p.nz * p.nx, s.data());
            for (I z = 0; z < p.Mz; z += 2 * P) {
                x_back(p, w, s.data(), z, g.data());
                for (I c = 0; c < 2 * P; ++c) for (I x = 0; x < p.Mx; ++x) f[(q * p.Mz + z + c) * p.Mx + x] = g[x * 2 * P + c];
            }
        }
    }
}
void chdns_to_spectral(void* pl, const double* f, double* h) {
    const Plan& p = *(Plan*)pl;
#pragma omp parallel if (p.nq * p.nz * p.nx > SMALL)
    {
        Work w(p); std::vector<double> s(2 * p.Mz * p.nx), g(p.Mx * 2 * P);
#pragma omp for schedule(static)
        for (I q = 0; q < p.nq; ++q) {
            for (I z = 0; z < p.Mz; z += 2 * P) {
                for (I c = 0; c < 2 * P; ++c) for (I x = 0; x < p.Mx; ++x) g[x * 2 * P + c] = f[(q * p.Mz + z + c) * p.Mx + x];
                x_forw(p, w, g.data(), z, s.data());
            }
            z_forw(p, w, s.data(), h + 2 * q * p.nz * p.nx);
        }
    }
}

// H = u x omega, amplitudes to amplitudes.  With classes (nc > 0): cls[nz][nx] gives each wave (the mean too) a class and
// W[nc][nc][nc] a weight, H on class c = sum_ab W[a][b][c] (u_a x omega_b).  Returns max of |u|/dx + |v|/dy + |w|/dz.
double chdns_cross(void* pl, const double* u, const double* o, double* H, double dx, const double* dy, double dz,
                   I nc, const int32_t* cls, const double* W) {
    const Plan& p = *(Plan*)pl;
    const I hp = 2 * p.nz * p.nx, sp = 2 * p.Mz * p.nx, N = p.Mx * 2 * P, C = nc > 0 ? nc : 1;
    double top = 0;
#pragma omp parallel if (p.nq * hp > SMALL) reduction(max : top)
    {
        Work w(p);
        std::vector<double> s(6 * C * sp), r(3 * C * sp), g(6 * C * N), e(3 * N), t(3 * N), m(hp);
#pragma omp for schedule(static)
        for (I q = 0; q < p.nq; ++q) {
            for (int f = 0; f < 6; ++f) {
                const double* h = (f < 3 ? u : o) + ((f % 3) * p.nq + q) * hp;
                for (I c = 0; c < C; ++c) {
                    if (nc > 0) {
                        for (I k = 0; k < p.nz * p.nx; ++k) { const bool in = cls[k] == c; m[2 * k] = in ? h[2 * k] : 0; m[2 * k + 1] = in ? h[2 * k + 1] : 0; }
                        z_back(p, w, m.data(), &s[(c * 6 + f) * sp]);
                    } else z_back(p, w, h, &s[f * sp]);
                }
            }
            for (I z = 0; z < p.Mz; z += 2 * P) {
                for (I f = 0; f < 6 * C; ++f) x_back(p, w, &s[f * sp], z, &g[f * N]);
                const double cy = 1 / dy[q], cx = 1 / dx, cz = 1 / dz; double mx = 0;
                for (I i = 0; i < N; ++i) {
                    double a = 0, b = 0, d = 0;
                    for (I c = 0; c < C; ++c) { a += g[c * 6 * N + i]; b += g[(c * 6 + 1) * N + i]; d += g[(c * 6 + 2) * N + i]; }
                    mx = std::max(mx, std::fabs(a) * cx + std::fabs(b) * cy + std::fabs(d) * cz);
                }
                top = std::max(top, mx);
                for (I c = 0; c < C; ++c) {
                    std::fill(e.begin(), e.end(), 0.0);
                    for (I b = 0; b < C; ++b) {
                        const double* v = g.data();
                        if (nc > 0) {
                            std::fill(t.begin(), t.end(), 0.0); bool any = false;
                            for (I a = 0; a < C; ++a) {
                                const double x = W[(a * C + b) * C + c]; if (x == 0) continue;
                                any = true; const double* ga = &g[a * 6 * N];
                                for (I i = 0; i < 3 * N; ++i) t[i] += x * ga[i];
                            }
                            if (!any) continue;
                            v = t.data();
                        }
                        const double *u0 = v, *u1 = v + N, *u2 = v + 2 * N, *o0 = &g[(b * 6 + 3) * N], *o1 = o0 + N, *o2 = o1 + N;
                        double *e0 = e.data(), *e1 = e0 + N, *e2 = e1 + N;
#pragma omp simd
                        for (I i = 0; i < N; ++i) {
                            e0[i] += u1[i] * o2[i] - u2[i] * o1[i]; e1[i] += u2[i] * o0[i] - u0[i] * o2[i]; e2[i] += u0[i] * o1[i] - u1[i] * o0[i];
                        }
                    }
                    for (int f = 0; f < 3; ++f) x_forw(p, w, &e[f * N], z, &r[(c * 3 + f) * sp]);
                }
            }
            for (int f = 0; f < 3; ++f) {
                double* h = H + (f * p.nq + q) * hp;
                if (nc <= 0) { z_forw(p, w, &r[f * sp], h); continue; }
                for (I c = 0; c < C; ++c) {
                    z_forw(p, w, &r[(c * 3 + f) * sp], m.data());
                    for (I k = 0; k < p.nz * p.nx; ++k) if (cls[k] == c) { h[2 * k] = m[2 * k]; h[2 * k + 1] = m[2 * k + 1]; }
                }
            }
        }
    }
    return top;
}

// Basis tables, by parity: for psi, psi', psi'', chi, chi' the matrices T[t][par] of size [nq/2][number of j of parity par],
// at the points y > 0, packed one after the other as chdns.py lays them out (n0, n1 = numbers of even and odd j).
struct Tab { const double* m[2]; I n[2]; int sym; };     // sym: parity of the function for even j (0 even, 1 odd)
static void tables(const double* T, I hq, I nv, I ne, Tab* t) {
    for (int k = 0; k < 5; ++k) {
        const I n = k < 3 ? nv : ne;
        for (int par = 0; par < 2; ++par) { t[k].n[par] = (n + 1 - par) / 2; t[k].m[par] = T; T += hq * t[k].n[par]; }
        t[k].sym = k == 1 || k == 4;
    }
}
static const I CW = 32, RW = 2 * CW;                     // modes per block, doubles per block

// (a, b) -> u[3], omega[3] at the points, all waves but the mean, which is set to zero
void chdns_synth(I nx, I nz, I nq, I nv, I ne, const double* T, const double* kx, const double* kz, const double* a, const double* b,
                 double* u, double* o) {
    const I nm = nx * nz, hq = nq / 2;
    Tab t[5]; tables(T, hq, nv, ne, t);
#pragma omp parallel if (nx * nz * nq > SMALL)
    {
        std::vector<double> A(((nv > ne ? nv : ne) + 1) * RW), C[2], F[5];
        for (auto& c : C) c.resize(hq * RW);
        for (auto& f : F) f.resize(nq * RW);
#pragma omp for schedule(static)
        for (I m0 = 0; m0 < nm; m0 += CW) {
            const I nw = std::min(CW, nm - m0);
            for (int k = 0; k < 5; ++k) {
                const double* c = k < 3 ? a : b;
                for (int par = 0; par < 2; ++par) {
                    std::fill(A.begin(), A.end(), 0.0);
                    for (I j = 0; j < t[k].n[par]; ++j) std::memcpy(&A[j * RW], c + 2 * ((2 * j + par) * nm + m0), 2 * nw * sizeof(double));
                    gemm(hq, t[k].n[par], RW, t[k].m[par], A.data(), C[par].data());
                }
                for (I q = 0; q < hq; ++q) {              // point q of the table is y > 0: upper index nq/2 + q, mirror nq/2 - 1 - q
                    double *up = &F[k][(hq + q) * RW], *dn = &F[k][(hq - 1 - q) * RW];
                    const double *e = &C[t[k].sym][q * RW], *d = &C[1 - t[k].sym][q * RW];
                    for (I i = 0; i < RW; ++i) { up[i] = e[i] + d[i]; dn[i] = e[i] - d[i]; }
                }
            }
            for (I q = 0; q < nq; ++q) for (I w = 0; w < nw; ++w) {
                const I k = m0 + w; const double x = kx[k % nx], z = kz[k / nx], k2 = x * x + z * z;
                const I at = 2 * (q * nm + k), nn = 2 * nq * nm;
                if (k2 == 0) { for (int f = 0; f < 3; ++f) u[f * nn + at] = u[f * nn + at + 1] = o[f * nn + at] = o[f * nn + at + 1] = 0; continue; }
                const double* f[5]; for (int g = 0; g < 5; ++g) f[g] = &F[g][q * RW + 2 * w];
                const double r = 1 / k2;
                double L[2], ur[2], wr[2], ox[2], oz[2];
                for (int i = 0; i < 2; ++i) {
                    L[i] = f[2][i] - k2 * f[0][i];
                    ur[i] = (x * f[1][i] - z * f[3][i]) * r; wr[i] = (z * f[1][i] + x * f[3][i]) * r;
                    ox[i] = (z * L[i] + x * f[4][i]) * r; oz[i] = (z * f[4][i] - x * L[i]) * r;
                }
                u[at] = -ur[1]; u[at + 1] = ur[0]; u[nn + at] = f[0][0]; u[nn + at + 1] = f[0][1]; u[2 * nn + at] = -wr[1]; u[2 * nn + at + 1] = wr[0];
                o[at] = -ox[1]; o[at + 1] = ox[0]; o[nn + at] = f[3][0]; o[nn + at + 1] = f[3][1]; o[2 * nn + at] = -oz[1]; o[2 * nn + at + 1] = oz[0];
            }
        }
    }
}

// force H at the points -> right-hand sides:  Na_j = int k2 psi_j Hy - i psi_j' (kx Hx + kz Hz),  Nb_j = int chi_j i (kz Hx - kx Hz)
// T2: transposed tables times the weights, [n of parity][nq/2], order psi, psi', chi
void chdns_project(I nx, I nz, I nq, I nv, I ne, const double* T2, const double* kx, const double* kz, const double* H, double* Na, double* Nb) {
    const I nm = nx * nz, hq = nq / 2, nn = 2 * nq * nm;
    const double* M[3][2]; I n[3][2]; const int sym[3] = {0, 1, 0};
    for (int k = 0; k < 3; ++k) for (int par = 0; par < 2; ++par) { n[k][par] = ((k < 2 ? nv : ne) + 1 - par) / 2; M[k][par] = T2; T2 += hq * n[k][par]; }
#pragma omp parallel if (nx * nz * nq > SMALL)
    {
        std::vector<double> G[3], S(hq * RW), O((ne + 2) * RW), R[2];
        for (auto& g : G) g.resize(nq * RW);
        for (auto& r : R) r.resize((ne + 2) * RW);
#pragma omp for schedule(static)
        for (I m0 = 0; m0 < nm; m0 += CW) {
            const I nw = std::min(CW, nm - m0);
            for (auto& g : G) std::fill(g.begin(), g.end(), 0.0);
            for (I q = 0; q < nq; ++q) for (I w = 0; w < nw; ++w) {
                const I k = m0 + w; const double x = kx[k % nx], z = kz[k / nx], k2 = x * x + z * z; const I at = 2 * (q * nm + k), g = q * RW + 2 * w;
                const double *h0 = H + at, *h1 = h0 + nn, *h2 = h1 + nn;
                G[0][g] = k2 * h1[0]; G[0][g + 1] = k2 * h1[1];
                G[1][g] = x * h0[1] + z * h2[1]; G[1][g + 1] = -(x * h0[0] + z * h2[0]);
                G[2][g] = -(z * h0[1] - x * h2[1]); G[2][g + 1] = z * h0[0] - x * h2[0];
            }
            for (int par = 0; par < 2; ++par) std::fill(R[par].begin(), R[par].end(), 0.0);
            for (int k = 0; k < 3; ++k) for (int par = 0; par < 2; ++par) {
                const double sg = (par ^ sym[k]) ? -1 : 1;
                for (I q = 0; q < hq; ++q) {
                    const double *up = &G[k][(hq + q) * RW], *dn = &G[k][(hq - 1 - q) * RW]; double* s = &S[q * RW];
                    for (I i = 0; i < RW; ++i) s[i] = up[i] + sg * dn[i];
                }
                gemm(n[k][par], hq, RW, M[k][par], S.data(), O.data());
                if (k < 2) { for (I i = 0; i < n[k][par] * RW; ++i) R[par][i] += O[i]; }
                if (k == 1) for (I j = 0; j < n[k][par]; ++j) std::memcpy(Na + 2 * ((2 * j + par) * nm + m0), &R[par][j * RW], 2 * nw * sizeof(double));
                if (k == 2) for (I j = 0; j < n[k][par]; ++j) std::memcpy(Nb + 2 * ((2 * j + par) * nm + m0), &O[j * RW], 2 * nw * sizeof(double));
            }
        }
    }
}

// c <- solve (B + bt A) c' = (B - al A) c + g N + z No, B = p0 M + p1 D + p2 I, A = q0 M + q1 D + q2 I with
//   v:   B = k2 M + D,  A = nu (I + 2 k2 D + k4 M)          eta: B = M,  A = nu (I + k2 M)
// M, D symmetric with entries on the diagonal and 2 and 4 off it: band[3][n].  kind 0 v, 1 eta.
// al = bt = 0 gives the time derivative of the coefficients when keep = 0 drops the old c.  The mean is left at zero.
void chdns_advance(int kind, I nx, I nz, I n, const double* Mb, const double* Db, const double* kx, const double* kz, double nu,
                   double al, double bt, double g, const double* N, double zt, const double* No, double keep, double* c) {
    const I nm = nx * nz;
#pragma omp parallel if (nx * nz * n > SMALL)
    {
        std::vector<double> d(n * nx), l1(n * nx), l2(n * nx), r(2 * n * nx);
#pragma omp for schedule(static)
        for (I l = 0; l < nz; ++l) {
            const double z2 = kz[l] * kz[l];
            for (I j = 0; j < n; ++j) {
                const I J = j * nx;
                for (I m = 0; m < nx; ++m) {
                    double k2 = kx[m] * kx[m] + z2; if (k2 == 0) k2 = 1;
                    double s[3], e[3];
                    for (int h = 0; h < 3; ++h) {
                        const double M = j >= 2 * h ? Mb[h * n + j] : 0, D = j >= 2 * h ? Db[h * n + j] : 0, E = h == 0;
                        const double B = kind == 0 ? k2 * M + D : M, A = nu * (kind == 0 ? E + 2 * k2 * D + k2 * k2 * M : E + k2 * M);
                        s[h] = B + bt * A; e[h] = keep * (B - al * A);
                    }
                    const double* C = c + 2 * (l * nx + m); const I st = 2 * nm;
                    double x = e[0] * C[j * st], y = e[0] * C[j * st + 1];
                    if (j >= 2) { x += e[1] * C[(j - 2) * st]; y += e[1] * C[(j - 2) * st + 1]; }
                    if (j >= 4) { x += e[2] * C[(j - 4) * st]; y += e[2] * C[(j - 4) * st + 1]; }
                    for (int h = 1; h < 3; ++h) if (j + 2 * h < n) {
                        const I i = j + 2 * h; const double M = Mb[h * n + i], D = Db[h * n + i];
                        const double B = kind == 0 ? k2 * M + D : M, A = nu * (kind == 0 ? 2 * k2 * D + k2 * k2 * M : k2 * M), f = keep * (B - al * A);
                        x += f * C[i * st]; y += f * C[i * st + 1];
                    }
                    const I at = 2 * (j * nm + l * nx + m);
                    x += g * N[at]; y += g * N[at + 1];
                    if (zt != 0) { x += zt * No[at]; y += zt * No[at + 1]; }
                    const double b2 = j >= 4 ? s[2] / d[J - 4 * nx + m] : 0;
                    const double b1 = j >= 2 ? (s[1] - (j >= 4 ? s[2] * l1[J - 2 * nx + m] : 0)) / d[J - 2 * nx + m] : 0;
                    double dd = s[0];
                    if (j >= 2) { dd -= b1 * b1 * d[J - 2 * nx + m]; x -= b1 * r[2 * (J - 2 * nx + m)]; y -= b1 * r[2 * (J - 2 * nx + m) + 1]; }
                    if (j >= 4) { dd -= b2 * b2 * d[J - 4 * nx + m]; x -= b2 * r[2 * (J - 4 * nx + m)]; y -= b2 * r[2 * (J - 4 * nx + m) + 1]; }
                    d[J + m] = dd; l1[J + m] = b1; l2[J + m] = b2; r[2 * (J + m)] = x; r[2 * (J + m) + 1] = y;
                }
            }
            for (I j = n - 1; j >= 0; --j) for (I m = 0; m < nx; ++m) {
                const I J = j * nx + m; double x = r[2 * J] / d[J], y = r[2 * J + 1] / d[J];
                if (j + 2 < n) { const I K = J + 2 * nx; x -= l1[K] * r[2 * K]; y -= l1[K] * r[2 * K + 1]; }
                if (j + 4 < n) { const I K = J + 4 * nx; x -= l2[K] * r[2 * K]; y -= l2[K] * r[2 * K + 1]; }
                r[2 * J] = x; r[2 * J + 1] = y;
            }
            for (I j = 0; j < n; ++j) std::memcpy(c + 2 * (j * nm + l * nx), &r[2 * j * nx], 2 * nx * sizeof(double));
            if (l == 0) for (I j = 0; j < n; ++j) if (kx[0] == 0 && kz[0] == 0) c[2 * j * nm] = c[2 * j * nm + 1] = 0;
        }
    }
}
}
