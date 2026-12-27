// Plane channel, exact equations, with a weight on each class of trios of wall-parallel waves.
// Fourier in x and z (2/3 rule), Chebyshev collocation in y, v / omega_y form, RK3 with Crank-Nicolson viscosity, fixed pressure gradient.
// Trio weights: w[a][b][c], a the group of the carrying (advecting) swirl, b the carried one, c the one that is pushed.  Energy is kept
// class by class if w[a][b][c] = w[a][c][b].  The mean (0,0) always enters with weight 1.  Called from switch_channel.py.
#include <cmath>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <algorithm>
#ifndef REAL
#define REAL double
#endif
typedef REAL real;
typedef double v8 __attribute__((vector_size(64), aligned(64)));
template <class T> T* alloc(size_t n) { void* p = aligned_alloc(64, ((n * sizeof(T) + 63) / 64) * 64); memset(p, 0, ((n * sizeof(T) + 63) / 64) * 64); return (T*)p; }

struct FFT {                                  // Stockham, radix 4/2/3, on vectors of L reals (re) + L reals (im)
  int n, L; std::vector<int> rad; std::vector<real> tw[2]; std::vector<size_t> off; real *wa, *wb;
  void init(int n_, int L_) {
    n = n_; L = L_; int m = n; while (m % 4 == 0) { rad.push_back(4); m /= 4; } while (m % 2 == 0) { rad.push_back(2); m /= 2; }
    while (m % 3 == 0) { rad.push_back(3); m /= 3; } if (m != 1) abort();
    int len = n;
    for (int r : rad) { off.push_back(tw[0].size()); int mm = len / r;
      for (int p = 0; p < mm; p++) for (int k = 1; k < r; k++) for (int s = 0; s < 2; s++) {
        double a = 2 * M_PI * p * k / len * (s ? 1 : -1); tw[s].push_back(cos(a)); tw[s].push_back(sin(a)); }
      len = mm; }
    wa = alloc<real>((size_t)n * 2 * L); wb = alloc<real>((size_t)n * 2 * L);
  }
  // s = 1: exp(+i), s = 0: exp(-i), no scaling.  in[], out[]: pointers to vectors
  void run(real** in, real** out, int s) {
    int len = n, st = 1; std::vector<real*> a(in, in + n), b(n); int ns = rad.size(); const real sg = s ? 1 : -1;
    for (int is = 0; is < ns; is++) {
      int r = rad[is], m = len / r; real* w = (is % 2) ? wb : wa;
      for (int i = 0; i < n; i++) b[i] = (is == ns - 1) ? out[i] : w + (size_t)i * 2 * L;
      const real* t = &tw[s][off[is]];
      for (int p = 0; p < m; p++) { const real* tp = t + (size_t)p * (r - 1) * 2;
        for (int q = 0; q < st; q++) {
          if (r == 4) {
            const real *__restrict x0 = a[q + st * p], *__restrict x1 = a[q + st * (p + m)], *__restrict x2 = a[q + st * (p + 2 * m)], *__restrict x3 = a[q + st * (p + 3 * m)];
            real *__restrict y0 = b[q + st * 4 * p], *__restrict y1 = b[q + st * (4 * p + 1)], *__restrict y2 = b[q + st * (4 * p + 2)], *__restrict y3 = b[q + st * (4 * p + 3)];
            real c1 = tp[0], s1 = tp[1], c2 = tp[2], s2 = tp[3], c3 = tp[4], s3 = tp[5];
#pragma GCC ivdep
            for (int i = 0; i < L; i++) {
              real ar = x0[i] + x2[i], ai = x0[i + L] + x2[i + L], br = x0[i] - x2[i], bi = x0[i + L] - x2[i + L];
              real cr = x1[i] + x3[i], ci = x1[i + L] + x3[i + L], dr = -sg * (x1[i + L] - x3[i + L]), di = sg * (x1[i] - x3[i]);
              y0[i] = ar + cr; y0[i + L] = ai + ci;
              real er = br + dr, ei = bi + di; y1[i] = er * c1 - ei * s1; y1[i + L] = er * s1 + ei * c1;
              er = ar - cr; ei = ai - ci; y2[i] = er * c2 - ei * s2; y2[i + L] = er * s2 + ei * c2;
              er = br - dr; ei = bi - di; y3[i] = er * c3 - ei * s3; y3[i + L] = er * s3 + ei * c3; }
          } else if (r == 2) {
            const real *__restrict x0 = a[q + st * p], *__restrict x1 = a[q + st * (p + m)]; real *__restrict y0 = b[q + st * 2 * p], *__restrict y1 = b[q + st * (2 * p + 1)];
            real c1 = tp[0], s1 = tp[1];
#pragma GCC ivdep
            for (int i = 0; i < L; i++) { real er = x0[i] - x1[i], ei = x0[i + L] - x1[i + L]; y0[i] = x0[i] + x1[i]; y0[i + L] = x0[i + L] + x1[i + L];
              y1[i] = er * c1 - ei * s1; y1[i + L] = er * s1 + ei * c1; }
          } else {
            const real *__restrict x0 = a[q + st * p], *__restrict x1 = a[q + st * (p + m)], *__restrict x2 = a[q + st * (p + 2 * m)];
            real *__restrict y0 = b[q + st * 3 * p], *__restrict y1 = b[q + st * (3 * p + 1)], *__restrict y2 = b[q + st * (3 * p + 2)];
            real c1 = tp[0], s1 = tp[1], c2 = tp[2], s2 = tp[3]; const real h = sg * (real)0.86602540378443864676;
#pragma GCC ivdep
            for (int i = 0; i < L; i++) {
              real ar = x1[i] + x2[i], ai = x1[i + L] + x2[i + L], dr = -h * (x1[i + L] - x2[i + L]), di = h * (x1[i] - x2[i]);
              real br = x0[i] - (real)0.5 * ar, bi = x0[i + L] - (real)0.5 * ai; y0[i] = x0[i] + ar; y0[i + L] = x0[i + L] + ai;
              real er = br + dr, ei = bi + di; y1[i] = er * c1 - ei * s1; y1[i + L] = er * s1 + ei * c1;
              er = br - dr; ei = bi - di; y2[i] = er * c2 - ei * s2; y2[i + L] = er * s2 + ei * c2; }
          } } }
      a = b; len = m; st *= r; }
  }
};

