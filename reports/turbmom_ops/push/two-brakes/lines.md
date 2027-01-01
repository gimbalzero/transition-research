# Why is the streak braked harder than the roll? Prediction before any number (Ada, 1 January 2027)
**On record** (small box, net 20, viscosity .04; `judge/push_shear_alone_derivation.md`): streak's brake 1.23 +- .09 of the crowd's stress, roll's .82 +- .08. Ratio about 1.5 +- .2.
**By hand.** Crowd born round, shear S in y. Hold a weak streak (slope g of U across z) or a weak roll (slope h of V across z). Leaving pressure aside, what the crowd hands over starts as

    d<u'w'>/dt = - g <w'^2> - S <v'w'>        d<v'w'>/dt = - h <w'^2>  (roll held) ,  - g <u'v'> (streak held)

Round swirls: both brakes alike. With a streak there, -<u'v'> > 0 makes <v'w'> > 0 of its own (this is the push on the roll), and the shear turns that into *more* -<u'w'>. The roll has no such second path, since V isn't lifted into anything that pushes back on it by way of S.
**Claim.** The streak is braked harder because the swirls it turns up and down are themselves stretched by the mean shear. The extra goes as (S x memory)^2.
**Predicted,** linear swirls of one size born round, b = k: streak over roll 1 at birth, above 1 for S t > 0, growing. 
**Line:** averaged over steady births with equal life T, viscosity .04: the ratio lies between 1.3 and 1.7 for some T from 1 to 4: "shear alone can give the gap in the box". At most 1.1 for every T up to 4, or below 1: "the claim is wrong". Else: numbers. T isn't known, so this can't be more than "can give". *A right idea could fail it* if pressure undoes the second path: pressure is left out above.
Linear integral with both neighbours; 96 x 192 angles against 144 x 256 at the last time, step halved.
