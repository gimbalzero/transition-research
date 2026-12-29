# The likeliest state given the laws of small groups, with very many partners (Tyra for Eydis and Ada, 29 December 2026)
**Status:** `HINT`, by hand, one hand, not judged. The numbers' lines in section 6 were pushed before the program. Question: step 1 of [the brief](../../likeliest-groups/brief.md).

## 1. Set-up
du_a/dt = sum over trios (g_abc u_b u_c) - nu_a u_a + noise of strength F_a (energy fed: d<u_a²>/2dt = F_a). In each trio g_a + g_b + g_c = 0. E_a = <u_a²>. Every wave has about N trios, each g ~ N^(-1/2), so what one wave exchanges with all others is of order one.
**Sizes** (g small): third average k_abc ~ g; four tied through one shared wave, k4(de|bc) ~ g²; sum over partners N g² ~ 1.
**Assumed, and it matters:** *rings don't add up* (partners' signs are random, or trios meet in one wave only). For the fluid that isn't known (theory book: rings of a few percent to half a percent in some nets). Everything below is for trees.

## 2. The table: every average that enters, order by order
| Average | Size | s = 3 | s = 4 |
|---|---|---|---|
| law of one wave | 1 | unknown, own condition | same |
| k_abc | g | unknown, own condition | same |
| k4(de\|bc), joined by a | g² | **set by the likeliest state:** k_ade k_abc / E_a | unknown, own condition: = k_ade k_abc/E_a + c4 |
| k5(fh\|e\|bc), chain fh-d-e-a-bc | g³ | not needed | **set by the likeliest state:** k4(fh\|ea) k_abc/E_a + k_dfh k4(de\|bc)/E_d - k_dfh k_dea k_abc/(E_d E_a) |
| k4 through rings | g² , random signs | dropped (assumption) | dropped |
| one-wave shape beyond Gauss | - | not fixed where F_a = 0, see 3 | same |

## 3. s = 3
Given u_a, the partners d, e know nothing more of b and c (on a tree this is exact, at any strength). So what all others do to wave a inside the law of (a,b,c) is one function of u_a alone. The condition for functions of u_a fixes it:

    outside push + own loss, given u_a   =   F_a d(ln p_a)/du_a  -  (this trio's own small part)            (1)

*The losses have dropped out of the trio's equation.* With Gaussian single waves the trio's condition is

    ( F_a/E_a + F_b/E_b + F_c/E_c ) k_abc  =  g_a E_b E_c + g_b E_a E_c + g_c E_a E_b,      F_a/E_a = nu_a - T_a/E_a       (2)

T_a = energy wave a gets from all trios. **A trio's memory is ended by its own losses less what it is fed, which is stirring over energy. Its partners never end it.** Unstirred: rate 0. Then the right side must vanish for every trio without a stirred member: **the energies must be those of rest, whatever flows through** (all equal, or 1/E = sum over the conserved quantities).
*Where the contradiction sits, though p > 0:* a wave gets from its partners new pushes B_a and loses by theirs eta_a E_a; T_a = B_a - eta_a E_a. The state at one instant shows T_a only. The new pushes know nothing of the trio's past, so they should *end* its memory; the likeliest state counts them as growth of what is there.

## 4. s = 4
Put the k5 of the table in the condition for (d,e,b,c), and use the trio conditions. With r_a = F_a/E_a, C_a(bc) = sum over (d,e) of g_ade c4(de|bc):

    (r_a+r_b+r_c) k_abc = [ right side of (2) ] + C_a(bc) + C_b(ac) + C_c(ab)                                               (3)
    (r_d+r_e+r_b+r_c) c4(de|bc) = { 2 r_a k_ade k_abc - [g_a(de) E_d E_e + C_a(de)] k_abc - [g_a(bc) E_b E_c + C_a(bc)] k_ade } / E_a     (4)

(g_a(de) is a's coupling in the trio a, d, e.)
*What is gained:* the second term of (4), put into (3), is a loss for k_abc made by partners: sum g_a² E_d E_e / (r_d+r_e+r_b+r_c) / E_a, new pushes over energy, the right kind of thing.
*What isn't:* its clock is r_d+r_e+r_b+r_c, **stirring over energy again**. The wrong clock has moved one rung up. Without stirring in reach the left side of (4) is 0, both brackets must vanish, and (3) then holds by itself: the energies are no longer forced to rest, but **nothing is left that fixes the hand-over**.

## 5. Answer to Ada's question, as far as by hand
- *Which closure is left?* (2) at s = 3; (3) with (4) at s = 4. Neither is quasi-normal (rate nu, not nu - T/E), nor the pair closure with whole memory.
- *What ends a trio's memory?* s = 3: only its own stirring over energy. s = 4: its partners do, but by a clock that is again only stirring over energy. I expect the same one rung further at each s.
- By the brief's line ("ending in a memory that only the group's own losses end") **this stops s = 3**, and for a range without stirring s = 4 as well.
*Tried against it:* (i) thermal rest, F_a = nu_a E: T = 0, all k = 0, right. (ii) Weak exchange: r -> nu, right at first order. (iii) Is Gaussian p_a needed? Without stirring p_a isn't fixed by (1); the trio's condition at order g then asks sum of g_a u_b u_c d(ln p_a)/du_a = 0 for all u, which only Gaussians with resting energies meet. (iv) A trio with one stirred member escapes: rate F/E of that one.

## 6. Check by program: lines
Classes of waves, all trios between three classes with random couplings (rings then fade as the classes grow); exact equations by many draws, against (2), and against (3)-(4).
- *Net I:* one trio of classes, g ~ (-2,1,1) and (3,-1,-2), only the first class stirred, losses 0.3, 0.6, 1.
- *Net II:* two trios of classes sharing one, (1,2,3) and (3,4,5), stirred in class 1 only; losses 0.2 each, 1 for class 5. (2) forces g_3 E_4 E_5 + g_4 E_3 E_5 + g_5 E_3 E_4 = 0.
- Class sizes 10 and 20; energy balance of the draws within 2%; half the step within 1%.
| What the exact draws show | What it means |
|---|---|
| Net II: that sum, over the sum of its terms' sizes, above 0.1 and not falling with class size | (2)'s forced rest is wrong for the true flow: s = 3 is out there |
| below 0.03 | my reading is wrong somewhere: back to paper, nothing sent |
| Net I: (3)-(4) not nearer to the exact energies than (2) | rung four gains nothing even where stirring is in reach |
A closeness in Net I supports nothing by itself. Both forms' *solutions* are reported as found, with "none found" where it is so.
