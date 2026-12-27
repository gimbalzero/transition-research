# The next order with the three-swirl answer solved for, on our nets (Sieghild, 27 December 2026)
**JUDGED (Gerhild, `judge/push_three_swirl_answer_derivation.md`, 27 December 2026): SOUND WITH LIMITS, for the paper work.** Equations and energy keeping are right. These corrections replace the text below:
1. Section 1, "In words: *three swirls ... crossed order.*" -> "The first dropped graph has five vertices and is crossed; from seven vertices on, uncrossed ones are dropped too."
2. Section 1, "time reversal with û shifted by du/dt is linear" -> "time reversal, u -> -u(-t), û -> û(-t) - u(-t)/F, is linear". After "Computed: 2e-4 at the second range" add "at 0.8 c0; 2e-3 at 1.5 c0".
3. Section 1, "The proof fails if" -> "The proof needs no cut in frequency, and N summed over all trios of a swirl. It fails if".
4. Section 1, "(c up to 2.5)" -> "(c up to 2.5, where my follower stopped; c = 4 was asked for)".
5. Section 2, "at most four lines are crossed, and each line" -> "with bare corners at most four lines are crossed; with solved corners any number. Each line". And "So a four-swirl state lives" -> "So every such state lives".
6. Section 2, "**No number is put in, but an assumption is:** while the four live they are strangers, apart from what (3) builds up again." -> "**No number is put in, but a choice is:** we stop after one loop. No physical reason for stopping there is known."
7. Section 5, "**The solution ends** near c = 4.1 to 4.7 (memory about 0.2), while the pair closure still has one at 0.07. Whether that is a fold or my iteration isn't known." -> "My follower stopped near c = 4.1 to 4.2; with smaller steps the solution goes on to at least 4.98 (65 frequencies) and 4.38 (129)." Book, "Why one trio's solution ends near a memory of 0.2." -> strike.
8. Section 6, "The order V² cancels, as it must; later orders don't." -> "At lowest order in the trio's own coupling V² cancels; V^4 doesn't. For strong carrying most of the hand-down is lost, as with pairs." Book, "Only the first order in the carrier's energy cancels." -> add "and only at lowest order in the trio's own coupling".
9. Answer (d) and section 3: "about eleven powers of ten" -> "eleven powers of ten at 65 frequencies, twelve to thirteen at the 129 to 257 we ask for". Book likewise.