struct Chan {
  int Kx, Kz, nx, nz, N, P, nm;               // modes kx 0..Kx, kz -Kz..Kz; grid nx, nz; N heights, P padded
  double ax, az, nu, dt; double *D, *D2, *Q, *Qi, *lam;     // column-major, P rows padded
  std::vector<double> ka, kb, k2; FFT fx, fz;
  double *phi, *v, *g, *U, *W, *Np, *Ng, *NpO, *NgO, *Lp, *Lg, *tmp, *tm2, *dv; double *hom;   // state and work
  double *NU, *NW, *NUO, *NWO;
  real *sp;                                   // spectral velocities u,v,w
  real *ph[3]; real *T[9]; real *scr, *cbuf; std::vector<real*> gph;       // physical fields, tensors
  int ng; std::vector<int> grp; std::vector<double> w; std::vector<char> dead; bool on;
  double stage; int hs;                       // for which stage the homogeneous solutions stand

  size_t S() const { return (size_t)nm * 2 * P; }
  int id(int i, int k) const { return i * (2 * Kz + 1) + k + Kz; }

  // C = A B^T style: out(vec) = M vec, for nv vectors of length P, M is P x N column-major
  void mul(const double* M, const double* x, double* y, int nv) const {
    int R = P / 8;
    for (int s = 0; s < nv; s += 4) { int c = std::min(4, nv - s);
      int r = 0; while (r < R) { int b = std::min(3, R - r);
        v8 z[4][3]; memset(z, 0, sizeof z);
        if (c == 4 && b == 3) { const double *x0 = x + s * P, *x1 = x0 + P, *x2 = x1 + P, *x3 = x2 + P;
          for (int j = 0; j < N; j++) { const v8* m = (const v8*)(M + (size_t)j * P) + r; v8 a = m[0], bb = m[1], cc = m[2];
            z[0][0] += a * x0[j]; z[0][1] += bb * x0[j]; z[0][2] += cc * x0[j]; z[1][0] += a * x1[j]; z[1][1] += bb * x1[j]; z[1][2] += cc * x1[j];
            z[2][0] += a * x2[j]; z[2][1] += bb * x2[j]; z[2][2] += cc * x2[j]; z[3][0] += a * x3[j]; z[3][1] += bb * x3[j]; z[3][2] += cc * x3[j]; }
        } else for (int j = 0; j < N; j++) { const v8* m = (const v8*)(M + (size_t)j * P) + r;
            for (int q = 0; q < c; q++) for (int e = 0; e < b; e++) z[q][e] += m[e] * x[(size_t)(s + q) * P + j]; }
        for (int q = 0; q < c; q++) for (int e = 0; e < b; e++) *((v8*)(y + (size_t)(s + q) * P) + r + e) = z[q][e];
        r += b; } }
    // rows beyond N must stay zero: M is padded with zeros
  }

