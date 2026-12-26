/* Exact equations on the waves of a small box, a sign for each trio, 16 draws at once (plan.md, conditions W1 to W9).
     du_k/dt = -S u_y x + 2 S k_x u_y k/k^2 - nu k^2 u + P_k (-i) sum_{p+q=k} c e(k,p,q) (k.u_q) u_p,     k = unit (a, b - s a, c),  ds/dt = S
   One wave of each pair k, -k is kept, u_{-k} = conj u_k.  Nothing is printed here, no seed is drawn here, signs and noise come from outside. */
#include <stdlib.h>
#include <string.h>
#define NB 2                                  /* blocks of 8 draws */
typedef double v8 __attribute__((vector_size(64)));
typedef v8 wave[6][NB];                       /* component m: real part 2m, imaginary part 2m+1 */

typedef struct {
    int H, T;                                 /* kept waves, trios (one of each mirror pair) */
    const int *tri;                           /* [T][3] kept wave of each leg */
    const int *side;                          /* [T][3] +1: the leg is the kept wave, -1: its mirror */
    const double *lab;                        /* [H][3] */
    double unit, nu, S, c;
    const unsigned char *flip;                /* [T][NB] bit j of block b: draw 8b+j has e = -1 */
    int nst; const int *st;                   /* stirred kept waves */
    double amp;                               /* kick: standard deviation of each of the four real numbers of a wave */
} box;

enum { LOST_FREE, LOST_ALL, MINUS_UV, MISS, KICKED, NACC };   /* sums over the steps; MISS: energy change less work plus loss, from step alone */

static void vectors(const box *b, double s, double (*k)[3], double *k2)
{
    for (int h = 0; h < b->H; h++) {
        const double *l = b->lab + 3 * h;
        k[h][0] = b->unit * l[0]; k[h][1] = b->unit * (l[1] - s * l[0]); k[h][2] = b->unit * l[2];
        k2[h] = k[h][0] * k[h][0] + k[h][1] * k[h][1] + k[h][2] * k[h][2];
    }
}

static v8 SIGN[256];
__attribute__((constructor)) static void table(void)
{
    for (int m = 0; m < 256; m++) for (int j = 0; j < 8; j++) SIGN[m][j] = m >> j & 1 ? -1.0 : 1.0;
}

/* the trio sum before projection: for the kept wave A of leg g, du_A = -i c e [(k_A.w_p) w_q + (k_A.w_q) w_p], w = conj u_leg if A is the leg itself, u_leg if A is its mirror */
static void trios(const box *b, double (*k)[3], const wave *restrict u, wave *restrict d)
{
    memset(d, 0, b->H * sizeof(wave));
    for (int t = 0; t < b->T; t++) {
        const int *w = b->tri + 3 * t, *z = b->side + 3 * t;
        v8 e[NB];
        for (int j = 0; j < NB; j++) e[j] = SIGN[b->flip[NB * t + j]] * b->c;
        for (int g = 0; g < 3; g++) {
            const int A = w[g], P = w[(g + 1) % 3], Q = w[(g + 2) % 3];
            const double sp = -z[g] * z[(g + 1) % 3], sq = -z[g] * z[(g + 2) % 3], *K = k[A];
            for (int j = 0; j < NB; j++) {
                const v8 px = u[P][0][j], py = u[P][2][j], pz = u[P][4][j], Px = sp * u[P][1][j], Py = sp * u[P][3][j], Pz = sp * u[P][5][j];
                const v8 qx = u[Q][0][j], qy = u[Q][2][j], qz = u[Q][4][j], Qx = sq * u[Q][1][j], Qy = sq * u[Q][3][j], Qz = sq * u[Q][5][j];
                const v8 ar = e[j] * (K[0] * px + K[1] * py + K[2] * pz), ai = e[j] * (K[0] * Px + K[1] * Py + K[2] * Pz);
                const v8 br = e[j] * (K[0] * qx + K[1] * qy + K[2] * qz), bi = e[j] * (K[0] * Qx + K[1] * Qy + K[2] * Qz);
                d[A][0][j] += ar * Qx + ai * qx + br * Px + bi * px;   d[A][1][j] -= ar * qx - ai * Qx + br * px - bi * Px;
                d[A][2][j] += ar * Qy + ai * qy + br * Py + bi * py;   d[A][3][j] -= ar * qy - ai * Qy + br * py - bi * Py;
                d[A][4][j] += ar * Qz + ai * qz + br * Pz + bi * pz;   d[A][5][j] -= ar * qz - ai * Qz + br * pz - bi * Pz;
            }
        }
    }
}

