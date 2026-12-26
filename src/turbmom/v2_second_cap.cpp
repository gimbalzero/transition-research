// The cap of form 1c by its dual, many problems at once: the same method as v2_second_cap.py (see there), for speed.
// Matrices are n x n, Hermitian, column by column (a row-by-row array is read as the conjugate problem, whose answer is the conjugate).
#include <algorithm>
#include <cmath>
#include <complex>
#include <vector>
typedef std::complex<double> Z;
typedef std::vector<Z> Mat;
typedef std::vector<double> Vec;
extern "C" {
void scipy_zgemm_(const char*, const char*, const int*, const int*, const int*, const Z*, const Z*, const int*, const Z*, const int*, const Z*, Z*, const int*);
void scipy_zheevd_(const char*, const char*, const int*, Z*, const int*, double*, Z*, const int*, double*, const int*, int*, const int*, int*);
void scipy_zpotrf_(const char*, const int*, Z*, const int*, int*);
void scipy_zpotri_(const char*, const int*, Z*, const int*, int*);
}
static Mat mul(int n, const Mat& A, const Mat& B, char ta = 'N', char tb = 'N') {
    Mat C(n * n);
    Z one(1), zero(0);
    scipy_zgemm_(&ta, &tb, &n, &n, &n, &one, A.data(), &n, B.data(), &n, &zero, C.data(), &n);
    return C;
}
static bool eig(int n, Mat& A, Vec& w, bool vectors) {
    char job = vectors ? 'V' : 'N';
    int lw = 2 * n + n * n + 8, lr = 1 + 5 * n + 2 * n * n + 8, li = 3 + 5 * n + 8, info = 0;
    std::vector<Z> work(lw);
    Vec rw(lr);
    std::vector<int> iw(li);
    w.assign(n, 0);
    for (const Z& a : A) if (!std::isfinite(a.real()) || !std::isfinite(a.imag())) return false;
    scipy_zheevd_(&job, "U", &n, A.data(), &n, w.data(), work.data(), &lw, rw.data(), &lr, iw.data(), &li, &info);
    return info == 0;
}
static void sym(int n, Mat& A) {
    for (int j = 0; j < n; j++)
        for (int i = 0; i <= j; i++) { Z a = 0.5 * (A[i + n * j] + std::conj(A[j + n * i])); A[i + n * j] = a; A[j + n * i] = std::conj(a); }
}
static Mat scaled(int n, const Mat& A, const Vec& d) {
    Mat B(A);
    for (int j = 0; j < n; j++) for (int i = 0; i < n; i++) B[i + n * j] *= d[i] * d[j];
    return B;
}
struct State { Mat Lh, M, P, V, Phi; Vec x; double err; bool ok; };

static State state(int n, const Mat& S, const Vec& r, const Vec& Ji, const Mat& Lh) {
    State s;
    s.ok = false; s.err = 1e300; s.Lh = Lh;
    Mat A = scaled(n, Lh, Ji);
    for (int i = 0; i < n; i++) A[i + n * i] += 1.0;
    int info = 0;
    scipy_zpotrf_("U", &n, A.data(), &n, &info);
    if (info) return s;
    scipy_zpotri_("U", &n, A.data(), &n, &info);
    if (info) return s;
    for (int j = 0; j < n; j++) for (int i = 0; i < j; i++) A[j + n * i] = std::conj(A[i + n * j]);
    s.M = A;
    s.P = mul(n, mul(n, s.M, S), s.M);
    sym(n, s.P);
    Mat X = scaled(n, s.P, Ji);
    for (int i = 0; i < n * n; i++) X[i] += Lh[i];
    for (int i = 0; i < n; i++) X[i + n * i] -= r[i] * Ji[i] * Ji[i];
    sym(n, X);
    if (!eig(n, X, s.x, true)) return s;
    s.V = X;
    s.Phi = mul(n, mul(n, s.V, Lh, 'C', 'N'), s.V);
    double e = 0;
    for (int i = 0; i < n; i++) s.Phi[i + n * i] -= std::max(s.x[i], 0.0);
    for (const Z& a : s.Phi) e += std::norm(a);
    s.err = std::sqrt(e);
    s.ok = std::isfinite(s.err);
    return s;
}
static double dot(const Mat& a, const Mat& b) { double s = 0; for (size_t i = 0; i < a.size(); i++) s += a[i].real() * b[i].real() + a[i].imag() * b[i].imag(); return s; }

