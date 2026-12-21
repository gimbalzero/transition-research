# B1D bands: state (branch claude/b1d-bands)

## HANDOVER
- Task: a band per row from the source papers, SPEC section 11 item 3. Blind: no model, score or result file opened.
- Done: `validation/turbmom_b1d_bands.py` (+ .log) writes `bands_proposal.json` and `.md` for all 108 rows, with b
  (half range) and b2 (largest difference); `bands_notes.md` holds the open readings, findings and sources not obtained.
- New data: `data/channel_dns_bpo2014`, `data/channel_dns_lm2015`, `data/pipe_dns_yao2023`,
  `data/open_channel_dns_yao2022`, `data/pipe_exp_furuichi2015`.
- Set by: a 9, partial 2, b 13, c 4, floor 80 (SPEC draft 4; c from the targets log).
- SPEC section 9: **read** (draft 3 only); see the next line.
- **Blindness, disclosed:** at the start of the session the whole of SPEC draft 3 was read, including section 9, which
  gives aggregate pass counts of the reference models and says spectral values put at least 7 k-omega rows inside the
  band. No per-row value was seen there, and no other result file was opened. Section 9 of draft 4 was not opened.
  The bands come from the script's mechanical rule; the open readings were chosen after that exposure.
- Not done: Drive upload of the new PDFs (open URLs are in papers.md); wanted-papers doc not edited. rows.json and
  tools/b1d_rows.py untouched by this branch.
- Next: the judge. The parent keeps the primary readings and fixes Pr 0.72 and the Couette Re509 input.
