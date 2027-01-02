# Working notes (Tetta)
## Programs
trees.py (trees, glued graphs, M) ; lead.py/.log (eigenvalues, corners) ; march3.py/.log (second route; march.py and
march2.py are the wrong/slow first tries) ; checks.py/.log (truth, Navier-Stokes corners, loss) ; loss.py/.log (free
corners) ; ladder.py/.log (two caterpillars with no 2- or 3-edge cut, 4 to 8 leaves) ; kinds.py/.log (counts).
## March numbers (E_m/t^6; N = 12, 16, 24)
t=.05 pairs .67174 .66779 .66506 ; loops -.55815 -.55516 -.55310
t=.2  pairs .61809 .61462 .61227 ; loops -.50046 -.49800 -.49632
Extrapolated by eye (t and step): about .663 / -.553 against 2/3 / -5/9.
## Step 2 in words
Three trees suffice: T1, T2 one move apart, T2, T3 one move apart, T1, T3 not. M on them is [[1,1,0],[1,1,1],[0,1,1]],
determinant -1: v = (1,-1,1) gives 3 - 4 = -1 while the truth gives 1. The same three-by-three matrix is behind the
judged n=3 failure of the one-kept-line form (there T1..T3 were the three paths).
Reading: pairs alone pass because "kept partner" is then equality; the truth passes because everything is partner.
A positive form with 0/1 weights needs "kept partner" to be an equivalence relation on amplitudes.
## What "exact through g^4" does and does not give
It fixes the loop only to order g^4. Step 1 needs it at every depth: that is (S), true of any Dyson-type form with the
loop written in the form's own lines. A form exact through g^4 built otherwise (e.g. from bare lines, or with
counter-terms at g^6) escapes this proof. I did not find a way to close that hole.
## (c) sources: what was read
| source | what I saw | what it says for us |
|---|---|---|
| Kraichnan 1961, J. Math. Phys. 2, 124 | search summary of abstract; colleague's full read (prior_art_reports/memory_that_ends_before.md, pair_memory_before.md) | models obey DIA; truncated series blow up; next irreducible terms "inadmissible" (sec. 6), better early, divergent late; vertex correction good on the oscillator (1.27 vs 1.25), higher orders ill-behaved |
| Kraichnan 1958, Phys. Fluids 1, 358 "Higher order interactions" | title and citation only | not read |
| Martin, Siggia & Rose 1973, Phys. Rev. A 8, 423 | abstract as given by search | pair averages and responses plus an auxiliary field; systematic approximations by vertex renormalisation. No positivity statement seen |
| Kraichnan 1985, decimation | search summary of the chapter abstract; Krommes pages via colleague | sample modes followed, the rest random forces held by realizability inequalities; complex, little studied. Carries amplitudes, so outside my class |
| Kraichnan 1968, 1970 Pade | JFM abstract via search; push_27_december.md | term-by-term series may not fix the function; convergence unknown |
| Nakano 1974 "Vertex correction in turbulence" | search snippet only (first search); abstract not obtained | first vertex correction scales like the bare corner |
| Eyink & Frisch review (arXiv 1011.2383, HTML) | parts | random coupling model omits vertex corrections; decimation and Pade outside the review |
| Stefanucci, Pavlyukh, Uimonen, van Leeuwen 2014 (1408.6163, ar5iv) | HTML, first 100k characters via a reader tool | straightforward vertex terms give negative spectra; positive completion by squares of half-diagrams; "approximations which are simultaneously conserving and PSD are exceptional"; series may be finite or infinite |
| Pawula 1967 | search summary | Kramers-Moyal truncation: two terms or all |
| Courcelle / Habel (bounded width of hyperedge-replacement graphs) | memory, not looked up | used in step 4b; a judge should check it |
| Robinson 1971 (moves join all trees) | memory | used in step 3 |
Held before, not re-read: Mou & Weichman 1993, Eyink 1994 (large-N: rings vanish with 1/sqrt N for random couplings);
Bowman-Krommes-Ottaviani 1993 (realizable Markovian closure, not exact at g^4 two-time); Flores & Fouvry II (next order
in bare corner diverges late); Green 2024 (conserving vs crossing, fermions).
## Rule slip
One web fetch returned a PDF (course copy of Kraichnan 1961) and the tool saved it in its own results folder. I did
not open it. All other reading was search results and HTML.
## Search of the ledger
Seen: T1010 (CLOSED: loops don't cancel in a crowd), T1008, T0948, T0613, T0882, T0884, T0720, T0765, T0777,
Ada-0101-23, Ada-0101-24. Words "loop crowd", "vertex correction", "realizability", "DIA next order", "decimation",
"fluctuation dissipation". No line states a no-go of this kind.
