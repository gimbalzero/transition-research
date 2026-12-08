This folder contains some basic statistics from DNS of fully developed flow in an open channel. Each folder, named after the corresponding value of Retau and box size/grid resolution, contains the following files:

* flowprop.dat - contains global information about the flow, including Reynolds number and friction coefficient. The meaning of the columns is as follows

#  1     2      3      4     5       6      7      8         9       10        11       12      13      14    15  16   17    18    19       20     21     22     23     24      25      26       27       28      29      30       31        32      33
# reb, retau, 4*cfav, utau, uclp, uprmspk, ypk, prodpeak, ypkprod, disspeak, ypkdiss, d2u2dy2, d2kdy2, etapw, tb, tm, ttau,  Nu,  tclp,  tprmspk, ytpk, vprmspk, ypkv, wprmspk, ypkw, uvprmspk, ypkuv,   vtpk,   yvtpk,  prms2w,  prsm2pk, yprms2pk, pwall

* reystress_center.dat - contains the first- and second-order moments of the velocity field. The meaning of the colums is as follows

# 1 - y^+
# 2 - U^+
# 3 - <u^2>^+
# 4 - <v^2>^+
# 5 - <w^2>^+
# 6 - <u v>^+

For any further information, please contact the author:
sergio.pirozzoli@uniroma1.it

