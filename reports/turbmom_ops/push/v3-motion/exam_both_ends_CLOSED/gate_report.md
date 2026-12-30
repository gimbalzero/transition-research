JUDGE REPORT  mode=GATE  item="v3 closed exam both ends"  commit=2cfc4f2c4  (Ulfhild)
VERDICT: CLEARED WITH CONDITIONS (FROZEN WITH LIMITS once C1 to C6 are written in; not to be run as the file stands)
Flow, quantities, L, T and the line order are fixed and the code computes them as the page says, but a physically impossible answer can get "not shown wrong", the program a form must bring leaves real forks, and the joint row's stated meaning is false.

FINDINGS (most serious first). D = exam_both_ends_CLOSED/.

1. [decides] No validity check on a form's answer (D/score.py answers(), words()). I ran score.py error, then words, on made-up draws and forms:
   - every energy at t=.5 and 1 NEGATIVE: "ends NOT FAILED, no miss seen" (the ratios cancel the sign; only the middle row fails);
   - every energy doubled, E(0)=3 (wrong start): "NOT FAILED, no miss seen", middle NONE SEEN;
   - NaN: CANNOT RUN, which the page calls "no failure". A form that blows up at real strength, a result the project cares about, is filed with "too dear".

2. [decides] The form's overall word is ambiguous. D/plan.md section 6 gives two words; "the middle has its own word and fails nobody at the ends". The brief says "a form that fails is marked failed". Ends NOT FAILED with middle FAILS: reading A, the form passed the exam; reading B, it is marked failed.

3. [decides] The program is not specified enough for two people to run the same test.
   (a) The cut: only "the closures are solved with the same largest size". The program's inputs (section 5) are "a file of k and E(k), viscosity, end time, spacing, step; endless isotropic box". Reading A truncates at the last k in the file; reading B lets waves go beyond it.
   (b) "other sizes" are allowed, but closures.py line() asserts "even sizes up to the cut". A form on uneven sizes is either interpolated (by whom, how) or CANNOT RUN.
   (c) SETTINGS.json: "doubled spacing, halved step, narrow L" is not checked by the code. With coarse = step pair = scored, n loses two of its three terms (my form "A" did this and was accepted). The page does not say who writes it; the maker is not told the start yet must say what "narrow L" is.
   (d) SETTINGS and the answer files are not hashed in score.py. A log holding several resolutions plus a SETTINGS file edited after the draws would be accepted; only process stops it.
   (e) The second hand must agree within .2%, but which of the two programs is scored is not said.

