JUDGE REPORT  mode=GATE  item="v4 twins test"  commit=60f5746ff2fb503a5137f3ca66cde46f698a8653  (Sigrdis)
VERDICT: NOT TESTABLE (as written)
The programs run and impose the wave correctly, but an exact symmetry of the equations makes the "twins" reading a sign-flipped copies reading, so one of the two things the lines say are being tested cannot come out either way.

Paths are under reports/turbmom_ops/push/v4-mean-and-swirls/.

FINDINGS (most serious first)

1. [decides] Twins are copies in disguise. Both waves have odd kz, so a shift of half a box in z turns A into -A. Hence twin(t) = shift[a copy under +A whose rest started as truth's rest shifted], and push_twin = -push_copy at every time. Removing the part in step with A keeps the sign, so "twins agreement" = minus (agreement of truth with a second copy under the SAME A).
   Run (Re 400, K 10, 60 units, both waves; other=truth*z in Three, so c[0] is the twin, c[1] that copy):
     |c0 - c1*z| <= 1.2e-16; |push(c0)+push(c1)| <= 1.4e-17 on pushes of 2e-3 to 6e-3.
   If rests forget their start, the copy-type number is the share of the residual push fixed by A's history, so twins <= 0 in expectation. (Truth also feeds A, so ">= 0" for the copy number is not a strict theorem. The identity is exact.)
   So: twins STAY needs two solutions under one A to anticorrelate at -.5. "All PART, twins and copies" is in practice "copies PART". The made-up cases "twins agree .7" and ".5" (twins_read.py:36) are not states these equations can be expected to reach. The blind guess "within .1 of zero" (twins_lines.md:35) treats the two as independent readings. A third of each run buys a second copies sample.
   The program's check shifts truth and twin together and never draws this consequence.

2. [limits] "What is left is called chance" (:16) is not chance. Least squares removes only the instantaneous part, per wall mode and component. An answer with memory stays. It adds to the copies number and subtracts from the twins number. The lines admit "stays in chance" (:47), not which way it pushes.
   With the committed reader on made series with chance identical in truth and twin and a delayed answer of share .30/.40/.45: twins .40/.20/.10, copies .29/.39/.44, both PART, i.e. STOP. By finding 1 this case should not arise in this net, but it shows the words do not measure chance agreement. The made case "strong answer" uses a purely instantaneous answer, which is removed exactly, so it cannot catch this.

3. [limits, before start] Code against "swirls died (energy below .001)" (:28): swirl() (twins.py:25) counts every mode with kx or kz nonzero, the imposed A included. In a short run the streak alone held .010 of .020. A twin or copy whose REST died under a strong A is not detected. Also, any one dead run of 20 voids everything; free-swirls records deaths at Re 400, so the whole spend can end in "report only".

4. [limits, before start] Scope statement is wrong. "One large wave", and only "a wave that isn't the largest of the box" is untested (:42). Neither wave is the largest: |k| = 1.67 (streak) and 2.02 (oblique), against 1.14 for the (1,0) wave, which is in the "rest", as is a wall mode at 1.57. So "small swirls" here includes waves larger than A, and the "push of the rest alone" includes theirs. A also carries every wall mode, small ones included.

5. [limits, before start] "Stop ... version 4 leaves small boxes" (:38) goes beyond the words. The stop concerns twins run forward, two waves, this net. The judged headers leave "Small boxes: open" and name other routes (memory weights, own response, coupled twins).

6. [limits] "Copies PART" is already near in the record for the streak: with every kx=0 wave followed (the streak among them) copies still part, +.027 to +.030 (free-swirls/report.md; unjudged, linear rate, not this push). Not proof that pushes agree below .5, and the oblique wave was not tried. With finding 1 the open content is narrower than the lines say: how much of the push a single wave's history fixes. STOP and GO ON do lead to different acts.

7. [limits] Text/code fork: "least squares, height by height" (:16). twins_read.py:6 regresses each cos/sin wall mode on its own A coefficient. A reader doing it at physical heights gets another residual, since A's shape mixes modes.

8. [limits] One number pools all components and wall modes, so the largest variance rules; a band or component that stays would be hidden. N=4 as "least N in a plane" (:5) is a choice of size ratio 2, not forced; the net has no such separation. A is fed by truth alone, so truth and twin are not exchangeable patches. 1600 units and four starts: the t bar honestly gives NOT TOLD if too few; I did not judge whether they suffice for the oblique wave, whose forgetting rate is unmeasured. .5 is fair as the bar only for N=4.

9. [minor] Cap (twins.py:41-42) counts finished runs only and restarts from zero on a second call; partial runs are recomputed, not resumed. The printed "first 10 time units" agreement is of the raw push, not the residual. Same truth starts serve both waves, so cells are not independent. No check of K; agreements near zero cannot meet a 2% two-grid rule and should not be reported as converged.

WHAT I FOUND RIGHT
net.py, net2.py byte-identical to free-swirls/programs. A is imposed at all four stages and after the step, taken from truth's stage value; signs -1 twin, +1 copy. The push excludes A from the rest, includes pressure, and its weighting is a volume mean. Seeds k and k+500. twins.py check reproduces the committed log; "made" reproduces its log. I see no hidden shift that would mask agreement: the streak push is an x average, and A pins the z phase (the half-box mirror is finding 1).

REQUIRED CHANGES
Before the start: 1 (the lines must own the identity: what is really measured, which words are reachable, what each step then rests on), 2 (no word or step may call the residual "chance" beyond what it is), 3, 4, 5, 7. May stand as written limits: 6, 8, 9.

WHAT THE RESULT COULD CLAIM once fixed
- Copies PART: "In this free-slip net at Re 400 and 600, for this wave, less than half of the variance-weighted residual push is shared by solutions under the same wave from different starts; so twins under +A and -A do not agree to .5."
- STAY (copies): "the wave's history fixes at least half of that residual push; twins then differ in sign there." Not "chance is shared".
- NOT TOLD or a death: nothing.

WHAT IT MAY NOT CLAIM
That twins and copies are two confirmations; anything on walls, small swirls much smaller than the wave, the largest wave of the box, N above the tested bar, coupled or restarted twins, whether twins' answer is right, or small boxes in general.

NOT CHECKED: no planned run, no agreements at planned settings; death odds and record length not computed; timing of Re 600 not re-timed; net's dealiasing beyond the committed checks; print literature. tools/verify_logs.py not used (the checks ran directly on copies of the programs). No closed file opened or displayed; one filename-only search for "twin" over reports/turbmom_ops read through the whole tree, closed files included, with their names filtered from the output. No benchmark row. Worktree unchanged; my directory sigrdis_work removed; no process of others touched.
