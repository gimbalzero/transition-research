# Lessons, as rules

Each of these cost this project time or a wrong number. The dated entries with evidence, and the old lesson numbers cited
elsewhere, are in [lessons_history.md](lessons_history.md).

## Designing a test
- Search before reserving. Grep the results, logs, data READMEs and derivations for the quantity you are about to
  predict. If a committed file already settles it, it is a reading, not a test. Search the literature too.
- A criterion whose every row a standard model also passes is not evidence for our rule.
- Say so when a test is only a consistency check. Spend sessions where the rivals predict different outcomes.
- A frozen rule defines every symbol it uses. "y" once had two readings, one giving FAIL and one PARTIAL.
- Check a derived formula's stated limits at one point numerically before the test runs.
- Every simplification a frozen prediction depends on is first measured against its fuller version on one solved state,
  and its size is written in the freeze. One that changes the transfer or the rates by more than about 10% is removed.
- Check an exact identity's condition number before using it to reduce data: a small residual once became a factor of 3.
- Before normalising by a maximum, check where in the data that maximum sits.
- Two failed designs in a row: stop and close the question or re-derive. Do not adjust the tolerance.
- An idea that looks good on data alone may be circular. Check that the screened quantity is not defined by the target.
- **On a published flow, "blind" means that nobody looked at the numbers, never that nobody knew the result.** Three of three people asked about one paper remembered something of it, one from the
  flow's conditions alone; a "no" shows only that nothing came to mind. Such a flow counts as seen: it can refute, a pass earns nothing. A pass needs a condition nobody published, or numbers
  committed before the reading. Say "not blind" beside the verdict (2026-12-23).
- **In-between points are runs too.** Search points, bracket ends and laws that lose their geometry term reached conditions near the rows on five occasions in one day. Give people a starter whose
  only solving function asks the guard first, instead of telling them to remember it (2026-12-23).

## Numbers
- A shared harness is not a convergence guarantee. Check two resolutions of every number you quote. The
  adverse-gradient march needs dx 0.0025; mixing layers need n 2401/4801.
- Different solvers of one rule differ by up to 2.4 points through near-wall treatment and stress definitions. A gain
  smaller than that is not evidence. Reconcile two implementations before quoting either.
- Mark calibration rows as fits in every table, and say when a choice was made after seeing a "held-out" flow.
- Scope a negative to the forms tested. Blame an assumption only in a rule whose equations contain it.
- Data READMEs are the source of truth for targets.

## Finding solver bugs: two independent codes and a sweep (owner, 2026-12-22)
Use this for every solver, and first when a number looks wrong or a flow will not converge.

1. **Two codes.** The second is written from the written equations only, by someone who has not read the first, with a
   different numerical method and no shared solver code.
2. **Compare the state before the numbers:** laminar or turbulent, converged or not, for each solve separately, a
   difference such as Delta U+ included. A wrong state can sit behind a plausible label.
3. **Sweep.** Run both over many conditions around the cases of interest (about 12 per flow and model), not only one
   chosen case. The held-out rows themselves are not run.
4. **Read the pattern.** Codes disagree: a bug or an unclear equation. One code fails at scattered conditions and works
   between them: its start-up or iteration. Both fail over the same whole range: perhaps the model itself.
5. **Find the cause** by printing the state after each stage of the solve, and fix that, not the symptom.
6. **Keep the failing cases as permanent tests,** then repeat the sweep.
7. **Test the equations, not only the change.** "Converged" needs the residual small at every node and the step measured before any
   clipping. In the free-shear solver a clipped k-omega step looked small at one front node; two starts, grids, tolerance and
   finer grids all agreed on a state that did not satisfy the equations, up to 0.47% off ([audit](judge/b1d_solver_free_gate.md)).
8. **Run each log on both processor types** (`NPY_DISABLE_CPU_FEATURES`, `OPENBLAS_CORETYPE=Haswell`) before merging: "converged"
   that changes with the processor was never converged. And merge only after the branch's own CI has finished.

Agreement is strong evidence, not proof: both codes inherit a mistake in the shared equations. Exact laminar and
manufactured solutions, and a check of the equations against the source paper, cover that.

Why: in the 1-D solver, k-omega fell to the laminar solution at scattered conditions, from both starts. The one
comparison case per flow had passed; the judge's sweep against the second code found it.

