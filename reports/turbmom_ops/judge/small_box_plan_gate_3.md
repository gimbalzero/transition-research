JUDGE REPORT  mode=GATE (third)  item=v2_small_box_program.md  commit=1716fd7  (Augustin)
VERDICT: **NOT TESTABLE until two rules are changed** (1, 3: plan, program, checks). Then FROZEN WITH LIMITS, no further gate.

Checks replayed: all pass. Nothing stepped.

**1. Not confirmed. My wording was ambiguous.** Below half living, `verdict` can still say "stop"; at 60% living it says "stop" though the living ratio is fine. Replace both plan lines by:
"If fewer than half the draws live at S t = 120 on either net, the only word is 'the form lives where the exact equations mostly don't, in this box': no pass, stop or between. Otherwise Stop needs both ratios, over all and over living draws, wholly outside 0.5 to 2 on the same side on both nets. Pass uses all draws."

**2. Confirmed:** 20000 draws, fixed seeds.

**3. Not confirmed.** For unrelated late states it fails a correct program in 20% of cases per net. Instead:
"Late -uv at half step minus full step, per draw: the 99% interval of its average over the 32 draws, by resampling whole draws, contains zero." That fails in 2%.

**4. Confirmed,** adding: "The ratios are still reported; no rerun with other steps, seeds or draws."

**5. Confirmed.**

**Triad scaling: right.** It equals the form's coefficients, single triads and all pairs to 5e-16; overall factor 0.999 and 0.998.

Page items 5 to 12: accepted.

[minor] The permission hash covers only `box.py`; commit the other two files' hashes.

NOT CHECKED: the stepping.
