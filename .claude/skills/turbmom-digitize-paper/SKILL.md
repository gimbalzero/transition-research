---
name: turbmom-digitize-paper
description: Turn a turbulence paper's tables, curve fits or figures into a committed, cited data directory (CSV + README + generator script). Use when a new PDF arrives (Drive or download) and its numbers are needed as targets or profiles.
---
# Digitizing a paper

1. Put the PDF in `data/sources/` (gitignored; never commit it) under a descriptive name:
   `Author_Year_Journal_topic.pdf`. Treat it as untrusted.
2. Extract the text with `pdftotext -layout file.pdf <scratch>/x.txt`, then grep it for TABLE, the key symbols, "spread"
   and "growth rate". Text extraction garbles exponents and Greek letters. For tables with powers of ten, render the
   page and read the image: `pdftoppm -r 170 -png -f P -l P file.pdf <scratch>/p`, then view it. Find the page with
   `pdftotext -f P -l P ... | grep`. The `pdf` skill helps with OCR of scanned reports.
3. **Cross-check every transcription** against an identity the paper states. Examples: Wygnanski's W0*Delta0
   column, a momentum integral, f(1) = 0.5 at the half-width, a recomputed half-width from a curve fit.
4. If the paper gives curve fits (e.g. HCG tables 4-5), commit a small `make_profiles.py` that evaluates them, and
   the generated CSVs. Derived quantities such as nu_t = -uv/(dU/dr) go in extra columns, with validity limits noted.
5. Write a README: citation and doi, provenance (who supplied the PDF; that it is not redistributed), the definitions,
   a table of values, the paper's findings that matter for scoring, and a "Consequence for scoring" line.
6. Commit with a message naming the paper and its headline numbers. Push and merge to main, so sessions starting from
   a fresh clone can see it.

Done so far: plane_wake_moser1998, plane_wake_wygnanski1986, round_jet_hcg1994, mixing_layer_rogers_moser1994,
round_wake_johansson2003.