  // two spectral fields (modes with flag) -> one packed physical field, re = A, im = B
  void toPhys(const real* A, const real* B, const char* use, real* out) {
    const size_t V = 2 * P; std::vector<real*> in(std::max(nx, nz)), ou(std::max(nx, nz)); real* zero = cbuf; memset(zero, 0, V * sizeof(real));
    real* col = cbuf + V; std::vector<char> any(2 * Kx + 1, 0);
    for (int ii = -Kx; ii <= Kx; ii++) { int i = abs(ii); bool hit = false;
      for (int k = 0; k < nz; k++) in[k] = zero;
      for (int k = -Kz; k <= Kz; k++) { int m = id(i, ii < 0 ? -k : k); if (!use[m]) continue; hit = true;
        real* c = col + (size_t)(k + Kz) * V; const real *a = A + (size_t)m * V, *b = B ? B + (size_t)m * V : zero; 
        if (ii >= 0) for (int j = 0; j < P; j++) { c[j] = a[j] - b[j + P]; c[j + P] = a[j + P] + b[j]; }
        else for (int j = 0; j < P; j++) { c[j] = a[j] + b[j + P]; c[j + P] = -a[j + P] + b[j]; }
        in[(k + nz) % nz] = c; }
      any[ii + Kx] = hit; if (!hit) continue;
      for (int k = 0; k < nz; k++) ou[k] = scr + ((size_t)(ii + Kx) * nz + k) * V; fz.run(in.data(), ou.data(), 1); }
    for (int k = 0; k < nz; k++) { for (int i = 0; i < nx; i++) in[i] = zero;
      for (int ii = -Kx; ii <= Kx; ii++) if (any[ii + Kx]) in[(ii + nx) % nx] = scr + ((size_t)(ii + Kx) * nz + k) * V;
      for (int i = 0; i < nx; i++) ou[i] = out + ((size_t)i * nz + k) * V; fx.run(in.data(), ou.data(), 1); }
  }
  // packed physical field -> adds to two tensors, only modes with flag; fac scales
  void toSpec(real* f, real* A, real* B, const char* use, int K) { bool only0 = K == 0;
    const size_t V = 2 * P; std::vector<real*> in(std::max(nx, nz)), ou(std::max(nx, nz)); real* dump = cbuf; const real nn = (real)(0.5 / ((double)nx * nz));
    for (int k = 0; k < nz; k++) {
      if (only0) { real* o = scr + ((size_t)Kx * nz + k) * V; memcpy(o, f + (size_t)k * V, V * sizeof(real));
        for (int i = 1; i < nx; i++) { const real* c = f + ((size_t)i * nz + k) * V; for (size_t j = 0; j < V; j++) o[j] += c[j]; } continue; }
      for (int i = 0; i < nx; i++) { in[i] = f + ((size_t)i * nz + k) * V; ou[i] = dump; }
      for (int ii = -K; ii <= K; ii++) ou[(ii + nx) % nx] = scr + ((size_t)(ii + Kx) * nz + k) * V; fx.run(in.data(), ou.data(), 0); }
    real* col = cbuf + V; // (2K+1) x (2Kz+1) results
    for (int ii = -K; ii <= K; ii++) { for (int k = 0; k < nz; k++) { in[k] = scr + ((size_t)(ii + Kx) * nz + k) * V; ou[k] = dump; }
      for (int k = -Kz; k <= Kz; k++) ou[(k + nz) % nz] = col + ((size_t)(ii + Kx) * (2 * Kz + 1) + k + Kz) * V; fz.run(in.data(), ou.data(), 0); }
    for (int i = 0; i <= K; i++) for (int k = -Kz; k <= Kz; k++) { int m = id(i, k); if (!use[m]) continue;
      const real *c = col + ((size_t)(i + Kx) * (2 * Kz + 1) + k + Kz) * V, *d = col + ((size_t)(-i + Kx) * (2 * Kz + 1) - k + Kz) * V;
      real *a = A + (size_t)m * V, *b = B ? B + (size_t)m * V : nullptr;
      for (int j = 0; j < P; j++) { a[j] += nn * (c[j] + d[j]); a[j + P] += nn * (c[j + P] - d[j + P]); }
      if (b) for (int j = 0; j < P; j++) { b[j] += nn * (c[j + P] + d[j + P]); b[j + P] += nn * (d[j] - c[j]); } }
  }

