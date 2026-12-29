# The linked form on small nets: nearer than pairs, but no gain that needs linking (Marit, 29 December 2026)
**SCREEN. AUDITED, upheld with limits (Ragnheid, [report](../../judge/v5_linked_form_screen_audit.md), whose wordings bind);** the judge's own program agrees on all twelve nets. Corrected here after the audit. Form: [page.md](page.md), section 9. Lines: [lines_2.md](lines_2.md), second version, pushed before the runs. Twelve made-up nets of six swirls, c = 1. No flow.

**In one sentence.** Two swirls linked and one from strangers beats the pair closure on 12 of 12 nets, but a control that holds only whole trios gives nearly the same answers, so these nets show no gain that needs linking. (Net 10 is level rather than nearer: .043 against .044, with errors near .01.)

| Miss over the exact energy handed over, medians over 12 nets | Table O (orthogonal, decides) | Table R (independent entries) |
|---|---|---|
| pair closure | .096 | .096 |
| median over 51 assignments | .035 | .082 |
| worst of 51 | .041 | .202 |
| spread over the 51 | .043 | .218 |
| nets with spread above pairs' miss | 0 | 12 |
| nets with worst miss below pairs' | 12 | 0 |

**Words by the lines.** O: "nearer than pairs, for all 51 assignments, on these nets". R: "who is the stranger moves the answer by more than pairs are wrong". Nets 6 and 10 missed check 5 with 4 tables and were run again with 16 (standard error .006 and .009, line .01); all twelve now count.

**How much is built in.** With table O, 3 of the 51 are the exact flow under other names (miss .005 to .007, noise). With table R they are not: R doesn't solve even a lone trio, so its spread says little about the roles. The other 48 mix two swirls each: median miss .035. Most of the spread is the distance between the three and the 48.

**Control T** (written down after O and R were read, before it was run; `programs/linked_control.log.txt`). Each trio exact, every swirl scrambled between its two trios, no stranger to choose. Its miss is .88 to 1.20 times that of the 48 on **12 of 12** nets. By its line: *the gain is explained by exact trios alone, and these nets say nothing for many swirls.*
*What happens with many weak trios isn't shown here, for neither form.* T is no way out: repeated meetings with one wave fade in a finer net (`one-partner`, judged), and strangers that answer turn into the pair closure when weak trios are many (`trio-in-sea`, judged). I expect the same of T; not run.

**Checks.** Table R at nets 6 and 10 has only 4 tables (standard error .013 and .015) and by check 5 leaves those out: 10 of 10 there. One copy against the exact flow: I had written "within 1% on 3 nets". **False:** net 0 was off by 1.6%. The judge and I read it as noise; a longer run says it isn't (1.5%, error .4%). **The reference was wrong, not the program:** `exact_1.log.txt` read the exchange from energies, n(E - F), which settle slowly, and its stated error was too small. Read from trio products in longer runs, at two steps, the exact answer moves by 1.6% of |e| on net 0, .8% on net 10 and at most .6% elsewhere (`programs/exact_check.log.txt`). All tables here use the new one (`exact_1b.log.txt`). No word changes. A lone trio is exact with O within .8% for every stranger; with R it is off by up to 20%. Energy given and energy lost agree within four standard errors on 99.7% or more (O). Copies doubled and step halved move spread and median miss by at most .006 with O and .011 with R (limit .015). R's nets 6 and 10 weren't given more tables, as check 5 asked. All assignments share their random seeds.

**What it doesn't say.** Nothing on many swirls, the ride, shear, walls or a fluid. Nor that linking is useless: with six swirls in four trios it had little to do.
**Next.** The same two forms where each swirl has many weak trios. If the linked form goes to the pair closure there too, it is out as a repair of pairs.
