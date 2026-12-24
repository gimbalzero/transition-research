JUDGE REPORT  mode=GATE, fifth check  item=R = -1 pilot  commit=3d1848d

**VERDICT**
- **Finding: UPHELD WITH LIMITS.** The turbulence died in this one run.
- **The rapid/slow question: unanswered.** No reading exists.
- **Production: NO GO at both rates.** Your standing order is right.
- **Replacement:** (c) is admissible now. (a) and (b) only as a new, judged plan.

## 1. THE FINDING

**It follows from the printout, and decay began earlier than the page says.**
- Mean ε is 3.6e-5 (my recalculation), about 500 times below the start.
- If ε fell exponentially from S t 100, its printed mean and fluctuation give a decay time near 16 shear times. ε was then already about 4% of its starting value at S t 100, and k about a tenth. This is an estimate, not a reading.
- So "didn't last beyond about 100" is right. "Lived for 100" is not shown.

**The cause table is honest. Additions:**

| Possible cause | Ruling |
|---|---|
| The pause at S t 102.8, where steps fall from 47 to 20 per shear time. **The page misses this coincidence** | Unlikely. k was already low there, and a resume refuses a different rotation, size or viscosity. The resume check itself ran at R = 0 only |
| Uniform mode (up to 29% of k) | Not a cause of decay by itself. It can't grow for good at R = -1 |
| Box shape | **Open.** 3:2:1 was chosen for R = 0. At R = -1 the driven velocity component is the other one |
| Remeshing | Unlikely. The printed loss is tiny, but it averages the dead period too |
| Code error in rotating nonlinear flow | **Open, low odds.** The nonlinear term doesn't contain rotation, and the rotation terms pass linear theory. But check 5 isn't finished either, so *no* developed shear flow is validated yet |

"Reynolds number too low" is the likeliest cause, not a shown one. Size, shape, start and chance were not separated.

## 2. THE CONSEQUENCE

- **Nothing decides between the rapid part and slow part plus dissipation.** R = 0 alone gives three rapid numbers for four coefficients and can't fail.
- **R = 0 can test one thing:** whether slow part plus dissipation is proportional to b (three numbers, one constant, two checks). That concerns the *form* at one state, not which part varies. The plan calls this split "data only", so using it as a test needs a new judged plan before it is opened.
- **Cost:** about 2.7 machine-days for A1, A2 and A1c. Not worth it now. If the new pair needs another Reynolds number, R = 0 must be rerun there.
- **Let the R = 0 pilot and check 5 finish.** Both are needed for any further use of the code.

## 3. REPLACEMENT

| Option | Ruling |
|---|---|
| (a) R = -1, higher Reynolds number | **Admissible as a new plan.** It does override "no second try", so say so openly. No coefficient was seen, so it isn't a rescue of a reading. By the page's speeds a five-run campaign costs about 33 machine-days at 2000 and 120 at 3000 |
| (b) R = -0.5 | **Admissible in principle, doubtful in practice.** This rate was dropped because the box has an exact runaway mode, with net growth 0.46 S at this size. "Sustained" must mean statistically steady, not growing. The checks can fail (two for the rapid part, five for L), so the obstacle is the box |
| (c) derive, state what is untested | **Admissible now.** It may not cite this pilot as support |

**These would be rescues:**
- another seed or start at the same size;
- loosening the drift, mode or length limits;
- reading coefficients from the decaying record;
- readmitting R = -0.5 with a weaker mode limit;
- calling a growing or bursting state stationary.

**Conditions for a new plan**
1. **Order:** paper analysis, sources, sizes, rules and rehearsal are committed; then the judge; then pilots.
2. **From sources, read in full:** evidence of sustained turbulence at that rate, with Reynolds number, box, start and lifetime. If none exists for the rate, the plan says so and gives its odds.
3. **Code first:** check 5 passes. Then a developed nonlinear run *with rotation* is compared with published data, limits committed beforehand. Brethouwer's runs at R = -1 or -1/2 may serve; no constant is set. The weakness of that check stays stated.
4. **Rate:** chosen on paper for its power to fail and for the box mode, before any run at it.
5. **Reynolds number:** set from the source with a margin, using the length that source uses, and **the same at both rates.** Never lowered to fit the cost.
6. **Box:** justified for that rate. Where the mode can grow, the box effect is measured at that rate (my first-gate condition). The 20% limit and the always-made repeat without the mode stay.
7. **Pilots:** one size per rate, two starts fixed in advance, both must pass. Lengths at least as planned before, and covering the source's own test of lifetime. No ladder of sizes.
8. **Closing:** if either start fails, or a production run dies, the simulation line closes for this question. Every attempt is reported, this one included.

**The 10 machine-day cap:** nothing scientific hangs on it. It is a budget. It does decide which Reynolds numbers can be reached, so a stop because of it reads "too costly", never "not stationary". Change it only before a new plan is judged.

## 4. WORDING

**Ledger, new entry:**
> "Assumption: turbulence at zero absolute vorticity (R = -1) is statistically stationary at S Lz²/ν = 1000 in a 3:2:1 shear-periodic box. **Failed in our own simulation, one start:** it decayed and had largely died by about 100 shear times. Provisional. Likeliest cause: Reynolds number too low; not shown. Box, start and chance not separated; the code has no check yet in developed rotating flow."

**Entries 140 to 142: unchanged.** Add: "not tested by the R = -1 pilot; no reading was made".

**Map, condition 2 ("a lasting equilibrium: open"): stays open.**

**Direction page:**
> "The campaign ended before production by its own rule: the R = -1 pilot was not stationary. Whether the rapid part, or slow part plus dissipation, varies between rotation rates is **unanswered**. The R = 0 split, if ever computed under this plan, is data only. No simulation goes on without a new judged plan. Any derivation begun now rests on what was known before this pilot, and names this question as untested."

**May not be written:**
- that turbulence can't be sustained at R = -1;
- that models without a state at R = -1 are supported, or those with one refuted;
- that either part was shown, or not shown, to vary;
- anything about a benchmark row.

**Pilot page:** add the pause coincidence, and replace "lived for a while" with the estimate above, labelled as one.

**DISCLOSURES:** I read the printout, both pages, the causes log and code text. The sealed record was not opened or asked for. No row was solved and nothing was committed. I made no files.

**NOT CHECKED:** the cited paper (your author read it in part); the exact decay history; the R = 0 pilot; the page's speed estimates for larger grids; T3's new log; the author's paper study of (b).