  void velocities(const double* v_, const double* g_, const double* U_, const double* W_) {     // -> sp
    mul(D, v_, dv, 2 * nm); size_t V = 2 * P;
    for (int m = 0; m < nm; m++) { real *u = sp + m * V, *vv = sp + S() + m * V, *ww = sp + 2 * S() + m * V; const double *d = dv + m * V, *gg = g_ + m * V, *vs = v_ + m * V;
      if (k2[m] == 0) { for (int j = 0; j < P; j++) { u[j] = U_[j]; ww[j] = W_[j]; u[j + P] = ww[j + P] = vv[j] = vv[j + P] = 0; } continue; }
      double a = ka[m] / k2[m], b = kb[m] / k2[m];
      for (int j = 0; j < P; j++) { u[j] = -(a * d[j + P] - b * gg[j + P]); u[j + P] = a * d[j] - b * gg[j]; ww[j] = -(b * d[j + P] + a * gg[j + P]); ww[j + P] = b * d[j] + a * gg[j];
        vv[j] = vs[j]; vv[j + P] = vs[j + P]; } }
  }

  // tensors T[3 i + j] = u_i u_j (j carries i) in spectral space.  full: total velocity, weight 1.  extra: sum over groups of (w - 1)
  void tensors(bool full) {
    size_t V = 2 * P, G = (size_t)nx * nz; std::vector<char> all(nm, 1); for (int q = 0; q < 9; q++) memset(T[q], 0, S() * sizeof(real));
    toPhys(sp, sp + S(), all.data(), ph[0]); toPhys(sp + 2 * S(), nullptr, all.data(), ph[1]);
    if (full) { static const int c1[3][2] = {{0, 1}, {2, 4}, {5, 8}};                 // uu,uv | uw,vv | vw,ww  (index 3i+j, i<=j)
      for (int q = 0; q < 3; q++) {
        for (size_t c = 0; c < G; c++) { const real *__restrict a = ph[0] + c * V, *__restrict b = ph[1] + c * V; real* __restrict o = ph[2] + c * V;
          if (q == 0) for (int j = 0; j < P; j++) { o[j] = a[j] * a[j]; o[j + P] = a[j] * a[j + P]; }
          else if (q == 1) for (int j = 0; j < P; j++) { o[j] = a[j] * b[j]; o[j + P] = a[j + P] * a[j + P]; }
          else for (int j = 0; j < P; j++) { o[j] = a[j + P] * b[j]; o[j + P] = b[j] * b[j]; } }
        toSpec(ph[2], T[c1[q][0]], T[c1[q][1]], all.data(), Kx); }
      memcpy(T[3], T[1], S() * sizeof(real)); memcpy(T[6], T[2], S() * sizeof(real)); memcpy(T[7], T[5], S() * sizeof(real)); }
    if (!on) return;
    // physical fields of the groups; the last by subtraction (total fluctuation is ph minus the mean)
    int z0 = id(0, 0); const real *mu = sp + z0 * V, *mw = sp + 2 * S() + z0 * V;
    std::vector<std::vector<char>> use(ng, std::vector<char>(nm, 0)); std::vector<int> o0(ng, 0);
    for (int m = 0; m < nm; m++) if (grp[m] >= 0) { use[grp[m]][m] = 1; o0[grp[m]] = std::max(o0[grp[m]], m / (2 * Kz + 1)); }
    int l = ng - 1;
    for (size_t c = 0; c < G; c++) { real *a = gph[2 * l] + c * V, *b = gph[2 * l + 1] + c * V; const real *pa = ph[0] + c * V, *pb = ph[1] + c * V;
      for (int j = 0; j < P; j++) { a[j] = pa[j] - mu[j]; a[j + P] = pa[j + P]; b[j] = pb[j] - mw[j]; } }
    for (int q = 0; q < l; q++) { toPhys(sp, sp + S(), use[q].data(), gph[2 * q]); toPhys(sp + 2 * S(), nullptr, use[q].data(), gph[2 * q + 1]);
      for (size_t c = 0; c < G * V; c++) gph[2 * l][c] -= gph[2 * q][c];
      for (size_t c = 0; c < G; c++) for (int j = 0; j < P; j++) gph[2 * l + 1][c * V + j] -= gph[2 * q + 1][c * V + j]; }
    for (int c = 0; c < ng; c++) { bool any = false; for (int a = 0; a < ng; a++) for (int b = 0; b < ng; b++) if (w[(a * ng + b) * ng + c] != 1.0) any = true; if (!any) continue;
      static const int pr[5][2] = {{0, 1}, {2, 3}, {4, 5}, {6, 7}, {8, -1}};
      for (int q = 0; q < 5; q++) { real* o = ph[2]; int i1 = pr[q][0] / 3, j1 = pr[q][0] % 3, i2 = pr[q][1] / 3, j2 = pr[q][1] % 3;
        for (size_t e = 0; e < G; e++) { real* oo = o + e * V; memset(oo, 0, V * sizeof(real));
          for (int b = 0; b < ng; b++) { real ad[3][256]; bool h = false; memset(ad, 0, sizeof ad);        // carrying velocity for carried group b
            for (int a = 0; a < ng; a++) { real f = (real)(w[(a * ng + b) * ng + c] - (full ? 1.0 : 0.0)); if (f == 0) continue; h = true; const real *A = gph[2 * a] + e * V, *B = gph[2 * a + 1] + e * V;
              for (int j = 0; j < P; j++) { ad[0][j] += f * A[j]; ad[1][j] += f * A[j + P]; ad[2][j] += f * B[j]; } }
            if (!h) continue; const real *A = gph[2 * b] + e * V, *B = gph[2 * b + 1] + e * V; const real* cb[3] = {A, A + P, B};
            const real *x1 = cb[i1], *y1 = ad[j1]; for (int j = 0; j < P; j++) oo[j] += x1[j] * y1[j];
            if (pr[q][1] >= 0) { const real *x2 = cb[i2], *y2 = ad[j2]; for (int j = 0; j < P; j++) oo[j + P] += x2[j] * y2[j]; } } }
        toSpec(o, T[pr[q][0]], pr[q][1] >= 0 ? T[pr[q][1]] : nullptr, use[c].data(), o0[c]); } }
  }

