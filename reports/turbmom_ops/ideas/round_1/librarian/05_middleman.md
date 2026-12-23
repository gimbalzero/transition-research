LIBRARIAN REPORT  commit=d582d75
Vera, fourth batch: "middleman". Couette-type, rotating and curved flows are in words only. No scores. The middleman card says others committed while it ran; I report d582d75.

## Short answers
1. **Yes.** Exponential lives with isotropic birth give `-uv/k` of at most about 0.226.
2. **Yes,** as a quadratic stress law (QCR, and D81 from rapid distortion), with `vv < ww`.
3. **No transfer measurement on file for channel or plain shear.** There is a channel table of the stress carried at zero streamwise wavenumber.
4. **I found no run here with those modes removed or damped.** A repeat of that kind was discussed for our homogeneous box and has no recipe yet.
5. **I found no such record.** A compensation between friction and local error is recorded for a different model and a different miss.
6. **The project's own screen line, not a measurement.**

## 1. Rapid distortion with random lives
- **`ideas/v2_rival.md`, `v2_rival_scripts/ceiling.py` and `.out`** (inviscid, isotropic birth, plane shear):
  - exponential lives: largest `-uv/k` 0.2257 to 0.2263, at `S T` = 2.0;
  - **any** single distribution of lives, equal lives included: at most 0.281 (equal lives, `S t` = 4.0). The page proves this for steady or exponentially growing turbulence.
  - So condition 13 is not only the equal-lives case.
- **LOOP2** (`first_principles/`) is the same object run as random replacement at one rate: uu, vv, ww, -uv over q² = 0.520, 0.156, 0.324, 0.114, that is `-uv/k` 0.228.
- **What the calibration shear flows show:** 0.28 to 0.33.
- **Not covered by the ceiling,** as the page says: lives that depend on direction or size, births that are not isotropic, viscosity.

## 2. `vv - ww` as the source of streamwise vorticity
**The exact budget** (`ideas/v2_rolls.md`, judged: budget and scaling argument sound):
`W = <(vv - ww) v_y + vw (v_z + w_y)>` must be positive; an eddy viscosity gives a negative W.

| Form | Sign | Size | What came out |
|---|---|---|---|
| Quadratic law / QCR (published; Speziale 1987, Spalart 2000) | `ww - vv = A U'² > 0` | QCR's A = 0.3 | linear test: rolls grow in Couette flow and not in the channel |
| D81, second-order rapid distortion on a k-omega host | `ww > vv`, same as simulations | `b33 - b22` = 0.163 at S t 1.19; exact linear theory 0.117; channel at y+ 100, Re_tau 2000, 0.120 | rolls grow in linear tests; the solves ended without a verdict |
| Channel stresses read on the QCR scale (judge) | same | 0.53 at y+ 100, 0.25 at y/h 0.3, median 0.32 | the coefficient is not constant across the layer |

- **D81's normal stresses** (`turbmom_derivations.md`, K1): `b11` was 3.4 times too small and `b33` had the wrong sign against the channel; only `b33 - b22` enters the roll forcing.
- **A known caveat** (prior-art report): an explicit algebraic stress model has normal-stress differences and still gave no rolls.
- **Curved walls, screen S-ROLL** (`b1d/screen_roll.md`): rolls would grow and could help the concave wall; the convex wall's error stayed.

## 3. Transfer from short-lived eddies to streamwise-constant motion
- **Budget, published, Couette only:** Kawata & Tsukahara 2021 and Chiarini 2021 report that motions varying along the stream feed the uniform or large rolls (read in parts, `v2_rolls.md` sections 1 and 8). The page records none found for the channel.
- **On file for the channel, stresses only:** `data/channel_spectra_shape/shape_measures.csv`, from Hoyas & Jiménez and del Álamo spectra, Re_tau 550, 950, 2000, y+ about 100 to 600 (y/h 0.05 to 0.3). Share of each stress at `kx = 0`:

  | uu | vv | ww | uv |
  |---|---|---|---|
  | 5 to 10% | 0.4 to 1.6% | 0.6 to 1.0% | **2 to 8%** |

  - Set this beside the card's roll share of 35% of the log-layer stress.
  - Caveats: `kx = 0` depends on the box length, which the README does not give; long but finite waves are not in it; the table is from the owner sandbox, not benchmark data.