// Newton from `start` (or from the answer for shared motions); returns the state, the relative miss of the demand, and whether all conditions hold
static const double SCALES[8][2] = {{0.25, 1}, {0.25, 3}, {0.125, 1}, {0, 1}, {0.375, 3}, {0.375, 10}, {0.5, 3}, {0.125, 0.3}};
static bool newton(int n, const Mat& S, const Vec& r, const Mat* start, double tol, State& s, double& over, int& cuts, int scale) {
    Vec q(n), J(n), Ji(n), a;
    double size = 0, sum = 0;
    for (int i = 0; i < n; i++) { q[i] = 1 / std::sqrt(r[i]); J[i] = SCALES[scale][1] * std::pow(r[i], SCALES[scale][0]); Ji[i] = 1 / J[i]; size = std::max(size, std::max(J[i] * J[i], r[i] / (J[i] * J[i]))); sum += r[i]; }
    Mat W = scaled(n, S, q);
    over = 1e300; cuts = 0;
    if (!eig(n, W, a, true)) return false;
    if (a[n - 1] <= 1 + tol) {
        s.M.assign(n * n, 0); s.Lh.assign(n * n, 0);
        for (int i = 0; i < n; i++) s.M[i + n * i] = 1;
        over = std::max(a[n - 1] - 1, 0.0);
        return true;
    }
    Mat Lh;
    if (start) Lh = *start;
    else {
        Mat Y(W);
        for (int j = 0; j < n; j++) { double f = std::max(std::sqrt(std::max(a[j], 0.0)) - 1, 0.0); for (int i = 0; i < n; i++) Y[i + n * j] *= f; }
        Lh = scaled(n, mul(n, Y, W, 'N', 'C'), J);
        sym(n, Lh);
    }
    s = state(n, S, r, Ji, Lh);
    if (!s.ok) return false;
    std::vector<char> act(n * n);
    Vec Wt(n * n), dia(n * n);
    for (int round = 0; round < 60 && s.err > 1e-13 * size; round++) {
        Mat Mh = mul(n, mul(n, s.V, scaled(n, s.M, Ji), 'C', 'N'), s.V), Ph = mul(n, mul(n, s.V, scaled(n, s.P, Ji), 'C', 'N'), s.V);
        Mat Hf(n * n);
        Vec th(n * n);
        for (int j = 0; j < n; j++) for (int i = 0; i < n; i++) {
            bool pi = s.x[i] > 0, pj = s.x[j] > 0;
            double t = pi && pj ? 1 : (pi != pj ? std::max(s.x[i], s.x[j]) / (std::abs(s.x[i]) + std::abs(s.x[j])) : 0);
            int k = i + n * j;
            th[k] = t; act[k] = t > 1e-14;
            if (!act[k]) Hf[k] = -s.Phi[k];
            Wt[k] = act[k] ? (1 - t) / t : 0;
            dia[k] = Wt[k] + Mh[i + n * i].real() * Ph[j + n * j].real() + Mh[j + n * j].real() * Ph[i + n * i].real();
        }
        auto both = [&](const Mat& h) { Mat t = mul(n, mul(n, Mh, h), Ph), o(n * n);
            for (int j = 0; j < n; j++) for (int i = 0; i < n; i++) o[i + n * j] = t[i + n * j] + std::conj(t[j + n * i]);
            return o; };
        Mat T = both(Hf), b(n * n), x(n * n), z(n * n), p;
        for (int k = 0; k < n * n; k++) if (act[k]) { b[k] = -s.Phi[k] / th[k] - T[k]; x[k] = b[k] / dia[k]; }
        double b2 = std::sqrt(dot(b, b));
        if (b2 > 0) {
            Mat o = both(x), rr(b);
            for (int k = 0; k < n * n; k++) if (act[k]) { rr[k] -= Wt[k] * x[k] + o[k]; z[k] = rr[k] / dia[k]; }
            p = z;
            double rz = dot(rr, z);
            for (int it = 0; it < 400 && std::sqrt(dot(rr, rr)) > 1e-10 * b2; it++) {
                Mat g = both(p);
                for (int k = 0; k < n * n; k++) g[k] = act[k] ? g[k] + Wt[k] * p[k] : Z(0);
                double pq = dot(p, g);
                if (!(pq > 0 && rz > 0)) break;
                double al = rz / pq;
                for (int k = 0; k < n * n; k++) if (act[k]) { x[k] += al * p[k]; rr[k] -= al * g[k]; z[k] = rr[k] / dia[k]; }
                double old = rz;
                rz = dot(rr, z);
                for (int k = 0; k < n * n; k++) p[k] = z[k] + rz / old * p[k];
            }
        }
        for (int k = 0; k < n * n; k++) x[k] += Hf[k];
        Mat step = mul(n, mul(n, s.V, x), s.V, 'N', 'C');
        double al = 1;
        bool moved = false;
        while (al > 1e-4) {
            Mat nw(n * n);
            for (int k = 0; k < n * n; k++) nw[k] = s.Lh[k] + al * step[k];
            sym(n, nw);
            State g = state(n, S, r, Ji, nw);
            if (g.ok && g.err < (1 - 1e-4 * al) * s.err) { s = g; moved = true; break; }
            al *= 0.5;
        }
        if (!moved) break;
    }
    Mat D(s.P);
    for (int i = 0; i < n; i++) D[i + n * i] -= r[i];
    double gap = 0;
    Mat Lam = scaled(n, s.Lh, Ji);
    for (int k = 0; k < n * n; k++) gap -= (Lam[k] * std::conj(D[k])).real();
    D = scaled(n, D, q);
    Vec w;
    if (!eig(n, D, w, false)) return false;
    over = std::max(w[n - 1], 0.0);
    if (!eig(n, Lam, w, false)) return false;
    for (double v : w) cuts += v > 1e-4;
    return over < 1e-6 && std::abs(gap) < 1e-8 * sum && w[0] > -1e-6;
}

