JUDGE REPORT  mode=GATE  item=v10 test of strangers, change 3  commit=9be6eb5cd85d3a0ded35128014e39cda07926bc7
VERDICT: cleared with conditions (FROZEN WITH LIMITS)
The 64-draw grid check is an acceptable check of the number to be reported, but the stated cause of the failure does not hold, and the "above 3" outcome with its table row can be reached by fields with random phases.
(Paths are in reports/turbmom_ops/push/v10-gas-of-swirls/.)

FINDINGS (most serious first)
1. [decides] "Above 3" does not discriminate. F is pooled over draws whose box energies differ, so it carries a factor <m2^2>/<m2>^2. My screen (box.py below; seeds 1000-1063, 32^3, dt .02, unsheared, not converged): the random-phase twins alone give pooled F = 3.60 +- 0.09 at t = 0 and 3.28 +- 0.05 at 5 T, both clear of 3 by more than two sigma. The median single-box twin F is 3.07 and 2.99. The "above" line (strangers.py.txt read(), `hi = F - 2e > 3`) ignores the twins. So row 3 of lines_strangers.md ("F < 3 at walls comes from walls, driving or higher speed; strangers may stay...") can be reached with no independent swirls in the flow. The same file says "F > 3 doesn't show that it is kept". A decaying run at a u'/nu = 20 to 5 T also cannot assign wall values of F to walls, driving or speed. "Box's own share" covers few waves, not this energy spread. The spread also makes "below" harder to reach (conservative, so a "below" stays valid).
2. [decides for the table] Row 1, "drop every law with strangers as partners", is wider than the reading allows. page.md section 3 says the theorem "speaks of all swirls at one instant, while a gas law needs independence only of partners about to meet. A gas plus a part that depends on it isn't touched." F < 3 at 5 T here shows only that this whole field is no longer an independent Poisson superposition. Row 2 likewise does not single out the follower road over swirls that know of each other (5e); it is a priority choice.
3. [limits] Change 3's "Cause found... sensitive to any small change" is not supported, and my test goes against it. Same grid (64^3), check draws 0 and 2, every wave perturbed by relative 1e-6 and 1e-3 (pert.py): w fourth moment at 5 T is 0.161068 / 0.160811 (draw 0) and 0.154238 / 0.154229 (draw 2), a change of at most 0.16%. The grid differences are up to 8%. The 1e-6 values reproduce the committed log. The committed log never perturbs anything, so it could not show sensitivity. What it does show is grid dependence of single strong draws: the top-shell share of the loss is 8-9% on 64^3. Time step is excluded at 80^3 only; on 96^3 no half step was run (cfl 5.96). I found no program fault.
4. [limits] "Each draw's energy balance is right to 3e-5" is no evidence of resolution. Without shear the dealiased truncated equations conserve energy exactly in the nonlinear term, so the balance tests time stepping only. The draws log holds only w, without shear; no sheared draw was examined.
5. [limits] Repair or loosening: mostly repair. The line stays 2%, a one-sigma demand is added, and the checked quantity is now the reported one (64 draws), which is what rule 7 asks. But the pair goes back from 80/96 (change 2) to 64/80. For draw 0, 64 and 80 agree (0.161068, 0.161433) while 96 gives 0.148860. So a 64/80 pass does not show convergence beyond that pair, and no single draw is converged. Averaging cancels erratic differences; that is the only ground for it. It was written after two failures with F of the check draws seen (declared). The main seeds 100-163 differ from the check seeds in code; I found no committed main draw.
6. [limits] Forks in the decision. (a) "above 3 throughout": the code decides at 5 T only, other marks "decide nothing". Reading A uses 5 T, reading B all marks. (b) "below 3 only with shear": if case O is undecided, not converged or unread, reading A counts that as not below (row 2), reading B as no decision.
7. [limits] strangers_check.log.txt is not the output of the committed script. Its first three lines were committed at 7beb890 when NG = 64; NG is now 80 and they were never regenerated. The sheared energy miss 4.22e-03 is the 64^3 value quoted in change 1. The new per-draw check covers the run itself.
8. [minor] CLAUDE.md asks for a resume shown bit-identical before a long run; none is committed for `run`. The balance miss is taken at the end only, not "over the run" (cancellation possible). The twin difference used by "below" is not grid-checked. The header still says "Under 2 core hours". From my timing (about 60 core s per 64^3 draw), I estimate nearer 7 core hours than 4.5; this is rough. The single-wave check reproduces (0.23156426) but does not exercise the nonlinear term.

Question 3 (program against page): equations, shear term, folding, initial swirls and normalisation, twins (one random phase per wave, strengths and divergence kept), pooled F, jackknife, the "below" line and the print order (balance, grid check, then readings for what passed) match the text, apart from 6(a).
Question 4 (twins): right as a guard on "below"; absent from "above". "Undecided" can also come from large coherent structures that are in the twins too.
Question 5: not worth it as the table stands. It is worth it with the conditions: the one informative outcome is "below", which rests on a sound theorem. The check draws (3.6 to 6.7) make it look unlikely, but they do not rule it out.

CONDITIONS (all before launch, in committed files)
C1. Row 3, any "above" result, carries no conclusion about walls, driving, speed or keeping strangers as partners.
C2. Rows 1 and 2 claim no more than: at 5 T, in this decaying low-speed box, the whole field is not an independent superposition. No law is dropped beyond that.
C3. Forks 6(a) and 6(b) are each settled in one sentence.
C4. The "Cause found" paragraph is marked not supported (finding 3), and the page states that single draws are not grid-converged and only pooled F may be quoted.
C5. A resume of `run` is shown bit-identical and committed.
C6. The check log is regenerated from the committed script, or its first three lines are labelled 64^3.

WHAT THE RESULT MAY CLAIM: a "below" reading that passes its grid check: in this box, at this speed and time, independent swirls did not stay independent (screen-grade, per component read).
WHAT IT MAY NOT CLAIM: anything from "above" or "undecided"; anything about walls or higher speed; that all gas laws are dead; convergence of single draws or beyond the 64/80 pair.
NOT CHECKED: seeds 100-163 (not run, no F printed); the 80^3 and 96^3 log lines, the draws log as a whole and verify_logs (longer than my limit; scripts are .py.txt); time-step error on 96^3; sheared draws; a perturbation test on 80^3; the unsupported figures in change 1 (5.4%, 2.3%, 1.5%); prior-art and sealed or closed files (not opened).

MY COMPUTATIONS (read-only, on a copy of strangers.py.txt)
pert.py: Flow(64,0.), u = strangers(f,s), u *= (1 + eps*q/|q|), q = transform of white noise (seed 7), 200 steps of .01, w moments.
  seed 0 eps 1e-06: m2 0.199958 m4 0.161068 | eps 1e-3: m2 0.199811 m4 0.160811
  seed 2 eps 1e-06: m2 0.134903 m4 0.154238 | eps 1e-3: m2 0.134919 m4 0.154229
box.py: seeds 1000-1063, Flow(32,0.,dt=.02), twins as in draw(), t = 0 and 5 T; only twin F and box energy printed.
  t=0:  std/mean of box m2 0.42; TWINS pooled F 3.60 +- 0.09; median per-box 3.07
  t=5T: std/mean of box m2 0.31; TWINS pooled F 3.28 +- 0.05; median per-box 2.99
From the committed log, pooled w F of the four draws: 64^3 6.528, 80^3 6.670, 96^3 6.507.