4. [limits; decides how the joint rows may be read] "Joint action is 1 if the two ends act apart, each as if the other weren't there" (plan.md section 3; score.py JOINT) is false as a general statement. It holds only if both ends MULTIPLY the band energy. S alone puts energy into the band (closures.log: .087 beside M's .55, .158 of M). From closures.log at t=1, pairs, with LM/M=a, MS/M=r, S alone/M=F:
   - multiplicative null: 1
   - L multiplies M's energy, S drains it, S-S feed added regardless, (a(r-F)+F)/(a r): .953 (2.2: .975)
   - effects simply add, (a+r-1)/(a r): 1.060
   The closures' own values are 1.042 (pairs) and 1.003 (2.2), and T is 1.9%. So the size and even the sign of "joint action" depend on a null that nothing forces. The number itself is well defined and comparing form with draws on it is sound. What is not supported: reading a word on it as "right or wrong about how the two ends act together", and the "nothing happens (1) lies inside T" flag for these rows.

5. [limits] G outside L with a gate of 1.5%. "The comparison is fair whatever the cut does" holds only for a form whose equations are consistent with a cut fluid. For a form written along fluid paths of an uncut fluid, up to G is an error of the comparison. A gate of 1.5% is as much as 80% of the joint rows' T (1.9 to 2.0%), so such a form could be failed there while right. The page's support, "28.4 against 36 moves LMS/M by about 1%", is in no committed file. I ran both closures at cuts 28.4, 36 and 42.7 (spacing .1, step .025; my 28.4 lines match closures.log digit for digit): counted rows move at most .28% (pairs MS/M), joint rows at most .08%, LMS/M .2 to .4% at t=1 (form about .7% at t=.5). So 1% is overstated for what I ran, and G=1.5% would be several times what the closures show. The first wording (bdd2633e4) had G inside the error with a 1% gate; this one has 1.5% and G outside.

6. [limits] NOT FAILED may be out of reach. Joint rows need L <= T, that is J <= about .36% after H and n. The page expects J of .2 to .8% (no committed source for that range). Any NO WORD on any of four rows gives NOT DECIDED. So the likely good outcome for a right form may be "not decided". This is honest, but should be expected. "A coarse program is no shelter" is only partly true: with L > T, abs(d) in (T, T+L] is NO WORD instead of FAILS. n of several percent shelters from FAILS there, though never up to NOT FAILED.

7. [limits] n holds abs(scored - narrow L). That is the form's sensitivity to a different start, neither its resolution nor the draws' noise, so a more sensitive form gets wider limits. For pairs and 2.2 it is small (.3 to .5% on LM). The page does disclose it. The box's own effect on the DRAWS (92 waves of L) is in no limit: a right form can be off by it. The page says "not measured".

8. [limits] The flow does not have "much larger and much smaller partners". Peaks are 4.6 and 3.2 apart, but the group edges are only 2 and 1.75 apart (1 to 2, 4 to 7), the read band 1.5 to 6 comes near both, and S is weakly turbulent. The page says "only roughly" in section 2 but asks the "much ... at once" question in section 1 and section 6 speaks of "both ends". "Larger added" and "smaller added" also contain L-L and S-S feeding into the band, not only partner action (S measured in the closures; L alone never run).

9. [limits] Flow choice. "Tried: five sets, kept the first in which the closures' answer moved by 1% or less with the cut and the gap stayed": the other four sets, the cut runs and the values that decided are not committed. The choice cannot be checked, and it selects a place where pairs and 2.2 differ. That makes it nearly certain that one of them FAILS wherever a word is given; this is by design and is no evidence about a new form. Counted rows were also re-picked between wordings after closure values existed (bdd2633e4: a 5% gap rule with LMS/M counted; now joint rows with half-gap 2%, and t=.5 counted only for joint). No draw existed, so this is declared-kind peeking at the closures only. Seen: LM is a relative of flow D (seen by 2.2 and 10, both of them rivals' sides) and M alone resembles earlier flows. "A flow none of them has seen" holds for the values, not for the kind.

10. [minor] T is described as "from closures.log alone" but is divided by the draws' value. error() does not check seed or case inside the npz files, nor HASHES.txt. It cannot evaluate H and G without the draws, so "Checks, then draws" has no code for stopping after the checks. A form's E(0) is never compared with 1.5 (see 1). The second hand's .2%, the 10 core hour ceiling, the narrow L of .4 to .9, the linear sum in L, and estimating by the ratio of sums are choices not in the list; none looks chosen to favour anything.

WHAT CHECKED OUT
- score.py test: all 9 lines ok. The error path and the words path run on made-up files.
- Order of the lines is sound: FAILS at abs(d) > T+L first is right, and a right form reaches FAILS only through noise above L or the unmeasured effects in 5 and 7.
- Jackknife of the ratio of sums with the same seeds paired is the right estimator. 4.0 is Student's two-sided 1% point for 5 degrees of freedom (4.03), and five counted rows give about 5% together.
- The table's values, n and half-gaps reproduce from closures.log (7.1, 3.8, 2.0, 1.9, 6.9%).
- L and T use nothing of a rival's: L is draw noise, step error and the form's own n; T is from pairs and 2.2. That meets the coordinator's ask, with the reservation in 7.
- "One of them must miss by T or more" is correct arithmetic.
- draws.py with made-up groups on 32^3: group energies exact, the groups identical across the four cases. Cost 14.7 core hours for the draws follows from 15.7 s a step (that figure not re-timed); ceiling 22 is consistent.

CONDITIONS (wording to write in)
C1. "Before any quantity is read, each form's lines must have E(0) = 1.5 within print accuracy in all four flows, and every energy finite and positive. A program that runs within its ceiling and returns otherwise, blows up, or whose energy rises, gets FAILED BY ITS NUMBERS, not CANNOT RUN. CANNOT RUN is only for a cost above the ceiling, shown by a timing." Code and a test line for each case.
C2. "The exam's word for a form is [the ends word only / FAILED if the ends word or the middle word fails]; the other is printed beside it." One of the two, fixed now.
C3. "A program's fields are zero above the last k of the start file. It reads and writes the even sizes of that file; a form that works on other sizes does the mapping inside the frozen program. SETTINGS.json is written by the second hand, not the maker; score.py refuses unless coarse has twice the scored spacing at the scored step, the step pair has one spacing and halved step, and the narrow-L lines are present. SETTINGS.json and every answer file are hashed and pushed at step 3, and score.py words checks the hashes. The scored program is the [maker's / second hand's]."
C4. Replace "Joint action is 1 if the two ends act apart ..." by: "LMS x M / (LM x MS) is a number to be matched. No value of it means 'no joint action': S alone also feeds the band, and other ways of having the ends act apart give other values (about .95 to 1.06 in pairs at t = 1). A word on it says the form does or does not give this number." Drop the "(1) inside T" flag for the two joint rows, and drop "unless a joint row has a word" from May not: "that both ends' joint action was tested" stays forbidden outright.
C5. "In every counted quantity the word is also formed with max(abs(d) - G, 0) in place of abs(d); where the two differ, the milder is given and both are shown." (This covers forms written for an uncut fluid without sorting forms into kinds.) And commit the cut-36 runs behind the 1% sentence or strike it.
C6. Said with every word: "partners are only 2 to 5 times larger and smaller; L-L and S-S also feed the band; LM and M are relatives of flows already seen; the box's effect on the draws is in no limit; n includes the form's answer to a narrower L." Commit the five sets tried with their closure values, or say they are not on record.

SECOND GATE: none needed if C1 to C6 are written in as worded (C2, C3 and C5 change score.py: a judge should read that diff and score.py test before the draws, a short check, not a new gate). A second gate IS needed for any change of flow, groups, counted rows, T, L, the gates on H or G, or the order of the word lines, and for any different fix of finding 4 or 5 (for example an added S-alone run or a new joint quantity).

WHAT THE RESULT MAY CLAIM: for one decaying flow at one strength, a named program's numbers differ, or are not seen to differ, from six exact draws by more than the stated noise in the named ratios; FAILED as "wrong at this strength in [quantity], by [d]"; NOT FAILED as "not shown wrong here".
WHAT IT MAY NOT CLAIM: that a form is right or better than another; that "much larger and much smaller partners" or the brief's two ends were tested; that their joint action was tested or explained; which term is at fault; that CANNOT RUN or NOT DECIDED favours a form; anything on shear, walls, settled flow or higher speed.

NOT CHECKED: no draw of the exam's flow was made (forbidden). Box effect and fluid cut effect on the draws (not measurable without draws; my cut runs are closures only, at spacing .1). Time per step, memory, and make_draws.sh end to end. The "made-up flow" program checks (5e-7, 7e-7). closures.log beyond the eight lines I re-ran (tools/verify_logs.py was not used: no committed .py prints that log). Whether any rival's form can be run, and whether any rival has already pushed an equation or seen these values (their pages and branches were not opened). The E1 to E7 round itself. Version 3's J range of .2 to .8%.

Housekeeping: nothing in the worktree was changed, nothing pushed, no agents started. About half a core hour, 2 cores at most. My own directory under ulfhild_scratch was removed.
