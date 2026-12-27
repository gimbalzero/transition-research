EXAMINER REPORT  mode=EXAMINE (after LINE)  commit=70460f386e82c4fee3c442b2a9ba49fdc6746bc9
# Does the memory end between walls? (Isentraud, 27 December 2026)
**AUDITED (Edelburg, `judge/push_memory_end_audit.md`): UPHELD WITH LIMITS for the full form; OVERTURNED for "linear motion + h ends by itself".** Corrections of the audit are in the text, marked [A].
**[A] h here isn't the judged h.** Its 1-P is all that the net's 3 + 3 motions can't hold, not the wall pressure. This makes streaks forget among themselves, which pressure can't do; it fades with more motions (gone at about 10).
**Made-up averages, closures only; no flow solved. Lines fixed 19:22:14 UTC (`lines.md`, sha256 e41c5e73...), first result 19:24:56 or later. No line changed.**

| Form | 6 cells, *guests* (no lone trio) | 6 cells, *shares* (lone trios) | Verdict |
|---|---|---|---|
| (a) full + cap | 3 settle, 3 undecided | 1 settles, 3 undecided, state II doesn't end on both nets | **NO DECISION by the lines.** Past the lined ages it restarts, see 1. [A] With the true pressure N1 II, guests, doesn't end (.101/.090); N2 II stays undecided |
| (b) linear + h + cap | 6 settle | 6 settle | **ALIVE at nu .02 only** [A] |
| (c1) full, no cap | 5 don't end, 1 undecided | 5 don't end, 1 settles | **FORM DEAD** for these states |
| (c2) linear + h, no cap | 6 settle | 6 settle | [A] Y settles by age 12 in 6 cells. **Not alive as a form without cap:** in state II the answer grows later, with 4 or more motions or the true pressure at nu .02, with 3 motions from nu .01 down |
| (d) memory off | 6 settle at 8 viscous lifetimes | - | control right |
| (f1) frozen; (f2) frozen partners, no cap, nu/100 | both fail everywhere | f2 fails | controls right |

**Numbers.** Change of Y at the last doubling (6 to 12), base / half step; line .05 and half of the change before.
| | N1: I | II | III | N2: I | II | III |
|---|---|---|---|---|---|---|
| a, guests | .0030/.0038 | .0164/.0176 | .0071/.0066 | .0011/.0012 | .0212/.0166 | .0086/.0101 |
| a, shares | .046/.062 | **.084/.094** | .0045/.0044 | .0030/.0030 | **.081/.097** | .0061/.0049 |
| b, both ways | <= .0002 | <= .0002 | <= .0002 | <= .0002 | <= .0002 | <= .0002 |
| c1, guests | .0033/.0058 | blow-up | 1.0/1.0 | blow-up | blow-up | .081/.110 |

The undecided cells of (a), guests, stay under 5% but don't shrink (ratio .6 to 1.3 where .5 is asked).

## 1. The full form with cap: the cap bounds, it doesn't end
- *Survivors* e = tr(G R G^H)/tr R fall to .01 to .13 by age 6 and then stay or rise: .013 to .27 at age 12, and the largest answer sits at the cap (R-size 1.00) in every state. In (b) they are 1e-8 to 3e-4.
- **Outside the lines, run after the readings:** I carried four of the guests' marches further. In all four Y starts to change again. Change of Y between T/2 and T, over |Y(12)|:

| | 12 | 18 | 21 | 24 | 36 | 48 |
|---|---|---|---|---|---|---|
| N1 I | .003 | .004 | .046 | **.12** | | |
| N1 II (half step; 56 heights) | .016 (.018; .016) | .048 (.049; .048) | .066 (.099; .063) | **.17 (.16; .16)** | | |
| N1 III (over final Y) | .005 | .005 | | .007 | .19 | **.67** |
| N2 II (stops at 22.9, too fast for its step) | .021 | .068 | .077 | | | |

  [A] The restart is confirmed by a second program; its size isn't converged (.16 or .33 at age 24; .022 with 4 motions).
  So the "settles" of N1 I and N1 II at age 12 is a pause, not an end. The lines were too short for this form; I leave the verdict as the lines give it. **I wouldn't read (a) as open in its favour:** nothing here shows an end, and the last age would be a hidden number.