  // tensors -> Np (for lap v), Ng (for omega_y), NU, NW
  void rhs() {
    size_t V = 2 * P; double *a = tmp, *b = tm2; std::vector<double> rr(V);
    // a: k2 T22 - P0 -> D ; b: Q -> D2 ; dv: ikz T12 - ikx T32 -> D
    for (int m = 0; m < nm; m++) { const real* t[9]; for (int q = 0; q < 9; q++) t[q] = T[q] + m * V; double x = ka[m], z = kb[m], k = k2[m];
      double *A = a + m * V, *B = b + m * V, *C = dv + m * V;
      if (k == 0) { for (size_t j = 0; j < V; j++) { A[j] = B[j] = C[j] = 0; } for (int j = 0; j < P; j++) { C[j] = t[1][j]; C[j + P] = t[7][j]; } continue; }
      for (size_t j = 0; j < V; j++) A[j] = k * t[4][j] - (x * x * t[0][j] + x * z * ((double)t[2][j] + t[6][j]) + z * z * t[8][j]);
      for (int j = 0; j < P; j++) { B[j] = -(x * t[1][j + P] + z * t[7][j + P]); B[j + P] = x * t[1][j] + z * t[7][j];
        C[j] = -(z * t[1][j + P] - x * t[7][j + P]); C[j + P] = z * t[1][j] - x * t[7][j]; } }
    mul(D, a, Np, 2 * nm); mul(D2, b, Ng, 2 * nm); for (size_t j = 0; j < S(); j++) Np[j] += Ng[j]; mul(D, dv, Ng, 2 * nm);
    for (int m = 0; m < nm; m++) { const real* t[9]; for (int q = 0; q < 9; q++) t[q] = T[q] + m * V; double x = ka[m], z = kb[m], k = k2[m]; double *A = Np + m * V, *C = Ng + m * V;
      if (k == 0) { for (int j = 0; j < P; j++) { NU[j] = -C[j]; NW[j] = -C[j + P]; } for (int j = 0; j < N; j++) NU[j] += 1.0; for (size_t j = 0; j < V; j++) A[j] = C[j] = 0; continue; }
      for (int j = 0; j < P; j++) { A[j] += -k * (x * t[3][j + P] + z * t[5][j + P]); A[j + P] += k * (x * t[3][j] + z * t[5][j]); }
      for (size_t j = 0; j < V; j++) C[j] = x * z * ((double)t[0][j] - t[8][j]) + z * z * t[2][j] - x * x * t[6][j] - C[j]; }
  }

