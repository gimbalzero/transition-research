JUDGE REPORT  mode=AUDIT  item=`push/round-start/` (report.md, book_entry.md, plan.md, run/)  commit=7f5fa25b  (Alfhild)

# VERDICT: UPHELD WITH LIMITS
Both fixed words stand. **No cap:** a second program, written from the equations, gives the same sign, wave and size, also with a net in which nothing leaks. **With the cap:** the word was thinly backed at S = 4, but finer steps now support it. Three sentences go too far: "everyday use", "shapes much of the memory", and "the cap map isn't the least one" as an unqualified statement.

## Rulings
**1. Order: GOOD.** Plan, lines, tau0, known answers, `read.py` and `joined.c` are in b38683f9 (07:24:41). S = 0 was read in 79d8c25f (07:28:35), before the log of sheared runs starts. `read.py` stops before printing any L when a check misses.
- *Repeat: right to do, nothing selected.* It was forced by a fixed line and changed no equation, net, step or line. I compared all five pairs, kept against repeated: L differs by 4e-10 at most, the lowest value at any time by 3e-9.
- [minor] Commits prove what was pushed when, not what was looked at. The amendment is headed 07:46 but was committed at 07:44:48. The cap's line and tau0's definition are called additions to the judged plan; I found them only in this plan. They still came before the sheared runs.

**2. "No cap": CONFIRMED.** My program (`own/f.c`: full 3x3 matrices, no mirror, own exchange) on W = 3:

| S | ages over 2 tau0 | L, mine | theirs, W 3, 64 ages | same, nothing leaks (mine) |
|---|---|---|---|---|
| 1 | 60 | -.00191 | -.00190 | -.0020 |
| 2 | 30 / 60 | -.0051 / -.0054 | -.0054 | -.0068 |
| 4 | 30 / 60 / 100 | -.0177 / -.0187 / -.0192 | -.0191 | -.0212 / -.0214 (steps as for 64 / 128 ages) |

Same waves, up to mirror image, and same times. S = 0: none, either way.
- *It counts against the form.* The exact equations cut to these waves move real swirls, so their averages are possible at every moment, by construction. No run is needed for that.
- *Waves beyond the net don't make it negative.* Dead or linear moves L by 6e-6 or less. In my last column a partner is dropped wherever k + q lies outside, so nothing leaks: the result is deeper, not shallower. Also, energised waves among themselves reach only |n_i| = 2, inside every net used.
- [limits] At S = 4 without cap the no-leak run runs away after about 1.5 tau0 (seen with 60 and 100 ages); the usual one doesn't. So late uncapped values depend on the net's edge. L, at .81 tau0, doesn't.

**3. Error d: HOLDS, but one change was left out.** The judged plan says "the three largest changes" and lists W 3 to 4 as well. With it, d = .00003, .0010, .0009 (reported .00001, .0003, .0007). |L|/d is then 70, 6.5 and 22, so the line of 3 is still met. Wave and sign agree at W 3, 4, 5, at 32 ages and with linear motion beyond (read from the saved files).

**4. "With the cap none found" at S = 4: ALLOWED by the frozen line, thin as reported, sound now.** That line sets no limit on d. The no-cap line does (d <= .001), and by it d = .0011 would have been "not settled". The 32-age value alone (-.00115) is past -.001. More ages, their program:

| ages | 32 | 40 | 48 | 64 | 96 | 128 |
|---|---|---|---|---|---|---|
| W 3 | -1.05e-3 | -5.4e-4 | -1.3e-4 | -1.4e-6 | -6e-7 | -3e-7 |
| W 4 | -1.13e-3 | | -1.7e-4 | (-1.8e-6) | | -2e-7 |
| W 5 | (-1.15e-3) | | | (-1.7e-6) | | -4e-7 |

In brackets: the saved runs. W 4 and W 5 beyond those with their mirror, which changes nothing at this size (ruling 1).

My program with my own search for the cap: -1.12e-3 (30 ages), -2e-6 (60). So it is step error. *May be said:* "none found, at 64 and 128 ages; with steps of tau0/24 or longer the capped program itself breaks the bound."