## Logs and CI
- Send only stdout to a log. Keep timings, dates and progress lines from parallel jobs out of it: they change on replay.
- Compare floating-point references across machines with a relative 1e-12; use `==` only within one process.
- Split long validation scripts by flow family so replays can run in parallel, and size `--jobs` to the cores each uses.
- Run the repository check on its own. `check | tail && git commit` committed a red check, because the exit code was
  `tail`'s.
- Look at the date of the last green main CI, not only the latest run: a backlog can lock it red.
- After a correction to a shared function, check that branches cut earlier do not still carry the old one.

## Working
- The work that paid off was one physical suspicion, an exact property it must satisfy, and a check of a few minutes
  with its rule written first. Check every operator that way before a long run.
- Re-derive every mean equation from the momentum equation before it is frozen or judged. Agreement with an older script is
  not a check: the curved-channel stress was wrong from Result 17 on (τ = a r + b/r² for a + b/r²) and passed two reviews. A
  second code must start from the governing equations, never from the page it is meant to check.
- A question whose inputs are already committed is answered in the main session, not by a helper.
- Stop at the decisive answer, once it is converged.
- Never put a score in a commit title: `git log` showed run 1's pass counts to a judge and a helper who were kept from the scores.
- Values read by text recognition are checked against the scan by eye, twice and independently, before they become a target or a
  scatter: 12 of 133 of Nikuradse's fully rough values were wrong, and 18 were missing.
- After an edit to the derivations file, diff it against main: a rewrite once landed in another, already judged entry.
- Take timestamps from `date -u`, never from memory.
- "The change is small" is not "the equation is solved": where k is smaller than the difference step, a solver stopped with an equation unsolved,
  and the check that shared its Jacobian agreed. Every solver prints each equation's residual, evaluated directly, off the rows, before it is trusted.
- A finding a helper must act on is sent with priority "next": ordinary messages wait for the end of its turn, once for 52 minutes.
- `check_repo.py` doesn't run the tests, and each push cancels the CI run before it: four tests stayed broken on the session branch for hours, found by a helper.
  After a change to a file a test reads, records included, run that part of the tests before pushing.
- An agent's clean-up with a wildcard deleted a folder of the coordinator (two public files, restored). Scratch space is shared: work in a directory made with
  `mktemp -d`, delete that exact path only, never a pattern.
- **"The final commit" needs its own green CI run before it is called final (2026-12-22).** The wall solver's last commit was reported with a clean
  cross-machine rerun and merged; its CI run then failed in four log lanes. Two logs were stale on that branch (newer ones existed elsewhere), three scripts differ
  on the other machine class. A helper's rerun covers only the scripts it names: ask which, and read the CI run of the exact commit.
- **After a merge, run `tests/test_validation_imports.py` too (2026-12-23).** The k-epsilon merge brought scripts that import a solver from an unmerged branch; only
  the b1d tests were run before the push, and CI went red on the import test. A script that needs another branch waits for that branch.
- **A session that has a solve running must not end its turn (2026-12-23).** One helper's container restarted three times, once 5 minutes after its turn ended, and
  each time the running solve was lost. Until the solve is written: keep working, or wait
  in the foreground in pieces under 10 minutes. That is not full protection: the same night two machines were restarted by the host in the middle of a turn,
  and a solve 3h25 in was lost. A solve over an hour saves its progress (a resume shown bit-identical), or a sealed second copy runs on another
  machine, with the rule for which copy counts written before either is finished.
- **Plan every family of rows for every yardstick at the start (2026-12-23).** The free-shear rows of three yardsticks were left out of their launches and
  nobody was assigned to them until the owner asked. The launch page lists all families, each with a run, a reason, or a named next step.
- **Test that a state is valid before testing that it is converged (2026-12-23).** A clipped unknown can hide an impossible value: k-omega states with a
  non-positive omega variable at 2 to 3 nodes had tiny corrections and a tiny clipped residual. Check signs on the unclipped unknowns first.
- **A small residual and an agreeing grid pair can both belong to a false state (2026-12-23).** The judge found coarse-grid states of a stress model with a hole of
  collapsed turbulence: solved to round-off, wrong by percents to factors, one on 100 and 200 cells alike, gone at 400. What finds them is a finer grid
  and a second start. Every solver's page shows each accepted value against grids to 3200 and the other start; a pair on 100 and 200 cells is never enough.
- **"Unconverged" describes our starts, not the model; two agreeing starts don't show a single solution (2026-12-23).** On three rows of a corrected SST column both
  starts failed, yet the second code found states that the first code then converged in five steps. On another row both starts agreed on a laminar state while a second one existed.
  Never write "has no solution" from failed iterations. Before a future column is frozen, off the rows, restart each code once from the other's answer.