  void homog() {                              // for each stage and mode: phi1, phi2, v1, v2 (wall value 1 at one side) and the 2x2 inverse
    static const double be[3] = {37. / 160, 5. / 24, 1. / 6}; size_t V = 2 * P; std::vector<double> r(4 * P);
    double *x = alloc<double>(4 * P), *y = alloc<double>(4 * P), *z = alloc<double>(4 * P);
    for (int s = 0; s < 3; s++) for (int m = 0; m < nm; m++) { double* H = hom + ((size_t)s * nm + m) * (4 * P + 8); if (k2[m] == 0) continue; double b = nu * be[s] * dt;
      memset(x, 0, 4 * P * 8);                // phi = lift (linear) + interior; (1 + b k2) phi - b phi'' = 0
      double* yy = &r[0]; for (int j = 0; j < N; j++) yy[j] = grid[j];
      for (int j = 0; j < N; j++) { x[j] = -(1 + b * k2[m]) * 0.5 * (1 + yy[j]); x[j + P] = -(1 + b * k2[m]) * 0.5 * (1 - yy[j]); }
      mul(Qi, x, y, 2); for (int c = 0; c < 2; c++) for (int j = 0; j < N; j++) y[c * P + j] /= (1 + b * k2[m] - b * lam[j]);
      mul(Q, y, z, 2); for (int j = 0; j < N; j++) { z[j] += 0.5 * (1 + yy[j]); z[j + P] += 0.5 * (1 - yy[j]); }
      memcpy(H, z, V * 8); mul(Qi, z, y, 2); for (int c = 0; c < 2; c++) for (int j = 0; j < N; j++) y[c * P + j] /= (lam[j] - k2[m]); mul(Q, y, H + 2 * P, 2);
      mul(D, H + 2 * P, x, 2); double a11 = x[0], a21 = x[N - 1], a12 = x[P], a22 = x[P + N - 1], de = a11 * a22 - a12 * a21; double* M = H + 4 * P;
      M[0] = a22 / de; M[1] = -a12 / de; M[2] = -a21 / de; M[3] = a11 / de; }
    free(x); free(y); free(z);
  }
  std::vector<double> grid;

