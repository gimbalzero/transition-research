JUDGE REPORT (Adelgund)  mode=AUDIT  item=results R5 and C2 of version 2.2  commit=184f061bc8709879159c406e55dd0af0ab5579f4
VERDICT: UPHELD WITH LIMITS
The scored numbers and the words the frozen lines give are right and reproduce, but the lab book entry claims more than they allow, and two side statements are wrong or misworded.

Paths: K = reports/turbmom_ops/push/kaneda-shear/ in the worktree. None of the findings changes a scored verdict.

FINDINGS (most serious first)
1. [limits; the main one, against C2-4] K/page.md, third lab book entry: "What broke. The hope that reading on paths pays wherever there is shear. On flows where little is carried far it costs."
   - Only one flow (R5) showed a cost. C2 could not tell form and pairs apart in the scored quantity.
   - It lays the result on reading on paths. C2's lines forbid that ("May not: ... that reading on paths ... is right or to blame"; form and pairs differ in more than one way), and 3f says "Not: which gap does it".
   - It generalises to a class of flows from one stirred flow at low speed.
   The status lines of page.md and endless_box.md do not do this.
2. [limits] "without shear the form loses energy up to 11% too fast" (endless_box.md status and 8c, page.md status; the lab book says "falls up to 11% too fast"). What is 11% is the energy LEFT: .2327 against .2620 at t = 1.6. The energy LOST is too large by .9, 4.2, 4.9 and 4.0% at t = .4 to 1.6 (from beside.log and total.json). The 8c table and the commit title word it correctly.
3. [limits] K/page.md 3f: "step .1 against .05: .2% or less". True for the form, false for the pair closure: net 17.5, t 10 to 20, energy 2.2657 against 2.2751 (.41%), stress .5352 against .5377 (.47%). The lines require the step error beside form and pairs.
4. [limits] R5, margins and net 26.5.
   - Pairs miss energy by 5.6% against a 4% limit. The draws' step error (at most 1 to 2%, gate) is not in the limit. The stress miss (13% against 5.5%) is clear, so the word stands.
   - B on 26.5 (1.14, 1.27, "beside") is at step .1, the step at which A blew up there, with no finer step for B. The lines' assumption that 26.5 has 17.5's step error failed for A.
   - "It was the step" rests on one diagnosis run of A to t = 16. It meets the written criterion, no more.
5. [minor] R5's reading stretch 20 to 30 was chosen with the 10 to 20 reading known (declared). The same runs over 10 to 20 give A 1.130, 1.233 and B 1.126, 1.239 (halves 2.0%, just over the line). Miss and word are the same.
6. [minor] R5-2: the table's word for "both miss, other mixture" is only "nothing earned over pairs". "Pairs are nearer" is the word of another row. As a description it is true (errors 5.6 and 13% against 14.5 and 25%). "It isn't the edge" rests on A against B (.4, .6%); B on 26.5 beside it supports it. The two predicted A-over-B numbers for 26.5 are not judged and 3f does not say so.
7. [minor] Reproduction (rule 7). The R5 raw outputs are not in the repository. tools/verify_logs.py covers validation/ only, so none of these logs is under replay. beside.log has no committed script. Its draws' sizes come from version 10's by_size.json (correctly, since total.json's sizes are superseded), which 8c does not name. The first line of verdict.log was added by hand.
8. [minor] No one-point model or mixing length on these rows; the pair closure and linear motion are the only baselines. Both are tests of an assumption (Kaneda's step with the listed gaps). Neither may be cited as evidence for a law. No fitted constant; the carried choices are those listed in endless_box.md 6 and the lines, plus reading A or B on a net.
9. [minor, information] On the low energy without shear (screen-grade, my runs):
   - With the scattered part switched off (endless.cpp mode 2, dk .25, step .05) the energy is lower still: -4.8, -10.7, -14.3% at t = .8, 1.2, 1.6, against -4.0, -8.7, -11.2% for the form. The added scattered part is therefore not what produces the deficit.
   - Memory damping at early times: -2 ln(G e^{nu k^2 t})/t^2, taken to t = 0, matches my own integral of k^2 q^2 sin^4/|k-q|^2 U(q) over q to about .5% for waves 1 to 5 (2% at wave 8). That coefficient also equals the exact Gaussian mean square pressure gradient. I found no error there. This does not clear the rest of endless.cpp.

CLAIM BY CLAIM
R5-1 holds. My own reader: A 1.1454, 1.2494; B 1.1408, 1.2562; pairs .9437, .8695. A over B .4 and .6%. The run to 30 and the change of stretch are in b681b00, and the run headers cite that commit.
R5-2 holds (finding 6).  R5-3 holds, within finding 4.
R5-4 holds. Wave (0,0,1) carries 65 to 69% of the form's energy excess and 111 to 112% of its stress excess. It also carries most of the pair closure's miss (65%, 81%). The "may not be said" list holds, and finding 1 breaks it.
C2-1 holds. I recomputed the hash from total.json (b1a01966...8b60, as in the lines). The file is byte-identical to the one in 0b15be4. Commit order: lines b84819f 20:51, answer cd808c3 22:19:02, values 0b15be4 22:20:31, score 184f061.
C2-2 holds. Recomputed: form -2.58, -5.78%; pairs -3.28, -1.35%; limits 7.62, 8.45 and 7.61, 8.49; linear +20.4, +70.8%; nearer can't be told; n at most .09%.
C2-3 holds (form -4.0, -8.7, -11.2% in energy left; pairs within .6%; memory and shell statements check), except the wording in finding 2. "Not the shear's" holds: at zeroth order no shear enters.
C2-4: the status lines hold apart from finding 2; the lab book does not (finding 1).

RE-RUNS (all match)
- endless R0, R2, R5 and pairs R0, R2, R5, linear R2: the lines at the four times match; form_R0.log and pairs_R0.log are bit-identical to the committed files.
- score_c2.py on the committed logs gives verdict.log.
- P_17_s1 rebuilt and rerun: equals the supplied binary to 3e-16.
- Form B_17_s1 to t = 5: line identical.

WHAT THE RESULT MAY CLAIM
- R5: on this one stirred, cut-net flow at low speed, net 17.5, the form with its listed gaps is about 14% and 25% high in energy and stress, the pair closure 6% and 13% low. Both miss; nothing earned over pairs.
- C2: in total sigma at t = .8 and 1.6, first order in shear, on this one decaying flow, neither is outside its limit; they can't be told apart.
- Beside, without a verdict: the form's round energy is up to 11% low.
WHAT IT MAY NOT CLAIM
That reading on paths, Kaneda's step or any one gap is the cause; anything about a class of flows ("where little is carried far"); any verdict on net 26.5; that the form is right in weak shear; strong shear without stirring, walls, high speed, strong carrying.

NOT CHECKED
- The form's runs to t = 30 were not re-run; I read the supplied binaries, which I did not reproduce beyond t = 5 (form) and t = 20 (pairs, step .1).
- The exact draws and teeth.py were not re-run. Version 10's draws and errors were taken as audited.
- R5 at a coarser net was not re-run.
- Push times (only commit times). The author's statement that no value was read.
- Version 10's pilot and plan hold early numbers on the strength of the exchange on a related start; whether they were read can't be checked.
- R4, sections 3b to 3e, the memory tests, equations (1) to (8), and endless.cpp at first order (judged earlier).
- Closed files were not opened. My searches were limited to the kaneda-shear and version 10 folders and tools/. The repository was not changed.
