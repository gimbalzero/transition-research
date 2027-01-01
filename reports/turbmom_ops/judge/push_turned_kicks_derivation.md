JUDGE REPORT (Ealdgyth)  mode=DERIVATION  item=push/turned-kicks (Ada-0101-22)  commit=4753edcc (lines f032996c)

VERDICT: SOUND WITH LIMITS for the signs, the closure statement (as a statement about the mean answer), the sum and "no word". UNSOUND as worded for four things: "the missing half is the kicks", "by factors, whatever the life" for the push, the brake's "two to two and a half times" as a property of unturned kicks, and "an exact demand, read from a closure alone, without a flow".
One sentence: a closure's answer to one of its own waves does leave kicks and brakes unturned, and a closed toy shows nothing restores them; but the sum gives no stable size or direction, and the turning rule it is measured against doesn't hold in this box even for the true flow.

| Question | Ruling |
|---|---|
| 1. Streak = turned shear, signs, factors | upheld, with conditions partly missing |
| 2. Own wave: L turned, D and Sigma left | upheld for the mean answer, at any width; "exactly the stress" not upheld for the whole push in the budget |
| 3. The sum | upheld, reproduced; one bad row in out_long.txt |
| 4. "No word" | upheld; the life rule and its wording line are faulty |
| 5. Brake 2 to 2.5 times too strong | number upheld; comes mostly from the net lean of one-moment kicks |
| 6. "Exact demand", "from a closure alone" | first under conditions, second not earned |
| 1.7 to 1.9 explained | labelled fairly in lines.md; not in lab book and ledger |

Marks: [H] my algebra, [K] my program, [R] read. Programs and outputs in my folder: own.py, var.py, toy.py and their .txt.

FINDINGS

1. [holds, limits] Signs and factors. With shear arrow (S, g) the axes turn by g/S. No stress across the arrow gives <v'w'> = -(g/S)(ww - vv) and <u'w'> = (g/S)<u'v'>, as written [H]. ww > vv makes the push feed the streak. Stated: weak, wide, slow, one settled mirror-symmetric state for each shear. Missing:
   - A settled state in endless shear isn't known to exist. Otherwise only "same history, same moment, width first and time second" is left. Two judges said this today; the page cites neither.
   - "Slow" means slower than the crowd needs to swing round.
   - Streak endless along x and y.
   - The rule isn't a symmetry of a 3:2:1 box.

2. [holds, the centre] What the closure's equations say [H, from pairs-between-walls/page.md section 1].
   - Sig_K = 4 sum A(K;p,q) G_p C_q A(p;-q,K). Acting on u_K it is 2 sum A(K;p,q) <da_p a_q>, with da_p the answer G_p to the coupling dL = 2A u_K. Both legs give the same, hence 4.
   - So the feed back is the stress of dC = int G dL C + transpose. That is C = G D G+ varied in L alone, with D and Sigma (also inside G) left as they are. This is exact in the closure for every wave, wide or not. Width is needed only to call dL a turn.
   - At zero distance a wide wave also carries the crowd bodily, with a speed that grows without limit. That part drops out at first order by reflection symmetry; its gradient is the tilting of waves and belongs to the turn.
   - A mean layer or streak held in pairs changes G and C, and D and Sigma are built from them. So they do turn, and in endless fluid with a settled state (full) holds by frame independence. That pairs reach such a state isn't shown.

3. [holds] No cancellation restores the turning [K, toy.py]. Toy: direct interaction with full two-time memory, no energy made by the coupling, no direction except the shear. Three parts per swirl, no waves, no pressure or carrying.

   | toy | full, solved again: push, brake | D, Sigma frozen: push, brake |
   |---|---|---|
   | b .2, step .1 | 1.000, 1.000 | -.669, .704 |
   | b .2, step .05 | 1.000, 1.000 | -.667, .692 |
   | b .1 | 1.000, 1.000 | .156, 1.101 |

   - The step is therefore not automatic, and the missing part can have either sign: the brake comes out too weak in one case, too strong in the other. The structure gives no direction. Pairs' size and sign are open.
   - Limits: at b .2 the answer has fallen only to .03 at the last age. At b .1 (fallen to 3e-5) only one step was run. b .3 found no living state, and a fifth case wasn't reached.

4. [decides] "Short of (full) by exactly the stress that turning D and Sigma would add" holds for the mean answer only.
   - The closure also kicks wave K itself (D_K). In the settled budget of pairs' own streak and roll, those kicks correlate with the streak and bring push and drag too. For a wide wave they aren't smaller than the Sigma part, because the two balance. So "pairs' push on their own streak" in the budget isn't short by exactly that.
   - The short part is D *and* Sigma. The claim "the missing half is the kicks" and the ledger's idea name one of the two without a reason.
   - It isn't only flatness. Kicks or brakes that last are also not carried along the turned shear when they are frozen. Round ones with memory would therefore fail as well [H, not computed]. The ruler (round kicks without memory) can't show this. My lasting-kicks ruler gives 1.000 only because its kicks ride with the turned shear.

