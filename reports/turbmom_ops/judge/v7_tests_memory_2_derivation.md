JUDGE REPORT  mode=DERIVATION  item="v7 tests for a memory, second edition"  commit=b8605098  (Gyrid)
VERDICT: UNSOUND as written; usable after the wordings below. M1-M4, M7, M8 hold. M5 and M6 are failed by exact cases their conditions admit; the large-carrier line and D6 misstate the exact flow.
[H] by hand, [K] gyrid_work/rows.py and d6.py (logs rows.log, d6.log). [d] decides, [l] limits, [m] minor.

FINDINGS, most serious first
1. [d] M5. "Add swirls" can be read as new members (holds) or as more independent motion in members already moving (false). Under the second, "<w_j w_k>=0 for j!=k" meets the condition, yet [K] dT/dt jumps 0 -> 0.525, -0.35, -0.70, the change of source. A form written in energies per wave invites it.
2. [d] M6. "L taking the three to themselves" allows L to mix them (mean gradient); then "L T" is false. [K] exact dT/dt -0.0446, formula -0.0361; the gap is L_aj<u_j u_j u_k>.
3. [d] Part B, large carrier. False for fixed waves. [H,K] carrier V cos(dy), passive wave: each wave's response is J0(kVt) for EVERY d>0. Trio k=(1,2,-3), Vt=1: -0.045 of its start at d=0.1 and 0.001; 1 only at d=0. It is at places, or summed over the sidebands, that nothing is lost. The sheet's own D3 says this.
4. [d] D6, "any rule read along paths must give them the same answer". Same gradient history holds only along the carrier's own paths, averaged over places; "must" needs a rule that reads nothing else. [K] sizes 1 and 100, equal gradient: two-point correlation at separation 2 is -0.358 against -0.397 (at 0.5: 0.770, 0.765).
5. [l] C, plain pairs, M5 "passes". M5 binds "every state"; direct interaction carries history from a start, like Kaneda's form, which reads "doesn't bind". The first judge's finding 8 (additions belong to every-state forms) conflicts with its D row. Read: doesn't apply.
6. [l] "Doesn't see the main fault of either" is wrong for plain pairs: the carried-ride fault, on record, is what M2 sees.
7. [l] M2. A ride counted among the swirls changes their averages; the first judge's 2(e) ("swirls' own") was not in W3 and is still missing.
8. [l] Proposed row omits "no stirring"; "kit 1b" is one pair plug on SETTLED stirred nets, not this start, so "every pair closure" isn't shown; a small set is not the flow, weak swirls not turbulence.
9. [m] Words: "doesn't bind" isn't one of the five (use "doesn't apply"); "can't fail" is defined only in C; B ("no tests") holds a demand, "must get it". Column 2 drops the owner's "in the endless box" (M2) and his stated assumption (M4).

ROWS (hold / conditions / who it can't touch)
M1 holds. Empty for any form that keeps one T.
M2 holds with W-a. Tried: lopsided ride on a complex trio [K] (same to 1e-10); homogeneous white stirring, shear with GC=0 [H]. Excluding any frame-fixed force is narrower than needed (a uniform drive is harmless). The one row that separated the two customers.
M3 holds. Empty for forms with no hand-given strength.
M4 holds. Tried: non-normal G(t), viscosity, coupling, forward and back in tau [K]: change .36, .038, .0039, goes as tau. Doesn't apply to steady-gradient-only forms.
M5 holds for new members only (finding 1, W-b). Tried both. Doesn't apply to stated-start and settled forms.
M6 holds for L taking each swirl to itself (W-c). Tried mixing L. Can't be tried by any pair or memory form.
M7 holds. Tried: mixing L, Gaussian start [K]: T/e^4 converges, T(e)=T(-e). "The trio's memory" is the form's object, not the exact flow's; T/e^4 is the test.
M8 holds as raw <X X*>; W-d. Exact by mixing [H]; no program. Can't be tried by either customer.
A: every row but M2 is met by construction by both customers.
B: other lines printable and fair. C column 1: M5 wrong (5), rest follow. Column 2: matches the owner's page as summarised; not re-derived from its equations.
D: 1, 2, 3, 5 sound; 4 needs M2's and M4's conditions; 6 unsound (4); 7 duplicates 2, harmless.

PROPOSED ROW. Right that the term after linear motion is e^6: T is even in e [H,K], so no e^5. "Exact" for the chosen finite set. I did not compute the e^6 term. It may be put in use as something to print, worded:
"Print, no pass or fail. A finite set of swirls, a given steady gradient, viscosity stated; Gaussian start of independent zero-mean swirls; no stirring; the start scaled by e. At a fixed time, T = e^4 T4 + e^6 T6 + O(e^8). Print trio by trio the form's T4, T6 and any odd term beside the exact T4, T6, gradient on and off, same set and start. It speaks of weak swirls, that set and that time only. One pair plug misses part of the like correction in settled stirred nets (kit 1b); this start has not been tried. A form that takes no such start: can't be tried."

IDENTITY THE SHEET LACKS. Under M7's conditions, finite set, fixed time: (T/e^4 - its linear value) falls as e^2, never as e. It fails a memory whose clock is an rms speed from the start (loss rate ~ e gives an e^5 term [K]), which M7 passes. Forms built as series in the coupling pass by build, so it is no general test of a good memory. I found no other; I did not search the record.

CHANGES, exact wording
W-a, M2, replace the last sentence of the test cell: "The one-time averages of all swirls other than the ride, and the exchange among them, don't change."
W-b, M5, test cell begins: "Give motion at one moment to swirls that were at rest until then (other members, never more motion in one already moving), of zero mean, independent of ..." Condition: "the sum over the new swirls of A_a <w_j w_k> is zero for every old a; ...".
W-c, M6 conditions: "one trio only, L taking each of the three to itself (L u_a = -d_a u_a, so that L T = -(d_a+d_j+d_k) T), means zero, stirring none or Gaussian white".
W-d, M8, add: "the whole average, not taken about its mean; a response or memory that dies away is not this object".
W-e, large carrier: "print how the form's memory of a trio of fixed waves, and of its sum with the neighbouring trios the carrier joins it to, change as d goes to 0 at fixed carrier speed and finite time. In the exact flow the one-time exchange at places, or so summed, loses the carrier's effect except through its strain; one trio of fixed waves does not, however small d is. M2 sees only d = 0."
W-f, D6: "Size and speed go together at equal gradient. Scaled copies of a carrier, with the same time dependence, give along the carrier's own paths, averaged over places, the same history of velocity gradient; so a rule that reads nothing else must answer them alike. The exact flow need not unless both carriers are much larger than the trio."
W-g, D4: add "under the conditions of M2 and M4".
W-h, C, plain pairs M5: "doesn't apply (stated starts)". Paragraph: "The sheet sees the ride fault of plain pairs and no other fault of either".

WHAT THE SHEET MAY CLAIM: M1, M3, M4, M7 are exact quick checks as worded; M2, M5, M6, M8 with W-a to W-d. A pass is worth little.
WHAT IT MAY NOT CLAIM: that a trio of fixed waves is unaffected by a long carrier; that every path rule must answer scaled carriers alike; that plain pairs pass M5; that every pair closure misses the e^6 term; that it tells a good memory from a bad one.

NOT CHECKED: Kaneda's equations (push/next-form) and Ada's kit (not rerun; design and one log read); Tyra's sheet beyond its text; exam pages behind D; the e^6 term; literature; verify_logs.py (the item has no script). Closed files: none opened or shown. One git grep of mine over reports/*.md on three revisions did pass through closed paths; it printed no line from any. Nothing refused; repository unchanged.
