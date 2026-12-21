# Never-seen rows outside the bar: inventory and choice rule (for Result 118)

Written 2026-12-19 on branch `claude/blind-scoring-c1`, base main e78a855, before any column was run on any flow
listed here. Task: honest never-seen rows for `principle-c1` (frozen, no refit) and, where a path exists, for S-A
and k-ω 2006, on attached flows that are not in the bar and were not used to fit or choose any constant, under the
data-set-level standard of benchmark v7 (`constants/calibration/principle-c1.md`). The reservation is
[`../turbmom_results/R118.md`](../turbmom_results/R118.md).

## 1. The choice rule (fixed before the inventory was sorted)

A candidate row enters R118 only if all of these hold.

- **R1 Data set.** It is attached under `data/` with a citation, it is not the data set behind any bar row's target
  or band, and it is not in a vault class (`vault/heldout1.commit.json` names: plane channel at Re_τ 8016 and 10⁴,
  radial free jet, radial wall jet, asymptotic suction layer, sink-flow layer). Sink flow (`data/sink_flow_spalart1986`)
  is excluded with the vault's sink-flow rows although it is a different data set.
- **R2 Calibration standard (v7, per column).** For `principle-c1`: no constant was fitted on the data set (every
  fit is at or before 8ba34779, 2026-12-08 05:45; every candidate data set arrived later, table below), and no
  choice that governs the row was first fixed in a commit that showed the data set's outcome (clause b, checked per
  data set by commit). For S-A (source 1992/1994) and k-ω 2006 (book 2006, Wilcox 2008 read): the v7 clauses,
  including the unjudged same-year/mixed-date clause; rows counted under (c) or the mixed-date clause are labelled
  calibration, unverified.
- **R3 Target.** A citable measured or simulated value in the committed README (the source of truth), at a quantity
  the in-house harness already computes for that class (C_f, friction factor, Re_τ, spreading rate). Band by the
  benchmark's existing rule: ±3% for DNS, ±5% for LES, and for experiments the band the data README states. A data
  set whose README gives no target quantity or no basis for a band is out (never invent a target).
- **R4 Solver path.** The column's own code path as used on the corresponding bar family (the scorer's
  `principle`, `komega` and `sa` models), fed the new case through an adapter that adds no physics. A case that
  needs new physics code, a new geometry or an older implementation of the rule (lesson 25) is "no path" for that
  column and is listed, not scored.
- **R5 Interpolation rows.** A row with the same flow and case definition as a bar family and its defining
  parameter inside that family's range (±2%) re-samples a prediction the bar already scores. It is scored and
  reported, but kept out of the headline never-seen count. A row whose computation is identical to a bar row's
  (only the target differs) is out.
- **R6 Grouping.** Rows of one data set are not independent; counts are given per row and per data set.
- **R7 SEEN.** Any committed outcome of a column on a chosen data set is listed. A never-seen row whose outcome is
  already committed is never-seen, not blind, and is labelled so.

## 2. When each candidate data set arrived (first commit, full history)

All after the last `principle-c1` fit (8ba34779, 2026-12-08 05:45):
square duct 06:27 (8 Dec), curved channel 06:02, rotating pipe 06:30, compressible 06:57, annulus (Orlandi) 07:11,
supersonic duct 12:17, rotating channel 12:20, rect duct 16:33, KKH/CPQS-profiles/Corenflos/injection-suction/
wall jet Gupta/annulus Wang 17:02 (8 Dec); Cheng 02:20 and Zhang 02:29 (9 Dec); round wake 02:13, plane wake
Wygnanski 02:05, Superpipe and HRTF 13:45, Kitsios 14:04, coflow jet 19:48, oil film 20:45 (10 Dec); Klebanoff
00:16, Lee-Moser Couette 04:30, Sillero/Eitel-Amor/Knoop/Rkein 15:50 (11 Dec); Stanley 01:20, ER2023 01:47 (12 Dec);
Laval channel 01:48 (13 Dec). Method: `git log --follow --reverse` on the files of each directory after
`git fetch --unshallow` (the directories were moved under `data/` at cfa52ea, 18 Dec).

## 3. Inventory

c1 = `principle-c1`; kω = k-ω 2006; SA = S-A. "ns" never-seen, "cal" calibration, "cal-u" calibration
unverified (clause c or mixed-date). Paths: Z = high-Re ZPG march (scorer `zpghi` recipe), P = 1-D parallel
(`rans1d`/`sigma.parallel`), CP = two-wall Couette-Poiseuille (`sigma.parallel` / `parallel_komega`, mode
"wall"), A = APG march from a DNS station with the data set's U_e(x) (D70's construction M), W = similarity
solution (`sigma.similarity`).

### 3a. Chosen (enter R118)

**The SEEN column below is incomplete; R118 §7 (Amendment 1, after `judge/R118_gate.md`) supersedes it.** The CPQS
target is R32's zero-stress P, not the mean of the codes (R118 §3.4).

