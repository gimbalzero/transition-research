# What "the book" has been run on and looked at (both rounds)

Henrik, 2026-12-23. Drawn only from the_book.md, the_book.py, the_book_v2.md, the_book_v2.py (and starter.py at 8b92c03, which the log names for replays). No session record. Nothing run or solved.
"pipe 181/361/550/1000" means the files at Re_tau 181.1, 361.2, 550.1, 999.0. The plates are 252 and 359.
The second card's "No data-only or closed condition was evaluated" is overridden by the ruling at its head.
At 8b92c03 the starter had no channel-twin check, so the v2 pipe solves of forms without a pipe term ran.

## (a) Forms run as a pipe at 181, 550 or 1000 with no acting pipe term

By the ruling these were the channel there.

| form | what | where it ran as a pipe at 181, 550, 1000 |
|---|---|---|
| C0 (Cess, no idea) | control | the_book.py s.3; the_book_v2.py s.2, s.3 (-ln l); both cards' tables |
| C1 (dropped) | g x Cess | the_book.py s.3 |
| F1m (dropped) | min(book, flat core) | the_book.py s.3 |
| F1 (kept) | sqrt tau(70), no area | the_book.py s.3, and s.4 at page 50, 70, 100 |
| F1s | tau(70) | the_book.py s.3 |
| F2 (lean integral) | reach 70 (also 50, 100) in v1; reach 50 in v2 | the_book.py s.3, s.4; the_book_v2.py s.2 |
| F3 (spine) | two-sided | the_book.py s.3 |
| F0, F0b ("law minus its idea", g = 1) | page 70, 40 | the_book_v2.py s.2; v2 card section 5 column (-0.145, -0.042, -0.021) |
| F7 | page 40 linear, no area | the_book_v2.py s.2, s.3; v2 card section 5 (+0.046 at 181) |
| F8 (wall slope) | no area | the_book_v2.py s.2 |

With an acting pipe term (not in the list): F1a, F1b (first hand-in), F7b (second hand-in), F8b, and in exploration F1b-D2, F1b-x.
In a channel F1 = F1a = F1b, F7 = F7b, F8 = F8b.
Choices made with pipe 181 to 1000 in view (so the channel there is no independent test of them, per the ruling's last sentence): page height 70 and then 40; exponent 1/2 and then 1; area per receiving area; square-root form over D^2; F counted from y_o.

## (b) Flow by flow

F = fitted or chosen on; C = formula compared with it; R = run, no comparison; L = data only looked at.

| flow, Re_tau | quantity | heights | what |
|---|---|---|---|
| channel 5186 | bulk velocity | whole | F: kappa (0.416, later 0.4185), with +-1% bracket; every form refitted |
| channel 5186 | S+ | 10 to 40 (arrays 5 up) | reference of every rise and of the data's ln g; u_rms/(yS) reference (v2 s.5) |
| channel 5186 | -uv | 10 to 40 | L/reference (data ln g, the basis of page 70) |
| channel 5186 | S*/S (sorted shear, estimate) | 5 to 100 | L, data only (v1 s.7) |
| channel 5186 | core shape F "follows the 5186 outer region closely" | outer | C (statement on v1 card section 4) |
| channel 5186 | l (= reference of -ln l); u_rms | 5 to 40; to 150 | reference; L |
| channel 109 | ln g of -uv/S against half ln tau(70), tau(40), crest | 10 to 40 | F: page height, exponent |
| channel 109 | rise of S+ | 10 to 40 | F: "page height is sharp mostly through channel 109" |
| channel 109 | largest abs(U - data); bulk velocity | whole; bulk | C (v1 and v2 print the bulk error) |
| channel 109 | -ln l | 5 to 40 | C: C0, F1b, F7 (script), F7b (card) |
| channel 109 | u_rms/(yS), crest, wall variance | 5 to 150 or 0.8 Re | L, compared with ln g |
| channel 109 | data's share -0.91 at y+ 60 | 60 | L (v2 section 5; the flow is named one sentence earlier) |
| channel 109 | budgets uu, vv, ww (identity, pressure loop) | whole | C (exact identity against the file) |
| channel 150 | ln g data | 10 to 40 | F (v1 s.1; v1 did not solve it) |
| channel 150 | rise, bulk velocity, abs(U - data), -ln l | 10 to 40; whole; 5 to 40 | C (v2) |
| channel 150 | budgets; u_rms crease | whole; 5 up | C; L |
| channel 150 | one exploratory solve | - | R: stopped by the guard, no number seen |
| pipe 181 | ln g; rise; bulk velocity | 10 to 40; bulk | F (page, exponent, area factor) |
| pipe 181 | abs(U - data); -ln l; u_rms crease; S*/S | whole; 5 to 40; to 100+ | C / C / C / L |
| pipe 181 minus channel at equal stress | factor on K - 1 at y+ 20 against the packet's "l 4 to 8% shorter" | 20 | C (v1 section 5, v2 section 9); this uses the channel-181 packet number |
| pipe 361, 550, 1000 | ln g; rise; bulk velocity | 10 to 40; bulk | F (in the rms over seven flows) |
| pipe 361, 550, 1000 | abs(U - data); -ln l; u_rms crease | whole; 5 to 40 | C |
| plate 252, 359 | stress from the file | whole | input of the solve |
| plate 252, 359 | ln g; rise | 10 to 40 | F |
| plate 252, 359 | abs(U - data) to y = d99; -ln l; u_rms crease | whole; 5 to 40 | C |
| channel 1400 (and the dipped channel E3) | S+ | 10, 15, 25 | R: C0, F1b, F2, F3 (v1); C0, F0, F0b, F1, F1b, F2, F7, F8 (v2) |
| E1, E2 (h+ 140) | S+ | 10 to 40 | R |
| channel below about 70; zero wall stress; stress rising | words | - | R (claims, no data) |
| thin cylinder R+ 21, 43 | -ln(l/l_5186) | 15, 20, 30 | C with the packet's sentence (F1b, F7b, F8b). Seen in the run in which F7b was chosen over F1b; card: "not made blind" |
| plane Couette | g = 1 | - | C in words with the packet's fact; not run |
| channel 182 to 186, 543 to 550; pipe 495; channel 2004 | packet numbers | 10 to 40 | L (the packet was read) |
| experimental pipes R+ 3327 to 530 000; plates Re_tau 359, 1272, 1990; uniform shear, decay, wake | round 1 datapack.txt | as printed | L |
| other cards (lent from above and deductible in parts, lines of passengers and rest places); librarian batches 4 and 5 | whatever they print | - | L |

## (c) What can't be settled from the files

- First-round exploration: "about 330 further guarded solves, plus unguarded root-finding and plate evaluations". Forms and Reynolds numbers are not recorded. It includes the g = 1 run at channel 109 (-0.26).
- The second round's "earlier run and exploratory crease tables" (about 270 comparisons with 112 in the committed run) are not recorded by condition.
- The first round's "about 700" comparisons are a reconstruction.
- Librarian batches 4 and 5 and the "parts" of other cards: which numbers were on those pages is not stated. I did not open the librarian folder.
- F1b-D2 and F1b-x are on the card but not in the committed script: the conditions they ran on are unknown.
- Which open-channel rows are the twins: no open-channel data is mentioned as opened.
- The first card says channel 150 was not solved, but it names it among the data used (section 3); v2 solved it.
