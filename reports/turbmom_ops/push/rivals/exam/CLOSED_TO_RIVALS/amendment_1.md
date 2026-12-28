# Amendment 1 (Osburga, 28 December 2026), meeting the gate's conditions (`gate_report.md`, Gunnhild). CLOSED TO THE RIVALS
Committed before any exam value was opened and before any form was seen. Where it differs from `plan.md` or `lines.md`, this page holds; they stay as frozen.
**Seen since the lines:** the gate report, with values of these flows (plain pairs' r, de, ds; the twins' difference; a flat factor's effect; the slow
wave at size 2). The .01 and the "half" of `lines.md` are not moved because of them. The two new lines below answer conditions 2 and 3; I wrote them knowing those values.

**1. Yardstick.** Accepted. Step .025 base (.0125 check), committed at `0ea4c0e`, after the commit the gate read. `yardstick_acceptance.log` (no stresses,
no draws; stress moves tested against the closure's own value at .009, which implies r's .01) is pushed before anything is opened. If any flow fails there,
nothing is opened and the failure goes back to the judge.

**2. Flat factor.** Second control: pairs with every exchange times f = .95, 1.035, 1.08, 1.15 (`pairs_form.py --factor`), base level, numerical parts
borrowed from plain pairs on the same net, through `score.py`. So that no constant can pass, a line is added:
- **Rings, second line (P, each size).** D = <uv>(P) / mean <uv>(X1, X2, X3) - 1. A P group passes only if the fix line passes **and** |D_form - D_draws| <= |D_draws| / 2
  with e (e = 2 x jackknife and twin scatter together, plus the form's numerical part). It needs |D_draws| - 2s > .01, else "no difference" and no pass. It never fails a form.
- A closure blind to the trios' signs gives D = 0 exactly (the same equations for flow and twins), so no flat factor, nor any such closure, can pass rings, at either size.
- If a factor nevertheless passes rings or the exam in `score.py`, the exam gives no word.

**3. Carrying.** Accepted.
- **Carrying, second line (W, each size).** D = <uv>(W) / <uv>(P) - 1, what the slow wave does. A W group passes only if the fix line passes **and**
  |D_form - D_draws| <= g / 2 with e, g = |D_pairs - D_draws| (needs g > .01 with its error). Mending rings alike in P and W leaves D near the pairs'. It never fails a form.
- If a factor passes carrying, a form's "carrying passes" is void (no word).
- **Ride and strain are not readable apart**, and W's gap also holds rings. `score.py` reports from the draws the slow wave's mean square velocity, its
  share of the energy and its memory at lags 2 and 8, and words the W verdict: "large" only if it holds at least as much energy as the largest shell wave,
  "slow" only if c(2) >= .5. From the gate it is expected to read, at size 2, "one added wave, not large in energy, not wholly slow". The flows are not changed.

**4. Ride control.** `score.py` runs it on the exam's draws: P at sizes 2 and 8, harm line only (r, de, ds, dm). It must have an accepted answer at size 2
and FAIL there, and FAIL at size 8 if it has one. No accepted answer at size 8 ("unshown") is stated and doesn't block. Otherwise the exam gives no word.

**5. One go.**
- Order: all draws done; sha256 and counts of every raw file and yardstick answer pushed; each form's program and imports hashed and pushed; only then are that
  form's solves run, and after them `score.py`.
- Nothing in a form changes after its first solve starts. One exception: a program that stops with no answer on any net for a fault of reading or writing files may
  be replaced once, the new hash pushed first; its author is told the error text only, no number.
- `score.py` runs once per form. No second go once any word is known. A fault in `score.py` found after that is reported, with both outputs, to the judge.
- `OUT.json` is written outside the repository; its sha256 is pushed. It is opened only when the comparison's judge asks through the coordinator: then it is
  pushed under `CLOSED_TO_RIVALS/`, the judge reads it first. I read only that it was written, and its errors if it wasn't.

**6. Interface.** `interface.md` says `A` rules where `F`, `dF` would give another coupling; practice adds a public net with a dead swirl and one with changed
signs; `runform.py` gives a form neutral file names (n00 ...), in an order set by a hash of the true names.

**7. Cost.** Forms in the order their programs are pushed. Within a form: start 0 at size 2 (P, X1-3, W; levels 0, 1, 2), then size 8, then starts 1 and 2 alike.
4 core hours an answer (then killed: **no answer**), 48 core hours a form (what hasn't started then: **not run**, a status of its own; a group with it gets
NOT RUN, neither pass nor fail, and the word names it).

**8. Wording,** adopted as written: **May be said of a pass:** "On two small wave sets, gradient held, no no-slip walls, the form removed at least half of
the pairs' extra stress miss and harmed nothing by over .01"; with W: "also with one added wave". **May not be said:** that it gets rings, ride or strain right;
that it holds at other Reynolds numbers, many waves, walls or an answering mean; that one passing form beats another. NO DECISION is no support.
r, de and gain are not set side by side in the comparison. Also: a form chosen with knowledge of the wavenumber 1/3, or of anything here, must say so.

**Also changed in `score.py`** (the gate's minor finding): a negative square of de, ds or dm is noise and now counts as 0, not as a miss.
**Not changed:** the fix line, its b and e; "one size is enough" for a pass (a fail at either size still fails).
**Left open for the judge:** nu = .02 equals the earlier S and U cells (S/nu is new); scatter between twins enters the new ring line but not the fix line.

## Added 28 December, about 18:40 UTC: two changes of path in the yardstick and controls. No value opened
1. Where a solve on a level's grid does not settle, it is first settled on doubled ages, cut to the level's ages and solved there. The same equations on
   the same grid; only the start differs. Needed for W at size 2: each start settled at some levels, none at all three.
2. At size 8 the twins' pair answers are derived from the plain flow's (`derive.py`): the pair equations hold each trio's sign squared, so R and C are the
   same and each trio's third moments carry its sign. Checked at size 2, all three twins and levels, against separate solves: equal to the last bit.

## Added 28 December, about 20:00 UTC: the yardstick's path at size 8, and condition 1. No value opened
3. At size 8 the base grid (ages 51.2) runs off from a cold start while doubled ages settle. So `path.py` settles the doubled-ages grid first and starts
   the base and half-step grids from that answer (controls alike; the factor control on W at size 2 too). Same grids and equations.
4. At size 8 the yardstick has one start. W at size 2 is accepted from start 0 only; its starts 1 and 2 did not settle at every level.
**Condition 1 is met:** `yardstick_acceptance.log`, all ten flows.

## Added 28 December, about 20:45 UTC: the controls' path. No value opened
5. Larger factors run off from a cold start. Controls at size 8 and the factor on W at size 2 are reached from the plain pair answer on the long grid, the
   ride or factor turned on in quarters (`--ramp`), then cut to the other grids. All 40 factor nets and 6 ride answers settled (hashes pushed).