/* whole right-hand side at tilt s; r: loss in the waves not stirred, loss, -uv (left at 0 without shear), both waves of a pair counted */
static void rhs(const box *b, double s, const char *stirred, const wave *restrict u, wave *restrict d, v8 r[3][NB], double (*k)[3], double *k2)
{
    vectors(b, s, k, k2);
    if (b->c != 0) trios(b, k, u, d); else memset(d, 0, b->H * sizeof(wave));
    memset(r, 0, 3 * NB * sizeof(v8));
    for (int h = 0; h < b->H; h++) {
        const double *K = k[h], vis = b->nu * k2[h];
        for (int j = 0; j < NB; j++) {
            v8 n = {0};
            for (int ri = 0; ri < 2; ri++) {
                const v8 x = u[h][ri][j], y = u[h][2 + ri][j], z = u[h][4 + ri][j];
                v8 dot = (K[0] * d[h][ri][j] + K[1] * d[h][2 + ri][j] + K[2] * d[h][4 + ri][j]) / k2[h];
                dot -= 2 * b->S * K[0] / k2[h] * y;                      /* pressure of the main flow, along k like the projection */
                d[h][ri][j]     -= dot * K[0] + vis * x + b->S * y;
                d[h][2 + ri][j] -= dot * K[1] + vis * y;
                d[h][4 + ri][j] -= dot * K[2] + vis * z;
                n += x * x + y * y + z * z;
            }
            n *= 2 * vis;
            r[1][j] += n;
            if (!stirred[h]) r[0][j] += n;
            if (b->S != 0) r[2][j] -= 2 * (u[h][0][j] * u[h][2][j] + u[h][1][j] * u[h][3][j]);
        }
    }
}

static void energy(int H, const wave *u, v8 e[NB])       /* half the square, both waves of a pair */
{
    memset(e, 0, NB * sizeof(v8));
    for (int h = 0; h < H; h++) for (int m = 0; m < 6; m++) for (int j = 0; j < NB; j++) e[j] += u[h][m][j] * u[h][m][j];
}

/* one Gaussian kick at tilt s, across the present wave vector; g [stirred wave][4][16]: real and imaginary part along e1, then e2 */
void kick(const box *b, double s, wave *u, const double *g, v8 *acc)
{
    double (*k)[3] = malloc(b->H * sizeof *k), *k2 = malloc(b->H * sizeof *k2);
    v8 e0[NB], e1[NB];
    vectors(b, s, k, k2);
    energy(b->H, u, e0);
    for (int i = 0; i < b->nst; i++) {
        const int h = b->st[i];
        const double *K = k[h], *n = g + (size_t)i * 4 * 8 * NB;
        int m = 0;                                                       /* e1 across k and the axis least along k; a tie goes to the first, whatever the rounding */
        for (int a = 1; a < 3; a++) if (K[a] * K[a] < K[m] * K[m] - 1e-9 * k2[h]) m = a;
        double x[3] = {0}, y[3], q[3], z = 0;
        x[m] = 1;
        for (int a = 0; a < 3; a++) q[a] = K[(a + 1) % 3] * x[(a + 2) % 3] - K[(a + 2) % 3] * x[(a + 1) % 3];
        for (int a = 0; a < 3; a++) z += q[a] * q[a];
        z = 1 / __builtin_sqrt(z);
        for (int a = 0; a < 3; a++) q[a] *= z;
        z = 1 / __builtin_sqrt(k2[h]);
        for (int a = 0; a < 3; a++) y[a] = z * (K[(a + 1) % 3] * q[(a + 2) % 3] - K[(a + 2) % 3] * q[(a + 1) % 3]);
        for (int a = 0; a < 3; a++) for (int ri = 0; ri < 2; ri++) for (int j = 0; j < 8 * NB; j++)
            ((double *)u[h][2 * a + ri])[j] += b->amp * (n[ri * 8 * NB + j] * q[a] + n[(2 + ri) * 8 * NB + j] * y[a]);
    }
    energy(b->H, u, e1);
    for (int j = 0; j < NB; j++) acc[KICKED * NB + j] += e1[j] - e0[j];
    free(k); free(k2);
}

