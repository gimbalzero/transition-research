JUDGE REPORT  mode=DERIVATION  item="v4 letting go"  commit=e1b1a3230261d60ed6000c58f4036da9e769eedd
VERDICT: UNSOUND
The narrow point survives (the list as written, with "long" read as long along the stream only, doesn't fix N), but the family is wrongly described: it breaks turning about the wall normal, which the page says it keeps; it breaks large-swirl carrying; and c = 0 fails demand 3.

Short names: LG = push/v4-mean-and-swirls/let_go.md; D = demands list.
Marks: [decides] [limits] [minor]. Judge: Ludmila.

RULINGS
1. Plain loss: SOUND WITH LIMITS.   2. Family: UNSOUND.   3. "List doesn't fix the size": SOUND WITH LIMITS (narrow form only).
4. Demand 11: SOUND.   5. Remarks on 4 and 7: SOUND WITH LIMITS.   6. Answer 3: UNSOUND as worded.   7. Program: partial check.

FINDINGS (most serious first; computations: judge_out4/mine.py, exact Fourier sums, periodic box, under 1 s)

1. [decides] "What it does break" is wrong (LG, family section): "turning the axes about any line that isn't normal to the wall or along the stream". This says turning about the wall normal is kept. It isn't. g depends on kx alone, and a turn about y mixes kx with kz. Full system (mean legs included, weight 1 where a leg is x-even), 90 degrees, N of the turned field against turned N:
     about y (wall normal): c=1 1e-16, c=2 0.34, c=0 1.55
     about x (stream):      c=0, 1, 2 all about 1e-16
   Between plane walls the turn about y is the one continuous turn that matters. Only if the chosen "stream" axis is turned along with everything is it kept, and then every turn is kept and the sentence is wrong the other way. D's demand 6 has shifts and the z mirror only, so the list misses this symmetry too. The added demand LG proposes (Kelvin) is not the only omission. No member with this symmetry and demand 10 together is shown.

2. [decides] Demand 4. g -> 1 only when the partner is long ALONG X compared with the others. A large swirl that is large in every direction, acting on a small one whose smallness is across the stream, gets another weight. Long partner k=(1,0,1), short wave (1,0,100), scale ratio about 70: the exchange into the sum wave is exactly c times the flow's (0 at c=0, 2 at c=2). (2,0,100): 0.33 and 1.67. So a uniform-looking speed doesn't carry the small swirl with weight one.
   D's word "very long wave" can be read as small kx, since D says "wave" for a wave number along x. On that reading the family passes. But then D4 isn't the exact statement it claims to be: a partner long only along x is not like a uniform speed. The blackboard (theory_book/README.md, section 2) states the demand as "A very large slow swirl acts on a small one almost like a uniform speed", and the family breaks that. So "our earlier family kappa/c broke demand 4, this one doesn't" may not be used: this one breaks large-swirl carrying too, for part of the pairs. By the same computation g must be 1 on these trios, and with trios like (1,1,2) that have g = c this forces c = 1 for THIS family. It is then no counterexample to the list plus the blackboard's demand.
   The same limit holds for "(2 min/max)^2 ... squeezing is right at leading order": no computation, and it presumes the short wave's cross-stream numbers aren't much larger than its kx.

3. [decides] "any c >= 0" is false at c = 0 for demand 3. The trio (k, k, 2k) has g = c. At c = 0 a lone wave drives nothing at 2k (computed: 0.0; c=1: 1.14; c=2: 2.29). D3 says "N drives 2k". For other c it drives c times the flow's amount, so D3 is met only as "something at 2k, nothing at k". The program tests the lone wave at c = 2 only. (No demand forces c >= 0 either; [minor].)

4. [decides] Answer 2's first sentence is not what was shown: "With the energy handed back, no demand breaks it". "It" is the plain loss -u/T. The family is no loss with a return: it has no T and no loss term, it only reweights the flow's own exchange. And a loss -u_k/T on wave k with any hand-back still acts on a lone wave at k, which breaks demand 3 (with T finite for a lone wave). So the sentence isn't shown and, read plainly, is false. page.md's "For Ada" line repeats it.

5. [decides for wording] "So the list can't supply T" (LG answer 2) doesn't follow. T = u*^2/(U'<vv>) is a property of the mean state. LG itself says "What isn't shown: that the mean flow changes with c". Members with different N may have the same T. What is shown is that the list doesn't fix N. "So version 4 can't put this back by itself" goes further still: it rests on a list LG says is incomplete (Kelvin's theorem, which with the rest excludes c != 1, is version 4's own equations).

6. [limits] Demand 9, "as far as it asks anything". D9 asks for heat at each height, in motion ever finer than y. LG argues only that in a steady state all that is fed becomes heat. I checked that each weighted trio's transport is still a y-divergence, so the local budget keeps its form; nothing shows that the family makes the fine motion or puts the heat at the right height. Say "D9 not tested beyond the total energy balance".