  void step() {
    static const double al[3] = {29. / 96, -3. / 40, 1. / 6}, be[3] = {37. / 160, 5. / 24, 1. / 6}, ga[3] = {8. / 15, 5. / 12, 3. / 4}, ze[3] = {0, -17. / 60, -5. / 12};
    size_t V = 2 * P, SS = S(); int z0 = id(0, 0);
    for (int s = 0; s < 3; s++) {
      velocities(v, g, U, W); tensors(true); rhs();
      if (s == 0) { mul(D2, phi, Lp, 2 * nm); mul(D2, g, Lg, 2 * nm);          // viscous terms from the state itself, so a resume is bit-identical
        for (int m = 0; m < nm; m++) for (size_t j = m * V; j < (m + 1) * V; j++) { Lp[j] = nu * (Lp[j] - k2[m] * phi[j]); Lg[j] = nu * (Lg[j] - k2[m] * g[j]); }
        mul(D2, U, LU, 1); mul(D2, W, LW, 1); for (int j = 0; j < P; j++) { LU[j] *= nu; LW[j] *= nu; } }
      double b = nu * be[s] * dt;
      for (size_t j = 0; j < SS; j++) { tmp[j] = phi[j] + dt * (al[s] * Lp[j] + ga[s] * Np[j] + ze[s] * NpO[j]); tm2[j] = g[j] + dt * (al[s] * Lg[j] + ga[s] * Ng[j] + ze[s] * NgO[j]); }
      memcpy(rp, tmp, SS * 8); memcpy(rg, tm2, SS * 8);
      // omega_y: zero at the walls
      mul(Qi, tm2, dv, 2 * nm); for (int m = 0; m < nm; m++) for (int c = 0; c < 2; c++) { double* d = dv + m * V + c * P; double q = 1 + b * k2[m]; for (int j = 0; j < N; j++) d[j] /= (q - b * lam[j]); }
      mul(Q, dv, g, 2 * nm);
      // lap v and v
      mul(Qi, tmp, dv, 2 * nm); for (int m = 0; m < nm; m++) for (int c = 0; c < 2; c++) { double* d = dv + m * V + c * P; double q = 1 + b * k2[m]; for (int j = 0; j < N; j++) d[j] /= (q - b * lam[j]); }
      mul(Q, dv, phi, 2 * nm);
      for (int m = 0; m < nm; m++) for (int c = 0; c < 2; c++) { double* d = dv + m * V + c * P; if (k2[m] == 0) continue; for (int j = 0; j < N; j++) d[j] /= (lam[j] - k2[m]); }
      mul(Q, dv, v, 2 * nm);
      for (int m = 0; m < nm; m++) { if (k2[m] == 0 || dead[m]) { memset(phi + m * V, 0, V * 8); memset(v + m * V, 0, V * 8); memset(g + m * V, 0, V * 8); memset(rp + m * V, 0, V * 8); memset(rg + m * V, 0, V * 8); continue; }
        double* H = hom + ((size_t)s * nm + m) * (4 * P + 8); double* M = H + 4 * P;
        for (int c = 0; c < 2; c++) { double *p = phi + m * V + c * P, *q = v + m * V + c * P; double d0 = 0, d1 = 0; for (int j = 0; j < N; j++) { d0 += D[(size_t)j * P] * q[j]; d1 += D[(size_t)j * P + N - 1] * q[j]; }
          double c1 = -(M[0] * d0 + M[1] * d1), c2 = -(M[2] * d0 + M[3] * d1);
          for (int j = 0; j < P; j++) { p[j] += c1 * H[j] + c2 * H[P + j]; q[j] += c1 * H[2 * P + j] + c2 * H[3 * P + j]; } } }
      for (size_t j = 0; j < SS; j++) { Lp[j] = (phi[j] - rp[j]) / (be[s] * dt); Lg[j] = (g[j] - rg[j]) / (be[s] * dt); }
      // mean flow, walls move with -shift
      for (int c = 0; c < 2; c++) { double *u = c ? W : U, *L = c ? LW : LU, *nn = c ? NW : NU, *no = c ? NWO : NUO; double wall = c ? 0 : -shift;
        for (int j = 0; j < N; j++) wrk[j] = u[j] - wall + dt * (al[s] * L[j] + ga[s] * nn[j] + ze[s] * no[j]); memcpy(wr2, wrk, P * 8);
        mul(Qi, wrk, wr3, 1); for (int j = 0; j < N; j++) wr3[j] /= (1 - b * lam[j]); mul(Q, wr3, wrk, 1);
        for (int j = 0; j < N; j++) { u[j] = wrk[j] + wall; L[j] = (wrk[j] - wr2[j]) / (be[s] * dt); } }
      std::swap(Np, NpO); std::swap(Ng, NgO); std::swap(NU, NUO); std::swap(NW, NWO); }
    (void)z0;
  }
  double *LU, *LW, *rp, *rg, *wrk, *wr2, *wr3; double shift;
};

