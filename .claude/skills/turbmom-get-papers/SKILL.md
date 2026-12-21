---
name: turbmom-get-papers
description: How to obtain research PDFs for this project - what works (open repositories, NTRS, theses, owner's Google Drive), what is blocked, and Drive size limits. Use before trying to download any paper.
---
# Getting papers

- **Works:** arXiv, NASA NTRS (ntrs.nasa.gov), institutional repositories, open theses (e.g. Johansson 2002 at
  turbulence-online.com), author pages, the web-fetch agent for open PDFs. Search with standard mode first.
- **Blocked; do not retry:** scripted or headless-browser downloads from publisher sites and bot-checked pages (JFM,
  AIP, Elsevier, ResearchGate). List the paper for the owner instead. Shadow
  libraries, borrowed logins and paywall workarounds are never used.
- **Owner's Drive:** folder "turbmom papers" (look it up by title with Drive `search_files`; the hypersonic subfolder
  is separate). The owner uploads papers there. To pick them up, search `createdTime > '<last check>'` in that folder,
  then `download_file_content` and save under `data/sources/` with a descriptive name. Verify the title and page count.
- **Every paper used goes to Drive (owner's rule, 2026-12-11).** When you use a paper (a target, data, a method, a
  constant), cite it where you use it, add a row to `reports/turbmom_ops/papers.md`, and upload the PDF to "turbmom
  papers" with a descriptive title (`FirstAuthor_Year_Journal_Volume_topic.pdf`) and a Drive description naming
  the full citation and where it is used. Then set the register's PDF column to `Drive`. If no lawful copy exists,
  set it to `wanted` and add the paper to the wanted doc. Without Drive access (child sessions), put the open URL
  in the register and in your report; the parent uploads at merge.
- **Uploading to Drive:** about 7 MB per file and 10 MB per call. Compress large PDFs with
  `gs -sDEVICE=pdfwrite -dPDFSETTINGS=/ebook` and upload them one at a time.
- **Wanted list:** the Drive doc "Wanted papers (turbulence project)" holds what is still missing; `papers.md` marks
  the same papers `wanted`. Keep both current.
