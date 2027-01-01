# Held streak, slope .75: state

Updated 2027-01-01 03:50 UTC. **Job complete.**

- Net 20: done (02:42:58 to about 02:50 UTC, 16 of 16 batches). Filed in `sealed/` (8192 bytes, sha256 checks). Log line: energy 1.591162 +- 0.013556, dead draws 0 of 128.
- Net 40: done (02:50:28 to before 03:48 UTC, 16 of 16 batches, one launch, no resume). Filed in `sealed/` (8192 bytes, sha256 checks). Log line: energy 1.821987 +- 0.018460, dead draws 0 of 128.
- Odd, neither changes the program: the two logs name different commits (32473c2, 05b42e1) because a state page was committed between the two starts; `held.cpp.txt` is the same and both built copies match it byte for byte. Each log's first line shows `env: OMP_NUM_THREADS=1` while the program runs on 4 threads as `run.sh` sets them (launcher's own field).
- Sealed readings not opened; `read.py` not run.
