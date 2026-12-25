# Three questions about the seventh form's life in the box (Emeka, 2026-12-25)
By hand, unjudged. Asked by Ada. **Predictions for the cheap checks are pushed before they run.**

## 1. Why is the energy spread so evenly: box edge or form?
**By hand, the box edge is enough to explain it, and I can't exclude the form.**
- *Any* energy-keeping exchange of this kind with a cut-off set of waves has a rest state: the same energy in every wave and direction. Real flow with the same waves has it too. Shares there are about a third each.
- The set can't drain itself. With k = 2.4 and -uv/k = 0.24 the shear puts in 0.58. Viscosity would need waves up to about (loss/ν³)^(1/4) = 28 to take that; the box stops at 3. **At viscosity 1/100 the box is ten times too coarse.** To fit into waves up to 3 the viscosity would have to be about 0.19, and then
  shear and viscosity are of like strength (S/ν k² = 5): nothing would live. *So no box this small can be both resolved and alive.*
- By estimate viscosity takes 2ν<k²>k, about 0.3. The rest, about half, must leave when waves tilted out of the set are dropped. That is a drain of my program, not of the fluid.

**Cheap checks, a few minutes each:**
| | Check, seventh form, net 2.5 | Prediction | Reads as |
|---|---|---|---|
| E1 | Exchange of an exactly even state, no shear or viscosity | zero | the rest state exists in the program |
| E2 | Alive state: mean energy per wave in shells of k | falls by less than a factor 3 from the shell around 1 to the one at the edge (a k^(-5/3) range: about 29) | flat: the edge fills up |
| E3 | Share of the energy leaving by dropped waves | 0.35 to 0.65 | |
| E4 | Viscosity 1/50 and 1/25 in place of 1/100, start energy 1 | if alive, uu share rises from 0.42 to above 0.45 and vv falls | moves towards 0.52, 0.19, 0.29: points to the box. Doesn't move: points to the form. *Confounded:* lower speed alone does part of this |

**The check that would truly separate them** is the exact equations on the same few waves, averaged over many starts: same edge, exact exchange. It takes minutes, but it is a simulation, and those are on hold. Not run; Ada's decision.

