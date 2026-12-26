JUDGE REPORT  mode=GATE, addition on the memory window  item=push/bench/real_time.md as at 976693a  (Eglantine, 2026-12-26, written before any word of RT1 to RT5 was read; I have seen none)
VERDICT: **RT4 to t = 5 is not enough. The words and lines stay; what they are said OF changes.** Until the two runs below are in, the subject of every sentence is "form 1c with its memory cut at 1.5 units", not "form 1c". My table B was too weak here: it asked only whether 1.5 and 3 agree in the first five units.

**Why** (own runs, first user's net without stirring, step 0.05, to t = 3; [Re_tau] window against full memory)
1. [decides] A cut can't show what it drops. RT1's state holds nothing older than 1.5, so no figure from it proves the dropped part small. Only a run with longer memory measures it.
2. [decides] Neither figure can stand for the other. At 20 the part of the exchange from ages over 1.5 was 5% (6% in the worst wave), yet energy differed by only 0.06%, in a flow that dies. So agreement of energies doesn't show small dropped terms, and a small share isn't agreement. Both are asked.
3. [limits] The largest survivor against R is a poor sign alone: 1.00 at the end of a window of 1.5, also at 60, where the last quarter of the window gave 0.9% of the exchange. The energy held must stand beside it (there 0.67 with k_x = 0, 0.03 without).
4. [limits] When swirls get weak, fading by pressure goes to zero with them and only viscosity is left, far slower than 1.5 units. The exchange is then small as well. So the lines below aren't asked where largest <uv> is under 1% of the wall stress.

**(a) Table C: no word and no line changes. Table E:** see (d). A cut can hold swirls up or let them down, so it touches "lives" and "died" alike; "came to rest" may be the window's doing; an averages-negative stretch must also be found with longer memory; "no answer", "still fading", "still growing" change in subject only.

**(c) Two runs, both in every case, whatever anybody reads; one machine each, start energy 6, step 0.02, border 1e-6**
| Run | Window | To | Needs (my estimate) |
|---|---|---|---|
| **RT6** | 10: **nothing is ever dropped** | 10, at least 5 | 10 to 12 h; state 1.7 GB, 6 GB free disk, 8 GB memory |
| **RT4x** | 3, goes on from a copy of RT4's state | 20 | 9 h; as RT4 |
In `REAL`: `"RT6": (6.0, 0.02, 10.0, 10.0, 1e-6, False)`, `"RT4x": (*REAL["RT4"][:2], 20.0, *REAL["RT4"][3:])`; in `FROM`: `"RT4x": "RT4"`. RT4x goes on whatever RT4's word is, except "didn't count" or "blew up"; the start check, which now wants "ran to its end", is changed for it alone. If only one machine is free, RT6 goes first. Command as in section 6, X = RT6 or RT4x, from the commit that holds this ruling's wording, the entries and the figures' program. RTcheck must still end with 19.05937850. The clock of 27 December 07:30 UTC holds.

**(b) Figures.** Program by Emmeline, tried on the first user, committed before any word is read. Each runner runs it on their own machine, on the state; the output goes to a closed file that is opened with the word. RT6 and RT4x: at every whole t. RT1, RT2, RT4, RT5, RT3: from the last state. Per wave (kx, kz), both mirror halves together, k_x = 0 in a table apart. "Size" is the sum of the sizes of the eigenvalues, waves weighted as in the energy. No mean flow, friction or profile.
| Figure | Line | Allows |
|---|---|---|
| **P(a)**: size of the exchange from ages over a, over the size of the whole exchange, a = 1.5 and 3 (RT4x: 1.5; RT6: both) | at most 1% over all waves, at most 5% in every wave that holds 1% of the exchange | "the part dropped by a cut at a is small", at those times |
| **Q**: the same for each quarter of the window | last quarter: as P | in RT4x only: "no sign that ages over 3 matter". Never "memory fades" |
| **K**: energy of the survivors at the window's end over that of R, and the largest eigenvalue against R; in RT4x and RT6 also at ages 1.5 and 3 | K energy over 0.1 in a wave with 1% of the swirls' energy: "memory is still held there" must be said, k_x = 0 or not | nothing about for ever; not a failure by itself |
**Agreement:** energy and largest <uv> within 5% at every whole t from 2 on where largest <uv> is over 1% of the wall stress. RT1 against RT6, RT4x against RT6, RT1 against RT4x.

**(d) Wording for the page**
"*(Window, ruled before any word was read.)* Births older than the window are dropped, so RT1 to RT5 follow form 1c with its memory cut. **What may be the subject of a sentence:**
 - *Times up to RT6's end:* 'form 1c' (this start, box, net, step and border), for what RT6 itself shows, if RT6 counts. For RT1 or RT4x only if they agree with RT6 and P(1.5), or P(3), measured in RT6 is within its line.
 - *Later, to t = 20:* 'form 1c, as far as a memory of 3 units shows, checked against full memory to t = [RT6's end]', if RT1 and RT4x have the same word and agree, RT4x agrees with RT6, P(1.5) and P(3) in RT6 and P(1.5) and Q in RT4x are within their lines.
 - *Else, or if RT6 or RT4x is missing, short of t = 5 (RT6) or of t = 20 (RT4x), or didn't count:* 'form 1c with its memory cut at 1.5 units', with the figure that missed. If RT1 and RT4x have different words: 'depends on the window', both words given, nothing said of form 1c.
 - *Times past t = 20 (RT1x), and RT3:* always 'form 1c with its memory cut at 1.5 units'; for RT3 also 'window untested from this start'.
The sentences of section 4 stand with the subject so chosen; 'form 1c's swirls die' becomes 'the swirls of [subject] die'. 'Lives' and 'came to rest' add: 'a window can make a state look steady; this is no steady state of form 1c'. 'Averages went negative' is said of the subject only if RT6 or RT4x covers the stretch too and is at least 0.8 times as deep there, besides RT2 and RT5; else 'negative with a cut memory'. No outcome allows 'memory fades', 'memory lasts' or 'a steady state exists'. All other conditions (RT2, RT5, Cdead, C-exact, step) stay as they are; the comparison of RT4 with RT1 to t = 5 stays too."
**Order:** wording, entries and figures' program committed, RT6 and RT4x started; then words may be read. Sentences on form 1c wait for both.
NOT CHECKED: anything on RT1 to RT5; RT6's time and memory by running (from single timings: fading 0.13 s an age on 2 threads, partner sum 0.26 s an age on one, and the page's 0.2 s an age); Severine's report beyond reading; the lines of 1% and 5% are round numbers of mine, set without a result; my small flows die and are not walls at Re_tau 150.
