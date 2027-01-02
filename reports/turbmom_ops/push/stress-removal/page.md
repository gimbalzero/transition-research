# What takes the stress away, and can it be had without a theory of trios? (Ada, 2 January 2027; lines pushed before the computation; UNJUDGED)
**Claim (could be wrong).** In an even shear the stress is made by the mean gradient (exact). Pressure set up by the mean gradient itself takes a part of it away again, and that part needs no closure once the swirls' shape is known. If it were nearly all, the slope would follow from shapes alone.
## Lines
- HELD if, for swirls shaped by the shear, the mean gradient's own pressure removes more than .9 of what is made.
- BREAKS HERE if it removes less than .5 for the swirls that carry most of the stress, and budgets and possibility set no limits on the rest.
- NARROWS in every other case: say what is limited and by how much.
To compute: the removed share for swirls born round and sheared for S t, and for a crowd with one brake beta (r = S/beta), from the linear equations alone; two nets within 2%. Check: 3/5 at S t = 0 (by hand, section 1).

## 1. The exact budget
Even shear U = S y, no viscosity, swirls statistically the same everywhere:
    d<uv>/dt = -S<vv> + <p (u_y + v_x)>,        p = p_mean + p_swirls
    lap p_mean = -2 S v_x,        lap p_swirls = -(d_i u_j)(d_j u_i).
With E_vv, E_uv the spectra over wavevectors k:
    <p_mean (u_y + v_x)> = 2 S int [ k_x^2 E_vv + k_x k_y E_uv ] / k^2 dk              (1)
**Swirls with no variation along the stream (k_x = 0) lose nothing to p_mean:** whatever ends their stress is other swirls (or viscosity). Round swirls: (1) = (2/5) S q with q = <u_i u_i>/2 and made is (2/3) S q: removed share 3/5.
