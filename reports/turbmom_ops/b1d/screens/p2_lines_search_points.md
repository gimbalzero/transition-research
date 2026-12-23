# Rows touched by the friction search of p2_lines.py

*Nadia, 2026-12-23. Nothing solved; the search is replayed on stored answers ([script](p2_lines_search_points.py), [output](p2_lines_search_points.txt)). `p2_lines.py`, `f_omega.py` and their published outputs are unchanged.*

The search for the friction at equal bulk Reynolds number runs from 0.85 to 1.18 times the target Re_τ and doesn't go through the row guard. It was used by F-omega (six models) and by P2 (two constant sets), on eight flows.

| Flow of the search | Row within 2% | Where | Models or sets |
|---|---|---|---|
| channel 1000 | open channel, row 19 (Re_b 20000) | inner points, 0.3% | all eight. *Declared before:* the target itself is this row |
| channel 5200 | open channel, row 22 (148000) | upper end, 0.0 to 1.2% | all but k-epsilon |
| channel 150 | open channel, row 17 (2850) | upper end, 0.3 to 0.4% | S-A, P2 fitted, P2 published |
| pipe 1000 | pipe, row 6 (44000) | upper end, 0.8 to 1.8% | SSG/LRR-ω, S-A, SST, P2 fitted, P2 published |
| pipe 550 | pipe, row 5 (17000) | lower end, 1.3% | k-epsilon |

- **Nothing at these points was printed, compared or kept;** the end of a bracket only tells the search on which side the answer lies. No published number changes.
- *Accuracy:* Re_b of a search point comes from an estimated slope, moved by ±0.04; the smallest distance is listed. Good to about 1%, so cases between 2 and 3% (k-ω at pipe 1000; k-epsilon at channel 1000 against row 2) can't be excluded.
- **F-omega's page already names rows 17, 19 and 22 and the pipes at 17000 and 44000 "in passing".** For P2 it says that none of its pipe solves came within 2% of a row. **By this replay that isn't right:** the upper end for pipe 1000 lies 1.4 to 1.7% from row 6 for both P2 sets.
- **Before anyone uses the search again:** every point through the guard, and a bracket within 1% of a linear estimate (as in `friction_split_second.py`).