5. [holds] The sum. My program uses another route: exact v, quadrature for u and w, and the *kicks* turned instead of the shear.
   - It agrees with the page's true and pairs tables within .01 for T = 1 to 5 and within 2% up to T = 12 (the bad row aside); near T = .5 the brake ratio divides by a stress near zero. The author's program replays out_true.txt byte for byte. Kick tensor, factor 1/2, mirror average, derivative in g, ruler and both ratios are right.

   | T (true kicks) | 6 | 7 | 8 | 10 | 12 | 16 |
   |---|---|---|---|---|---|---|
   | stress per energy | .227 | .225 | .220 | .210 | .201 | .191 |
   | r_push | 1.87 | 2.46 | 2.99 | 3.64 | 3.80 | 3.77 |
   | r_brake | 3.98 | 5.04 | 6.21 | 8.48 | 10.1 | 11.3 |

   - [limits] The T = 12 row in out_long.txt (-.106, +.956, +.558) is numerical blow-up. At half the step the author's program gives .201, 3.72, 9.97. The bad row is committed without a mark. The page doesn't use it.
   - [minor] "Half the step: the same to .01" is .02 off for r_brake at T = .5.

6. [decides] "Changing both answers by factors, whatever the life" is wrong for the push. r_push passes through 1 between T = 4 and 5 and then goes to 1.9 and 3.8. With fading lives it is .41, .61, .83, 1.28 at T = 1, 1.5, 2, 3. Too small or too large is decided by the unknown life. "Push too small" in the forecast for pairs' kernel rests on T up to 3 only. That r_push grows past 1 stands in the page's own table, but no sentence says it.

7. [limits] The reading. "No word" follows: no life reaches .247 (most .227, near T = 6).
   - The line has a fault. "Above .85: the kicks don't matter" would also be read at r_push = 1.9 with a brake four times too strong.
   - It nearly mattered. With kicks that last .6 or 1.2, or kicks on k^2 5 to 10 only, the stress does reach .247, at T about 4 to 6. r_push there is about .9 to 1.5, which would have read "the claim is wrong in this form".
   - .247 is pairs' own value (.2470); the true record has .2485 without waves (0,0,n), and .305 with them. Which waves are left out isn't said.

8. [decides] Stress per energy is not a fair clock here. The kicked crowd isn't the record's crowd. Its (ww - vv)/E is .30 to .34 at T 1 to 4, the record's is .05 (pairs .03), and no life up to 16 brings it below .2. The ratios divide by this flatness, six times too large. So lives 1 to 2 can't be called "about the box's swirls". Their T is a fall-back written beforehand, with no physical ground. Allowed: ".30 to .42 of this model crowd's own turned answer", nothing on pairs' half.

9. [decides] What makes the brake too strong. Flat kicks make more w for the streak to lift, and the leaning of the kicks makes the crowd's own -uv small. The ratio divides by that small number.

   | r_brake, T = 1, 2, 3 | |
   |---|---|
   | as on the page | 2.58, 2.18, 2.23 |
   | net lean of the kicks removed (x-mirror average), flatness kept | **1.27, 1.16, 1.28** |
   | round partners, energy by size only | .96, 1.02, 1.23 |
   | each kick round across its wave, true strengths | 8.4, 2.6, 2.3 |
   | round partners, true energy by wave | 4.9, 1.9, 1.8 |
   | kicks on k^2 up to 2; up to 5; 5 to 10; above 10 | 1.2, 1.9, 2.5; 1.8, 2.0, 2.4; 2.4, 2.1, 2.0; 5.0, 2.6, 2.3 |
   | fading life | 2.6, 3.3, 4.3 |
   | kicks that last .3, .6, 1.2 | 2.9 to 3.4, 2.1, 2.0 to 2.1 |

   - Against shells, fading lives and lasting kicks, "about twice or more" survives, except for the largest waves at T = 1.
   - It doesn't survive removing the lean: most of the excess is the small lean *against* the shear (-uv is -.05 of the half trace), mostly from which waves are kicked. The judge of the births found today that exactly this lean turns to the other sign within .15 to .3 shear times once partners are followed in time. My lasting kicks keep the one-moment tilt, so they don't test that.
   - "Too strong by 2 to 2.5" is a property of kicks read at one moment, not of unturned kicks. In the toy the brake is once too weak, once too strong.
   - The same change gives r_push .10, .44, 1.33, so the push isn't robust either.

10. [decides] "Exact demand".
   - For the exact theory, whose whole slow mean answer is dF/dU, it is a right demand under the conditions of finding 1. It is requirement R2, and every local rule without a preferred direction meets it. For a closure's own wave it does have content, because that answer can fail (finding 3). That is new beside the earlier judged pages.
   - "Can be read from a closure alone, without a flow" isn't earned. It needs the closure's own settled state in endless shear (none on file), waves wide without limit, and zero frequency. Lab book and ledger state none of these.
   - **In the 3:2:1 box it isn't a demand at all.** The longest streak is as wide as the box. By the project's own judged record the true flow pushes 1.7 to 2.0 times what the turning rule gives there (ledger Vivienne-0101-6 [R]). A flow that is right fails the ratio by two. So the page's "Next" (pairs' own widest streak against pairs' own flatness) can't show a fault of pairs by missing 1.