Base c388f9e. **Label: HINT** (author's own numbers, screen-grade, three practice nets and one trio; the 40 not touched, no lines fixed).

**Answer.** (a) No number: yes. (b) Energy: yes, proved. (c) Without the correction it is the pair closure with whole memories: yes. (d) A net of six: about a minute. A wall at Re_tau 180: out of reach by about eleven powers of ten as written.
It also breaks an exact demand, slow carrying: less than the pair closure, but clearly.

## 1. The equations
Net: du_a/dt = -n_a u_a + c sum_t A^t_a u_b u_c + f_a, with sum over a of A^t_a = 0, white f of strength 2 n_a F_a, steady state. Fields: u, and û, which marks a nudge. Pair functions of one frequency w:
C_a = <u u>, G_a = <u û> (the answer), <û û> = 0. As a matrix, D_a = [[C, G], [G*, 0]]. Γ_t is the full vertex of trio t = (a,b,c), with one index (u or û) per leg. The bare one, γ_t, has only û on one leg: c A_a, c A_b, c A_c.

    (1) G_a = 1/(-i w + n_a - S_a) ,   C_a = |G_a|² (2 n_a F_a + N_a)
    (2) [S_a, N_a](w) = sum_t c A^t_a ∫dv/2π  D_b[u,y](v) D_c[u,z](w-v)  Γ_t[x y z](-w, v, w-v)         x = u gives S, x = û gives N
    (3) Γ_t = γ_t + sum over triangles of ∫dv/2π  Γ_A(a;x,y) Γ_B(b;x,z) Γ_C(c;y,z) D_x D_y D_z           all three inner vertices full
    (4) T_t = ∫∫ D_a D_b D_c Γ_t  (all legs u, equal times) ,    n_a (E_a - F_a) = c sum_t A^t_a T_t

- **Triangles on six swirls:** two per trio. One uses the other three faces (the ring; it carries the product of four trios' signs). One uses the same trio three times.
- **Vertices needed:** all seven index patterns per trio, i.e. ûuu (3), ûûu (3), ûûû (1). uuu is zero by causality. Leaving out the noise types (ûûu, ûûû) breaks both checks: equal feeding is missed by up to 9% and the energy balance by 0.04 instead of 2e-5 (`t10.log`).
- **Dropped, one thing:** graphs of (3) with two or more loops (first one: five full vertices, crossed). In words: *three swirls that meet others before they part never do so in crossed order.* Nothing else is dropped on the tetrahedron, where averages of two different swirls vanish by symmetry. First error: relative order c⁴ in the hand-down (pair closure c²); slopes measured on one net 3.7 and 1.6 (`t1.log`).
- **Known, not ours:** the Martin-Siggia-Rose vertex equation, the "one-loop order" of Flores & Fouvry.

**Energy: proof.** (2) and (3) come from one functional, Φ = γΓD³ - ½ΓΓD³ + (four Γ, six D). Stationary in Γ gives (3); its derivative by D is then (2). So the summed self-energy is symmetric, N is real (checked: 2e-8), and the equation for C is the same from both ends.
At equal times it is (4), with one and the same T_t for all three legs, because Γ_t is one object. sum A = 0 then gives sum n(E-F) = 0. The proof fails if the three inner vertices are treated unequally (say one bare, two full), or if index types are dropped.
*One temperature:* time reversal with û shifted by du/dt is linear and leaves the bare action unchanged, so C = E G and E = F hold exactly. Computed: 2e-4 at the second range, falling with the range.

**Possible averages: unknown, no proof.** The pair closure has N = a sum of squares. Here N = bare × full, which is not a square, so N(w) < 0 isn't excluded, and no model stands behind the cut. In every settled solve C(w) > 0 and all energies were positive, also with one swirl unfed (c up to 2.5). In time: not looked at.

## 2. What differs from the ring forms that died
F1 to F4 were equations for averages at one time; the four-swirl states needed a lifetime from outside (F1), a chosen ratio (F3), or a sentence hiding one (F4). Here cut any graph of (3) between two times: at most four lines are crossed, and each line is a swirl's own C or G from (1).
So a four-swirl state lives as long as its members' own memories multiplied. **No number is put in, but an assumption is:** while the four live they are strangers, apart from what (3) builds up again. 
Whether averages stay possible in time, which every four-swirl form that was run there failed, isn't answered.

## 3. Unknowns and cost
**A saving.** In ages the vertex round costs (steps)^5 (Flores & Fouvry: 62 h on 128 cores). In a steady state each triangle is *one* integral over frequency: (points)³.

| System | Unknowns, counted | One round | Against the mark |
|---|---|---|---|
| Six swirls, 65 / 129 / 257 frequencies (dw = 0.31, period 20) | 28 functions of two frequencies | 0.2 / 1.3 / about 10 s, timed | 30 to 80 s a solve, all three ranges |
| 28 swirls (8 points in space, 56 trios) | 4e7 bytes | seconds | minutes |
| 276 swirls (24 points, 2024 trios) | 2e9 bytes | 0.1 core hours | hours |
| Round box, 1000 triangle shapes, one frequency range | 2e9 | 1e2 core hours; more for a long range of sizes | dear |
| Wall, Re_tau 180 (224 waves, 64 heights) | 7e15 bytes | **3e11 core hours** | mark 3 a round (30 a solve): **1e11 over** |

All rows but the first are counts (`cost.py`), good to a power of ten at best. *Can a reduction without a chosen number close the gap?* Not shown by any:
- **Rates for memories:** saves about 1e5, leaves 1e6. Which rate stands for Γ isn't fixed: a choice. With shear an answer isn't one rate at all.
- **30 shapes per leg in height:** a tolerance, not physics. With rates it leaves about 1e3. The fast-sum report expects little from it.
- **Far partners as strangers:** exact only if ring signs are random. A fluid's are set by geometry, so this assumes the answer.
- **Only like-sized rings:** a chosen cut. A criterion almost exists: for a carrier, squares and rings cancel at second order, so the pair may be dropped together once its sum is below a tolerance. Beyond second order (3) doesn't cancel (section 6). PARKED.
- **All inner vertices bare:** needs no stored Γ. Erratic on the practice nets, some solves didn't settle.

## 4. The test on the 40
- **Truth:** Osmund's second table, h of both twins at the table's c.
- **Rivals:** pair closure with whole memories (set ring = 0, same program); OG rungs 1 and 2 (rates); inner vertices bare.
- **Readings:** larger of the twins' errors in ln h; largest error in ln E; twin gap D (sign on the 22 nets with |D| > 0.03, and size); nets without an answer, counted as misses.
- **Conditions on a solve:** follow it up from weak c (cold starts blew up on several cases that have an answer); 129 against 257 frequencies within an amount fixed before; balance (4).
- **Kills the form:** no clear gain over whole-memory pairs; wrong twin signs; many nets without answer; a negative C(w) or E. **Kills the core** ("four swirls live as long as their members"): the crossed graphs, computed, as large as the ring itself on nets that settle.
- **For somebody else to fix, since I have seen practice numbers:** every line, the tolerance on frequencies, what counts as no answer.
- **Worth more than the 40:** 5 to 8 points in space (10 to 28 swirls), where many rings with *geometric* signs meet and exact answers are still cheap; ten times the pushing with one swirl fed, where F1 to F4 gained nothing; the carrying test below.

## 5. Practice, a hint (`t2.log`, `t8.log`, `t5.log`; exact: random runs, error of h at most 0.1%)
Seeds 9001 to 9003, fixed before any solve, none dropped; ranges 129 and 257 were added after the first results. Errors in ln h, twin / twin. D = ln(h/h').

| Net, memory left | Pairs, whole memories | Full vertex (257 frequencies) | D: exact, pairs, full |
|---|---|---|---|
| 9001, 1/2 | +0.079 / +0.084 | -0.002 / -0.004 | 0.004, 0, 0.007 |
| 9002, 1/2 | +0.116 / +0.251 | +0.056 / +0.075 | 0.135, 0, 0.116 |
| 9003, 1/2 | +0.037 / +0.078 | -0.000 / -0.020 | 0.041, 0, 0.061 |
| 9001, 1/3 | +0.104 / +0.105 | -0.013 / -0.013 | 0.001, 0, 0.001 |
| 9002, 1/3 | +0.145 / +0.265 | +0.056 / +0.112 | 0.120, 0, 0.064 |
| 9003, 1/3 | +0.021 / +0.116 | +0.004 / -0.020 | 0.094, 0, 0.118 |

- *Frequencies:* 65 points gave 9002 at 1/3 as +0.055 on the worse twin; 129 and 257 give +0.110 and +0.112. The coarse range flatters. Between 129 and 257, h moves by at most 0.2%.
- *One trio, fed 0.1, 1, 0.1 (129 frequencies):* memory 0.72, 0.54, 0.33: full -0.012, -0.028, -0.047; pairs +0.165, +0.176, +0.177. **The solution ends** near c = 4.1 to 4.7 (memory about 0.2), while the pair closure still has one at 0.07. Whether that is a fold or my iteration isn't known.
- *Beyond the brief:* one carried trio and one trio with an unfed swirl. All computing: about 35 minutes, one thread (estimated).

## 6. Weakest point, and odds
**Slow carrying** (an exact demand). Let one slow swirl V carry a trio (k1+k2+k3 = 0, white stirring). Then the exact h doesn't depend on V at all. Computed (`t4.log`, 65 frequencies), carrying strength 0, 0.5, 1, 2:

    exact 0.285 0.285 0.284 0.283     pairs 0.299 0.280 0.236 0.162     full vertex 0.299 0.297 0.285 0.238

The order V² cancels, as it must; later orders don't. At the strongest carrying the full vertex loses 20% where pairs lose 46%. In a fluid with large slow swirls this error grows with their strength. Pairs are cured by reading on the moving fluid; I know no vertex equation of that kind.
Second: nothing protects possible averages. Third: only three nets, one ring each. Fourth: net 9002 is still 6 to 11% off.

**Odds (my guess):** passes a fair test on the 40: 70%. Still clearly better than pairs with many geometric rings: 45%. Becomes the wall equation: 1 to 2%. Helps the project otherwise: 35%, as a yardstick for how large rings are, and as the first case here of a ring's lifetime coming from inside.

**Searched in our own work:** 3PI, effective action, vertex equation, full vertex, vertex correction, De Dominicis, parquet. Hits: `push/rings/brief.md` lines 37 and 38 (named, not tried), `prior_art_reports/pair_memory_before.md` line 5 (no order is unchanged by random uniform carrying), `push_27_december.md` section 4. No earlier attempt found.

**Papers.** Read in part: Flores & Fouvry 2025, arxiv.org/abs/2509.22164 (equations 18 to 25, costs, figure 2). From memory, not opened: Martin, Siggia & Rose 1973 (vertex equation); De Dominicis & Martin 1964 and Berges 2004, arxiv.org/abs/hep-ph/0401172 (the functional Φ).

**Files:** `ring.py`, `ring.c` (solver), `follow.py`, `t1.py` to `t10.py` with logs, `cost.py`. `net.py`, `lib2.py`, `mc2.c` are Osmund's, unchanged. No closed file opened; repository untouched; nothing refused.

**Status (coordinator, 27 December 2026):** a hint, stored word for word. Waltraud (examiner) sets the lines and tests it on the 40 nets.
