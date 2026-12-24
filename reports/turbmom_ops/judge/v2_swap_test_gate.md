JUDGE REPORT  mode=GATE (short)  item=b1d/v2_broken_assumption.md, revised Tests 1 and 2  commit=6887852b

**VERDICT**
- **Test 1: GO WITH CONDITIONS** (C1 to C5 below).
- **Test 2: GO WITH CONDITIONS** (its text as now on the page, plus C1 and C6).
- **Order:** commit the text and one runner for both tests. Then Test 1, then Test 2. This replaces my earlier order. Test 2 shows the rapid part, so it goes last.

The rule can be run once with one reading, and its rehearsal reproduces. A "rapid" answer would be informative, but narrow. A "lump" answer would not be.

## 1. My seven points

| Point | State |
|---|---|
| 1 swaps defined | Met. The two lumps are a sound definition. **The "lump" outcome is still not earnable** (finding A). |
| 2 forks | Met on the page. The combined rule exists only inside the rehearsal script (finding B). |
| 3 no vote for SSG, LRR | Met |
| 4 floor | Met: 0.040, on the page and in the code |
| 5 each paper by itself | Replaced by the rule change; ruled on in section 2 |
| 6 evidence seen | Met, and more open than I asked |
| 7 rehearsal | Met |

The corrections are faithful, with one exception that comes from **my own wording**. I wrote that the lumped term "fails exactly at onset". For a Gaussian start, linear theory with viscosity matches -g1 x b at first order if g1 = 1. What fails is one constant for onset and later. See C5.

## 2. The rule change: acceptable and clean
- **Order of commits:** rule and acceptance line at 09:44 with the log reading "not run yet"; first result and the change at 09:56; second result at 10:09. `turbmom_v2_swap_common.py` was not touched after the first commit.
- **Random numbers:** seeds moved from 5000+ to 9000+.
- **One change only, and it is stricter.** It can only turn names into "not decided". My point 5 guarded against losing a one-paper finding. The first rehearsal showed that such a finding is wrong 25 to 28% of the time in the "papers differ" world, so it has no value.
- **Limit:** the numbers of the acceptance line are unchanged, but its unit moved from "each paper" to "the common name". Read per paper, the second rehearsal would fail (21% and 31%). The page says so. No further change is allowed.

## 3. Is 2.9% enough?
Alone, no: 4 of 140 allows up to 7.2% (95%). I added sets, so no more need to run.

| "Papers differ" world | Sets | rapid | lump | wrong |
|---|---|---|---|---|
| committed | 140 | 1 | 3 | 2.9% |
| author's code, my seeds | 330 | 10 | 2 | 3.6% |
| **together** | **470** | **11** | **5** | **3.4%** (95%: 2.0 to 5.5%) |

With my seeds the rapid world is named in 87 of 110 (79%), and "none" gives no name in 55 sets.

**The gap the author names, now rehearsed by me:**

| Fault shared by both papers | Sets | rapid | lump |
|---|---|---|---|
| shared drift, split at random between R and L (two versions) | 220 | 11 (5.0%) | 8 (3.6%) |
| shared drift, all of it in the lump (two versions) | 220 | **0** | 15 |
| ε/k wrong by 1.5 in both, either way (own generator) | 120 | 0 | 0 |
| loss 3 times faster in every component, fast runs (own generator) | 60 | 0 | 0 |
| loss of b_12 6 times faster, fast runs (own generator) | 60 | 0 | 0 |
| loss of b_12 3 times faster, slow runs only (own generator) | 60 | 0 | 0 |

- A shared cause raises wrong names to 8 to 10% when it acts partly in the rapid part. It never gave "rapid" when it acted only in the lump.
- So "rapid" is safe about **where** the error sits, and less safe about **why**.
- With my own generator, which puts the drift inside the equation, the full rapid fault is named in 42 of 60 (70%) and a half-size one in 10 of 60 (17%). My version of "papers differ" stays under the floor, so it does not test the wrong-name rate.

## 4. Is a positive outcome informative?
**"Rapid": yes.** About 80% under E2's full drift, against 2% when papers differ independently and 5% with a shared, split cause.

**Finding A (decides how "lump" is read).** "Lump" came up in 0 of 280 true lump worlds of the committed rehearsal and 0 of 120 of my stronger ones, but in 5 of 470 worlds where papers differ and 15 of 220 with a shared drift in the lump. It may not be reported as a name.