*(Added after the ruling: the judge's 1/20 runs on two nets give shares 0.52, 0.24, 0.23 and 0.54, 0.24, 0.22. So most of the evenness at 1/100 is the poorly resolved box. vv stays above the measured 0.19 there too.)*

## 2. Does the exchange's strength depend on the box spacing?
**By hand: no, as long as the energy is spread smoothly over many waves.** With cells of size δ³ each average is R = δ³Φ. The fading sums over one wave: Σ δ³ gives an integral. The exchange of one wave sums over one wave too, with two averages: δ³ Σ δ³, so dΦ/dt is an integral as well. No δ is left over.
- *Exceptions.* A streak that holds finite energy in a single wave (test 1) isn't smooth; there the same formula gives a finite rate too, but the assumption of many independent partners is then used where there is one. In test 2 the plane k_x = 0 holds a finite share of all waves; in open space it has no volume. **So the
  streaks' part depends on the box length along the stream**, for real flow as for the form.
- E5, one evaluation: round spectrum Φ ~ k² exp(-1.5 k²), nets with spacing 1 and 0.5 out to 3: fading at k = 1 within 10%, energy received by the shell 0.9 to 1.1 within 25% (few triads at spacing 1).

## 3. Which known fault would decide a channel?
**Shear missing from the memory, not the wall fault W6.** By hand:
- *Shear.* With the measured time 0.2 k/ε, shear turns a swirl by S T = 0.7 in the log layer (S k/ε about 3.5) and by 2 or more near y⁺ 10 to 15. That isn't small anywhere, and it is largest where the energy is made. Solvei's first-order result has the seventh form at a momentum of 0.287, asked 0.44 to 0.76: a third or more
  too little. It also leaves the rotating rows without the right motion in the exchange.
- *W6.* A memory on the force smears the vorticity source over sqrt(ν s), 3 to 5 wall units for lags of 10 to 20. The smeared source adds a term of order y³ to u, so the powers of W1 and W3 survive and their coefficients change. If -uv below y⁺ 5 were wrong by all of itself (-uv about 0.0007 y³, from memory),
  U would shift by about 0.1, or 1.5% in friction. Of the size of the tighter limits: it must go in the end, but it doesn't decide life or slope.
- **Not known:** whether shear in the memory would keep the seventh form alive. The eighth has it, and its averages turn negative.

## 4. Where I disagree with [Isolde's reading](../../ideas/round_3/what_next_isolde.md)
Agree: ask for a held-up sheared flow first, and that streaks have to feed the waves.
1. **"Fed through a guessed exchange" is a weaker reason for A than it looked.** On a lone steady streak the plane average with the seventh form gives 0.83 of the exact peak growth, no false feeding. But test 1 had no shear, a fixed strength, and energy only: her test is still needed.
2. **Her test is lenient on closures with the exact source.** At first the gain follows from the source alone, whatever the memory (check P3). By S t = 2 a streak of strength aβ/S = 0.5 has turned the waves by 1. So the eighth form may come within 25% there without its memory being tested.
   The seventh has no build-up time and should give too much early. I would add the same gain at S t = 4 and 8, reported and unmarked.
3. **The price of A is larger than stated.** An average along the stream alone isn't steady: streaks come and go. Each row would need a run in time with averaging, which is a simulation of a reduced flow.
4. Her odds of one in ten have no derivation; nor do I have a better number.

---
## Results of E1 to E5 (after the push of everything above)
Script and log `validation/turbmom_v2_alive_why.*`, about 6 minutes on four cores. Unjudged, screen-grade. Seventh form, net 2.5, start energy 1, averages over S t 20 to 30.

| Viscosity | uu, vv, ww | -uv/k | Out by viscosity / by dropped waves, share of what shear puts in | Energy per wave, around 1 over the edge | Cross-flow energy, S t 20-30 over 10-20 |
|---|---|---|---|---|---|
| 1/100 | 0.41, 0.27, 0.32 | 0.234 | 0.35 / 0.50 | 6.2 | 1.23 |
| 1/50 | 0.45, 0.26, 0.29 | 0.263 | 0.55 / 0.34 | 8.7 | 1.37 |
| 1/25 | 0.51, 0.25, 0.24 | 0.307 | 0.76 / 0.17 | 16 | 1.96 |
| *measured in uniform shear (R4, R5)* | *0.52, 0.19, 0.29* | *0.28 to 0.33* | | *about 23 to 29 for k^(-5/3)* | |

- **E1 holds** (1e-17). **E3 holds** (0.50 at 1/100). **E5 holds:** spacing 1 against 0.5 changes the fading by 3.5% and the energy received by 2%. One smooth round spectrum only.
- **E2 fails: 6.2, not below 3.** The energy doesn't lie flat up to the edge. "The box edge is enough to explain it" was too strong: the state is far from the rest state in size, though near it in direction.
- **E4 is mixed.** uu rises as predicted, to 0.51, and -uv/k goes into the measured range. **vv hardly falls: 0.25 at best, against 0.19.** At 1/25 vv and ww are nearly equal, which the measurements are not.
- **"No box this small can be both resolved and alive" is wrong as I wrote it.** At 1/25 the form is still alive there, and viscosity takes three quarters of the energy. So the drain by dropped waves isn't what keeps it alive.
- At 1/25 the energy is still rising (1.96): no settled state, and its shares may still move.

**Answer to question 1, as far as it goes:** the edge accounts for a good part of the evenness in uu. The high vv isn't explained by it and may belong to the form. With changed viscosity the speed changes too, so this doesn't separate them. The exact equations on the same waves would; that is a simulation and wasn't run.

**Saved progress:** `run(job, save=file)` stores its state every S t = 2; stopped and picked up again it gives identical numbers for both forms. The strong-start script uses it when `ALIVE_SAVE` names a directory. That run's log still hasn't been replayed: it is longer than a few minutes.
