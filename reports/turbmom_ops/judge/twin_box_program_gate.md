# JUDGE REPORT  mode=GATE  item=ideas/round_4/twin_box/program  commit=ec736ca  (Casilda)
**RULING: CLEARED WITH CONDITIONS.** The program does what the frozen plan says; I found no wrong sign, ratio, seed or window. C1 to C3 go in first. No further reading is needed if the difference
to ec736ca is only these lines, the matching count line in `checks.py`, `seeds.txt` and README text, all checks pass, and the go file holds the new hashes.

## Conditions
**C1, draws** (replaces the draw numbers of W5, and in A those of W1 and the plan's table): "Step halved: 512 draws with true and 512 with twin signs, in A at Re 8 and 16 and in B. In A on net 1 at Re 8 and 16, the true, 0.8, 1.25 and guarded runs at full step have 512 draws each. Limits, levels, words, sign draws and the rule 'nothing is rerun' stay." In `runs()`:

    many = which == "1" and re in (8, 16)
    add("A", which, re, "true", 512 if many else 128)
    add("A", which, re, "true", 512 if many else 128, c=0.8)
    add("A", which, re, "true", 512 if many else 128, c=1.25)
    add("A", which, re, "guarded", 512 if many else 256, 16)
    ...
    add("A", "1", re, "true", 512, halved=True)
    add("A", "1", re, "guarded", 512, 16, halved=True)
    ...
    add("B", "1", 8, "true", 512, halved=True)
    add("B", "1", 8, "plain", 512, 32, halved=True)

`seeds.txt` is written anew; only the draws column of runs 5-12, 32-35, 44, 45 may change (true in my copy).
**C2, "small"** (added to W3): "A strength that counts but failed its step check has no mark, so 'small here' can't be said by A; 'they matter' may still come from the other strengths." In `word_a`, after the `if carry:` block:

    if any(counts["1", re] and counts["2", re] and not step_ok.get(re, True) for re in (4, 8, 16)):
        return "no decision"

**C3, budget** (added to W8): "The kernel's budget sum may join total energy, work and loss in both boxes; nothing else may. For box B the report prints the budget as pass or FAIL, without its size." In `report`:

    for b in "AB":
        size = f"{budget[b]:.1e} " if b == "A" else ""
        show(f"box {b}: energy budget, worst draw, over the energy put in: {size}{ok(budget[b] < 0.01)} (limit 1%)")

I put all three into a private copy: every check passes there; time trial 0.38 h on 2 processes, limit 3 h.

## What I was asked to rule on
**(a) More draws: yes, not a loosening.** The check asks whether a 99% interval lies *inside* +-0.05. More draws make it narrower; the limit and the 1% stay. My made-up runs, share that passes without any step error (slope 0.36; scatter 2%, 2.5%, 3.3%): plan 0.79, 0.35, 0.01; with 512: 1.00, 1.00, 0.99. A true step change of 0.05 passes in 0 of 150 either way.
"No draws added later" forbids adding after a result; there is none. It does raise A's chance of having a mark at all, for "matter" and "small" alike.
**The same fault sits in B, and the README doesn't say so.** Without trios I get a scatter of -uv per draw of 13.5% (net 1). With 128 draws the B check passes 0.90 at 15%, 0.41 at 20%, 0.07 at 25%; with 512: 1.00, 0.98, 0.84. The scatter with trios is unknown. Hence B is in C1.
**(b) Budget in B: allowed as in C3.** The gate itself asked for the budget; there is none without energy, work and loss. No energy leaves the kernel.
**(c) Words.** Choice 7 (failed step check): both readings fit the text. "Small" is asked at "all strengths that count", and a strength without a mark isn't shown to be small. The stricter one holds: C2. Choice 8 (both pairs carry, only Re 16 differs): the program's strict reading is the letter of W3 ("a strength that would carry A's word"); it stays. Printing "-uv above 0: pass or FAIL" is allowed.
Choices 1 to 6, 9, 11 and 12 fit the plan.
**Seen before?** The committed files bear out "no flow number seen": `trial.log` holds a time, `checks.log` residuals and known answers, the power table made-up numbers, the 3.3% is without trios, the slopes are the first gate's paper estimate. The checks do step the true flow over whole windows and delete it unread; files can't prove that nobody looked.

## What I checked
- **C, line by line:** legs and mirrors in the trio sum, factor -i, both orders, sign times coupling; pressure +2 S k_x u_y k/k²; tilt b - s a; loss, -uv and energy with both waves of a pair; kick dt/(4 x kept stirred waves) for each number, so power 1; kick after each full step. All right.
- **Own right-hand side** written from the plan (net 1, tilt 0.2, coupling 1.25, plain signs after three put-backs): 7e-16 off the kernel.
- **Driver:** put-back (a, b+a, c) and birth label (a, b+a n, c) agree; the last kick falls on the upright net; guarded ties follow the 0.5 rule; windows 20-120 and 20-220; same sign draws at every strength; each run its own noise.
- **Words:** X, Y, Z, W4's wider interval (15 and 31 degrees), counting on both nets, neighbours, renamed 99%, step 99%, joint word: as written.
- **Checks rerun** (38 s): every residual the same as in the log. One line failed only because my copy lay outside a checkout, which that line tests; with a `.git` present it passes. `seeds.txt` is reproduced. Form 1c's three files are the same as at 6cd3a87. `t.c` is committed as `t.c.txt`.
- **Yes for the run:** `push_12_26.md` (owner's yes; rule 5 names box B as the exception) meets W9.

## Can k, b or -uv/k in shear leak?
Not from what is printed after C3. Y and its interval are ratios between twins; put-back, Z and the sign of -uv are one yes or no each; hashes tell nothing. The *size* of the budget miss in B grows with a high power of the swirl speed, so it would hint at the energy: hence C3.
[limits] The README's claim that total energy "can't be put together" from a record is wrong. The scatter over draws of the power put in gives the energy of the stirred waves, and it lies beside -uv; the loss bounds the rest. Only the sealing protects this. So nobody opens or summarises a record except through `words.report`. Anyone can also rerun the public program; that is forbidden by rule, not prevented.

## Other findings
- [limits] Re 16 probably won't count (first gate: slope 0.17), so all of A hangs on Re 4 and 8, and on one step check.
- [limits] Two nets, one shear, 16 tied sign draws: W7's sentences bind the write-up, "always said" included. The program doesn't print them.
- [minor] The two-line text "draws: 640 ..." in `checks.py` must tell the new counts.
**Not checked:** scatter with trios on; whether a start of 20 is long enough at Re 16; other processors; Percival's own box (not committed); 1c's blindness beyond the 12-step check.
