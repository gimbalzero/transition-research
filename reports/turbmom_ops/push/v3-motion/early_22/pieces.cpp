// Early powers of t of the exchange, form and pairs, no viscosity (../early_22.md).  usage: pieces dk N [file of rates, one a size]  > "k a E L_k L_partners A | P: ..." per size
// flux density X_k = a t + b t^3; start U = c k^2 exp(-2k^2/9), 1 a component.  Coefficients: round.cpp's (b6af0e005): T, h (form), P and D (pairs).
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
struct Co { double T, h, P, D; };
static Co coef(double k, double q, double m, double w) {
  double c = (m * m - k * k - q * q) / (2 * k * q); c = min(1., max(-1., c)); double s = sqrt(1 - c * c), Q[3] = {q * s, 0, q * c}, M[3] = {q * s, 0, k + q * c}, K[3] = {0, 0, k};
  auto pr = [](const double* n, const double* v, double* o) { double n2 = n[0] * n[0] + n[1] * n[1] + n[2] * n[2], d = (n[0] * v[0] + n[1] * v[1] + n[2] * v[2]) / n2; for (int i = 0; i < 3; i++) o[i] = v[i] - d * n[i]; };
  double Qk[3], Mk[3], MQk[3], QMk[3]; pr(Q, K, Qk); pr(M, K, Mk); pr(M, Qk, MQk); pr(Q, Mk, QMk); double kQk = k * Qk[2], m2 = m * m, pm = (1 - M[0] * M[0] / m2 + 1) / 2; Co o;
  double x = (m * m + q * q - k * k) / (2 * m * q), y = (k * k + q * q - m * m) / (2 * k * q), z = (k * k + m * m - q * q) / (2 * k * m), W = 2 * M_PI / k * q * m * w;
  o.T = 4 * M_PI * k * m * q * (m / k * (x * y + z * z * z)) * w; o.h = W * 2 * kQk * (Q[0] * Q[0] / 2) / m2;
  o.P = W * (kQk * pm + (MQk[0] + QMk[0]) * Q[0] / 2 + Qk[0] * Mk[0] / 2); o.D = W * (kQk * pm + Mk[0] * Qk[0] / 2); return o; }
int main(int, char** v) {
  double dk = atof(v[1]); int N = atoi(v[2]); vector<double> U(N + 1), H(N + 1), P(N + 1), X1(N + 1), D(N + 1); double s = 0;
  for (int i = 1; i <= N; i++) { double k = i * dk; U[i] = k * k * exp(-2 * k * k / 9); s += 4 * M_PI * k * k * U[i] * dk; } for (auto& u : U) u *= 1.5 / s;
  auto all = [&](auto f) { 
#pragma omp parallel for schedule(dynamic, 1)
    for (int i = 1; i <= N; i++) for (int q = 1; q <= N; q++) for (int m = max(1, abs(i - q)); m <= min(N, i + q); m++) f(i, q, m, coef(i * dk, q * dk, m * dk, dk * dk * ((m == abs(i - q) || m == i + q) ? .5 : 1))); };
  all([&](int i, int q, int m, Co o) { X1[i] += o.T * U[q] * (U[m] - U[i]); H[i] += o.h * U[q]; P[i] += o.P * U[q]; D[i] += o.D * U[q] * U[m]; });
  if (v[3]) { FILE* f = fopen(v[3], "r"); for (int i = 1; i <= N; i++) if (fscanf(f, "%lf", &P[i]) != 1) return 2; }   // other forgetting rates in the pairs' place (one path); D is unchanged
  vector<double> E(N + 1), k_(N + 1), pa(N + 1), k2(N + 1), pa2(N + 1), A(N + 1);
  // int_0^t of r^2/2, (t-r)^2/2, r(t-r) is t^3/6 each.  U(r) = U0 + X1 r^2/2.  Form: C = g U(r), g = 1 - H (t-r)^2/2.  Pairs: G = 1 - P (t-r)^2/2, C = U(r) - P U0 (t-r)^2/2 + (X1/2) r (t-r).
  all([&](int i, int q, int m, Co o) { double u = U[q] * (U[m] - U[i]);
    E[i] += o.T / 6 * (X1[q] * (U[m] - U[i]) + U[q] * (X1[m] - X1[i])); k_[i] -= o.T / 6 * H[i] * u; pa[i] -= o.T / 6 * (H[q] + H[m]) * u; k2[i] -= o.T / 6 * P[i] * u; pa2[i] -= o.T / 6 * (P[q] + P[m]) * u;
    A[i] += o.T / 6 * (X1[q] / 2 * (U[m] - U[i]) + U[q] * (X1[m] - X1[i]) / 2); });
  for (int i = 1; i <= N; i++) printf("%.4f %.10e %.10e %.10e %.10e %.10e %.10e %.10e %.6e %.6e %.6e\n", i * dk, X1[i], E[i], k_[i], pa[i], k2[i], pa2[i], A[i], H[i], P[i], (2 * (D[i] - P[i] * U[i]) - X1[i]) / (fabs(X1[i]) + 1e-12)); }