- **Agents share one scratch folder (2026-12-23).** A judge tidied up with `rm run*.py` and `pkill -f`. Nothing of value was lost, by luck. Every agent works in its own directory.
- **A limit of one flow can be a row of another (2026-12-23).** A rotating pipe or channel at zero rotation is the plain pipe or channel. The guard `check_not_a_row` compares only
  cases with the same flow name and let two such cases through; a helper found them by hand. Compare every planned case with all rows, also as the limit it is (no rotation, very mild
  curvature, thin ring), and never interpolate around a row. The guard itself is to be widened with the next solver version.
  The same day the judge found one more that the hand check had missed: for a law without a surface term, an open channel is half a plain channel, so a plain or unrotated channel at Re_b 20000 is the open-channel row.
  Compare the equations and the viscosity, not the names.
- **A shell with `PYTHONUNBUFFERED=1` hides lost output.** A child that ends with `os._exit` drops what it has not flushed; that passed here and failed on the CI runner. Flush before `os._exit`, and try such a script with the variable unset.
- **A closure that is good with exact inputs can fail once it finds its own inputs, and a fit can hide it.** The entropy closure was within about 0.05 S k at given R, D and Q\*; carrying its own D and Q\* it gave 15 to 35% too much shear stress, depending on the rate,
  where eddies are renewed at a single rate and the exact answer is known. Before fitting any constant, run the law with its own state on a case whose exact answer is known.
- **Look through our own derivations before calling a class empty.** A study ended with "no form survives" while a length derived here earlier (D7) met all its lines; the judge found it. Search D1 to D90 and the ledger for forms of the same kind first, and put them in the same table.
- **Check a reason against the current edition before a direction rests on it.** A law was dropped for a day because the coordinator quoted first-edition scores that no longer held.
- **An idea goes to a judge only after a search of our own Results for the same idea in other words.** "Every wall limits the eddy" cost an inventor and a judge; Results 32 and 43 already held the answer, and the version statement it set out to change cites Result 32. Put the search terms and the hits in the brief, and ask the author for them.
- **Never ask a session to search its own transcript (2026-12-23).** To list every number two idea growers had compared, a lead asked them to go through their session records. The app's safeguards
  read that as asking for internal reasoning and stopped both, several times, harmless later turns included. The need was real, the way was wrong: comparisons are logged by the script as they
  are made, and a list needed afterwards is drawn from committed files; what can't be shown counts as seen.
