# Prior art: transported a1 for jets against wakes (D60), stage BEFORE

Stored verbatim (2026-12-15). The checker had no file or shell tool, and worked from the parent's summary of D60 (branch claude/principle-jets-derivation, 9d792dd7), not from the entry itself.

**Already known?** Mostly, but not for the wake. Eisfeld (DLR internal report 2017; AIAA Aviation 2019; AIAA J. 2020/21, read in full) shows three things:
- Self-preserving free shear flows have a layer where P = ε and the anisotropy b_ij is constant.
- The value of b_xy in that layer differs between the plane jet, the round jet and the mixing layer.
- These differences, through the model's calibration, "might be" the cause of the round-jet/plane-jet anomaly. The 2017 abstract says they explain it.

His conclusion is that one constant set cannot work: a model "switching automatically between ... tailored coefficients ... depending on the local flow type" is needed and "still being sought".

So the claim that a1 differs between free flows at equal P/ε (P/ε = 1) is published for jets and the mixing layer. The plane wake is not in his data. The identity l_m = a1^{3/2} L_k/(P/ε) is Bradshaw's dissipation length L_ε = τ^{3/2}/ε divided by P/ε, which is already covered by F27.

The opposite reading is also published. Rodi (1972, through Launder, Morse, Rodi & Spalding 1973, pp. 365–370, read) made C_μ = g(P/ε) and set g > 1 at the start of two wakes. That puts the weak-shear (wake) behaviour on P/ε.

**(a) Measured a1 and v²/k.** These come from Eisfeld's Table 2, layer averages; the conversions a1 = 2|b_xy| and v²/k = 2(b_yy + 1/3) are my arithmetic.

| Flow | Data | a1 | v²/k |
|---|---|---|---|
| Plane jet | Gutmark & Wygnanski | 0.292 ± 0.010 | 0.39 |
| Round jet | Hussein, Capp & George | 0.262 ± 0.028 | 0.53 |
| Mixing layer | Delville | 0.346 ± 0.006 | 0.50 |
| Mixing layer | Bell & Mehta, Mehta, Tavoularis & Corrsin | 0.328 ± 0.024 | 0.50 |
| Boundary layer | Bradshaw hypothesis | 0.30 | — |

- Launder et al. 1973 use k = |uv|/0.3 for every test flow, after Harsha & Lee 1970 (abstract not read).
- Morel, Torda & Bradshaw use a1 = 0.15 on q², which is 0.30 on k.
- No measured plane-wake a1 was found. Your 0.38 is unverified by me.
- Wake spreading depends on the generator and on forcing (Wygnanski, Champagne & Marasli 1986; Moser, Rogers & Ewing 1998). So scatter in the wake a1 is likely, but I did not verify it.

**(b) Models that transport v² or a1.**
- **BFA and SST do not transport a1.** Both hold it fixed: about 0.30 on k in BFA, 0.31 in the SST limiter.
- **Reynolds-stress models fail the anomaly.** Mean-flow and Reynolds-stress closures both give round > plane (Pope 1978, in an earlier check). An SSG round jet over-predicts by about 17% and a linear (LRR-type) model by about 30% (secondary snippet, unverified). In local equilibrium SSG gives a single |b_xy| = 0.160 (a1 = 0.32), which matches none of the three flows (Eisfeld Table 4). Recalibrating to the mixing layer fixes the mixing layer only.
- **v2-f (Durbin 1995) on free shear: no spreading-rate results found.** From memory and unverified: away from walls f relaxes to its homogeneous value, so equilibrium v²/k is a function of P/ε alone, and the anomaly persists (an earlier check noted this too).
- **Check of the remedy against the measured data.** In ν_t = C_μ v² T with P = ε, a1² = C_μ v²/k. With C_μ = 0.22 (from memory, unverified) this gives 0.29 for the plane jet, 0.33 for the mixing layer and 0.34 for the round jet. Measured values are 0.29, 0.33–0.35 and 0.26. A transported v²/k matches the plane jet and mixing layer but gets the round-jet a1 wrong in direction, because the round jet has more v²/k and less a1.

**(c) Tying the jet-wake difference to a1 explicitly.** For jets against the mixing layer, and for the round/plane anomaly, yes: Eisfeld 2017–2021. For jets against the wake, nothing was found.

**(d) Known failures and criticisms.**
- Anisotropy calibrated for one flow transfers to no other (Eisfeld).
- Inside one free flow the anisotropy is not constant toward the edges or on the centreline.
- Rodi's g(P/ε) needed initial g values set for each case.
- Coherent-structure objections to RANS for free shear flows (Brown & Roshko 1974).

**What is untried** (medium confidence, shallow search):
- a1 measured in the plane wake and compared with jets at equal P/ε;
- one transported-v² or transported-a1 model scored on the plane jet, round jet, wake and mixing layer with one constant set;
- the round jet's inverted v²/k-against-a1 ordering stated as a test for v²-based closures.

**Sources**
- Eisfeld, B. (2020/21). Characteristics of incompressible free shear flows and implications for turbulence modeling. AIAA J. (also AIAA Paper 2019-2962). https://elib.dlr.de/143459/1/Eisfeld.Anisotropie.AIAA-Journal.2020.pdf (read in full)
- Eisfeld, B. (2017). Reynolds stress anisotropy in self-preserving turbulent shear flows. DLR-IB-AS-BS-2017-106. https://elib.dlr.de/113887/ (abstract only)
- Launder, Morse, Rodi & Spalding (1973). NASA SP-321. https://ntrs.nasa.gov/citations/19730019433 (pp. 365–370 read)
- Harsha & Lee (1970). AIAA J. 8(8), 1508–1510. doi:10.2514/3.5932 (record only)
- Moser, Rogers & Ewing (1998). JFM 367, 255–289 (abstract only)
- Pope (1978), Morel, Torda & Bradshaw (1973), Durbin (1995): already in the register.

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: shallow
read_in_full: 1
nearest: Eisfeld 2017-2021 (DLR-IB 2017; AIAA J. 2020/21): constant-anisotropy layer at P=ε; b_xy differs between plane jet, round jet and mixing layer and is tied to the round/plane anomaly
difference: extends the a1 explanation to the plane wake and proposes transporting v²/a1 instead of flow-type coefficient switching; nearest work not excluded
would_change: a published plane-wake a1 compared with jets at equal P/ε (for example Eisfeld's 2017 report or a wake DNS) would move it to N1; the identity alone is N0 (Bradshaw dissipation length)
```

Parts rated separately: the identity is N0; "a1 differs between free flows at equal P/ε" is N1 (Eisfeld); "transport v² or a1" as the remedy is N0 as a model class (v2-f, Reynolds-stress models). The published data contradict that remedy for the round jet, by the arithmetic in (b) above, which uses C_μ = 0.22 from memory, unverified.