**"Not decided": says almost nothing,** and does not clear the rapid part.

## 5. Code against page, and real files
- **Matches the page:** cubic in time for b, R and L, and in ln x; db/dt from the same cubic; swaps on the run's own b; equal weights; A and B pooled; floor; 0.5 lines. One thing is not on the page: b is clipped at ±0.7.
- **The committed rehearsal reproduces** (`verify_logs` OK).
- **Finding B (decides the conditions): no code reads the real files for this test.** I could not check a loader, only what it must do. At S t 0 the files fit the rule's normalisation. The model gives R = (0, 0, 0.4) for 11, 22, 12. HOM25 gives (-0.002, 0.004, 0.416), Brethouwer A (-0.002, 0.003, 0.396) and B (-0.002, 0.001, 0.397).
- **Limit:** L uses the slope of a cubic through stations 2 shear times apart, so its error lands in L. Another reason not to trust "lump".

## 6. New exposure of real values
None found. The rehearsal reads no measured value. The numbers on the page (HOM25 at S t 2 as X and Y, HOM25 rapid at S t 0, Brethouwer's slow part at S t 12) were already in this repository.

## CONDITIONS (exact text)

**C1, before either run:**
> "One runner for Tests 1 and 2 is committed before it is run. It uses `read()` unchanged, applies the both-papers rule, and takes b and x from T-ID's own loader. HOM25: R = (RPS11, RPS22, RPS12)/(10 k), k from Rij at the same station. Brethouwer R = 0: R = (rapid11, rapid33, rapid13) of the file as 11, 22, 12. Before anything else it checks R at S t 0 against (0, 0, 0.4) within 0.02 and stops if that fails. It prints e0, eR, eL and the name for each paper, the common name, and whether the ±0.7 clip was ever active. It is run once and its output is committed unedited."

**C2, if both papers give "rapid":**
> "In both fast papers the error of T-ID's whole-list set sits mainly in its rapid part: putting in the measured rapid part at least halves the error of b, and putting in the measured rest does not. In made-up data this answer came in about 80% of sets with linear theory's full drift, in 2% where the papers differ independently and in 5% where they share a cause that acts partly in the rapid part. It concerns this constant set in these two papers. It does not show that every constant set fails, why the rapid part is wrong (constants, eye direction, shear number or a cause shared by the simulations), or that this caused T-ID's MISFIT, which also involves the slow runs."

**C3, any other outcome, "lump" in both papers included:**
> "Not decided. The cause of the misfit is not identified. The test names a rapid fault of linear theory's full size in about 80% of made-up sets, one of half that size in about 17%, and never named a true lump fault. So this outcome clears nothing: not the rapid part, not the slow part, not the dissipation."
> "If both papers read 'lump', the numbers are printed, and the reading is 'not decided': in made-up data that name appeared only where no lump fault had been put in."

**C4, beside the acceptance:**
> "The acceptance line was set for each paper and is met only for the common name. With the judge's 330 further sets, wrong names where the papers differ are 16 of 470 (3.4%, 95% range 2.0 to 5.5%). With a cause shared by both papers and split between the lumps they are 19 of 220 (8.6%). The rule is not changed again."

**C5, Answer 1:**
> "... And that slow pressure and uneven dissipation together are -g1 x b with one constant g1: at the onset of shear from a Gaussian start linear theory asks for g1 = 1 (E1), far below any set in use."

**C6, Test 2:**
> "Test 2 is run after Test 1's output is committed. Its outcome does not change how Test 1 is read."

In C2, "eye direction" should read "eddy direction".

**MAY NOT CLAIM, whatever comes out:** the cause of the MISFIT; anything about slow runs; that A1, A2 or A3 is the one; that slow pressure or dissipation is cleared; that linear stress models are dead.

## DISCLOSURES
- I saw no real pressure or dissipation value beyond S t 0 other than those already on the page. I ran neither test and looked at no real residual.
- I did not open `judge/v2_tid_audit.md`.

## NOT CHECKED
- The real-data loader and runner: they do not exist yet. If the runner departs from C1, it comes back here.
- Whether e0 on the real data clears the floor.
- The author's account of what was seen, which rests on a transcript I don't have.
- My rates rest on fault sizes I chose, with 55 to 330 sets each.

Nothing was committed. My worktree and directory are removed.
