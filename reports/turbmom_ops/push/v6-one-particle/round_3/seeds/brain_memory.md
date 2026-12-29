# Seeds from memory in the brain (Torgeir, 29 December 2026; from the report, slightly shortened by Tyra). Papers read through a summarising tool
## B1. The echo of yourself
Remove one member from a huge network and record what the others do. Put it back: it nudges them, and they nudge it later. Its input splits into noise the others would make anyway and a delayed echo of its own past. The echo is the memory, and isn't chosen: it lasts as long as the others keep answering.
*Equation* (cavity): dN/dt = N {1 - N - mu m - sigma eta(t) + gamma sigma² int chi(t,s) N(s) ds}, <eta eta> the population's own correlation, chi its own response. *Roles.* N the followed velocity; eta the push from a flow that hasn't felt it; chi how the surroundings yield and hand back; reciprocity from the push making no energy. *Claim.* One bit disturbs each partner only slightly. *Breaks:* many weak partners.
*Source.* https://ar5iv.labs.arxiv.org/html/1901.10036 : "the impact of this new species on the previous trajectories is a small perturbation".
## B2. Beakers joined by tubes
A memory is water poured into a small beaker joined by a tube to a larger one, then a larger one. Water flows both ways through every tube, yet drains steadily onward, because almost all the room lies further along. Early forgetting is fast, late forgetting slow. No single time scale.
*Equation.* C_i du_i/dt = sum_k g_ik (u_k - u_i), g_ik = g_ki; the trace falls as t^(-1/2). *Roles.* A beaker is one size of motion, u its level, C the number of places of that size, g the exchange rate between neighbouring sizes (velocity difference over size), the far leak friction.
*Claim.* Exchange between sizes is even-handed; one-way flow comes only from small sizes having vastly more room, starting nearly empty. *Breaks:* linear; the paper chooses its ratios.
*Source.* https://ar5iv.labs.arxiv.org/html/1507.07580 : "the downstream variables also affect the upstream variables as the interactions are bidirectional".
## B3. Speak only if it reduces the shared error
Many cells jointly keep one picture accurate. Each senses only the part of the common error it can repair, and fires when firing would shrink the error. Excitation and inhibition then cancel closely without anyone arranging it. The firing looks random although strictly determined.
*Equation.* Minimise int |x - x^|² greedily; cell i fires when G_i.(x - x^) > |G_i|²/2: the threshold is half its own effect on itself, nothing set by hand [zero-cost form from memory]. *Roles.* The error is the crowding the flow is about to commit; G_i one eddy-sized event; firing a turnover; between events bits coast.
*Claim.* The push is a sum of discrete corrections, each by whoever is best placed, only when it helps. The arrow: error is removed when it appears, never before. *Breaks:* not crowding is instant and exact in a fluid.
*Source.* https://pmc.ncbi.nlm.nih.gov/articles/PMC3828152/ : "neurons should only fire a spike if that decreases the loss function".
## B4. The stock that each push uses up
A synapse holds a limited stock; each signal spends a share, and it refills slowly. If activity runs away the stock drains; if it dies the stock builds up. The network settles where each event sets off, on average, just one successor.
*Equation.* dJ/dt = (alpha/u - J)/tau_J - u J delta(t - t_spike); u<J> -> 1, <J> and the mean interval solved together. *Roles.* J the velocity difference available around a bit; a spike an overturning that flattens it; refill by the mean shear or larger motion; u the share flattened.
*Claim.* The surroundings hold themselves at exactly one successor an event, because spending and refilling balance. "One neighbour at a time" is then a result, and memory the self-consistent interval. *Breaks:* refill time and spend are put in.
*Source.* https://ar5iv.arxiv.org/html/0712.1003 : "depressing synapses are sufficient".