- **Count what the program really uses (2026-12-27).** A net program looked waves up by rounded numbers; for random waves the rounded parts didn't add up to the rounded sum, and trios were dropped without a word: 27 of 40 test nets had no exchange at all. A program on a made-up net prints how many trios it found against how many it should.
- **Show that the exact run is good enough on a net before planning a comparison there (2026-12-28).** A comparison of about 1% between walls passed four gates; then the exact equations on those nets turned out 6 to 8% off a finer run. The size of the net's own error comes first, on page one of the plan.
- **Deadly checks first, flows last (2026-12-28).** Of ten repairs, those tried on tiny nets first were out within the hour. Order checks by cost and by how many earlier forms each one stopped: `push/test-kit/brief.md`.
- **Unequal losses belong in the first check (2026-12-29).** A form did well on 130 nets without losses and broke on one trio with losses 5, 1, 1 at the weakest exchange. Put one such trio before any large set of nets. And put the bare guess "all energies equal" and pairs beside every closeness figure: relaxation makes many rules look good late.
- **Push the lines before the run, also for a screen (2026-12-29).** Lines committed together with their results can't be shown to have come first.
- **Put the exact energy beside every "pass" (2026-12-29).** A form kept every energy positive and was called mended; the fed swirl held three times too much, and the number stood in the log. Positive isn't right.
- **Move the end of a numerical range, not only its step (2026-12-29).** An average over sea strengths looked converged in its step; its cut at 7 hid a swirl fed 45 times too much.
- **Count the unknowns before writing "forces" (2026-12-29).** One equation for three numbers was read as fixing all three, and a proof was built on it. A judge found it with one example.
- **Unstirred swirls belong in the first check too (2026-12-29).** A form gave no negative energy on three nets with at most one unstirred swirl, and one in 379 of 500 trios with two. Between walls nothing is stirred.
- **Exact and without a number isn't the same as the only one** (version 10, judged, 29 December). A split of the flow by origin was exact and had no free number, so it was called forced; a second exact split behaved the other way. Before writing "forced", look for a second one.
- **A program that uses a symmetry restores it at every step** (version 9 and our own ladder), or rounding grows into a result.
- **Look at the whole table of averages, not at each one** (version 7): impossible chances hid behind averages that were each allowed.
- **Check that the logs are in the commit** (`git show --stat`): a folder called `runs` is ignored.
- **A closure held against equations cut to a net must be the closure of the CUT equations** (version 2.2, 29 December; with a judge). Check at second order first, waves that leave the net included. Ours missed by up to two thirds there, and an explanation of the miss was built on it.
- **Nothing goes under "For Ada" as a finding before a judge has passed it** (version 6's own rule, taken for all). Hints stay on the page, called hints.
- **Before a form is run on a new flow, search the record for its known faults first** (Ada, 31 December). Two judged pages already said version 2.2 makes impossible averages after a sudden start; the runs found it again, at the price of a morning.
- **A table of ratios needs the true flow's error stated for its own window, and draws enough** (same day): 256 draws put three figures 14% off together, since they hang on the same draws.
- **A reader that adds the expected answer to what it measured can't check it** (Ada, 31 December; found by the judge). And an argument laid beside a table must be laid beside every row, first of all the one that doesn't fit.
- **Look up the accepted shape of a test flow before the first run on it** (31 December). Five judged sections used a cube for shear alone; published work asks for a box at least twice as long as wide, and our own page had said so for weeks. No judge asked either: put "is this flow a fair model of what we want to know?" into the brief.
- **A total that agrees is split before it is praised** (31 December). Pairs' stress came within 5% in the longer box, by one wave at half strength and all others a fifth too strong.
- **A nearer total isn't a smaller fault** (31 December). Compare the part that failed, in the same units, before and after. And read a source's whole statement of its limits: the box chosen by one sentence of an abstract broke the next one.
- **A check of mixing must not start mixed** (31 December): draws started evenly over all states stay even whether the flow mixes or not. Look at averages of single long runs, and at how far they differ.
- **Before a theory is used as a yardstick, its printed equation is read and its own quantity named** (Ada, 1 January 2027). We gave version 2.2 the fading rate of a swirl's own velocity; it follows a moved particle's. Three tables were wrong, the blind test wasn't. Also: a part prescribed from outside (a strain, a stirring) can show faults that vanish once it obeys its own equation.
- **Print the largest part beside every sum that agrees** (Ada, 1 January 2027, found by the judge). Version 2.2's memory summed over waves came within 7%; single waves were 60 to 500 times too large and cancelled. And before "grows without bound" is written: hold the net, refine one thing at a time, and see whether the program's own rounding is what grows.
- **A ratio to a formula used outside its conditions isn't a share** (Ada, 1 January 2027, found by the judge). "The law explains half" was told to the owner; nothing had separated the halves. And a push per slope is also divided by the strength of what pushes before anybody says it doesn't weaken.
- **A claim goes to the owner after the judge, or with its doubtful part left out** (same day): of five sentences on the held streak told before the ruling, three had to be taken back.
- **A missing piece isn't the cause until the whole is put together with and without it** (found by the judge, 1 January 2027). Pairs lack half of the push on the roll, and also part of its drag; together their answer holds the roll as well as the true one.
- **Before a line is used, try it on a made-up case where the answer is the other one** (found by the judge, 1 January 2027). "The rate is above zero, so kicks are needed" would also have come out for a wave that keeps itself alive. Vivienne's made-up flows killed two readings the same night in minutes.
- **A measure that replaces another after a first reading is named as a change** (same report): "drag" went from one formula to another, and "about half" became "two thirds".
- **Predictions that share one input count once** (judge, 1 January 2027): "three out of three" was two, since one followed from the other. And what else would meet the line is asked before the run: a made-up flow where the streak feeds nothing met one of them.
- **A made-up flow names every input, caps included, and is run without them once** (judge, 1 January 2027): a fourth moment of 8, told as the mark of a constant brake, was made by a cap in the program; without it the flow ran away.
- **Lines and reading need a push between them that others can see**: 47 seconds apart carries only the author's word. The reader goes in with the lines.
- **Work the idea to its end on paper before any run** (owner, 1 January 2027). Take the simplest limit, derive to the final answer, hold it against numbers already at hand. A run comes after that, and its page says what paper could not settle.
- **Write the energy budget of every part before calling a balance a strength** (judge, 1 January 2027): a neutral streak and roll were called a steady flow; the swirls around them had no source for their energy. And **put the measured value into the formula before naming it the cause of a miss**: roundness was blamed, and with the true roundness the formula missed the other way.
- **Open the page behind a ledger line before you build on its idea** (1 January 2027): the objection that broke `one_account` stood in T0832's page, not in its line. And a check whose lines are identities of the model only tests the program.
- **Before committing a line, work out what a right idea would score on it, and how far the word hangs on the net you happen to draw** (examiner, 1 January 2027): of five lines one would have failed the exact law and one was decided by the number of trios per wave.
- **Before explaining a number near 1, look which quantity it is and whether two misses cancel in it; and check convergence at the last time you show** (judge, 1 January 2027).
- **Before naming a cause, split the computed answer into its causes, pressure among them, and look at the signs; before comparing one summed number, look at it by size** (judge, 1 January 2027: a reason with the wrong sign had been told to the owner).
- **Swirls born by hand give back the birth you put in.** Before an integral over linear swirls, vary the births first; if the answer moves, the births are the question (judge, 1 January 2027: a ratio of .55 was .35 to .90 for other fair choices).
- **A sum near zero isn't an absence.** Run controls that switch off one ingredient at a time before reading it (judge, 1 January 2027: "births don't lean" was +.1 and -.14).
- **Try the ruler on a wrong case before you set its line.** With random directions put in, `push/one-pace/` A was .28 where the flow gave .22: the test couldn't have told (1 January 2027).
- **First look where symmetry switches everything else off.** Waves (0,ky,0) feel no shear; one line of algebra there settled what a sum over thousands of waves had left open (judge, 1 January 2027). Take out waves whose answer symmetry fixes before naming a chance level, and count rides, not waves.
- **Work out what "no effect" reads on your measure before you draw its lines,** and stop when the wrong case you named beforehand doesn't come out as expected (judge, 1 January 2027: a "share" that reads .74 for nothing).
- **Ask whether the true flow passes before you ask it of a closure.** The turning rule fails by a factor of two in the small box for the exact flow itself (judge, 1 January 2027).
- **An energy is a square: check that every new form still is one, on three paths to one empty swirl, before anything else.** A safe sum of energies says nothing about each. Part of a correction can be worse than none (judge, 1 January 2027).
- **Use a fresh seed for each net's truth and compare the gap with its scatter;** look at the kicks' own table for impossible values, it turns bad before the energy does (judge, 1 January 2027).
- **Before "these demands exclude each other", try the dullest thing that meets them:** a series cut off and squared met the two demands a page called impossible together (judge, 2 January 2027).
- **Don't rank by two yardsticks.** "The answer leans hardest on it" and "mending it alone would spoil a balance" are different measures; a mend that spoils a balance has a large effect, not a small one (judge, 2 January 2027).
- **Check a comparison model's own energy before counting wins against it.** A borrowed solver lost a tenth of the energy in its first half step; 23 wins of 24 became 16 (judge, 2 January 2027). A step halved on one side only shows nothing.
- **A sum that lasts isn't a swirl that lasts.** Ask which waves carry it at each age before saying what a swirl does (judge, 2 January 2027).

- **Open the ledger lines a search prints before writing the page, and name them on it** (2 January 2027). T1086 held the main equation of `push/stress-removal/`; the search printed it, nobody opened it, the judge found it.
- **The last sentence of a page is its weakest** (2 January 2027). Four of six pages that day closed with a sentence on real walls or on "the only thing missing" that the work didn't reach. Before a judge is called, strike each closing sentence that names something the page didn't compute.
- **A judge's or helper's folder is made with plain `mkdir`, which fails if it exists** (2 January 2027). Ada used `mkdir -p` on an old name and told the judge it was empty; the judge overwrote an old report there. The committed copy was safe.
- **Before a check is run, write down one case in which it would come out wrong** (2 January 2027). Ada's check of `push/any-kicks/` compared a number with itself (full minus one part = the other part). And a general "no" names which averages, which starts and which processes, or it isn't written: three in one day were cut down by their judges.
- **A program that looks for a lowest value first refuses blown-up solves** (2 January 2027). `np.argmin` returns the place of a nan; three of Ada's 16 numbers were that. Use `np.nanargmin`, print how many were refused, and read the raw rows of every value that sits at the end of its range.
- **Every made-up net gets its own random draws, and every average its sampling error, before a line is read** (2 January 2027). In `push/living-large/` all nets shared two seeds; an energy drift of 5 to 7% that "failed" a line was luck of the draw, and the judge found it with two other seeds.
- **"Full equations" and "no term is missing" are checked with two swirls followed, not one** (2 January 2027). The case that was run hid the terms that were missing.