11. [limits] The factor 1.7 to 1.9. lines.md labels it fairly: seen before, offered after the fact, no prediction. Two limits are missing there.
   - By finding 2, held answer minus first-order answer is the change of D and Sigma plus finite slope, for a streak of *any* width. So the gap is accounted for by construction, and that says nothing for turning, flatness or kicks. Here "turning" itself isn't valid (finding 10).
   - The lab book puts the gap as the question and the turning as the reasoning, and the ledger's idea says "because", both without "after the fact". The audit forbids "ordinary pairs would give half *in this set-up*"; the lab book's first line comes close.

12. [limits] Choices. Owned on the page: one moment, one life, no crowd brake, wide limit, mirror average, T by stress per energy. Not owned:
   - dividing by the model's own flatness and stress instead of the record's;
   - which waves count in .247;
   - the lines .35/.70/.85, with nothing said for values above 1;
   - net lean of the kicks (finding 9);
   - kicks without memory as the ruler;
   - first-order answer taken for the whole budget.
   No fitted number found, and nothing looks chosen for the result.

13. [minor] The ledger's "The brake had been foretold nearly right" can be read as "the forecast was nearly right". The forecast (above .8, short by less than the push) was wrong, as the page says. RESTART's "First sum done, no word" is fair.

14. [minor] Lines and result are 3 min 7 s apart in git. The order is right; that nothing was computed before can't be shown.

MAY BE SAID
- "In the pair closure the mean feed back of one of its own waves on itself is the crowd's first-order answer with the shear changed and the swirls' kicks and brakes left as they are. In a small model closed in the same way, leaving them unturned changes push and brake; turning all gives the exact rule. Size and sign in pairs aren't known."
- "For linear swirls with the small box's kicks at one moment and equal lives, kicks left unturned give .30 to .42 of this crowd's own turned push and 2.6 to 2.2 times its brake at lives 1 to 2. The push passes 1 near life 4 to 5. By the lines: no word."
- "Most of the brake's excess comes from the kicks' small lean against the shear at one moment."
- "If a closure has one settled, mirror-symmetric state for each shear in endless fluid, the turning rule is a demand on its slow answer to waves much wider than its swirls."

MAY NOT BE SAID
- That the missing half is the kicks, or that kicks matter more than brakes.
- That pairs' push is short by *exactly* this, without "mean answer".
- "Push too small, brake too large" as what the structure or this sum foretells for pairs; "by factors, whatever the life" for the push.
- "The brake is two to two and a half times too strong" without "kicks read at one moment".
- That the demand can be read in the 3:2:1 box, or "from a closure alone" without the conditions.
- That the 1.7 to 1.9 is explained, confirmed or predicted by turning.

NOT CHECKED: pairs' real kernel (I saw rows of pairs_kernel_by_class.txt and drew nothing from them); whether pairs settle in endless shear; the kick part of the budget as a number; round kicks with memory left unturned (algebra only); partners followed in time; the runs behind the two records; Vivienne's 1.7 to 2.0 (read only); literature; tools/verify_logs.py (the outputs are .txt files, not a registered script and log; I replayed the program itself for the true record, not for out_pairs.txt). Two tool outputs were too long and the system saved copies outside my folder; I opened neither and read the files again from git. One of my toy runs outlasted its call and its output also went to a system task file; I read only my own copy. I didn't change the checkout. My folder stays because this report is in it.

Ledger: change Ada-0101-22. outcome: no decision. judged: with limits (Ealdgyth). idea: "... pairs turn the shear but not the kicks *and brakes* ...; offered after the gap was seen." why: "shown by two hands: no life gives the record's stress per energy (most .227), so no word. Shown by algebra: a closure's mean answer to its own wave leaves D and Sigma unchanged, at any width; in a judge's toy closed like pairs the full answer is 1.000 and the frozen one -.67 and .16 (push), .69 and 1.10 (brake)." happened: "Push .30 to .42, brake 2.6 to 2.2 of this crowd's own turned answer at lives 1 to 2; push passes 1 at life 4 to 5, 3.8 at 12. With the kicks' net lean removed the brake is only 1.2 to 1.3. The forecast for the brake was wrong." taught: "The crowd made this way is six times flatter than the record's, so its life can't be fixed by stress alone. In the 3:2:1 box the true flow itself misses the turning rule by 1.7 to 2.0, so missing it there shows no fault of a closure." open: "size and sign in pairs; kicks against brakes; a settled closure in endless shear with waves much wider than its swirls; kicks of the wave itself in the budget; kicks that last and aren't carried along." Related: Ada-0101-13, -18, -21, Vivienne-0101-6, -15.