/* `steps` Runge-Kutta steps of fourth order from tilt s0, a kick after each of the first `kicks` of them; g [kick][stirred wave][4][16] */
void advance(const box *b, double s0, double dt, int steps, int kicks, wave *u, const double *g, v8 *acc)
{
    const size_t N = b->H * sizeof(wave), n6 = (size_t)b->H * 6 * NB;
    static const double A[4] = {0, 0.5, 0.5, 1}, W[4] = {1 / 6., 1 / 3., 1 / 3., 1 / 6.};
    wave *v = aligned_alloc(64, N), *d = aligned_alloc(64, N), *sum = aligned_alloc(64, N);
    double (*k)[3] = malloc(b->H * sizeof *k), *k2 = malloc(b->H * sizeof *k2);
    char *stirred = calloc(b->H, 1);
    for (int i = 0; i < b->nst; i++) stirred[b->st[i]] = 1;
    v8 *U = (v8 *)u, *V = (v8 *)v, *D = (v8 *)d, *X = (v8 *)sum;
    for (int n = 0; n < steps; n++) {
        v8 r[3][NB], w[3][NB], e0[NB], e1[NB];
        memset(w, 0, sizeof w);
        memset(sum, 0, N);
        energy(b->H, u, e0);
        for (int a = 0; a < 4; a++) {
            if (a) for (size_t i = 0; i < n6; i++) V[i] = U[i] + dt * A[a] * D[i]; else memcpy(v, u, N);
            rhs(b, s0 + b->S * (n + A[a]) * dt, stirred, (const wave *)v, d, r, k, k2);
            for (size_t i = 0; i < n6; i++) X[i] += W[a] * D[i];
            for (int q = 0; q < 3; q++) for (int j = 0; j < NB; j++) w[q][j] += dt * W[a] * r[q][j];
        }
        for (size_t i = 0; i < n6; i++) U[i] += dt * X[i];
        energy(b->H, u, e1);
        for (int j = 0; j < NB; j++) {
            for (int q = 0; q < 3; q++) acc[q * NB + j] += w[q][j];
            acc[MISS * NB + j] += e1[j] - e0[j] - b->S * w[2][j] + w[1][j];
        }
        if (n < kicks) kick(b, s0 + b->S * (n + 1) * dt, u, g + (size_t)n * b->nst * 4 * 8 * NB, acc);
    }
    free(v); free(d); free(sum); free(k); free(k2); free(stirred);
}

/* for the checks: the right-hand side once */
void once(const box *b, double s, const wave *u, wave *d, v8 *r)
{
    double (*k)[3] = malloc(b->H * sizeof *k), *k2 = malloc(b->H * sizeof *k2);
    char *stirred = calloc(b->H, 1);
    v8 q[3][NB];
    for (int i = 0; i < b->nst; i++) stirred[b->st[i]] = 1;
    rhs(b, s, stirred, u, d, q, k, k2);
    memcpy(r, q, sizeof q);
    free(k); free(k2); free(stirred);
}