| Data set | Target, band | c1 | kω | SA | Path | SEEN (committed outcomes) |
|---|---|---|---|---|---|---|
| Sillero, Jiménez & Moser 2013, ZPG DNS, Re_θ 4000-6500 | C_f, ±3% | ns | ns | ns | Z, all three | none on C_f |
| Eitel-Amor, Örlü & Schlatter 2014, ZPG LES, Re_θ 1376-8183 | C_f, ±5% | ns | ns | ns | Z, all three | D70 T2′ 6δ segment marches from these stations (c1, SA) |
| Vallikivi, Hultmark & Smits 2015, HRTF ZPG, Re_θ 8402-234670 | C_f, ±3% (README) | ns | ns | ns | Z, all three | R77: c1 and kω, C_f within 0.8% to Re_τ 7.3e4 |
| Nagib, Chauhan & Monkewitz 2007, oil-film relation, Re_θ 15000-50000 | C_f, ±1.5% (scorer K rows) | ns | cal-u (mixed-date: Österlund 1999 data in the fit) | ns | Z, all three | `turbmom_scorecard_k.log`: all three columns scored |
| McKeon et al. 2004, Superpipe, Re_τ 1825-530030 | λ, ±2% (README) | ns | cal-u (2004 < 2006, clause c) | ns | P, all three | R77: c1 −3.3% to −5.8% above Re_τ 12055; kω and SA share the drift |
| Rkein & Laval 2023, APG DNS, Re_θ 2506-7826 | C_f(x), ±3% | ns | ns | ns | A, all three | D70 T2′: 6δ segments from x0 91 and 179 (all three columns) |
| Cheng, Pullin, Samtaney & Luo 2023, zero-friction CP, Re 4000-2×10⁴ | Re_τ,t, ±3% DNS / ±5% WRLES | ns (R32 rule predates the data) | ns | no path | CP, c1 and kω | R43: c1 −1.5% to +0.1% (older `principle.length` path) |
| Coleman, Pirozzoli, Quadrio & Spalart 2017 (CPQS), Re 3000-12000 | P at zero friction, ±3% | **cal** (clause b: R32, 87fd8e2, fixed the stress-region wall rule in the commit that showed this outcome) | ns | no path | CP, c1 and kω | R32: c1 −1% to −5% |
| Johansson, George & Gourlay 2003, round wake | S, 0.27-0.68 | ns (R18 and R50 fixed with other data sets; data set arrived after R50) | cal-u (2001-2003 < 2006) | ns | W, all three | R62 (`turbmom_r62_wakes.log`): c1 S 0.0381 |

### 3b. Not chosen, with the rule that excludes them

| Data set | Reason |
|---|---|
| Lee & Moser 2018 plane Couette, Re_τ 501 | R5: within 2% of the bar row couette509 (Re_τ 507); same computation |
| Hoyas & Oberlack 2024 Couette budgets | R1: same data set as the bar row couette1975 |
| Pirozzoli square duct; Vinuesa rectangular duct | c1: clause b for the square duct (9cc1989d fixed τ as the forcing-set stress in the commit that showed the duct outcome); both: R4, no scorer path for any column (2-D cross-section code exists only for the older principle path) |
| Orlandi 2025, Zhao 2026, Wang 2026 annuli | R4: no scorer path (older `principle.length` path only; none for kω, SA) |
| Curved channel, rotating channel, rotating pipe | R4: needs curvature or rotation terms that no column's scorer path has; c1's curved channel is also clause b (0bca3219) |
| Supersonic channel, pipe, duct (Modesti & Pirozzoli) | R4: compressible path only for the older principle code, with its semi-local choice fixed in the commit that showed the outcome (c877685a) |
| Channel with injection and suction (Sumitani & Kasagi) | R4: no transpiration path |
| Rough-wall sets | R4: no roughness input in c1 |
| Zhang et al. 2024 skewed CP | R4: needs a two-component parallel solver (R44's own script) |
| Corenflos et al. 1993 CP experiment | R3: u_τ given to two digits with no stated uncertainty and no second experiment |
| Knoop et al. 2025 PIV ZPG | R3: u_τ method and uncertainty not stated |
| Klebanoff 1955 | R3: intermittency only, no C_f target |
| Kitsios et al. 2017 APG | R3/R4: three profiles per case and no U_e(x) or C_f(x) history to march against |
| Stanley et al. 2002 plane jet | R5: identical similarity computation to the bar's plane-jet row |
| Temporal plane jets (ER2023), coflow plane jet | R4: no temporal or co-flow similarity path |
| Wygnanski 1986, Weygandt & Mehta 1989 plane wakes; Mehta 1991 mixing layer | R1: sources of (or possibly inside) bar bands |
| Gupta 2020 wall jet | R2 ambiguous for c1 (arrived 8 Dec 17:02, before the R50 choice that governs the wall jet; counted calibration); SA has no wall-jet path |
| Homogeneous shear sets | R4: no column path for an unbounded flow |
| Separated sets (Laval converging-diverging channel, Gaussian bump, Coleman bubble, curved steps, Krank/Xiao/Balakumar/Temmerman hills, Uzun hump, Le-Moin-Kim step) | R4: c1 has no separated-flow solver; the references would need new 2-D geometries. Under the bar's convention c1 would count these as failed; they are not scored or counted here |
| Sink flow (Spalart 1986) | R1: vault class |

### 3c. Interpolation rows (R5), scored but outside the headline

- ZPG: the bar's family covers Re_θ 1007-4061 (to 4142 with the 2% margin): Sillero 4000; Eitel-Amor 1376, 2241,
  3014, 3739.
- Pipe: the bar's family covers Re_τ 496-12055 (to 12296): Superpipe surveys 4, 6, 8, 9, 10, 11.

## 4. Limits of this inventory

- The bar's in-house reading is used (v7). R11 (SU2, 1-D/2-D/3-D) is not met here; see R118 §9.
- Clause-b checks rest on commit messages, the result files and the calibration JSON; a choice fixed without a
  trace in those would be missed.
- The separated data sets are the largest never-seen group and are not scored. The headline is therefore wall-bounded
  attached flow plus one free-shear row.
