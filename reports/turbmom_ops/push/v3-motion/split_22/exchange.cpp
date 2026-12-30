// The form's exchange formula with GIVEN energies and memories (../split_22.md).  g++ -O3 -march=native -fopenmp
// usage: exchange dk N nr dr FILE > "k X gain loss"     FILE: for i = 1..N, for s = 0..nr: U(k_i, r_s)  Gc(k_i; t, r_s)  Ga(k_i; t, r_s);  r_nr = t
//   X_k = sum_{q,m} b int_0^t dr [ Ga_k Cq Cm - Ga_m Cq Ck ],  C = Gc U(r):  two memories (averages) and one answer in each term. Ga = Gc = g gives the form (round.cpp: the same coefficient, trapezoid in r).
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
int main(int, char** v) {
  double dk = atof(v[1]), dr = atof(v[4]); int N = atoi(v[2]), R = atoi(v[3]) + 1;
  vector<double> C((N + 1) * R), G((N + 1) * R), X(N + 1), P(N + 1); FILE* f = fopen(v[5], "r");
  for (int i = 1; i <= N; i++) for (int s = 0; s < R; s++) { double u, c, a; if (fscanf(f, "%lf %lf %lf", &u, &c, &a) != 3) return puts("FILE TOO SHORT"), 2; C[i * R + s] = c * u; G[i * R + s] = a; }
#pragma omp parallel for schedule(dynamic, 1)
  for (int ik = 1; ik <= N; ik++) { double k = ik * dk, gain = 0, loss = 0;
    for (int iq = 1; iq <= N; iq++) for (int im = max(1, abs(ik - iq)); im <= min(N, ik + iq); im++) {
      double q = iq * dk, m = im * dk, x = (m * m + q * q - k * k) / (2 * m * q), y = (k * k + q * q - m * m) / (2 * k * q), z = (k * k + m * m - q * q) / (2 * k * m);
      double b = 4 * M_PI * k * m * q * (m / k * (x * y + z * z * z)) * dk * dk * ((im == abs(ik - iq) || im == ik + iq) ? .5 : 1), a = 0, l = 0;
      const double *gk = &G[ik * R], *gm = &G[im * R], *ck = &C[ik * R], *cq = &C[iq * R], *cm = &C[im * R];
#pragma omp simd reduction(+ : a, l)
      for (int s = 0; s < R; s++) { double w = (s == 0 || s == R - 1) ? dr / 2 : dr; a += w * gk[s] * cq[s] * cm[s]; l += w * gm[s] * cq[s] * ck[s]; }
      gain += b * a; loss += b * l; }
    X[ik] = gain; P[ik] = loss; }
  for (int i = 1; i <= N; i++) printf("%.6f %.12e %.12e %.12e\n", i * dk, X[i] - P[i], X[i], P[i]);
}
