# B1D bands: state (branch claude/b1d-bands)

## HANDOVER
- Task: a band per row from the source papers, SPEC section 11 item 3. Blind: no model, score or result file opened.
- Done: `validation/turbmom_b1d_bands.py` (+ .log) writes `bands_proposal.json` and `.md` for all 108 rows;
  `bands_notes.md` holds the open readings, five findings, and papers not obtained.
- New data: `data/channel_dns_bpo2014`, `data/pipe_dns_yao2023`, `data/open_channel_dns_yao2022`.
- Set by: a 11, partial 2, b 10, c 4, floor 81 (SPEC draft 4, merged from main; c from the targets log).
- **Blindness, disclosed:** at the start of the session the whole of SPEC draft 3 was read, including section 9, which
  gives aggregate pass counts of the reference models and says spectral values put at least 7 k-omega rows inside the
  band. No per-row value was seen there, and no other result file was opened. Section 9 of draft 4 was not opened.
  The bands come from the script's mechanical rule; the open readings were chosen after that exposure.
- Not done: the further independent sources listed in bands_notes.md; Drive upload of the new PDFs (open URLs are
  in papers.md); wanted-papers doc not edited. rows.json and tools/b1d_rows.py untouched.
- Next: parent decides the open readings, then the judge.