7. [limits] Answer 3. "The one way without a number that we know is a closure in pairs ... version 2". The blackboard's section 4 is headed "The equation we have, and why it is set aside", and records unforced choices: the cap ("a choice nothing forces", line 99) and "several ways of putting [full answers] in are equally exact". "Without a number" isn't "without a free choice" (rule 11), and LG says neither. (From my own knowledge, not checked: the plain Eulerian pair closure with no number, Kraichnan's DIA, fails large-swirl carrying.) "I see that only where the box is endless" is an admission with no argument behind it, so it may not be used as a result that pair closures fail D10 elsewhere. "There the streaks' share is zero" drops page.md section 2's condition (correlation integrable, integral > 0).

8. [minor] "payments between lengths by about a factor 2" is wrong for c=0: at |kx|=1, 0.0018 against 0.0154 (factor 8), and at |kx|=2 the sign flips (+0.0025 against -0.0057) (logs/family.log.txt). True of c=0.5 and 2 at |kx|=1. 42% and 83% match the log.

9. [minor] "g is a fixed smooth function": it has kinks (|k|, min, max), and the one at kx=0 makes the exchange long-ranged along x. D10 still holds in the sense given (one system whose rule doesn't contain L). "Averages need not know L any more than the flow's do" isn't shown.

10. [limits] Demand 7 remark. N's average is zero; what goes as energy^(3/2) or squared is the average transfer <u'.N> or the three-wave average. Right for a closure that claims only developed states. A rule claimed for any ensemble at any instant must scale as 3/2, and then halving is a test. Demand 4 remark: "very long partners carry with weight one, nothing about like sizes" is right, but needs "long in every direction" (finding 2).

11. [limits] Program. Re-run in judge_out4: output identical to logs/family.log.txt. tools/verify_logs.py SKIPs it ("no .log", because the log is in logs/), so it isn't reproducible by the rule-7 tool. It checks, in a triply periodic box, one random field: c=1 equals the flow; total energy and helicity; no x-even part; size and payments; a lone wave at c=2. It doesn't check walls, demands 4, 5, 6, 8, 9, 10, or c=0 in demand 3. LG's "Computed:" lines claim no more than it computes, except as in finding 8; "(demands 1 to 8, 10 and 11 hold)" is by hand.

12. [minor] "Our record says it gives no lifetime by itself": the record says so only at the order where rings first enter, from a Gaussian start in a round field, with the whole series, walls and dynamics open.

WHAT I RE-DERIVED AND FOUND RIGHT
- Demand 1 against -u/T: integral u'.(-u'/T) < 0 for T > 0. Demand 3 as conditioned.
- Energy, any symmetric g, walls or periodic: for each trio, u_a.(u_b.grad)u_c + u_c.(u_b.grad)u_a = u_b.grad(u_a.u_c), a divergence; pressure does no work.
- Demand 11 between no-slip walls: g symmetric in p,q gives N_k = -P sum g (w_q x u_p, symmetrised) since gradients drop into the pressure; w_a.(w_b x u_c) summed over a trio's legs cancels in pairs; the pressure term is the wall integral of p w_y, and w_y = 0 there under no slip. The pairs cancel trio by trio with any symmetric g. (The program checks only the periodic box.)
- Demands 2, 6, 7, 8, 10 for the family; 5 holds because N has no rotation term; demand 3 for c > 0 in the weak sense of finding 3; demand 4 for partners long along x.

WHAT THE RESULT MAY CLAIM
- "A plain loss -u/T, T > 0, breaks energy conservation among the waves (D1), and D3 if it acts on a lone wave."
- "Reweighting trios by g = 1+(c-1)2 min/max of |kx|, c > 0, keeps total energy and helicity (walls included), D2, D6-D8, D10, and D4 read as long ALONG THE STREAM only; it changes N. So the list as written does not fix the waves' exchange."
- "It breaks Kelvin's theorem, turning about the wall normal, and carrying by large swirls that aren't much longer along the stream. Whether the mean flow changes with c, or whether any member survives once these are demanded, isn't shown."

WHAT IT MAY NOT CLAIM
- "With the energy handed back, no demand breaks it [the loss]."
- "The list can't supply T" / "version 4 can't put this back by itself" / "can't be put back from the demands alone" as statements about the momentum exchange or about all exact demands.
- "any c >= 0"; "this one doesn't break demand 4" without "read as along the stream"; "keeps turning about the wall normal"; D9 as met; the pair closure as free of choices.

NOT CHECKED
push/v3-motion's page and card 2B (only the copied list was read); the papers cited and whether weighted trios are in print; page.md section 8's published numbers; whether the mean flow changes with c (no run); form 1c's derivation itself; the DIA remark (from knowledge). Nothing sealed, scored or CLOSED was opened. One thread; only my own short programs ran; the worktree is unchanged; my files are all in judge_out4.
