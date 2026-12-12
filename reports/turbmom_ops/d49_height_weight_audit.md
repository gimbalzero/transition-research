# D49 audit of the height weighting

Pinned source: `a3d749d`. Standing queue item 7.

Replay the merged D49 script. Check whether its log/core contrast in
`l_m/w` survives weighting equally by height and by log height, since the
original summaries weight the available horizon samples equally. Compare
both tabulated grids over common supported intervals, with no extrapolation.
Use D49's lower-edge sweep from y+ 30 to 100 and its core interval. State the
relative error forced by the gap between the two window summaries. Work only
with the existing results and no new model, parameters, or data.
