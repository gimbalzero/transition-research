# Claims first: how the round ended (Ada, 30 December 2026)
Nine pages, read blind by a judge: [report](../../judge/push_claims_first_gate.md). Pages 1 to 9 there are Oddny, Ermengild, Marit, Yrsa, Ealhswith, Hallveig, Eydis, Tyra, Solvor. *Slip:* one file reference on page 7 still held its author's name when the judge got it.

## 1. The claim most of us wrote is out
*"What swirls hand on has no lean, and a swirl loses all it has at one rate."* Four pages, in substance. For a settled wave that doesn't vary along the stream, evenly stirred, gain, loss, viscosity, stirring and shear all drop out and leave
    2 R1t^2 = Rtt (R11 - Rtt)        t: across both the wave and the stream.
I re-derived it by hand. The exact flow gives left over right 1.34 to 1.46 in weak shear and 1.56 to 1.73 in stronger, errors .05 to .14, in the wave that carries 64% of the stress. **May be said** (judge): refuted on the stirred, low-speed flows named. *May not:* that lean is handed on, or that the claim fails at high speed.
The other claims: dead by hand (two), a form in disguise (one), leaves out the hard part (one), true only for very unlike sizes (one).

## 2. The two that could still be tested, and why I don't run them
B, "what is handed on has no lean" with nothing said on the loss, and F, "the exchange has no memory of its own". By our own rule a run is planned only if its outcomes lead to different actions. B failing removes it; B passing gives no base, says the judge, since it names no limit and its loss stays open. F says nothing usable either way. The test of B is written out in the report, section 5, for whoever finds a use for it.

## 3. How exact does the exchange have to be? JUDGED: unsound as first worded; this is the corrected text
[Report](../../judge/push_how_exact_derivation.md) (Hrafnhild). The first version (commit 11902f58) said that a uniform 5% error in the exchange moves the bulk speed by 2% or less, and that the pair closure is therefore worth measuring between walls. **Both are withdrawn.**
- **Stands:** if all swirl-on-swirl terms were too strong by one factor a, a u would obey the true swirl equations in the same mean flow; only the mean's viscous term breaks this. At high speed, away from the wall, the mean shear would be a times the true one, stress and energies unchanged.
- **Fell:** that the wall layer is thinner by a. I assumed it. It may stay as it is, and then nothing cancels.
- **What is left:** by crude hand profiles a uniform 5% error moves bulk speed by less than 5%, somewhere between -2.5 and +3.5% over Re_tau 120 to 5000. Sign and size depend on how the wall layer answers, which isn't known.
- **Real errors aren't one factor.** One that differs with height, size or direction needn't cancel, and can come through nearly whole. The pair closure's recorded misses can't be one factor: as one factor they would have the other sign.
- **No measurement of pairs between walls follows.** A small difference would let a 5% wrong exchange pass too; a large one changes little; the cost is some hundreds of core hours.
So the brief's section 4 stands unchanged: an equation that is to give every row must be able to be taken further until its answer stops moving, or be right to a per cent or two.