extern "C" void caps(int count, int n, const Z* S, const double* r, const int* first, Z* M, double* over, int* cuts, int* ok, int threads) {
#pragma omp parallel for schedule(dynamic, 4) num_threads(threads)
    for (int c = 0; c < count; c++) {
        int f = first[c], k = n - f;
        const Z* Sc = S + (size_t)c * n * n;
        Mat A(k * k);
        Vec rk(r + (size_t)c * n + f, r + (size_t)(c + 1) * n);
        for (int j = 0; j < k; j++) for (int i = 0; i < k; i++) A[i + k * j] = Sc[(i + f) + (size_t)n * (j + f)];
        sym(k, A);
        State s;
        bool good = false;
        for (int q = 0; q < 8 && !good; q++) good = newton(k, A, rk, nullptr, 1e-9, s, over[c], cuts[c], q);
        if (!good) {                                                  // walk from R, where M = 1, to S
            double at = 0, step = 0.25;
            Mat start;
            while (at < 1 && step > 1e-4) {
                double to = std::min(1.0, at + step);
                Mat B(A);
                for (Z& b : B) b *= to;
                for (int i = 0; i < k; i++) B[i + k * i] += (1 - to) * rk[i];
                State g;
                double o; int cu;
                if (newton(k, B, rk, start.empty() ? nullptr : &start, 1e-9, g, o, cu, 1)) { at = to; start = g.Lh; step *= 2; s = g; over[c] = o; cuts[c] = cu; }
                else step *= 0.4;
            }
            good = at >= 1;
        }
        ok[c] = good;
        Z* Mc = M + (size_t)c * n * n;
        std::fill(Mc, Mc + n * n, Z(0));
        if (!s.M.empty()) for (int j = 0; j < k; j++) for (int i = 0; i < k; i++) Mc[(i + f) + (size_t)n * (j + f)] = s.M[i + k * j];
    }
}
