JUDGE REPORT  mode=AUDIT  item=`push/pairs-ride-tests/`  commit=4c1202d3  (Liutgard, 28 December 2026)

# VERDICT: UPHELD WITH LIMITS
Test A's numbers stand on a second hand. They show a fault of pairs under a *given* ride in one small net, not in a wall flow. Test 0 has no word. **My first report needs two corrections (c, a).**

## Findings
1. **[limits]** Test 0 had no line; owned. Measurements only.
2. **[limits] My conditions.** *Met:* a status for "not settled"; step and last age at V = 4 and 8. *Not met:* expected p stated beforehand; step and age at V = 1, 2, 16; more than one lifting swirl; 2c against A.
3. **[limits]** For U, "as scaled" holds only for the answer continued from V = 0 (see a).
4. **[minor]** Logs are .txt, so `verify_logs.py` can't replay them: PROVISIONAL stays.

## (a) Test A
- **The ride enters correctly [H]:** a constant random velocity gives loss (k.V)² G and gain (k.V)² C.
- **My check:** Wiborada's couplings and sums, my own ride solver (another root method):

| | mine | theirs |
|---|---|---|
| S, V = 0, 1, 2 | .872, 2.226, 3.970 | .877, 2.250, 3.988 |
| S, V = 4, 8 | 7.500, 14.580 | 7.515, 14.596 |
| U, V = 0, 1, 4 | .774, 2.018, 6.834 | .779, 2.039, 6.848 |

  **p = .959; factor 2.55 (theirs 2.56).** Both hold. An earlier scheme of mine gave 3.4 at V = 1 but broke the energy balance by 64%; discarded for that.
- **Correction:** I said .7 "sits on the expected answer". That was in units of the swirls' own rate. In these units the page's trio gives about .88.
- **Draws control: enough** for "exact is 0", better than a trio carried whole. The pair program is tested by the second hand.
- **Second answer:** real in U at .00005 (stress .0038, p = 0), and admissible. So p belongs to a branch, and "which solution" stays an open choice. In S the one found has negative energies (-.4%).

## (b) One-trio shares
**Neither is wrong.** The record's legs are 1, .6, 1.6 (`pairs-high-speed/drift.py`, `share`); I get .9128, .7669, .5501. Equal legs are another trio.

## (c) Drag
- **Sign and size right:** into cos 2y I get -.0724, theirs -.0728; spanwise opposite. My earlier -.032 was at other viscosity and stirring. "Unsheared: nothing" and the exactly opposite signs are forced by one lifting swirl a wave.
- **Against mixing (streamwise, S):** .045, .025, .022, .020, .019 at V = 0, 1, 2, 4, 8. **It levels off.**
- **Correction: my c0/c1 = c (u_tau/V)², and so "2c against A", is not borne out.** Under strong ride the ride terms cancel for *any* spectrum of C inside the ride's band [H], so C needn't go to G R; the exchange decides. Waldrada's "strong ride pulls C to G R" falls too.
- If the ratio s stays constant near a wall: a dying slip falls as y^s, and V² ends at about A u_tau²/(2s). With s of order .02 that takes some 25 e-folds: irrelevant at any real speed. The other sign, spanwise here, isn't stopped. One net, crude conversion: a hint.

## (d) Section 1
- **One link stronger:** "ride weakens exchange, energy settles in proportion to V" holds, with a settled, positive answer up to V = 16.
- **Unchanged:** the rest. Section 1 stays a HINT.
- **Same fault?** Yes, where swirls carry the stress and viscosity is slight: too much stress at given gradient is too little gradient at given stress. By rescaling their table, a ride equal to the rms leaves about .45 of the shear, not 1/2.6. Viscosity was fixed here, so this is an estimate.

## (e) Wall test at Re_tau 120
- **Sign: a lean, not a prediction.** Rings and ride both push towards too little shear, so too low a bulk speed (e < 0). This weakens the plan's "either way", but viscous layers and the feedback on swirls aren't covered.
- **Size: none.** The ride there is made by the flow, in a small box. The plan's -1 to -4% comes from a model with hardly any ride, so a larger miss wouldn't surprise.

## (f) Words
**May be said**
- "In a small model shear flow, a uniform random ride as strong as the swirls multiplies the pair closure's stress by 2.6; the exact flow doesn't change. Two hands agree."
- "From 4 to 8 times that ride the stress grows as V^.96."
- "Pairs put a false local stress on a uniform slip, a few per cent of mixing, with no net force."

**May not be said**
- "Pairs give 2.6 times the stress in a channel"; "the wall law is lost", as shown.
- "The false drag vanishes under strong ride", or that it saves or sinks section 1.
- "Pairs have one answer"; any size for Re_tau 120.

**Lab book:** enter as PROVISIONAL, two hands for A and the cos 2y force. *Reasoning:* right. *Outcome:* add "on the branch continued from no ride". *Taught:* add "(4) the local force falls to about 2% of mixing and stays there under strong ride". Name the record's trio (1, .6, 1.6).

## Not checked
The draws (log read); V = 16; U unstirred; other sizes; second answers by own run; a wall. My V >= 1 cells have one step each. A search too wide printed a few lines of `b1d/edition1/rows.json`; not used. Nothing refused, repository unchanged. Programs: `ride6.py`, `map.py`, `w1.log` to `w3.log`.
