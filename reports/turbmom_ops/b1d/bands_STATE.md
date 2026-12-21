# B1D bands: state (branch claude/b1d-bands)

## HANDOVER
- Task: a band per row from the source papers, SPEC section 11 item 3. Blind: no model, score or result file opened.
- Done: `validation/turbmom_b1d_bands.py` (+ .log) writes `bands_proposal.json` and `.md` for all 108 rows;
  `bands_notes.md` holds the open readings, five findings, and papers not obtained.
- New data: `data/channel_dns_bpo2014`, `data/pipe_dns_yao2023`, `data/open_channel_dns_yao2022`.
- Set by: a 11, partial 2, b 10, c 3, floor 82.
- Not done: the further independent sources listed in bands_notes.md; Drive upload of the new PDFs (open URLs are
  in papers.md); wanted-papers doc not edited. rows.json and tools/b1d_rows.py untouched.
- Next: parent decides the open readings, then the judge.