- **Plain shear without rotation, our own box** (`b1d/v2_hst_pilots.md`, one run, provisional): the mode uniform along x and y held 8% of k and **22.7% of -uv**. It is only part of all x-uniform motion. The record behind the page is sealed and I did not open it.

## 4. Streamwise-constant modes removed or damped
- **Here:** not run. `judge/v2_hst_plan_gate2.md` speaks of a repeat with the uniform mode removed (rapid part only), with no recipe.
- **Read here, a different cut:** Rawat et al. 2015 over-damped the **small** scales in Couette flow and the large motions survived. Kawata & Tsukahara cut the box to its minimum length, which keeps the uniform mode and removes long waves.
- **From memory, not in our reports, needs a prior-art check:** Jiménez & Pinelli 1999 damped streaks near the wall in a channel simulation and the near-wall turbulence decayed. The repo cites the paper only as unverified.

## 5. Two populations: good friction with poor a priori stresses
I found no record of this for an earlier two-population form. The relatives:
- **a35, active plus inactive split** (`lines/wildcard/STATE.md`): checked kinematically only, no friction. Two assumptions did not hold: the channel's `vv/(-uv)` is 1.39, above the homogeneous-shear maximum of 1.21, and the Couette excess energy is mainly streamwise.
- **Route C, rolls from forced linear dynamics** (`ideas/v2_route_c.md`): designed, not run.
- **LOOPB wall line:** wall-layer stress ratios and slopes, no friction.
- **The one recorded compensation** (`b1d/f_omega_result.md`, `judge/f_omega_audit.md`): in a stress model on the omega frame at high Re, too steep a gradient at y+ 60 to 100 wins back a velocity deficit from below, so friction hides most of the near-wall length miss. That is one population, and a different fault.
- The card's own reading, that errors in S and stress offset each other, I did not find analysed anywhere.

## 6. The "+0.35" line of condition 3
- **Where it was set:** line 2 of the project's route-A screens, "upper end at least +0.35" (`b1d/screen_route_a_plan.md` section 5, `b1d/screen_route_a.md`, 2026-12-22).
- **What it is:** `b1d/what_a_rule_needs.md` says "our screen's line, not a measurement" and grades it O (our reading). Its published-source note says that source gives no support for +0.35.
- **What is measured:** only that the energy falls in the simulated run at R = +1/2. No simulated rate on file lies between R = 0 and +1/2.
- **Who:** the page names no person. I found no owner or judge ruling that set the number.

## Search record

| Question | Terms | Main hits |
|---|---|---|
| 1 | random, exponential, Poisson lives; lifetime distribution; 0.226; condition 13 | `v2_rival.md`, `ceiling.out`, LOOP2 |
| 2 | `vv - ww`; normal-stress difference; streamwise vorticity; secondary flow; quadratic law | `v2_rolls.md`, D81, QCR, `screen_roll.md` |
| 3 | `kx = 0`; uniform mode; lift-up; inverse transfer; co-spectra; Kawata | `channel_spectra_shape`, `v2_rolls.md`, pilots page |
| 4 | removed, damped or filtered modes; minimal box; autonomous cycle; Jiménez & Pinelli | judge gate 2, `v2_rolls.md` |
| 5 | two-population; active/inactive; compensate, offset, cancel; a priori | a35, route C, F-omega audit |
| 6 | +0.35; upper end; window; route A | screen plan and result, `what_a_rule_needs.md` |

**Not searched or not read:** score and run files, sealed or injection files, the `.npz` spectra, the PDFs, other branches, the web, most code, and the long lines my searches truncated.