extern "C" {
void* ch_new(int Kx, int Kz, int nx, int nz, int N, double ax, double az, double nu, double dt, double shift, const double* y, const double* D, const double* D2, const double* Q, const double* Qi, const double* lam) {
  Chan* c = new Chan; c->Kx = Kx; c->Kz = Kz; c->nx = nx; c->nz = nz; c->N = N; c->P = (N + 15) / 16 * 16; if (c->P > 256) abort(); c->ax = ax; c->az = az; c->nu = nu; c->dt = dt; c->shift = shift; c->nm = (Kx + 1) * (2 * Kz + 1);
  int P = c->P, nm = c->nm; auto pad = [&](const double* M) { double* o = alloc<double>((size_t)P * N); for (int j = 0; j < N; j++) for (int i = 0; i < N; i++) o[(size_t)j * P + i] = M[(size_t)i * N + j]; return o; };
  c->D = pad(D); c->D2 = pad(D2); c->Q = pad(Q); c->Qi = pad(Qi); c->lam = alloc<double>(P); memcpy(c->lam, lam, N * 8); c->grid.assign(y, y + N);
  for (int i = 0; i <= Kx; i++) for (int k = -Kz; k <= Kz; k++) { c->ka.push_back(ax * i); c->kb.push_back(az * k); c->k2.push_back(ax * ax * i * i + az * az * k * k); }
  c->fx.init(nx, P); c->fz.init(nz, P); size_t S = c->S(), G = (size_t)nx * nz * 2 * P;
  double** st[] = {&c->phi, &c->v, &c->g, &c->Np, &c->Ng, &c->NpO, &c->NgO, &c->Lp, &c->Lg, &c->tmp, &c->tm2, &c->dv, &c->rp, &c->rg}; for (auto p : st) *p = alloc<double>(S);
  double** sm[] = {&c->U, &c->W, &c->NU, &c->NW, &c->NUO, &c->NWO, &c->LU, &c->LW, &c->wrk, &c->wr2, &c->wr3}; for (auto p : sm) *p = alloc<double>(P);
  c->hom = alloc<double>((size_t)3 * nm * (4 * P + 8)); c->sp = alloc<real>(3 * S); for (int q = 0; q < 3; q++) c->ph[q] = alloc<real>(G); for (int q = 0; q < 9; q++) c->T[q] = alloc<real>(S);
  c->scr = alloc<real>((size_t)(2 * Kx + 1) * nz * 2 * P); c->cbuf = alloc<real>((size_t)((2 * Kx + 1) * (2 * Kz + 1) + 2 + nz) * 2 * P); c->dead.assign(nm, 0); c->on = false; c->ng = 0; c->homog(); return c; }
void ch_free(void* h) { Chan* c = (Chan*)h; double* a[] = {c->D, c->D2, c->Q, c->Qi, c->lam, c->phi, c->v, c->g, c->Np, c->Ng, c->NpO, c->NgO, c->Lp, c->Lg, c->tmp, c->tm2, c->dv, c->rp, c->rg, c->U, c->W, c->NU, c->NW, c->NUO, c->NWO, c->LU, c->LW, c->wrk, c->wr2, c->wr3, c->hom};
  for (auto p : a) free(p); real* b[] = {c->sp, c->ph[0], c->ph[1], c->ph[2], c->scr, c->cbuf, c->fx.wa, c->fx.wb, c->fz.wa, c->fz.wb}; for (auto p : b) free(p); for (auto p : c->T) free(p); for (auto p : c->gph) free(p); delete c; }
// grp[m]: group of each mode, -1 for the mean; w: ng^3 weights; dead: modes held at zero
void ch_weights(void* h, int ng, const int* grp, const double* w, const int* dead) { Chan* c = (Chan*)h; for (auto p : c->gph) free(p); c->gph.clear(); c->ng = ng; c->on = ng > 0; c->grp.assign(grp, grp + c->nm); c->w.assign(w, w + ng * ng * ng);
  for (int m = 0; m < c->nm; m++) c->dead[m] = dead[m]; for (int q = 0; q < 2 * ng; q++) c->gph.push_back(alloc<real>((size_t)c->nx * c->nz * 2 * c->P)); }
static void cp(Chan* c, double* a, double* b, bool in) { for (int m = 0; m < c->nm; m++) for (int q = 0; q < 2; q++) { double *x = a + ((size_t)m * 2 + q) * c->P, *y = b + ((size_t)m * 2 + q) * c->N; memcpy(in ? x : y, in ? y : x, c->N * 8); } }
// state: phi, v, g as [mode][re,im][height], U, W
void ch_state(void* h, double* phi, double* v, double* g, double* U, double* W, int in) { Chan* c = (Chan*)h; cp(c, c->phi, phi, in); cp(c, c->v, v, in); cp(c, c->g, g, in);
  if (in) { memcpy(c->U, U, c->N * 8); memcpy(c->W, W, c->N * 8); } else { memcpy(U, c->U, c->N * 8); memcpy(W, c->W, c->N * 8); } }
void ch_steps(void* h, int n) { Chan* c = (Chan*)h; for (int i = 0; i < n; i++) c->step(); }
void ch_vel(void* h, double* out) { Chan* c = (Chan*)h; c->velocities(c->v, c->g, c->U, c->W); size_t S = c->S(); for (int q = 0; q < 3; q++) for (int m = 0; m < c->nm; m++) for (int r = 0; r < 2; r++) for (int j = 0; j < c->N; j++) out[(((size_t)q * c->nm + m) * 2 + r) * c->N + j] = c->sp[q * S + ((size_t)m * 2 + r) * c->P + j]; }
// tensors of the weighted trios alone (full = 0) or of everything (full = 1)
void ch_tensors(void* h, int full, double* out) { Chan* c = (Chan*)h; c->velocities(c->v, c->g, c->U, c->W); c->tensors(full); for (int q = 0; q < 9; q++) for (int m = 0; m < c->nm; m++) for (int r = 0; r < 2; r++) for (int j = 0; j < c->N; j++) out[(((size_t)q * c->nm + m) * 2 + r) * c->N + j] = c->T[q][((size_t)m * 2 + r) * c->P + j]; }
}
