---
name: turbmom-get-papers
description: How to obtain research PDFs for this project - what works (open repositories, NTRS, theses, owner's Google Drive), what is blocked, and Drive size limits. Use before trying to download any paper.
---
# Getting papers

- **Works:** arXiv, NASA NTRS (ntrs.nasa.gov), institutional repositories, open theses (e.g. Johansson 2002 at
  turbulence-online.com), author pages, the web-fetch agent for open PDFs. Search with standard mode first.
- **Blocked; do not retry:** scripted or headless-browser downloads from publisher sites and bot-checked pages (JFM,
  AIP, Elsevier, ResearchGate). Automated download of paywalled papers is refused. Instead, list the paper for
  the owner.
- **Owner's Drive:** folder "turbmom papers" (look it up by title with Drive `search_files`; the hypersonic subfolder
  is separate). The owner uploads papers there. To pick them up, search `createdTime > '<last check>'` in that folder,
  then `download_file_content` and save under `data/sources/` with a descriptive name. Verify the title and page count.
- **Uploading to Drive:** about 7 MB per file and 10 MB per call. Compress large PDFs with
  `gs -sDEVICE=pdfwrite -dPDFSETTINGS=/ebook` and upload them one at a time.
- **Wanted list:** keep the Drive doc "Wanted papers (turbulence project)" current. Still missing (Dec 2026):
  - Townsend 1976; Pope 2000 ch. 5; Wilcox ch. 4-5;
  - Johansson & George 2006 JFM 555; Uberoi & Freymuth 1970;
  - Marasli et al. 1989; Chan et al. 2015; Flack & Schultz 2010;
  - the Lee & Moser Re_tau 5200 profile files.
