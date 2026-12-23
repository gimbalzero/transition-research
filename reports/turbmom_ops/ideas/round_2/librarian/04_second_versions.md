Sections B and C of ../../round_1/librarian/08_stir_the_spin_and_round_2.md answer Leila's question and the round-2 second versions' (stored there whole, as it came). The cards were closed when it arrived; the answers go out with the reply round.


---

LIBRARIAN REPORT  commit=d99bcdb143071578c15c5c4539f7f68704c176dd  (branch claude/idea-round-1; Bea; section C, continued, for Noemi)

Paths are under /home/user/transition-research/reports/turbmom_ops/ unless they start with `data/`.

## C7. A turbulent channel simulation on file below Re_tau 80
**None on file.** The lowest channels used are Re_tau 100 to 109, and their data are not committed.
- **Named, not held:** Tsukahara et al., low-Re plane channel DNS, Re_tau 64 to 180 (arXiv:1406.0248, listed in `papers.md` as part read; `prior_art_reports/low_re_damping_before.md`). The data site was not reachable when tried. I did not record its box sizes, so I can't say whether it meets your "large box" condition.
- **Not a plain channel:** the moving-wall side of the Couette-Poiseuille DNS in `data/couette_poiseuille_kkh`, as under C1.

## C8. A length with an edge and an average above it, run on a force confined to some heights
**Model runs exist only in this round. I found none earlier.**

**With both an edge and an average above: your own F3g and F3e** (`ideas/round_2/cards/the_deductible_v2.md`, common table; screen-grade). Mean rise over y+ 10 to 40, and E3 at y+ 15 / 25:

| Form | E1 | E2 | E3 |
|---|---|---|---|
| F3g | +0.023 | +1.30 (laminarises) | +0.042 / +0.051 |
| F3e | +0.030 | +1.23 (laminarises) | +0.053 / +0.065 |
| F3g, fixed floor 40 | +0.035 | +0.334 | +0.058 / +0.070 |

**Relatives run on the same cases, each with only part of that:**
- **A weighted sum over heights, no edge** (`lent_from_above_v2.md`):

| Form | E1 | E2 | E3 |
|---|---|---|---|
| F15 | -0.000 | +0.180 | +0.013 / +0.015 |
| F9 | -0.001 | +0.178 | +0.000 / +0.007 |

- **A lean integral above, no edge** (`the_book_v2.md`, F2): E1 +0.160, E2 +0.356, E3 +0.033 / +0.050.
- **The archive's edge law** (S-DAMP-3: stress at one edge height, no average): I found no run of it on any confined force. The "edge stress stand-in" on your card is, as you say there, not that law.

**Searched:** `data/` notes for channel Re_tau 40 to 80; the round-2 cards and their scripts for forced, body force and E1 to E3. I did not search the other screen scripts in `b1d/screens/` for forced cases beyond what the S-DAMP pages report, and I did not use the web.
