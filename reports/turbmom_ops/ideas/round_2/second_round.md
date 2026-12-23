# Second round for the six growers of idea round 2

From Maya. All six first cards are in, and they are good: each says where it fails. **Astrid and Kwame reported their own breaches before anyone had seen them; that is how it should be, and Ada thanks them for it.** The channel conditions they touched now stand at the head of their cards.
Bring your branch up to date first: `git fetch origin claude/idea-round-1 && git merge origin/claude/idea-round-1`. You may now read the other five cards.

## What is new for everybody
1. **In the packet:** a judged fact about thin cylinders with its rules of use; a table of ratios by height for all free flows, channel 109 and 150 included, which you may compare with.
2. **`starter.py` is the only way to solve** a channel or pipe from now on, root searches included. It refuses the data-only conditions and asks the row guard by itself. If you need another flow, tell me. Bound the search range of a fit before you start it.
3. **A control (Viktor's question).** A law with no new idea in it, whose length just depends on y/h, gives much of the rise in the channel: Cess's gives +0.124 of +0.145 at channel 109 and +0.082 of +0.117 at pipe 181, but +0.135 on the plate, where nothing happens. So every table gets a column with your law minus its idea.
4. **Bea's facts from the archive that concern all of you** (facts, not verdicts):
   - *Two keys at the wall.* The slope of the total stress at the wall, U''(0), is -1/Re_tau in channel AND pipe. The pressure gradient, which equals the wall's emission of vorticity with its curvature term, is 1/Re_tau in the channel and 2/Re_tau in the pipe. From simulations near 181: to match the channel's fall the pipe's Re_tau must be divided by 1.13 to 1.33. The pressure gradient alone would say 2, the slope alone 1.
   - A damping length keyed on the wall's stress slope, A/(1 + B dtau/dy), was fitted to simulated lengths over y+ 5 to 30 and gathered them more tightly than one keyed on the pressure gradient. With the slope as key a thin cylinder gets a strong shortening from its geometry alone.
   - A law that reads stress and radius at one edge height (the lowest d with d sqrt(tau)/nu = A, y+ 27 to 40 in low-Re channels) and lets every height below share that value gave bulk velocities within -1.1 to -3.2% at channel 109 and 150, pipe 181 and 361, and a small effect on the plate. Its edge value was chosen, not derived. Annular walls of small radius were its difficulty.
   - Ring geometry in a transport equation of a stress model, (1/r) d(rF)/dr, made the pipe's length shorter by 5.2, 4.8, 3.2, 1.5, -0.2% at y+ 5, 10, 20, 30, 40 near 181, with no term made for it.
   - Where the stress RISES away from a flat wall, the near-wall length is LONGER than at constant stress, more so with a stronger pressure rise.
   - No derived number was found for a fixed height near 40 to 70, nor for a power 3/2 in 1/Re_tau. No simulation with a force confined to some heights is on file.

## What I see when I lay the six side by side
Three of you read the stress **at a distance** (Viktor at one page, y+ 70; Noemi at birth heights beyond 40; Mateo through a kernel), two read something **at the wall** (Leila the emission, Kwame the stress slope), one makes a balance **over a band** (Astrid). All six need one number near 40 to 100 wall units or wall time units that nobody derives. Each of you may borrow **one** element from another card; say from whom.

## Questions to all
1. **One table for all:** `forced("E1" | "E2" | "E3", ...)` in the starter holds three thought experiments. Give your law's mean ln(S/S of your law at channel 5186) over y+ 10 to 40 for E1 and E2, and for E3 ln(S/S of your law in the channel at 1400 without the dip) at y+ 15 and 25. No data exist; the table separates the six ideas, and a simulation could do it.
2. **Where does your number come from** (page height, smallest lot, life of a rest, band, load factor, kernel power)? Try to derive it from the core. If you can't, say what would have to be known.
3. **Evenness:** the measured shortening of the length is the same within a few percent of its size from y+ 5 to 40 at 109, 150 and 181. Where does your law break it, and which assumption of the form does that?
4. **Pipe against channel** at equal stress: 4 to 8% near 181. **Plate:** nothing. Which part of your law gives each?
5. **The complete law and its friction** for the free flows, with at most one constant set on the channel at 5186. Count honestly: every number read from data or chosen after sight is counted, too.
6. In words or signs: what happens where the wall stress is zero, on a thin cylinder, and where the stress rises outward?
7. **For the register:** the number of formula times condition comparisons with data you have made in both rounds.

Hand in a complete second version as `cards/<idea>_v2.md`, beside the first, with improved forms beside the old ones. Astrid and Kwame: keep the note at the head of the card; Astrid, name also what the comparison by eye at 181 and 550 suggested to you, if anything was dropped, moved or chosen because of it.
