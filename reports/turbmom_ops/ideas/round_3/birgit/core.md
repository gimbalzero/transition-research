# Birgit: cores, written before reading anything else of ours (2026-12-25, never edited)

Read so far: `ideas/round_3/own_principle.md`, `AGENTS.md`, the one-page map shown at session start. Claims below are unchecked.

## The picture

A swirl is a tube of vorticity. Kelvin: without viscosity the circulation of its material loop never changes. So a swirl
does not "forget" by losing circulation. It forgets when the loop's shape and tilt no longer say which way the fluid
in it moves. Something must deform the tube. Carrying it along does nothing. Turning it bodily does nothing by itself.
Only **strain** (from the mean flow and from other swirls) deforms it, and **viscosity** rubs it out.

## Core 1: the swirl breaks from inside (resonance with its neighbour's strain)

       other tube                 our tube, cross-section pressed to an ellipse      inside it
          ( @ )    --strain-->          .-''''-.                                    a tilted wave, turning
                                       (   -->  )  by strain e                      once per two passes of the
                                        '-....-'                                    ellipse, is pumped: / / / /

**Claim.** A swirl keeps its motion until the strain it feels has pumped a wave inside it to take it apart. The time is
the reciprocal growth rate of that exact linear problem (elliptical instability), not a turnover time with a constant.
In weak strain e the known result is a rate (9/16) e, from the equations. With turning at rate Omega of the frame, for a
core turning at gamma, I expect (3 gamma + 2 Omega)^2 e / (16 (gamma+Omega)^2), with no resonance for -3/2 < Omega/gamma < -1/2
(to be re-derived).

**Why it should hold.** It is the fastest known way an otherwise steady vortex destroys itself in a weak outside strain,
at any size and any high Reynolds number; it is three-dimensional (two-dimensional swirls keep their memory, as they should).

- Box turbulence: e at size 1/k comes only from swirls larger than it (smaller ones do not deform it uniformly, the mean
  wind only carries it). Its variance follows from the spectrum and isotropy alone.
- Near a wall: the pumped wave is tilted (60 degrees to the tube axis at no rotation) and must fit, with the tube, between
  the swirl centre and the wall. A tube lying nearer the wall than the wave needs cannot break this way: the wall makes
  memory longer for a given size, and caps the size.
- Uniform shear: shear is half strain, half turning; the mean alone is the edge case (no closed ellipse). A swirl's own
  vorticity gamma plus the mean's S/2 sets whether it is a swirl at all: tubes spinning against the mean differ from
  tubes spinning with it. So memory is **not** the same for the two senses.
- Free layer: same law, no wall; the largest swirl is the layer's own roller and feels only the mean strain.
- Rotation: acts exactly, through the resonance above, including the range where it switches off.
- Viscosity alone: the wave decays at nu k^2; no breakdown if that exceeds the pumping. Then only diffusion.

**Weak points.** Needs a tube with its own vorticity well above the strain; in strong shear that fails. The linear rate
says when breakdown starts, not when it ends. It gives a time, and no law yet for where the energy goes.

## Core 2: the swirl is leaned over until pressure stops its crossing motion

       t = 0:  | | |   crossing motion v          later:  / / /  leaned by the gradient     much later: ======  v -> 0
                                                                                            (pressure, incompressibility)

**Claim.** The motion a swirl was given is the velocity of a wave-like vorticity sheet. Every velocity gradient it sits in,
mean or from other swirls, leans its wavefronts; pressure then removes the velocity across them. Memory time is the
time integral of the surviving velocity (no threshold, so no number to choose), under the whole deformation it feels.

- Box: the gradient is that of the larger swirls, random; the time follows from their statistics.
- Near a wall: a wave cannot be longer across the wall than the distance allows, and needs a mirror partner to keep v = 0
  there; leaning a wave that is already flat against the wall kills less.
- Uniform shear: for one wave, v(t) = v0 k0^2/k(t)^2, so the time is of order 1/S from the equations; waves lying along
  the flow are never leaned and remember longest (streaks).
- Free layer: as uniform shear, plus the rollers' own gradient.
- Rotation: Coriolis turns the given motion round in the leaned sheet; the integral of an oscillating memory is smaller
  (stable side) or grows (unstable side).
- Viscosity alone: exp(-nu int k^2 dt), exact.

**Weak point.** Linear for each wave; the other swirls are treated as a gradient they only partly are.

## Where the two differ (a test)

Core 1 says a two-dimensional or along-axis-uniform swirl keeps its memory in any weak strain; core 2 says a strain in its
own plane leans it and ends its crossing motion. Under strong uniform shear core 2 gives a time set by 1/S, core 1 one set
by the strain the swirl's neighbours and the mean put on a still-closed core, and none once the core is torn open.