- *What ends the first fall (to 1/e²):* states I and III partners' forgetting (.69 to .74 of the losses). State II viscosity (.55 to .57) and cap (.38 to .43); partners' terms there forget first and then feed. With lone trios the cap takes .50 to .84 in state II and .64 in N1 I. From age 24 to 48 (N1 III) partners' terms feed 3061 and the cap removes 3059, viscosity 72: from there **the cap isn't a correction, it is the memory.**
## 2. What keeps it going (N1, state II, one term left out, base step, to age 12)
- Uncapped it still blows up or grows without h, S, Z or D; **without F it doesn't** by age 12. With the cap: without F .0055, without F and Z .0004, but without D .42, h .12, S .08 (full: .016).
- So the main feeder there is **F with the lasting shift eta'**, the unfading part's own path, not the spread D. By hand: eta' grows by g, g by eta' times the slope of the swirls' mean force, so the two can feed each other. D alone also grows later (without Z: 1e4 at age 12).
- *Not general:* on N2 II leaving out F only delays the uncapped blow-up (10.0 to 11.6). In state III it isn't F: capped, the level is unchanged without it; uncapped it still grows. Which term it is wasn't found.
- *Trios with all k_x = 0* (last change over their own Y, guests): .0246 in N1 II, where they make most of the whole change; .009 in N2 II, .0016 to .0044 else, where trios with one k_x = 0 wave make most of it.
- *Largest k_x eta_x* (rms over heights), guests: at T_p .8 to 1.1 (I, III) and 4.3 to 4.9 (II); at age 12, 4.3 to 14.5. So the second-order rate is outside its range at every late age read here.
## 3. Linear motion + h
[A] Y settles by age 12 at nu .02, in two nets, three states, both ways. The answer dies in states I and III. In state II it dies only with 3 motions and this h; otherwise the cap holds it, and without cap it grows. With 3 motions: the cap takes .00 to .04 of the losses. Forgetting makes .54 to .72 of it, viscosity .26 to .43. T_p = 1.4 to 2.9, so age 12 is 4 to 9 of its lifetimes.
[A] At viscosity/100 the settling of state II is a result of three motions: with 6, cap on, Y changes by .11 and .13 at ages 24 and 36 (N1). With the true pressure and nu .002 it doesn't settle on either net by age 12. h has no sign and feeds the wave (1,0).
## 4. Which trios this rests on (second hand's report at 50810414 read during the work)
*Guests:* every wave meets q and -q together, the bent swirl outside the net is a linear answer; **no lone trio** (N1 40 of 40, N2 70 of 70 paired). It rests on the judged kernel alone. *Shares:* 13 of 17 (N1) and 21 of 35 (N2) are lone, with Kunhild's share (mode c). Verdicts of b, c1, c2 are the same both ways. **State II of (a) "doesn't end" at age 12 only with lone trios, so for that share only.** Section 1's late restart is without lone trios.
## 5. Checks
Kernel against real particles in U + eps u, my own second program: miss .0067, .0017, .0004, .0001 at 12 to 96 steps; leaving out any term .30 to .55. Against `tiny.py` (shares, linear answers): below 1e-12. Exchange against 240000 Gaussian draws: miss .0078, sampling error .0084. Cap against a second minimiser: 4e-8; duality gap <= 2e-7. Energy sum <= 3e-14. 4 + 4 modes (N1, base step): b settles; a: .011, .005, .013 for I, II, III with ratios .36, .17, .44, so all three under the line at age 12, III too.
**From Kunhild:** the splitting of S, Z, D, F over single trios and the cap's iteration idea. The stationary form (one march in age), guests, step, budget, checks are mine.
[A] The particles move in the cut equations, so this check can't see what 1-P leaves out. `table.py` allows 5e-5 beyond the lines.
## 6. Verdicts
- **(c1) FORM DEAD** (made-up states II and III, both nets, both ways, both steps). Broken assumption: the second-order rate used at all ages. Worth another look if a derived rate stays right past k_x eta_x = 1.
- **(a) NO DECISION; idea PARKED.** Missing: a march to at least age 48 at two steps under lines fixed beforehand. [A] (b) ALIVE for these cells at nu .02. (c2) Y settles by age 12; the form without cap isn't usable in state II. Core untouched in all.
- A pass doesn't show that a solved state has such R, that a steady state exists, or that the memory is right.
## 7. My slips and limits
f1's printed survivors are those of linear motion; its frozen memory has 1 by definition, and I counted it so. f2 on N2, and with shares, ran at one step only. (d) N2 III first missed the half-step rule because the last age moved with the step; at the same last age .000045 at both steps (`control_d.log`). The row guard was asked after the runs, not before: clear (Re_tau 19.7 and 197; nothing solved for a flow). About 210 marches; 12 short ones are only in `check` logs.
**Not checked:** (a) past age 12 at half step except N1 II; (a) late with shares; the other share (P); more than 4 + 4 modes; nets with small k_x or many waves; other viscosity for (a); R that solves (2); guests with full instead of linear answers. No closed file opened, nothing refused, nothing changed outside my folder.
