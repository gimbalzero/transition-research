JUDGE REPORT  mode=AUDIT  item=`push/turning-part`, the one reading  commit=1d49b618  (Irmgard)

**VERDICT: UPHELD WITH LIMITS.** The frozen rules were applied as written, the numbers repeat with my own code, and the main word is "undecided". `report.md` stays within the allowed sentences. "A third to half of core 2" isn't in it, and isn't earned.

## Rulings
1. **C1 to C6: in, before the reading.** They are in the plan in my words and in `turning.py`; the stored gate file equals my report word for word. The new reader gives all ten made-up cases line for line as in `check_turning.log` (nine pass, "late0" fails as declared), and `check_rules.py` 14 of 14. The log names 334b0713, with no changed file but the log itself. Since then plan, reader, rivals and widening are unchanged; the sets are the ones I gated.
   - *Limit:* commit times show the order (334b0713 at 02:36:01, a1ba777b at 02:36:36). That the first was *pushed* before the reading I can't show: here both arrived in one fetch.
2. **Words: right.** From the stored intervals, by my own rules: five "positive", C 5 to 8 "undecided", none "small", start met in six; main word "undecided". My one repeat from the stored columns, own code, 20000 resamples, other seed:

   | | A 2.5-5 | A 5-8 | A 8-12.7 | C 2.5-5 | C 5-8 | C 8-12.7 |
   |---|---|---|---|---|---|---|
   | c, 1e-4 | 28.7 | 25.3 | 25.7 | 39.8 | 14.8 | 21.0 |
   | mine | 17.3 to 40.7 | 8.4 to 41.8 | 12.2 to 38.8 | 27.2 to 51.9 | -1.0 to 30.3 | 1.2 to 39.9 |
   | theirs | 17.4 to 41.1 | 8.8 to 41.8 | 12.1 to 38.8 | 27.4 to 51.7 | -1.2 to 30.2 | 1.0 to 39.5 |

   Both C 5 to 8 and C 8 to 12.7 lie within 0.0002 of zero at the lower end. The first misses "positive" narrowly, the second wins it narrowly.
3. **`report.md`: keeps to the sentences.** It claims nothing on later ages. "With the nudge's own part left in it would say positive" is true and rightly changes nothing.
   - *[limits] `book_entry.md`* leaves out two things that must be there: the conditions (round at birth, S = 0.5, two low speeds, two independent sets), and that a positive early sign was expected and isn't a blind success.
4. **Trial of the guard: no harm found.** Both versions of the program leave before any set is loaded, so the trial could show nothing. It is declared. That it refused is her word; no log is committed. I had tried the same, and the safety control stopped me.

## The sizes beside the rivals
Middle values are 0.20 to 0.65 of 2c and 0.14 to 0.49 of 2a. "A third to half" fits neither range, and hides intervals that run from about zero to 0.84 of 2c.

**May be said, exactly:** "In each of the six, the whole 95% interval of c lies below what core 2 gives, in form 2c and in form 2a (middle values 0.20 to 0.65 of 2c, 0.14 to 0.49 of 2a). No line was set for this before the reading, so it is an after-look and carries no word. It doesn't refute core 2: the rivals' numbers use the matched clock, and a loss in the measurement that grows with age isn't excluded."

Also: "In five of six the interval lies above zero; the six are two independent sets."

**May not be said:** that the box shows a turning as a joint result; that core 2 is supported, refuted, or right up to a factor; any measured factor used in an equation; that the turning grows, stops or returns to zero at later ages (the curves are printed, no line was set, and neighbouring ages share their noise); that C 5 to 8 differs from the others, or that small swirls turn less; that 1c is shown wrong by this reading.

## Not checked
The time of the push; the refused trial; the known part of the nudges beyond the four I remade at the gate (I used the stored files); the widening's own runs. From the stored columns I formed only c and its interval, once. Repository unchanged. Programs: `au/words.py`, `au/repeat.py`.