**5. "43%": RIGHT as counted, but misleading alone.** The counting line of 1e-6 hardly matters. What matters is where the cap acts (W 3, 64 ages, M the cap's factor, 1 = untouched):

| Share of pairs where M falls by more than | 1e-6 | .01 | .1 | .5 |
|---|---|---|---|---|
| S = 1 | 3% | 2% | .1% | 0 |
| S = 2 | 12% | 11% | 7% | 3% |
| S = 4 | 43% | 42% | 39% | 32% |
| S = 4, each wave weighted by its energy then | 64% | 38% | 5% | under .1% |

So at S = 4 the cap is very strong in waves with little energy: it removes one direction almost wholly. In waves that hold the energy it acts often, mostly by less than 10%. "It isn't a rare guard" is earned. "It shapes much of the memory" is earned only for the weak waves. The share says nothing on what the cap does to the flow.

**6. `form.c`'s cap map: TRUE, but it is the search that fails, not the construction.** Its formula (best M in each frame, then the best frame) is exact. It tries 24 frames, and a narrow valley can fall between them. On made-up pairs: no miss if only R(t) is nearly empty. If **both** averages are, M is off by more than .01 in .2% of pairs with random directions, 4% with nearly equal ones (tilt up to .05), 33% at tilt up to .003. The bound is then broken by up to 4e-4 of the total. With R slightly negative (-1e-6) it is broken in 92%, by up to 2e-3.
- *No published number is touched as far as I found:* both strong-shear reports say the cap wasn't run.
- ***The bench doesn't have this fault.*** `v2_bench_cap.one` and `cap_newton` search no frames; they minimise and then certify the bound and the price. On the same pairs, and on blocks of 5 to 10 motions, every certified map met both conditions. The tight one (real-time runs) certified all, down to weak shares of 1e-10. The older one refuses many below its border of 1e-6, and says so. The exact check's form logs show "uncertified 0" on every line that counts them. In the real-time logs I found no such count, so there I rule on the program, not on the runs.

**7. "Needed in everyday use of this form": NOT EARNED [decides the wording].** One start, sudden shear, one direction, no holding force, low speed, 2 tau0, a small box. A settled flow, walls and real spectra weren't touched. The start isn't quite "ordinary" either: 26 equal waves and every other wave exactly empty. "Or something that does its work" is fair. *Widest true sentence:* "Without a cap the form gives impossible averages not only from specially chosen starts but also from this round start put suddenly in shear, at S tau0 = 1.5, 3 and 6, within its energised waves and in under one lifetime. So possible averages can't be taken for granted in shear: this form needs a cap, or better equations, before it is used there."

**8. book_entry.md: exact corrections**
1. "Does an ordinary one, a round flow put in shear, get there too?" -> "Does a round one, put suddenly in shear, get there too?"
2. "errors .00001, .0003, .0007" -> "errors .00003, .0010, .0009 (W 3 to 4 included)".
3. "at S = 4 that rests on the finest ages alone" -> "at S = 4 the value is -1.1e-3 at 32 ages, -2e-6 at 64 and -4e-7 at 128 (judge): step error".
4. "The cap then acts in 43% of all waves and pairs of times." -> add "It is strong in waves with little energy; weighted by energy it changes the answer by more than a tenth in 5%."
5. "The hope that only odd starts need a cap. Shear alone brings a round flow there within a lifetime" -> "The hope that only specially chosen starts go wrong. Shear with this form's exchange brings this round start there within a lifetime (lowest at .8 to 1.3 tau0)".
6. "a demand the form must meet in everyday shear, by a cap or by better equations. At strong shear the cap is a large part of the form" -> "a demand the form doesn't meet by itself in shear; it takes a cap or better equations. At S tau0 = 6 the cap acts too often to be called a guard".
7. "the old cap map failed only for nearly empty averages" -> "the old cap map's search (24 frames) misses the least when both averages are nearly empty, or one is slightly negative; its formula is right".
8. "128 ages with the cap at S = 4" leaves the "Unsure" list. Add: "late uncapped values depend on the net's edge". "unjudged" -> "judged: upheld with limits".

In report.md the title, the d column, "it shapes much of the memory", failure 2 and "What it tells" need the same changes.

## May be said
The two fixed words, with "on this net" and "no proof"; the sentence in 7; "1c without its cap goes there too, slightly deeper".
## May not be said
That a cap is needed in everyday or settled flow, or at walls; that 1c's cap is right, or enough for all starts; that 43% measures its effect; that the bench's or the exact check's cap is in doubt; that shear alone does it.

## Not checked
Cause of the late runaway without leaks. The 1c runs. The no-cap line in my program beyond W 3. That the cap's answer is right. `go_controls.sh` wasn't replayed (logs read; the program's sheared result is confirmed by mine). `verify_logs.py` wasn't used: this isn't a validation script. The bench's cap was tried on made-up blocks only, up to 10 motions, and its logs read by their "uncertified" counts only. No Re_tau 150 flow run, no closed file opened, nothing refused, the repository unchanged. Programs and logs lie beside this report.
