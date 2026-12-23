# Version 1 (principle-c1) on the wall rows: the page to quote

**29 of 110 wall rows passed. Final check (2 injection/suction rows) not run. 13 rough-wall rows cannot run and count as misses. Free shear not run: version 1's score is incomplete until it is, with the same files.**

| Rows | Passed |
|---|---|
| Its own calibration rows | 18 of 45 |
| All other wall rows | 11 of 65 |
| First edition of the limits, same answers | 26 of 112 |
| S-A, on the same rows | 26 of 110 |
| k-omega 2006, on the same rows | 25 of 110 |
| SST, on the same rows | 18 of 110 |
| Rows that at least one standard model misses | 23 of 104 |
| Rows that all three standard models miss | 5 of 63 |

Rows passed that all three miss: channel.Ub.Re186, compressible_channel.Cf.CH15C, cp_cpqs.Retau_fpg.C3000a, cp_kkh.Retau_moving.CP1, pipe.Ub.Re1132.

Held rows: 0. One version scored; M = 174 logged screens (counted from 2026-12-22 only), all for later versions ([versions.md](../versions.md)). Not blind: the data of 106 of the 108 first-edition wall rows had been touched by our code, and the constants were fitted to, or the form was chosen with sight of, the 45 calibration rows. No ranking on small differences.

> Second edition. 67 of the 106 scored wall-bounded limits are the chosen floor, not a measured uncertainty; 20 of the
> 106 scored centres have no second route. These replace the figures 69 of 108 and 25 printed below. Limits not
> confirmed: curved channel convex R 3, 10, 20 and 40.5; rotating pipe N 4; supersonic CH15A; rough pipe r/k 30.6 and
> 60; all six transitional rows. A verdict on rough pipe r/k 126 that a 0.46% lower centre would flip is undecided.

Two rows, both walls of the annulus at radius ratio 0.99, count as misses because the correction test gave no number for at least one of their solves. Both starts had an accepted grid pair and no finer-grid label. This is not evidence that the rule misses the measured values there. ([ruling](../../judge/b1d_v1_held_rows.md))

Version 1's own notes, wall rows (the file says 117 and 50, free shear and the final check included; here 110 and 45):

- 13 rows of F5 have no defined form ("cannot run"), so version 1 cannot pass all 117.
- Curved channel: the mean velocity held at 1 is the r-weighted mean (SPEC section 4); the value with the plain gap mean is printed beside and never scored.

---

# B1D published scores (wall-bounded 1-D; wall rows only; partial: F4, F7 left out)

**S-A: not finished, not shown.**
**k-omega 2006: not finished, not shown.**
**SST: not finished, not shown.**

Quote this file only. The tables further down come from the frozen scorer, which has no word for a held row or a machine fault: there both read "not run: no answer given".

Made with tools/b1d_adapter.py sha256:47d185ed1f43ce378c405be8d18ae359afde6165ca5e2aee268b78c36ee420a3; tools/b1d_publish.py sha256:90592110cda18bd10313cb827a5afe1f547cb19d055a944c10905cb9a4b969b3.

## Held rows: 0

None.

## Not run: machine fault

None.

## Why families are missing

- F4 transpiration [principle-c1 (version 1)]: 2 rows no answer given
- F7 free shear [principle-c1 (version 1)]: 5 rows free shear not solved (wall rows alone)

## Held solves released by the judge

- annulus_axial.Cf_i.alpha0.99 [v1] main: unconverged (correction inf; reports/turbmom_ops/judge/b1d_v1_held_rows.md)
- annulus_axial.Cf_o.alpha0.99 [v1] main: unconverged (correction inf; reports/turbmom_ops/judge/b1d_v1_held_rows.md)

## Rows solved more than once

- annulus_axial.Cf_i.alpha0.0244 [principle-c1 (version 1)], record used 933492ecdd1fd5333e6dee8e3e5f4a482aa96d32f0ff636f390be01ab00cfce3:
  - run fec9d1a02b96 at 2026-12-22T18:29:41+00:00: record 4862c6cce04818b9946c8408c01ee86dc813b06d3d866dbbac785ecb1ddd9a53
  - run 5330a693f545 at 2026-12-22T18:39:44+00:00: record 933492ecdd1fd5333e6dee8e3e5f4a482aa96d32f0ff636f390be01ab00cfce3, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- annulus_axial.Cf_i.alpha0.0476 [principle-c1 (version 1)], record used e84c3d17e35ac0e3d5720007f8ab0125b71f32b3af5e442608f2a6a591c63135:
  - run fec9d1a02b96 at 2026-12-22T18:29:41+00:00: record 660ec980e1c67dfb810fc85a6cb4c13da67cb075b591b2ffcaf9983bba37258a
  - run 5330a693f545 at 2026-12-22T18:39:44+00:00: record e84c3d17e35ac0e3d5720007f8ab0125b71f32b3af5e442608f2a6a591c63135, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- annulus_axial.Cf_i.alpha0.111 [principle-c1 (version 1)], record used 67bd07f7fde2a5d6e4c5bf260f1bc4c39316c56d409ebc7ccba8db5801ec9a63:
  - run fec9d1a02b96 at 2026-12-22T18:29:41+00:00: record 3737dfc628debfa50acca7fb9e4734343f4186c08269a0b585bdbcbde01cd5ac
  - run 5330a693f545 at 2026-12-22T18:39:45+00:00: record 67bd07f7fde2a5d6e4c5bf260f1bc4c39316c56d409ebc7ccba8db5801ec9a63, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- annulus_axial.Cf_i.alpha0.2 [principle-c1 (version 1)], record used 8a57f5ef793397ab3e1c2ad6fd773f00969c2eadecc3f0b5ce4961a651fb5cdf:
  - run fec9d1a02b96 at 2026-12-22T18:29:42+00:00: record 7268ca47c4751c3f1c11c9f0b3b7304b795407156d2f88ddea942173a5abd48e
  - run 5330a693f545 at 2026-12-22T18:39:45+00:00: record 8a57f5ef793397ab3e1c2ad6fd773f00969c2eadecc3f0b5ce4961a651fb5cdf, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- annulus_axial.Cf_i.alpha0.5 [principle-c1 (version 1)], record used 16091f54f88c2076e72e95b1e9eaa0754d2174866eaf97f60dd588a3bb7f3d91:
  - run fec9d1a02b96 at 2026-12-22T18:29:41+00:00: record 1a780645dcfecd6bf72f398a570c4bdcd46ff785483f8c3ee6b67e1c778f69fe
  - run 5330a693f545 at 2026-12-22T18:39:45+00:00: record 16091f54f88c2076e72e95b1e9eaa0754d2174866eaf97f60dd588a3bb7f3d91, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- annulus_axial.Cf_i.alpha0.99 [principle-c1 (version 1)], record used 3c1c5ebed0957497aea4c02e5d836692ac77b25e12cce805f04d523b7968ce4d:
  - run fec9d1a02b96 at 2026-12-22T18:29:41+00:00: record af62484aedf92f5774eb0f63e36756ef4df03d080dc35bcf7a45e12b03543be8
  - run 5330a693f545 at 2026-12-22T18:39:45+00:00: record 3c1c5ebed0957497aea4c02e5d836692ac77b25e12cce805f04d523b7968ce4d, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- annulus_axial.Cf_o.alpha0.0244 [principle-c1 (version 1)], record used 933492ecdd1fd5333e6dee8e3e5f4a482aa96d32f0ff636f390be01ab00cfce3:
  - run fec9d1a02b96 at 2026-12-22T18:29:41+00:00: record 4862c6cce04818b9946c8408c01ee86dc813b06d3d866dbbac785ecb1ddd9a53
  - run 5330a693f545 at 2026-12-22T18:39:44+00:00: record 933492ecdd1fd5333e6dee8e3e5f4a482aa96d32f0ff636f390be01ab00cfce3, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- annulus_axial.Cf_o.alpha0.0476 [principle-c1 (version 1)], record used e84c3d17e35ac0e3d5720007f8ab0125b71f32b3af5e442608f2a6a591c63135:
  - run fec9d1a02b96 at 2026-12-22T18:29:41+00:00: record 660ec980e1c67dfb810fc85a6cb4c13da67cb075b591b2ffcaf9983bba37258a
  - run 5330a693f545 at 2026-12-22T18:39:44+00:00: record e84c3d17e35ac0e3d5720007f8ab0125b71f32b3af5e442608f2a6a591c63135, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- annulus_axial.Cf_o.alpha0.111 [principle-c1 (version 1)], record used 67bd07f7fde2a5d6e4c5bf260f1bc4c39316c56d409ebc7ccba8db5801ec9a63:
  - run fec9d1a02b96 at 2026-12-22T18:29:41+00:00: record 3737dfc628debfa50acca7fb9e4734343f4186c08269a0b585bdbcbde01cd5ac
  - run 5330a693f545 at 2026-12-22T18:39:45+00:00: record 67bd07f7fde2a5d6e4c5bf260f1bc4c39316c56d409ebc7ccba8db5801ec9a63, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- annulus_axial.Cf_o.alpha0.2 [principle-c1 (version 1)], record used 8a57f5ef793397ab3e1c2ad6fd773f00969c2eadecc3f0b5ce4961a651fb5cdf:
  - run fec9d1a02b96 at 2026-12-22T18:29:42+00:00: record 7268ca47c4751c3f1c11c9f0b3b7304b795407156d2f88ddea942173a5abd48e
  - run 5330a693f545 at 2026-12-22T18:39:45+00:00: record 8a57f5ef793397ab3e1c2ad6fd773f00969c2eadecc3f0b5ce4961a651fb5cdf, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- annulus_axial.Cf_o.alpha0.5 [principle-c1 (version 1)], record used 16091f54f88c2076e72e95b1e9eaa0754d2174866eaf97f60dd588a3bb7f3d91:
  - run fec9d1a02b96 at 2026-12-22T18:29:41+00:00: record 1a780645dcfecd6bf72f398a570c4bdcd46ff785483f8c3ee6b67e1c778f69fe
  - run 5330a693f545 at 2026-12-22T18:39:45+00:00: record 16091f54f88c2076e72e95b1e9eaa0754d2174866eaf97f60dd588a3bb7f3d91, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- annulus_axial.Cf_o.alpha0.99 [principle-c1 (version 1)], record used 3c1c5ebed0957497aea4c02e5d836692ac77b25e12cce805f04d523b7968ce4d:
  - run fec9d1a02b96 at 2026-12-22T18:29:41+00:00: record af62484aedf92f5774eb0f63e36756ef4df03d080dc35bcf7a45e12b03543be8
  - run 5330a693f545 at 2026-12-22T18:39:45+00:00: record 3c1c5ebed0957497aea4c02e5d836692ac77b25e12cce805f04d523b7968ce4d, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- channel.Ub.Re186 [principle-c1 (version 1)], record used b3b03955a9a30138742bb66ef4592907f8c35531db506f3f411b42c8a04f7608:
  - run fec9d1a02b96 at 2026-12-22T18:29:37+00:00: record d2f0c72c7498139b52e941efd49a901204538e4e5fa42698b4137a3b5cd51d92
  - run 5330a693f545 at 2026-12-22T18:39:41+00:00: record b3b03955a9a30138742bb66ef4592907f8c35531db506f3f411b42c8a04f7608, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- channel.Ub.Re2004 [principle-c1 (version 1)], record used b1e1dee2321d6ea43e8bbd85ebeabcd5ccc463e84b9baba4364f2f21d961c6c1:
  - run fec9d1a02b96 at 2026-12-22T18:29:38+00:00: record 502a432004921232f3a47fff0ae50d242156e08516963fc558e83c29c9392e02
  - run 5330a693f545 at 2026-12-22T18:39:41+00:00: record b1e1dee2321d6ea43e8bbd85ebeabcd5ccc463e84b9baba4364f2f21d961c6c1, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- channel.Ub.Re4179 [principle-c1 (version 1)], record used b5c47282fb736a5598de24c9e9778ff436c059011dfe14792d89c11db185703c:
  - run fec9d1a02b96 at 2026-12-22T18:29:38+00:00: record c439fdbc2dc479df41094916c95e5a297134db502e87672b2ee97eda0520810f
  - run 5330a693f545 at 2026-12-22T18:39:41+00:00: record b5c47282fb736a5598de24c9e9778ff436c059011dfe14792d89c11db185703c, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- channel.Ub.Re547 [principle-c1 (version 1)], record used 58b446477d665578659b4f87c1c82e654a316339f8fcd892729c8175a20d9c21:
  - run fec9d1a02b96 at 2026-12-22T18:29:38+00:00: record 4732327c10fe254fb30582749deaca60351dc83048f8643b6a015c3baca47d60
  - run 5330a693f545 at 2026-12-22T18:39:41+00:00: record 58b446477d665578659b4f87c1c82e654a316339f8fcd892729c8175a20d9c21, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- channel.Ub.Re934 [principle-c1 (version 1)], record used 9f0d8d29f82a2cb564ec39a52ec3333fdcdd7442772b54f28aee1954f77e1051:
  - run fec9d1a02b96 at 2026-12-22T18:29:38+00:00: record 501489616f03e7f7205bfe23c6196bd1b5b00288374458d549f0b7f16d991b91
  - run 5330a693f545 at 2026-12-22T18:39:41+00:00: record 9f0d8d29f82a2cb564ec39a52ec3333fdcdd7442772b54f28aee1954f77e1051, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- compressible_channel.Cf.CH15A [principle-c1 (version 1)], record used d0fed0cc28aecb83eacd9ea8400ff79e1466fa94a777573cf3d9512d7bcb8a1b:
  - run fec9d1a02b96 at 2026-12-22T18:30:04+00:00: record b820337c9f65d7f76d0b89da6eb4abd26b7711e0149a2b5ac68c3334464cb987
  - run 5330a693f545 at 2026-12-22T18:40:06+00:00: record d0fed0cc28aecb83eacd9ea8400ff79e1466fa94a777573cf3d9512d7bcb8a1b, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- compressible_channel.Cf.CH15B [principle-c1 (version 1)], record used 0467be900d17c034edb4c5a5924f444c7f58b0896e1982a8686c61ee0f5be8d4:
  - run fec9d1a02b96 at 2026-12-22T18:29:50+00:00: record 7b12a2f7434d558ba5c79212f9940dbf6b728f18609beda44cbae75fbad59cb7
  - run 5330a693f545 at 2026-12-22T18:39:53+00:00: record 0467be900d17c034edb4c5a5924f444c7f58b0896e1982a8686c61ee0f5be8d4, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- compressible_channel.Cf.CH15C [principle-c1 (version 1)], record used dca41dca70f54520b063dacc2a8a249173eaa18376b3c9864a8ac485fdeee162:
  - run fec9d1a02b96 at 2026-12-22T18:30:03+00:00: record d31b491cf06c6ae56934982e757c3927dc12a6b8e0f2961d8ec7672227052af6
  - run 5330a693f545 at 2026-12-22T18:40:06+00:00: record dca41dca70f54520b063dacc2a8a249173eaa18376b3c9864a8ac485fdeee162, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- compressible_channel.Cf.CH3 [principle-c1 (version 1)], record used 28dbfa3914a7e66f6f684456ae571382f4f3f659c73659ac1abaf8ecabc07084:
  - run fec9d1a02b96 at 2026-12-22T18:30:29+00:00: record f151a0edf34ca11ea4e77a50264b6472abc0371da6726140ec2ca1ba92ac64ea
  - run 5330a693f545 at 2026-12-22T18:40:33+00:00: record 28dbfa3914a7e66f6f684456ae571382f4f3f659c73659ac1abaf8ecabc07084, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- compressible_pipe.Cf.P15A [principle-c1 (version 1)], record used 9d5cdd8d309696003660a974086324ec5ec19bfee0d9797a6a39b1d44127f767:
  - run fec9d1a02b96 at 2026-12-22T18:30:06+00:00: record 007d6209c2b27d1ddd3eff91baf51f4e3516bcd94a8c4170959d94291f635f68
  - run 5330a693f545 at 2026-12-22T18:40:09+00:00: record 9d5cdd8d309696003660a974086324ec5ec19bfee0d9797a6a39b1d44127f767, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- compressible_pipe.Cf.P15B [principle-c1 (version 1)], record used a745631111158fa6217406281e0dc7cf13135b41a2d20465b6aa87141c961689:
  - run fec9d1a02b96 at 2026-12-22T18:29:54+00:00: record 1ee1c4f77136655f84a069aa1429c4adf64e609beb97e9fbf402a84162ea7391
  - run 5330a693f545 at 2026-12-22T18:39:55+00:00: record a745631111158fa6217406281e0dc7cf13135b41a2d20465b6aa87141c961689, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- compressible_pipe.Cf.P15C [principle-c1 (version 1)], record used d57c1b7a9a4503ea2be2cc7709afd0ded00fcbde28786707293e3cf1cad8b9c5:
  - run fec9d1a02b96 at 2026-12-22T18:30:06+00:00: record 6e34e1dba36221635ab80b4e4af323601a3e90fc30457c0204c4f7b928190946
  - run 5330a693f545 at 2026-12-22T18:40:08+00:00: record d57c1b7a9a4503ea2be2cc7709afd0ded00fcbde28786707293e3cf1cad8b9c5, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- couette.Cf.Re1033 [principle-c1 (version 1)], record used 50201d7fe3cf112d9f660f4863b94e777dcc945450b0d4fd590cabbed5c2a1ad:
  - run fec9d1a02b96 at 2026-12-22T18:29:42+00:00: record 14ee6109dcaaef566c8da29620720561f33c1b1e1ff4a4269b480f01eb07b958
  - run 5330a693f545 at 2026-12-22T18:39:46+00:00: record 50201d7fe3cf112d9f660f4863b94e777dcc945450b0d4fd590cabbed5c2a1ad, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- couette.Cf.Re170 [principle-c1 (version 1)], record used d8669a9d1e7253f3503c0a6d5a14e06f5bf1a232fb10b3277d9f064d484dd109:
  - run fec9d1a02b96 at 2026-12-22T18:29:42+00:00: record 61ffa038891a858f7848b23bac94e574140023f29a4d055761a2c6b7ad0ab85f
  - run 5330a693f545 at 2026-12-22T18:39:45+00:00: record d8669a9d1e7253f3503c0a6d5a14e06f5bf1a232fb10b3277d9f064d484dd109, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- couette.Cf.Re1975 [principle-c1 (version 1)], record used d84185d6454c96d42c3843c6d8561e62e1600d32a50d40220d02659dcfe45369:
  - run fec9d1a02b96 at 2026-12-22T18:29:43+00:00: record 0682577ef8d5a61c4b68753a1c164beb3fb707a1a2673c678596c58e1a9ad245
  - run 5330a693f545 at 2026-12-22T18:39:46+00:00: record d84185d6454c96d42c3843c6d8561e62e1600d32a50d40220d02659dcfe45369, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- couette.Cf.Re258 [principle-c1 (version 1)], record used 1864a64ec226268b51fc007109a47b8554d69502e5a78026fda43b0a81e4d746:
  - run fec9d1a02b96 at 2026-12-22T18:29:42+00:00: record 68600f205602d290d7ba95c0b2d8a3f17929ef53a36a1add2b8d6dcfe3d5944b
  - run 5330a693f545 at 2026-12-22T18:39:45+00:00: record 1864a64ec226268b51fc007109a47b8554d69502e5a78026fda43b0a81e4d746, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- couette.Cf.Re509 [principle-c1 (version 1)], record used 2b1f0e70e86c8f9cc87cc59a17c18c22b81d8298f5d79a62eea03e24b10e3fdc:
  - run fec9d1a02b96 at 2026-12-22T18:29:42+00:00: record c9427020fb4acd4c957725c57e8880d54235d3fce075c99ceea5d02e2551c5e1
  - run 5330a693f545 at 2026-12-22T18:39:46+00:00: record 2b1f0e70e86c8f9cc87cc59a17c18c22b81d8298f5d79a62eea03e24b10e3fdc, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- couette.Cf.Re989 [principle-c1 (version 1)], record used a397b7c1caed6dc8286a9006197b17235107bf1a4f099ab1bcf9785d50829061:
  - run fec9d1a02b96 at 2026-12-22T18:29:42+00:00: record 22687e96aa7ac3b3e10a6462592aaae994ac03ff5b0b2374964c39ffe57de732
  - run 5330a693f545 at 2026-12-22T18:39:46+00:00: record a397b7c1caed6dc8286a9006197b17235107bf1a4f099ab1bcf9785d50829061, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- cp_cheng.Retau_top.Re4000 [principle-c1 (version 1)], record used 0e5bc9b755dfb22fc4a66928d2785e4bf874cc72a758fb85b5386ed5a0ca358b:
  - run fec9d1a02b96 at 2026-12-22T18:29:59+00:00: record 0ef1d55f2eb330fbc9a520a17aef186763ed176f23dd309088b0d72d03baaeb8
  - run 5330a693f545 at 2026-12-22T18:40:02+00:00: record 0e5bc9b755dfb22fc4a66928d2785e4bf874cc72a758fb85b5386ed5a0ca358b, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- cp_cheng.Retau_top.Re6000 [principle-c1 (version 1)], record used 826380243261a8a6e8320b8a2c452b90c0c6565d873e6f8913e708eb2e00267e:
  - run fec9d1a02b96 at 2026-12-22T18:30:25+00:00: record b346c6a137eaf3efe2668dc97fb9148a49aca647069e262981998305ef325616
  - run 5330a693f545 at 2026-12-22T18:40:28+00:00: record 826380243261a8a6e8320b8a2c452b90c0c6565d873e6f8913e708eb2e00267e, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- cp_corenflos.Retau_fixed.couette_type.typcou4 [principle-c1 (version 1)], record used 2e4eca793f123f893faac9ed25dfbe365fd63ea06f093db7fee655b1d542ee09:
  - run fec9d1a02b96 at 2026-12-22T18:29:57+00:00: record 4c52e8133aac87b42dd91bb489681008725754f62288d9ce2c83adc5238d04f6
  - run 5330a693f545 at 2026-12-22T18:39:59+00:00: record 2e4eca793f123f893faac9ed25dfbe365fd63ea06f093db7fee655b1d542ee09, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- cp_corenflos.Retau_fixed.intermediate_type [principle-c1 (version 1)], record used 92e1626dcd5ecbc8a5e73999c25e9214f7642916b2d64772ce04001519aed524:
  - run fec9d1a02b96 at 2026-12-22T18:30:23+00:00: record 074e16d572e324680724db41d2263ef397064975252ac9de83a875c3003a5edf
  - run 5330a693f545 at 2026-12-22T18:40:26+00:00: record 92e1626dcd5ecbc8a5e73999c25e9214f7642916b2d64772ce04001519aed524, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- cp_corenflos.Retau_fixed.poiseuille_type [principle-c1 (version 1)], record used cf85c18c4b92c1f672bbdd9c39b8747d818ea7ae68933d5f5ca9d7d1046e38e3:
  - run fec9d1a02b96 at 2026-12-22T18:29:58+00:00: record 209289c85459699e331c0bfd2426485218155c2f9f129b09f7e68dd05bfa2d55
  - run 5330a693f545 at 2026-12-22T18:40:00+00:00: record cf85c18c4b92c1f672bbdd9c39b8747d818ea7ae68933d5f5ca9d7d1046e38e3, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- cp_corenflos.Retau_moving.couette_type.typcou4 [principle-c1 (version 1)], record used 2e4eca793f123f893faac9ed25dfbe365fd63ea06f093db7fee655b1d542ee09:
  - run fec9d1a02b96 at 2026-12-22T18:29:57+00:00: record 4c52e8133aac87b42dd91bb489681008725754f62288d9ce2c83adc5238d04f6
  - run 5330a693f545 at 2026-12-22T18:39:59+00:00: record 2e4eca793f123f893faac9ed25dfbe365fd63ea06f093db7fee655b1d542ee09, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- cp_corenflos.Retau_moving.poiseuille_type [principle-c1 (version 1)], record used cf85c18c4b92c1f672bbdd9c39b8747d818ea7ae68933d5f5ca9d7d1046e38e3:
  - run fec9d1a02b96 at 2026-12-22T18:29:58+00:00: record 209289c85459699e331c0bfd2426485218155c2f9f129b09f7e68dd05bfa2d55
  - run 5330a693f545 at 2026-12-22T18:40:00+00:00: record cf85c18c4b92c1f672bbdd9c39b8747d818ea7ae68933d5f5ca9d7d1046e38e3, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- cp_cpqs.Retau_fpg.C12000a [principle-c1 (version 1)], record used 8e2f46542fac0ec9d903ab17a4e28d412049f55949043070ab71c43a20e0d4b8:
  - run fec9d1a02b96 at 2026-12-22T18:29:59+00:00: record da1432c13a73e1a48d0670e4619194ab2644775d3d8ea8ad7809c76f8e2009ad
  - run 5330a693f545 at 2026-12-22T18:40:01+00:00: record 8e2f46542fac0ec9d903ab17a4e28d412049f55949043070ab71c43a20e0d4b8, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- cp_cpqs.Retau_fpg.C12000b [principle-c1 (version 1)], record used 9e962847c4a3e7568303091c292b88cbdf061e67db3c8e500a630949bacba6f6:
  - run fec9d1a02b96 at 2026-12-22T18:29:46+00:00: record b4c79737e4a2e0d254223002d28e2edb1448189da764ce263969c090365848c6
  - run 5330a693f545 at 2026-12-22T18:39:48+00:00: record 9e962847c4a3e7568303091c292b88cbdf061e67db3c8e500a630949bacba6f6, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- cp_cpqs.Retau_fpg.C3000a [principle-c1 (version 1)], record used 3fdac8f1d72af3579611a48250397808d33f5dcdb6c3f755715549cb5a0efd8a:
  - run fec9d1a02b96 at 2026-12-22T18:29:45+00:00: record 8fe277d8a375337b321ac0b4827cc8824bd9df58c465e7e987970a7e4bce24bf
  - run 5330a693f545 at 2026-12-22T18:39:47+00:00: record 3fdac8f1d72af3579611a48250397808d33f5dcdb6c3f755715549cb5a0efd8a, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- cp_cpqs.Retau_fpg.C6000a [principle-c1 (version 1)], record used 4cf5019ccc79b1edbb5ba1dfc02883a7835487698b6974eca9720865e2bf52f4:
  - run fec9d1a02b96 at 2026-12-22T18:29:59+00:00: record 6e72b647230caff72af3ad670a339f2c4f531a99a45714b3055ac140f96000a2
  - run 5330a693f545 at 2026-12-22T18:40:01+00:00: record 4cf5019ccc79b1edbb5ba1dfc02883a7835487698b6974eca9720865e2bf52f4, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- cp_cpqs.Retau_fpg.C6000b [principle-c1 (version 1)], record used 15994733517fc5c521ba1b1fab8248d2f4ccc01557057ea9a32b0eb9f71ab10b:
  - run fec9d1a02b96 at 2026-12-22T18:30:24+00:00: record ccc6242ee6645b2f6199f9a85e428900bdba6b8c1d5447960d9b4f5578dc3e9c
  - run 5330a693f545 at 2026-12-22T18:40:28+00:00: record 15994733517fc5c521ba1b1fab8248d2f4ccc01557057ea9a32b0eb9f71ab10b, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- cp_kkh.Retau_fixed.CP1 [principle-c1 (version 1)], record used ab0e88e3bee7534790ad8a38294db3b6ebe453e2af1db740860bab5dfe9221b2:
  - run fec9d1a02b96 at 2026-12-22T18:29:43+00:00: record 11fe57ca88bf26588ce68bb8fed3c63c5e4b05fda65360ea85bb888056a64562
  - run 5330a693f545 at 2026-12-22T18:39:47+00:00: record ab0e88e3bee7534790ad8a38294db3b6ebe453e2af1db740860bab5dfe9221b2, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- cp_kkh.Retau_fixed.CP2 [principle-c1 (version 1)], record used 35f0454191072f95124b540ab3bc220eb5027dba89059431a41b8f1f905c97b5:
  - run fec9d1a02b96 at 2026-12-22T18:29:43+00:00: record 8f1ed3b40cb530236544bb72b4954b6a5972052e748317ad7f1448b3d95daf8b
  - run 5330a693f545 at 2026-12-22T18:39:47+00:00: record 35f0454191072f95124b540ab3bc220eb5027dba89059431a41b8f1f905c97b5, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- cp_kkh.Retau_fixed.CP3 [principle-c1 (version 1)], record used c82ba83a058921ded51652f9d1c9d7257d567d9cd5ad17b26b1c1308573e1519:
  - run fec9d1a02b96 at 2026-12-22T18:29:44+00:00: record 07763ba3c4604e7c4247208f1f560cbaec66be21b09b80324dead9693ffb71e2
  - run 5330a693f545 at 2026-12-22T18:39:47+00:00: record c82ba83a058921ded51652f9d1c9d7257d567d9cd5ad17b26b1c1308573e1519, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- cp_kkh.Retau_moving.CP1 [principle-c1 (version 1)], record used ab0e88e3bee7534790ad8a38294db3b6ebe453e2af1db740860bab5dfe9221b2:
  - run fec9d1a02b96 at 2026-12-22T18:29:43+00:00: record 11fe57ca88bf26588ce68bb8fed3c63c5e4b05fda65360ea85bb888056a64562
  - run 5330a693f545 at 2026-12-22T18:39:47+00:00: record ab0e88e3bee7534790ad8a38294db3b6ebe453e2af1db740860bab5dfe9221b2, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- cp_kkh.Retau_moving.CP2 [principle-c1 (version 1)], record used 35f0454191072f95124b540ab3bc220eb5027dba89059431a41b8f1f905c97b5:
  - run fec9d1a02b96 at 2026-12-22T18:29:43+00:00: record 8f1ed3b40cb530236544bb72b4954b6a5972052e748317ad7f1448b3d95daf8b
  - run 5330a693f545 at 2026-12-22T18:39:47+00:00: record 35f0454191072f95124b540ab3bc220eb5027dba89059431a41b8f1f905c97b5, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- cp_kkh.Retau_moving.CP3 [principle-c1 (version 1)], record used c82ba83a058921ded51652f9d1c9d7257d567d9cd5ad17b26b1c1308573e1519:
  - run fec9d1a02b96 at 2026-12-22T18:29:44+00:00: record 07763ba3c4604e7c4247208f1f560cbaec66be21b09b80324dead9693ffb71e2
  - run 5330a693f545 at 2026-12-22T18:39:47+00:00: record c82ba83a058921ded51652f9d1c9d7257d567d9cd5ad17b26b1c1308573e1519, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- curved_channel.Cf_concave.R10.Re87000 [principle-c1 (version 1)], record used 31f0c46579265a3e04214a07111b5eb10b1f8e4e3125161c274fb88100153798:
  - run fec9d1a02b96 at 2026-12-22T18:30:26+00:00: record e987f14228b257ad10b65a63b263cac94d9ff101ddc3ac87b457a4c9ecae1a22
  - run 5330a693f545 at 2026-12-22T18:40:30+00:00: record 31f0c46579265a3e04214a07111b5eb10b1f8e4e3125161c274fb88100153798, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- curved_channel.Cf_concave.R20.Re87000 [principle-c1 (version 1)], record used 6aa29b336d9fea4ae3e74da1a28c21844b7eadbb0c191b8db3abe74bc30870b9:
  - run fec9d1a02b96 at 2026-12-22T18:30:01+00:00: record 3e5f5e7f45b2829dbb6d56b2eae50a4813a5b768a726642e89468bc1f4ea3a6f
  - run 5330a693f545 at 2026-12-22T18:40:03+00:00: record 6aa29b336d9fea4ae3e74da1a28c21844b7eadbb0c191b8db3abe74bc30870b9, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- curved_channel.Cf_concave.R3.Re87000 [principle-c1 (version 1)], record used 99a856278ed5520c341387026a5dd8b0a89c47a24528db3f0421315e05833e00:
  - run fec9d1a02b96 at 2026-12-22T18:29:47+00:00: record c6977e3a0d14d0e92bd49f1c64aea16d04c2b05397c3409abd51cf5f225724ce
  - run 5330a693f545 at 2026-12-22T18:39:51+00:00: record 99a856278ed5520c341387026a5dd8b0a89c47a24528db3f0421315e05833e00, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- curved_channel.Cf_concave.R40.5.Re87000 [principle-c1 (version 1)], record used 60604a95593746354b80c4262836f34380fe3c6c7be1879131b4d92e8dee4e21:
  - run fec9d1a02b96 at 2026-12-22T18:30:01+00:00: record 1debaf94f4e94f809cda2c72e54a356d79301d8699307a60983a862eedbcc93d
  - run 5330a693f545 at 2026-12-22T18:40:04+00:00: record 60604a95593746354b80c4262836f34380fe3c6c7be1879131b4d92e8dee4e21, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- curved_channel.Cf_concave.R6.Re87000 [principle-c1 (version 1)], record used 7d589fa70073c6c5fc094896369275bcc61a0ad41e47b511a778b5b112239bd8:
  - run fec9d1a02b96 at 2026-12-22T18:30:26+00:00: record 68535ab0ff1ea87d02489d73aea44f4887554e643454f0211114d266e052402f
  - run 5330a693f545 at 2026-12-22T18:40:30+00:00: record 7d589fa70073c6c5fc094896369275bcc61a0ad41e47b511a778b5b112239bd8, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- curved_channel.Cf_convex.R10.Re87000 [principle-c1 (version 1)], record used 31f0c46579265a3e04214a07111b5eb10b1f8e4e3125161c274fb88100153798:
  - run fec9d1a02b96 at 2026-12-22T18:30:26+00:00: record e987f14228b257ad10b65a63b263cac94d9ff101ddc3ac87b457a4c9ecae1a22
  - run 5330a693f545 at 2026-12-22T18:40:30+00:00: record 31f0c46579265a3e04214a07111b5eb10b1f8e4e3125161c274fb88100153798, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- curved_channel.Cf_convex.R20.Re87000 [principle-c1 (version 1)], record used 6aa29b336d9fea4ae3e74da1a28c21844b7eadbb0c191b8db3abe74bc30870b9:
  - run fec9d1a02b96 at 2026-12-22T18:30:01+00:00: record 3e5f5e7f45b2829dbb6d56b2eae50a4813a5b768a726642e89468bc1f4ea3a6f
  - run 5330a693f545 at 2026-12-22T18:40:03+00:00: record 6aa29b336d9fea4ae3e74da1a28c21844b7eadbb0c191b8db3abe74bc30870b9, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- curved_channel.Cf_convex.R3.Re87000 [principle-c1 (version 1)], record used 99a856278ed5520c341387026a5dd8b0a89c47a24528db3f0421315e05833e00:
  - run fec9d1a02b96 at 2026-12-22T18:29:47+00:00: record c6977e3a0d14d0e92bd49f1c64aea16d04c2b05397c3409abd51cf5f225724ce
  - run 5330a693f545 at 2026-12-22T18:39:51+00:00: record 99a856278ed5520c341387026a5dd8b0a89c47a24528db3f0421315e05833e00, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- curved_channel.Cf_convex.R40.5.Re87000 [principle-c1 (version 1)], record used 60604a95593746354b80c4262836f34380fe3c6c7be1879131b4d92e8dee4e21:
  - run fec9d1a02b96 at 2026-12-22T18:30:01+00:00: record 1debaf94f4e94f809cda2c72e54a356d79301d8699307a60983a862eedbcc93d
  - run 5330a693f545 at 2026-12-22T18:40:04+00:00: record 60604a95593746354b80c4262836f34380fe3c6c7be1879131b4d92e8dee4e21, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- curved_channel.Cf_convex.R6.Re87000 [principle-c1 (version 1)], record used 7d589fa70073c6c5fc094896369275bcc61a0ad41e47b511a778b5b112239bd8:
  - run fec9d1a02b96 at 2026-12-22T18:30:26+00:00: record 68535ab0ff1ea87d02489d73aea44f4887554e643454f0211114d266e052402f
  - run 5330a693f545 at 2026-12-22T18:40:30+00:00: record 7d589fa70073c6c5fc094896369275bcc61a0ad41e47b511a778b5b112239bd8, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- open_channel.Ub.Re181 [principle-c1 (version 1)], record used c9c23c76842a65bd43e2a0f3433ed1c3683ad8c05f740189444d08a3017484ed:
  - run fec9d1a02b96 at 2026-12-22T18:29:40+00:00: record d3efed17137ee125aaaee6558f884fb587278e7176a468caa3679a1276bddcfc
  - run 5330a693f545 at 2026-12-22T18:39:44+00:00: record c9c23c76842a65bd43e2a0f3433ed1c3683ad8c05f740189444d08a3017484ed, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- open_channel.Ub.Re1996 [principle-c1 (version 1)], record used d56d733774f6d187dcdc2736b219be9366a58198645d694466f9823fc8c3304e:
  - run fec9d1a02b96 at 2026-12-22T18:29:40+00:00: record c2cc6f49cbe75413f7b3bc9e7b2d63ce3074a635386600d12608cb77fee0216d
  - run 5330a693f545 at 2026-12-22T18:39:44+00:00: record d56d733774f6d187dcdc2736b219be9366a58198645d694466f9823fc8c3304e, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- open_channel.Ub.Re3009 [principle-c1 (version 1)], record used fa7438bc002c741ea6eb98b2724d51658ed15d712c7d74cf4a6fc362aea82c63:
  - run fec9d1a02b96 at 2026-12-22T18:29:41+00:00: record 544ed61f3f676c90c8ef3f88a65480a55a2ebd55e8aa09b16c56351090f57c5b
  - run 5330a693f545 at 2026-12-22T18:39:44+00:00: record fa7438bc002c741ea6eb98b2724d51658ed15d712c7d74cf4a6fc362aea82c63, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- open_channel.Ub.Re541 [principle-c1 (version 1)], record used e5b8b130c84a74459702d1f30980dad2c6f4ca38952d8c574ca96123c01e7d6c:
  - run fec9d1a02b96 at 2026-12-22T18:29:40+00:00: record 2d374e566a790fc9acf74d982577b69db04cd7422f125f617442c61f645f0498
  - run 5330a693f545 at 2026-12-22T18:39:43+00:00: record e5b8b130c84a74459702d1f30980dad2c6f4ca38952d8c574ca96123c01e7d6c, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- open_channel.Ub.Re6010 [principle-c1 (version 1)], record used e62e88762a859908a0036892a86a1cada4bf3a768d3c46754be84ed7c192d80c:
  - run fec9d1a02b96 at 2026-12-22T18:29:41+00:00: record dd63734c2d591bd88503248bede0bc3f6b13619eb21dca2868a45b918f6b6514
  - run 5330a693f545 at 2026-12-22T18:39:44+00:00: record e62e88762a859908a0036892a86a1cada4bf3a768d3c46754be84ed7c192d80c, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- open_channel.Ub.Re994 [principle-c1 (version 1)], record used f75721747c1d40124457a84c8a5efc68bb69af26c5d831cfb2d4cb4e82a7bb9f:
  - run fec9d1a02b96 at 2026-12-22T18:29:40+00:00: record ffa0f58a4c584c7df27dde30bc2bdce8029b21acdd9d29ffd2abb96be3dd0d76
  - run 5330a693f545 at 2026-12-22T18:39:44+00:00: record f75721747c1d40124457a84c8a5efc68bb69af26c5d831cfb2d4cb4e82a7bb9f, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- pipe.Ub.Re1132 [principle-c1 (version 1)], record used 6e8fde31999e7baf57a4c92b56f2240fa8e831e2014051452cd48258608c7ad5:
  - run fec9d1a02b96 at 2026-12-22T18:29:38+00:00: record 61a92e63f8282ad468ca0a6aea6a630a28c077eb954da66cfbf8cb384a34092d
  - run 5330a693f545 at 2026-12-22T18:39:42+00:00: record 6e8fde31999e7baf57a4c92b56f2240fa8e831e2014051452cd48258608c7ad5, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- pipe.Ub.Re12055 [principle-c1 (version 1)], record used 5e4c5ae102efaabf471be6a5980a53ad9b1f7edd6c20b6032d1f417c79f9b40a:
  - run fec9d1a02b96 at 2026-12-22T18:29:39+00:00: record d972524929bf83d30c5cf57261b63aab7fc75ac9bb9e68619726b507c96cf370
  - run 5330a693f545 at 2026-12-22T18:39:42+00:00: record 5e4c5ae102efaabf471be6a5980a53ad9b1f7edd6c20b6032d1f417c79f9b40a, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- pipe.Ub.Re1972 [principle-c1 (version 1)], record used 4255b6494be7a8f3717dc79fb5bfa6df8a6b59bc3da648bb07083520b6d6ca4f:
  - run fec9d1a02b96 at 2026-12-22T18:29:38+00:00: record d3b4d3bc9c33b2526ea6bb66ea43ce030909471fdd0e1653a8398954eb89ccd5
  - run 5330a693f545 at 2026-12-22T18:39:42+00:00: record 4255b6494be7a8f3717dc79fb5bfa6df8a6b59bc3da648bb07083520b6d6ca4f, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- pipe.Ub.Re3027 [principle-c1 (version 1)], record used 085d60a918f16c560df107037f8d75d1382fe361f52fffdd57586fde7c8a8655:
  - run fec9d1a02b96 at 2026-12-22T18:29:38+00:00: record 7000af9e660d8b89e8590b7d8e8d9b612f9d991047d1a504dd8fd869b5708c5b
  - run 5330a693f545 at 2026-12-22T18:39:42+00:00: record 085d60a918f16c560df107037f8d75d1382fe361f52fffdd57586fde7c8a8655, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- pipe.Ub.Re496 [principle-c1 (version 1)], record used 9589ac36d2f15633ea25045693d0039b07da049f2b284730c923496ec7847f2f:
  - run fec9d1a02b96 at 2026-12-22T18:29:38+00:00: record 57bdaa5d82e7d45c993e12e432d85a3daf51890487b74c206a10c787e2209f4c
  - run 5330a693f545 at 2026-12-22T18:39:42+00:00: record 9589ac36d2f15633ea25045693d0039b07da049f2b284730c923496ec7847f2f, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- pipe.Ub.Re6008 [principle-c1 (version 1)], record used 2a94949f57b0eb0285d454a8df9cf2e7672b60d18143a60a865f1fab315ddb29:
  - run fec9d1a02b96 at 2026-12-22T18:29:39+00:00: record b51763cfcd489304435a4d28b4b84316bd1070331eb0d4a07e442772a7cfd71f
  - run 5330a693f545 at 2026-12-22T18:39:42+00:00: record 2a94949f57b0eb0285d454a8df9cf2e7672b60d18143a60a865f1fab315ddb29, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rotating_channel.Retau_stable.Reb30000.Ro1.5 [principle-c1 (version 1)], record used c2d43d41502c5fa1f1f18629ebe6d88e05826014e526a03b084d717c45fa0b9c:
  - run fec9d1a02b96 at 2026-12-22T18:29:46+00:00: record a8eacb1d95f2476da10465debd339e8f787b4392017270b6fdb3f5ed19070267
  - run 5330a693f545 at 2026-12-22T18:39:49+00:00: record c2d43d41502c5fa1f1f18629ebe6d88e05826014e526a03b084d717c45fa0b9c, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rotating_channel.Retau_stable.Reb30000.Ro2.1 [principle-c1 (version 1)], record used c2d43d41502c5fa1f1f18629ebe6d88e05826014e526a03b084d717c45fa0b9c:
  - run fec9d1a02b96 at 2026-12-22T18:29:46+00:00: record a8eacb1d95f2476da10465debd339e8f787b4392017270b6fdb3f5ed19070267
  - run 5330a693f545 at 2026-12-22T18:39:49+00:00: record c2d43d41502c5fa1f1f18629ebe6d88e05826014e526a03b084d717c45fa0b9c, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rotating_channel.Retau_stable.Reb30000.Ro2.7 [principle-c1 (version 1)], record used c2d43d41502c5fa1f1f18629ebe6d88e05826014e526a03b084d717c45fa0b9c:
  - run fec9d1a02b96 at 2026-12-22T18:29:46+00:00: record a8eacb1d95f2476da10465debd339e8f787b4392017270b6fdb3f5ed19070267
  - run 5330a693f545 at 2026-12-22T18:39:49+00:00: record c2d43d41502c5fa1f1f18629ebe6d88e05826014e526a03b084d717c45fa0b9c, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rotating_channel.Retau_stable.Reb31600.Ro0.45 [principle-c1 (version 1)], record used e35a29f28d7ce74d0bddee2df1a6d8ea6b15a08366d666c16991c8b0b41aceeb:
  - run fec9d1a02b96 at 2026-12-22T18:30:00+00:00: record a0778a2001b0ffeaf8385b445614841446a42a8b2c8e31ec08e42d3fde721b16
  - run 5330a693f545 at 2026-12-22T18:40:02+00:00: record e35a29f28d7ce74d0bddee2df1a6d8ea6b15a08366d666c16991c8b0b41aceeb, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rotating_channel.Retau_stable.Reb31600.Ro0.9 [principle-c1 (version 1)], record used e35a29f28d7ce74d0bddee2df1a6d8ea6b15a08366d666c16991c8b0b41aceeb:
  - run fec9d1a02b96 at 2026-12-22T18:30:00+00:00: record a0778a2001b0ffeaf8385b445614841446a42a8b2c8e31ec08e42d3fde721b16
  - run 5330a693f545 at 2026-12-22T18:40:02+00:00: record e35a29f28d7ce74d0bddee2df1a6d8ea6b15a08366d666c16991c8b0b41aceeb, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rotating_channel.Retau_stable.Reb31600.Ro1.2 [principle-c1 (version 1)], record used e35a29f28d7ce74d0bddee2df1a6d8ea6b15a08366d666c16991c8b0b41aceeb:
  - run fec9d1a02b96 at 2026-12-22T18:30:00+00:00: record a0778a2001b0ffeaf8385b445614841446a42a8b2c8e31ec08e42d3fde721b16
  - run 5330a693f545 at 2026-12-22T18:40:02+00:00: record e35a29f28d7ce74d0bddee2df1a6d8ea6b15a08366d666c16991c8b0b41aceeb, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rotating_channel.Retau_unstable.Reb30000.Ro1.5 [principle-c1 (version 1)], record used c2d43d41502c5fa1f1f18629ebe6d88e05826014e526a03b084d717c45fa0b9c:
  - run fec9d1a02b96 at 2026-12-22T18:29:46+00:00: record a8eacb1d95f2476da10465debd339e8f787b4392017270b6fdb3f5ed19070267
  - run 5330a693f545 at 2026-12-22T18:39:49+00:00: record c2d43d41502c5fa1f1f18629ebe6d88e05826014e526a03b084d717c45fa0b9c, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rotating_channel.Retau_unstable.Reb30000.Ro2.1 [principle-c1 (version 1)], record used c2d43d41502c5fa1f1f18629ebe6d88e05826014e526a03b084d717c45fa0b9c:
  - run fec9d1a02b96 at 2026-12-22T18:29:46+00:00: record a8eacb1d95f2476da10465debd339e8f787b4392017270b6fdb3f5ed19070267
  - run 5330a693f545 at 2026-12-22T18:39:49+00:00: record c2d43d41502c5fa1f1f18629ebe6d88e05826014e526a03b084d717c45fa0b9c, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rotating_channel.Retau_unstable.Reb30000.Ro2.7 [principle-c1 (version 1)], record used c2d43d41502c5fa1f1f18629ebe6d88e05826014e526a03b084d717c45fa0b9c:
  - run fec9d1a02b96 at 2026-12-22T18:29:46+00:00: record a8eacb1d95f2476da10465debd339e8f787b4392017270b6fdb3f5ed19070267
  - run 5330a693f545 at 2026-12-22T18:39:49+00:00: record c2d43d41502c5fa1f1f18629ebe6d88e05826014e526a03b084d717c45fa0b9c, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rotating_channel.Retau_unstable.Reb31600.Ro0.45 [principle-c1 (version 1)], record used e35a29f28d7ce74d0bddee2df1a6d8ea6b15a08366d666c16991c8b0b41aceeb:
  - run fec9d1a02b96 at 2026-12-22T18:30:00+00:00: record a0778a2001b0ffeaf8385b445614841446a42a8b2c8e31ec08e42d3fde721b16
  - run 5330a693f545 at 2026-12-22T18:40:02+00:00: record e35a29f28d7ce74d0bddee2df1a6d8ea6b15a08366d666c16991c8b0b41aceeb, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rotating_channel.Retau_unstable.Reb31600.Ro0.9 [principle-c1 (version 1)], record used e35a29f28d7ce74d0bddee2df1a6d8ea6b15a08366d666c16991c8b0b41aceeb:
  - run fec9d1a02b96 at 2026-12-22T18:30:00+00:00: record a0778a2001b0ffeaf8385b445614841446a42a8b2c8e31ec08e42d3fde721b16
  - run 5330a693f545 at 2026-12-22T18:40:02+00:00: record e35a29f28d7ce74d0bddee2df1a6d8ea6b15a08366d666c16991c8b0b41aceeb, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rotating_channel.Retau_unstable.Reb31600.Ro1.2 [principle-c1 (version 1)], record used e35a29f28d7ce74d0bddee2df1a6d8ea6b15a08366d666c16991c8b0b41aceeb:
  - run fec9d1a02b96 at 2026-12-22T18:30:00+00:00: record a0778a2001b0ffeaf8385b445614841446a42a8b2c8e31ec08e42d3fde721b16
  - run 5330a693f545 at 2026-12-22T18:40:02+00:00: record e35a29f28d7ce74d0bddee2df1a6d8ea6b15a08366d666c16991c8b0b41aceeb, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rotating_pipe.lambda.Re0_3020.16.N0.25.case31 [principle-c1 (version 1)], record used e63de99880d46f957fe7dc005e5e93803a3f2846b0c2b7078e29721d01e3ab31:
  - run fec9d1a02b96 at 2026-12-22T18:30:00+00:00: record 3eca420af06e96c31ffa8cf124d7b90d84eeb47b677905c9b6abe42f2d167202
  - run 5330a693f545 at 2026-12-22T18:40:03+00:00: record e63de99880d46f957fe7dc005e5e93803a3f2846b0c2b7078e29721d01e3ab31, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rotating_pipe.lambda.Re0_3020.16.N0.5.case32 [principle-c1 (version 1)], record used 01cb09c24bce9384ec2fbe871d30e8ed96fa3b68aa7ec0e4e33d002a3f23b196:
  - run fec9d1a02b96 at 2026-12-22T18:30:25+00:00: record 750c1c2a67c160a4b315449ced8121d087c6e583b5b7ea94eac1f34552385ebe
  - run 5330a693f545 at 2026-12-22T18:40:29+00:00: record 01cb09c24bce9384ec2fbe871d30e8ed96fa3b68aa7ec0e4e33d002a3f23b196, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rotating_pipe.lambda.Re0_3020.16.N1.case33 [principle-c1 (version 1)], record used ad0caf5fb72cc2a2c3c2687d2fcf6a9f668dbbc9aedd0e5913b5a1b0d4ad6d7d:
  - run fec9d1a02b96 at 2026-12-22T18:30:00+00:00: record ec8c4b6b5fdf2baf4e1df09878da198282e5649362ab7997b89a61e9c1461ce0
  - run 5330a693f545 at 2026-12-22T18:40:03+00:00: record ad0caf5fb72cc2a2c3c2687d2fcf6a9f668dbbc9aedd0e5913b5a1b0d4ad6d7d, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rotating_pipe.lambda.Re0_3020.16.N2.case34 [principle-c1 (version 1)], record used 8a9fd68c31fa8dd3c0ce043e03a0cd92da01e819883a33aa0b09e2d26495655f:
  - run fec9d1a02b96 at 2026-12-22T18:29:47+00:00: record 7d208eb2c9c6bad7a4f7a705382c60890a75f8e10fac7e9a0c617a1d44727bca
  - run 5330a693f545 at 2026-12-22T18:39:50+00:00: record 8a9fd68c31fa8dd3c0ce043e03a0cd92da01e819883a33aa0b09e2d26495655f, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rotating_pipe.lambda.Re0_3020.16.N4.case35 [principle-c1 (version 1)], record used c258a0babc1fbb305236ef0223b0d26bc7700a2f1d94ee33b61d2b85430aed30:
  - run fec9d1a02b96 at 2026-12-22T18:30:01+00:00: record 736362f551222acfa8d906fc59aed233c939ff23bcdf8543ab19e3d0f8afa910
  - run 5330a693f545 at 2026-12-22T18:40:03+00:00: record c258a0babc1fbb305236ef0223b0d26bc7700a2f1d94ee33b61d2b85430aed30, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rough_channel.dU.Retau1000.kplus100 [principle-c1 (version 1)], record used 55e4db0546edf49352417f71090cd6c9c0bd1e67a371e8a8ae7d36a34501b055:
  - run fec9d1a02b96 at 2026-12-22T18:29:36+00:00: record 2656a4626f0a5e0958ff57d09074206f6f2559d92d0aa89e74ce1869eb835998
  - run 5330a693f545 at 2026-12-22T18:39:40+00:00: record 55e4db0546edf49352417f71090cd6c9c0bd1e67a371e8a8ae7d36a34501b055, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rough_channel.dU.Retau750.kplus75 [principle-c1 (version 1)], record used 778d9e8a7421fa0d939c01e13522f8b8f566e842c53278682bcf1aef73994818:
  - run fec9d1a02b96 at 2026-12-22T18:29:36+00:00: record 79a5818e3e4462d849cc0a0023057aa5133fd36dbb19e7ac8dc6e3353ff71721
  - run 5330a693f545 at 2026-12-22T18:39:40+00:00: record 778d9e8a7421fa0d939c01e13522f8b8f566e842c53278682bcf1aef73994818, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rough_channel.dU_trans.barros_p05.pt06 [principle-c1 (version 1)], record used 0a3080ee61acc2d85eeb6d1d029b9ce8b8523e621926bcd3a7dd0d873430a50a:
  - run fec9d1a02b96 at 2026-12-22T18:29:37+00:00: record c003e855bd9a6bbd2e77579a243d4d6c464cec9d740c8196e674a941e6f8ab69
  - run 5330a693f545 at 2026-12-22T18:39:40+00:00: record 0a3080ee61acc2d85eeb6d1d029b9ce8b8523e621926bcd3a7dd0d873430a50a, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rough_channel.dU_trans.barros_p15.pt26 [principle-c1 (version 1)], record used c39a6d9a644e866e7085ce32cb9f9e7c702242b4ecc20b9a587b2f37ff78c854:
  - run fec9d1a02b96 at 2026-12-22T18:29:37+00:00: record 88557807450987db61dc3adf840ef3b12f2d3d91cc1039ca728f732d7220f43c
  - run 5330a693f545 at 2026-12-22T18:39:40+00:00: record c39a6d9a644e866e7085ce32cb9f9e7c702242b4ecc20b9a587b2f37ff78c854, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rough_channel.dU_trans.graphite.Retau240.kplus40 [principle-c1 (version 1)], record used 04a27ad5a1fa194c98644451a897049f87a1c217868e9f2d0be44152d102104f:
  - run fec9d1a02b96 at 2026-12-22T18:29:37+00:00: record 3f109806ac482b622b8d8fcc6111948c0757d299522bf3bc622de4f8a0005f6e
  - run 5330a693f545 at 2026-12-22T18:39:41+00:00: record 04a27ad5a1fa194c98644451a897049f87a1c217868e9f2d0be44152d102104f, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rough_channel.dU_trans.graphite.Retau90.kplus15 [principle-c1 (version 1)], record used 2e2b76897cfc7c6fdff31eea3948c5d320e229710c0e9db3aafc7d8ab93bf1ba:
  - run fec9d1a02b96 at 2026-12-22T18:29:37+00:00: record ba40c9ce505e8184512d0e9c72807b993d0babb0c6992fa2ff45d2b732f50111
  - run 5330a693f545 at 2026-12-22T18:39:41+00:00: record 2e2b76897cfc7c6fdff31eea3948c5d320e229710c0e9db3aafc7d8ab93bf1ba, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rough_channel.dU_trans.grit.Retau180.kplus15 [principle-c1 (version 1)], record used 971399f2cecd00d1c2c60b2bddb1921cb47427f8221c09e0346ec118a64e5e0e:
  - run fec9d1a02b96 at 2026-12-22T18:29:37+00:00: record f932fec4ce05507df955f3224a9dfec5d385e26ca7e1a42a5295cb842e9e4648
  - run 5330a693f545 at 2026-12-22T18:39:40+00:00: record 971399f2cecd00d1c2c60b2bddb1921cb47427f8221c09e0346ec118a64e5e0e, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rough_channel.dU_trans.grit.Retau240.kplus40 [principle-c1 (version 1)], record used d53cbe7ff6e04f47c7f71b97063458efa889656ca515622a82005df6cf473260:
  - run fec9d1a02b96 at 2026-12-22T18:29:37+00:00: record d1bb11def0b5fca13ccb9b166e00416c6ed5734a24bdfdcfba20405c0c92737f
  - run 5330a693f545 at 2026-12-22T18:39:41+00:00: record d53cbe7ff6e04f47c7f71b97063458efa889656ca515622a82005df6cf473260, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rough_pipe.lambda.rk126.logRe5.970 [principle-c1 (version 1)], record used 87035474cc1d3950d2418ca5b346ca10575a096bbd0076283ac4760e726c6a5c:
  - run fec9d1a02b96 at 2026-12-22T18:29:36+00:00: record 6afec0cb904d17656db5d946643a4195b1fb2dbdee3a3a0ad154b9454e89b825
  - run 5330a693f545 at 2026-12-22T18:39:40+00:00: record 87035474cc1d3950d2418ca5b346ca10575a096bbd0076283ac4760e726c6a5c, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rough_pipe.lambda.rk15.logRe6.006 [principle-c1 (version 1)], record used 71b7b3516e3f8dd9feb564ff458ee99365e38bd05a206e61511ee4432ef98066:
  - run fec9d1a02b96 at 2026-12-22T18:29:36+00:00: record 2dea0e88025261aedc1768dbe5c248b8bae28d43b1d23ccfe7849a0de73449da
  - run 5330a693f545 at 2026-12-22T18:39:40+00:00: record 71b7b3516e3f8dd9feb564ff458ee99365e38bd05a206e61511ee4432ef98066, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rough_pipe.lambda.rk252.logRe5.991 [principle-c1 (version 1)], record used 00930576536f1f75335475c0c50d8192bb6c6f793d88c8e89e35a26b20af4ae2:
  - run fec9d1a02b96 at 2026-12-22T18:29:36+00:00: record 14b1eae6533450963ed683ac1ffdf51d25efe0a8a4afd7e288f468acaca8a204
  - run 5330a693f545 at 2026-12-22T18:39:40+00:00: record 00930576536f1f75335475c0c50d8192bb6c6f793d88c8e89e35a26b20af4ae2, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rough_pipe.lambda.rk30.6.logRe6.000 [principle-c1 (version 1)], record used 51c4b868a886393b65ff8326e8c033333909f8c791674fd8ab3faeee0a715739:
  - run fec9d1a02b96 at 2026-12-22T18:29:36+00:00: record 80b05a37997283fb3ae22ff2c3c404f8a0269a1786e1aa74b3f0db37e98d7db7
  - run 5330a693f545 at 2026-12-22T18:39:40+00:00: record 51c4b868a886393b65ff8326e8c033333909f8c791674fd8ab3faeee0a715739, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- rough_pipe.lambda.rk60.logRe5.962 [principle-c1 (version 1)], record used 1c844bb376e43d8fe0a5b9de11ed45483fd7e75d1a9ec6828213df42a0d3820e:
  - run fec9d1a02b96 at 2026-12-22T18:29:36+00:00: record 2536f0813c1cc45142ea03751122bbd98e1005afa60b98eada857ba078f1faa8
  - run 5330a693f545 at 2026-12-22T18:39:40+00:00: record 1c844bb376e43d8fe0a5b9de11ed45483fd7e75d1a9ec6828213df42a0d3820e, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- sink_flow.H.K1.5e-06 [principle-c1 (version 1)], record used 70e6f5bae96c5ddefaabac70438b7721682b1f0dfb6b3b7b302327dc4413ea52:
  - run fec9d1a02b96 at 2026-12-22T18:32:01+00:00: record c5e9376567a85ff10e27f482240ece91784916682abaa8562198cee2bffb398d
  - run 5330a693f545 at 2026-12-22T18:41:58+00:00: record 70e6f5bae96c5ddefaabac70438b7721682b1f0dfb6b3b7b302327dc4413ea52, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- sink_flow.H.K2.5e-06 [principle-c1 (version 1)], record used 0457d13908160a7f8b4e0980ce6bf67f7a20a8683a9201d0d3df46f982b22694:
  - run fec9d1a02b96 at 2026-12-22T18:31:35+00:00: record 5131ca4e35d9199072c0b10bf24723a06625c287cd9b953c520613fc2e59f38a
  - run 5330a693f545 at 2026-12-22T18:41:33+00:00: record 0457d13908160a7f8b4e0980ce6bf67f7a20a8683a9201d0d3df46f982b22694, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- sink_flow.H.K2.75e-06 [principle-c1 (version 1)], record used e8959f2b0c56d831032404ebc3e9ab89851bd5bda3aebd0a777b2306464b3851:
  - run fec9d1a02b96 at 2026-12-22T18:31:13+00:00: record c76351b5b597a1cda0184db01f5d6294f993ba0a0d109055b1e09f4549cc2b60
  - run 5330a693f545 at 2026-12-22T18:41:03+00:00: record e8959f2b0c56d831032404ebc3e9ab89851bd5bda3aebd0a777b2306464b3851, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- sink_flow.Re_theta.K1.5e-06 [principle-c1 (version 1)], record used 70e6f5bae96c5ddefaabac70438b7721682b1f0dfb6b3b7b302327dc4413ea52:
  - run fec9d1a02b96 at 2026-12-22T18:32:01+00:00: record c5e9376567a85ff10e27f482240ece91784916682abaa8562198cee2bffb398d
  - run 5330a693f545 at 2026-12-22T18:41:58+00:00: record 70e6f5bae96c5ddefaabac70438b7721682b1f0dfb6b3b7b302327dc4413ea52, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- sink_flow.Re_theta.K2.5e-06 [principle-c1 (version 1)], record used 0457d13908160a7f8b4e0980ce6bf67f7a20a8683a9201d0d3df46f982b22694:
  - run fec9d1a02b96 at 2026-12-22T18:31:35+00:00: record 5131ca4e35d9199072c0b10bf24723a06625c287cd9b953c520613fc2e59f38a
  - run 5330a693f545 at 2026-12-22T18:41:33+00:00: record 0457d13908160a7f8b4e0980ce6bf67f7a20a8683a9201d0d3df46f982b22694, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- sink_flow.Re_theta.K2.75e-06 [principle-c1 (version 1)], record used e8959f2b0c56d831032404ebc3e9ab89851bd5bda3aebd0a777b2306464b3851:
  - run fec9d1a02b96 at 2026-12-22T18:31:13+00:00: record c76351b5b597a1cda0184db01f5d6294f993ba0a0d109055b1e09f4549cc2b60
  - run 5330a693f545 at 2026-12-22T18:41:03+00:00: record e8959f2b0c56d831032404ebc3e9ab89851bd5bda3aebd0a777b2306464b3851, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- superpipe.lambda.11f [principle-c1 (version 1)], record used 4e23dc727cd1cf5db468093b308a2c0b195bae9d5d70fe1cf9587ccd7482dcd7:
  - run fec9d1a02b96 at 2026-12-22T18:29:39+00:00: record d729899297d7701fe09c273035d06c8354c2ef26db0057deada41a3e08079e30
  - run 5330a693f545 at 2026-12-22T18:39:43+00:00: record 4e23dc727cd1cf5db468093b308a2c0b195bae9d5d70fe1cf9587ccd7482dcd7, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- superpipe.lambda.14f [principle-c1 (version 1)], record used 26e9629607ed088c12b6ec94ab6e6d227fdc74c3cbe47bc66358669757699329:
  - run fec9d1a02b96 at 2026-12-22T18:29:40+00:00: record 0f6c882e23d93cdb314297cc8c36cdb8d6bf8201c43a708dfcc1ed896ef0b8e3
  - run 5330a693f545 at 2026-12-22T18:39:43+00:00: record 26e9629607ed088c12b6ec94ab6e6d227fdc74c3cbe47bc66358669757699329, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- superpipe.lambda.18f [principle-c1 (version 1)], record used b296437d6ec47cfbb69aa2e701db0400a726e609f4a5e135346a0b953f237fdc:
  - run fec9d1a02b96 at 2026-12-22T18:29:40+00:00: record 1f04f708274acdd8239743766343325d3986c94cc46605571268a3f2dbd5ac28
  - run 5330a693f545 at 2026-12-22T18:39:43+00:00: record b296437d6ec47cfbb69aa2e701db0400a726e609f4a5e135346a0b953f237fdc, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- superpipe.lambda.21f [principle-c1 (version 1)], record used 86c6950ee17bde0f7d66df508d3bcf157f3650427fd985779b5b016f661091bd:
  - run fec9d1a02b96 at 2026-12-22T18:29:39+00:00: record 289065d17e7de37c05a01380c2e0222d0705a152bb05c8b059ff261d0f1c1c54
  - run 5330a693f545 at 2026-12-22T18:39:43+00:00: record 86c6950ee17bde0f7d66df508d3bcf157f3650427fd985779b5b016f661091bd, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- superpipe.lambda.4af [principle-c1 (version 1)], record used 33a0b0f20d9f105794d914f435e95ba3bad63755a0b4cd95099c440201dad91d:
  - run fec9d1a02b96 at 2026-12-22T18:29:39+00:00: record 5079a99a491861aa484b85d7afb9dc6d53e61c9d471af1229d5c42150c50c91d
  - run 5330a693f545 at 2026-12-22T18:39:43+00:00: record 33a0b0f20d9f105794d914f435e95ba3bad63755a0b4cd95099c440201dad91d, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)
- superpipe.lambda.8f [principle-c1 (version 1)], record used ec388da4b1f84cccf85db4b876b6c282affd2d1f21145e9a8e11c342e7160fae:
  - run fec9d1a02b96 at 2026-12-22T18:29:39+00:00: record 143adf7664164bf5c30ccd7569bed8c64b07ba2028a363f8b2d928708e5bbcd7
  - run 5330a693f545 at 2026-12-22T18:39:43+00:00: record ec388da4b1f84cccf85db4b876b6c282affd2d1f21145e9a8e11c342e7160fae, repeat of fec9d1a02b96: first attempt left eight rotating-channel rows without a record (tool fault, launch3.md)

## Failed check solves (SPEC section 4 step 3)

None.

## Finer-grid labels (SPEC section 4; no status changes; held rows' values are not shown)

None.

---

# B1D scores (wall-bounded 1-D), partial: F4, F7 left out

- Column **principle-c1 (version 1)**: fitted-row labels principle-c1; tools/b1d_run_rows.py record sha256:b3b03955a9a30138742bb66ef4592907f8c35531db506f3f411b42c8a04f7608; tools/b1d_adapter.py sha256:47d185ed1f43ce378c405be8d18ae359afde6165ca5e2aee268b78c36ee420a3; tools/b1d_publish.py sha256:90592110cda18bd10313cb827a5afe1f547cb19d055a944c10905cb9a4b969b3 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:58b446477d665578659b4f87c1c82e654a316339f8fcd892729c8175a20d9c21 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:9f0d8d29f82a2cb564ec39a52ec3333fdcdd7442772b54f28aee1954f77e1051 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:b1e1dee2321d6ea43e8bbd85ebeabcd5ccc463e84b9baba4364f2f21d961c6c1 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:b5c47282fb736a5598de24c9e9778ff436c059011dfe14792d89c11db185703c @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:9589ac36d2f15633ea25045693d0039b07da049f2b284730c923496ec7847f2f @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:6e8fde31999e7baf57a4c92b56f2240fa8e831e2014051452cd48258608c7ad5 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:4255b6494be7a8f3717dc79fb5bfa6df8a6b59bc3da648bb07083520b6d6ca4f @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:085d60a918f16c560df107037f8d75d1382fe361f52fffdd57586fde7c8a8655 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:2a94949f57b0eb0285d454a8df9cf2e7672b60d18143a60a865f1fab315ddb29 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:5e4c5ae102efaabf471be6a5980a53ad9b1f7edd6c20b6032d1f417c79f9b40a @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:33a0b0f20d9f105794d914f435e95ba3bad63755a0b4cd95099c440201dad91d @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:ec388da4b1f84cccf85db4b876b6c282affd2d1f21145e9a8e11c342e7160fae @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:4e23dc727cd1cf5db468093b308a2c0b195bae9d5d70fe1cf9587ccd7482dcd7 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:26e9629607ed088c12b6ec94ab6e6d227fdc74c3cbe47bc66358669757699329 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:b296437d6ec47cfbb69aa2e701db0400a726e609f4a5e135346a0b953f237fdc @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:86c6950ee17bde0f7d66df508d3bcf157f3650427fd985779b5b016f661091bd @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:c9c23c76842a65bd43e2a0f3433ed1c3683ad8c05f740189444d08a3017484ed @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:e5b8b130c84a74459702d1f30980dad2c6f4ca38952d8c574ca96123c01e7d6c @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:f75721747c1d40124457a84c8a5efc68bb69af26c5d831cfb2d4cb4e82a7bb9f @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:d56d733774f6d187dcdc2736b219be9366a58198645d694466f9823fc8c3304e @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:fa7438bc002c741ea6eb98b2724d51658ed15d712c7d74cf4a6fc362aea82c63 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:e62e88762a859908a0036892a86a1cada4bf3a768d3c46754be84ed7c192d80c @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:933492ecdd1fd5333e6dee8e3e5f4a482aa96d32f0ff636f390be01ab00cfce3 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:e84c3d17e35ac0e3d5720007f8ab0125b71f32b3af5e442608f2a6a591c63135 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:67bd07f7fde2a5d6e4c5bf260f1bc4c39316c56d409ebc7ccba8db5801ec9a63 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:8a57f5ef793397ab3e1c2ad6fd773f00969c2eadecc3f0b5ce4961a651fb5cdf @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:16091f54f88c2076e72e95b1e9eaa0754d2174866eaf97f60dd588a3bb7f3d91 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:3c1c5ebed0957497aea4c02e5d836692ac77b25e12cce805f04d523b7968ce4d @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:d8669a9d1e7253f3503c0a6d5a14e06f5bf1a232fb10b3277d9f064d484dd109 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:1864a64ec226268b51fc007109a47b8554d69502e5a78026fda43b0a81e4d746 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:2b1f0e70e86c8f9cc87cc59a17c18c22b81d8298f5d79a62eea03e24b10e3fdc @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:a397b7c1caed6dc8286a9006197b17235107bf1a4f099ab1bcf9785d50829061 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:50201d7fe3cf112d9f660f4863b94e777dcc945450b0d4fd590cabbed5c2a1ad @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:d84185d6454c96d42c3843c6d8561e62e1600d32a50d40220d02659dcfe45369 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:ab0e88e3bee7534790ad8a38294db3b6ebe453e2af1db740860bab5dfe9221b2 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:35f0454191072f95124b540ab3bc220eb5027dba89059431a41b8f1f905c97b5 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:c82ba83a058921ded51652f9d1c9d7257d567d9cd5ad17b26b1c1308573e1519 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:cf85c18c4b92c1f672bbdd9c39b8747d818ea7ae68933d5f5ca9d7d1046e38e3 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:92e1626dcd5ecbc8a5e73999c25e9214f7642916b2d64772ce04001519aed524 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:2e4eca793f123f893faac9ed25dfbe365fd63ea06f093db7fee655b1d542ee09 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:3fdac8f1d72af3579611a48250397808d33f5dcdb6c3f755715549cb5a0efd8a @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:4cf5019ccc79b1edbb5ba1dfc02883a7835487698b6974eca9720865e2bf52f4 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:15994733517fc5c521ba1b1fab8248d2f4ccc01557057ea9a32b0eb9f71ab10b @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:8e2f46542fac0ec9d903ab17a4e28d412049f55949043070ab71c43a20e0d4b8 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:9e962847c4a3e7568303091c292b88cbdf061e67db3c8e500a630949bacba6f6 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:0e5bc9b755dfb22fc4a66928d2785e4bf874cc72a758fb85b5386ed5a0ca358b @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:826380243261a8a6e8320b8a2c452b90c0c6565d873e6f8913e708eb2e00267e @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:e35a29f28d7ce74d0bddee2df1a6d8ea6b15a08366d666c16991c8b0b41aceeb @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:c2d43d41502c5fa1f1f18629ebe6d88e05826014e526a03b084d717c45fa0b9c @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:e63de99880d46f957fe7dc005e5e93803a3f2846b0c2b7078e29721d01e3ab31 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:01cb09c24bce9384ec2fbe871d30e8ed96fa3b68aa7ec0e4e33d002a3f23b196 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:ad0caf5fb72cc2a2c3c2687d2fcf6a9f668dbbc9aedd0e5913b5a1b0d4ad6d7d @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:8a9fd68c31fa8dd3c0ce043e03a0cd92da01e819883a33aa0b09e2d26495655f @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:c258a0babc1fbb305236ef0223b0d26bc7700a2f1d94ee33b61d2b85430aed30 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:31f0c46579265a3e04214a07111b5eb10b1f8e4e3125161c274fb88100153798 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:6aa29b336d9fea4ae3e74da1a28c21844b7eadbb0c191b8db3abe74bc30870b9 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:99a856278ed5520c341387026a5dd8b0a89c47a24528db3f0421315e05833e00 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:60604a95593746354b80c4262836f34380fe3c6c7be1879131b4d92e8dee4e21 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:7d589fa70073c6c5fc094896369275bcc61a0ad41e47b511a778b5b112239bd8 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:71b7b3516e3f8dd9feb564ff458ee99365e38bd05a206e61511ee4432ef98066 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:51c4b868a886393b65ff8326e8c033333909f8c791674fd8ab3faeee0a715739 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:1c844bb376e43d8fe0a5b9de11ed45483fd7e75d1a9ec6828213df42a0d3820e @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:87035474cc1d3950d2418ca5b346ca10575a096bbd0076283ac4760e726c6a5c @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:00930576536f1f75335475c0c50d8192bb6c6f793d88c8e89e35a26b20af4ae2 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:778d9e8a7421fa0d939c01e13522f8b8f566e842c53278682bcf1aef73994818 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:55e4db0546edf49352417f71090cd6c9c0bd1e67a371e8a8ae7d36a34501b055 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:d0fed0cc28aecb83eacd9ea8400ff79e1466fa94a777573cf3d9512d7bcb8a1b @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:0467be900d17c034edb4c5a5924f444c7f58b0896e1982a8686c61ee0f5be8d4 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:dca41dca70f54520b063dacc2a8a249173eaa18376b3c9864a8ac485fdeee162 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:28dbfa3914a7e66f6f684456ae571382f4f3f659c73659ac1abaf8ecabc07084 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:9d5cdd8d309696003660a974086324ec5ec19bfee0d9797a6a39b1d44127f767 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:a745631111158fa6217406281e0dc7cf13135b41a2d20465b6aa87141c961689 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:d57c1b7a9a4503ea2be2cc7709afd0ded00fcbde28786707293e3cf1cad8b9c5 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:70e6f5bae96c5ddefaabac70438b7721682b1f0dfb6b3b7b302327dc4413ea52 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:0457d13908160a7f8b4e0980ce6bf67f7a20a8683a9201d0d3df46f982b22694 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:e8959f2b0c56d831032404ebc3e9ab89851bd5bda3aebd0a777b2306464b3851 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:0a3080ee61acc2d85eeb6d1d029b9ce8b8523e621926bcd3a7dd0d873430a50a @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:c39a6d9a644e866e7085ce32cb9f9e7c702242b4ecc20b9a587b2f37ff78c854 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:971399f2cecd00d1c2c60b2bddb1921cb47427f8221c09e0346ec118a64e5e0e @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:2e2b76897cfc7c6fdff31eea3948c5d320e229710c0e9db3aafc7d8ab93bf1ba @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:d53cbe7ff6e04f47c7f71b97063458efa889656ca515622a82005df6cf473260 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:04a27ad5a1fa194c98644451a897049f87a1c217868e9f2d0be44152d102104f @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4.

## Headline with F7: not available, partial: F4, F7 left out

F7 does not enter: not all its rows are run for every column.

## Headline without F7: mean of F1, F2, F3, F5, F6, F8 (6 of 8 families), partial: F4 left out (wall-bounded 1-D)

| column | headline | rows passed in these families |
|---|---|---|
| principle-c1 (version 1) | 21.4% (single-code) | 29 of 110 |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- 69 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- Bands set by the source against itself: cp_kkh.Retau_fixed.CP2 0.9%, cp_kkh.Retau_moving.CP2 8.4%, cp_kkh.Retau_moving.CP3 15.4%, cp_corenflos.Retau_fixed.poiseuille_type 3.9%, cp_corenflos.Retau_moving.poiseuille_type 5.6%, compressible_channel.Cf.CH3 2.3%. The two moving-wall rows catch large errors only.
- Couette-Poiseuille KKH CP2: its two walls are not independent tests. A rule that obeys the force balance passes both only if its fixed wall lands between 0 and +0.91%.
- Superpipe: the source states ± with no level, so the figure is doubled (2.2% on lambda). Rows 18f and 21f (±5.5%) separate models poorly, and their independent evidence lies on the low side only.
- Open channel at Re_tau 3009 and 6010: 0.3% is probably too tight, because independent simulations at lower Re_tau differ from this source by 0.5 to 1.2%.
- 25 centres have no second route and 13 more are checked only indirectly; they stand on the transcription alone and are marked so. The open channel centre at Re_tau 994 and the supersonic channel centres are themselves profile integrals.
- Curved channel: one-dimensional in r, with no Dean cells. The reference averages over them, so a miss may come from the missing cells as well as from the rule.
- Wilcox's roughness condition is stated up to k_s+ of about 400; the Nikuradse rows go to about 3000. A result of that condition there is an extrapolation.
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: S-A (with f_t2), k-omega 2006, SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 1b3588b4dff81c6c0ee14e4fe675b2aa0bfe8cf6224dc18c8c1d4c7681cdf712; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Family scores [rows passed] (wall-bounded 1-D)

| family | principle-c1 (version 1) |
|---|---|
| F1 pressure-driven | 66.7% [21/35] |
| F2 shear-driven | 15.6% [5/22] |
| F3 rotation, curvature | 0.0% [0/27] |
| F4 transpiration | — [0/2] |
| F5 roughness | 0.0% (single-code) [0/13] |
| F6 supersonic | 29.2% [2/7] |
| F7 free shear [calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known] | — [0/5] |
| F8 accelerating layer | 16.7% [1/6] |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.plane_wake.
- 69 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- Bands set by the source against itself: cp_kkh.Retau_fixed.CP2 0.9%, cp_kkh.Retau_moving.CP2 8.4%, cp_kkh.Retau_moving.CP3 15.4%, cp_corenflos.Retau_fixed.poiseuille_type 3.9%, cp_corenflos.Retau_moving.poiseuille_type 5.6%, compressible_channel.Cf.CH3 2.3%. The two moving-wall rows catch large errors only.
- Couette-Poiseuille KKH CP2: its two walls are not independent tests. A rule that obeys the force balance passes both only if its fixed wall lands between 0 and +0.91%.
- Superpipe: the source states ± with no level, so the figure is doubled (2.2% on lambda). Rows 18f and 21f (±5.5%) separate models poorly, and their independent evidence lies on the low side only.
- Open channel at Re_tau 3009 and 6010: 0.3% is probably too tight, because independent simulations at lower Re_tau differ from this source by 0.5 to 1.2%.
- 25 centres have no second route and 13 more are checked only indirectly; they stand on the transcription alone and are marked so. The open channel centre at Re_tau 994 and the supersonic channel centres are themselves profile integrals.
- Curved channel: one-dimensional in r, with no Dean cells. The reference averages over them, so a miss may come from the missing cells as well as from the rule.
- Wilcox's roughness condition is stated up to k_s+ of about 400; the Nikuradse rows go to about 3000. A result of that condition there is an extrapolation.
- F7: calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known. A pass means inside the scatter of measured spreading rates, not accuracy and not prediction. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the jet averaging window were not set blind. The similarity forms drop terms that the measured flows keep.
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: S-A (with f_t2), k-omega 2006, SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 1b3588b4dff81c6c0ee14e4fe675b2aa0bfe8cf6224dc18c8c1d4c7681cdf712; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Flow scores [rows passed] (wall-bounded 1-D)

| family | flow | principle-c1 (version 1) |
|---|---|---|
| F1 | channel | 100.0% [5/5] |
| F1 | pipe | 100.0% [12/12] |
| F1 | open_channel | 66.7% [4/6] |
| F1 | annulus_axial | 0.0% [0/12] |
| F2 | couette | 0.0% [0/6] |
| F2 | couette_poiseuille | 31.2% [5/16] |
| F3 | rotating_channel | 0.0% [0/12] |
| F3 | rotating_pipe | 0.0% [0/5] |
| F3 | curved_channel | 0.0% [0/10] |
| F4 | injection_suction | — [0 of 2 run] |
| F5 | rough_wall | 0.0% (single-code) [0/7] |
| F5 | rough_wall_transitional | 0.0% (single-code) [0/6] |
| F6 | compressible_channel | 25.0% [1/4] |
| F6 | compressible_pipe | 33.3% [1/3] |
| F7 | plane_jet | — [0 of 1 run] |
| F7 | round_jet | — [0 of 1 run] |
| F7 | plane_wake | — [0 of 1 run] |
| F7 | mixing_layer | — [0 of 2 run] |
| F8 | sink_flow | 16.7% [1/6] |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.plane_wake.
- 69 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- Bands set by the source against itself: cp_kkh.Retau_fixed.CP2 0.9%, cp_kkh.Retau_moving.CP2 8.4%, cp_kkh.Retau_moving.CP3 15.4%, cp_corenflos.Retau_fixed.poiseuille_type 3.9%, cp_corenflos.Retau_moving.poiseuille_type 5.6%, compressible_channel.Cf.CH3 2.3%. The two moving-wall rows catch large errors only.
- Couette-Poiseuille KKH CP2: its two walls are not independent tests. A rule that obeys the force balance passes both only if its fixed wall lands between 0 and +0.91%.
- Superpipe: the source states ± with no level, so the figure is doubled (2.2% on lambda). Rows 18f and 21f (±5.5%) separate models poorly, and their independent evidence lies on the low side only.
- Open channel at Re_tau 3009 and 6010: 0.3% is probably too tight, because independent simulations at lower Re_tau differ from this source by 0.5 to 1.2%.
- 25 centres have no second route and 13 more are checked only indirectly; they stand on the transcription alone and are marked so. The open channel centre at Re_tau 994 and the supersonic channel centres are themselves profile integrals.
- Curved channel: one-dimensional in r, with no Dean cells. The reference averages over them, so a miss may come from the missing cells as well as from the rule.
- Wilcox's roughness condition is stated up to k_s+ of about 400; the Nikuradse rows go to about 3000. A result of that condition there is an extrapolation.
- F7: calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known. A pass means inside the scatter of measured spreading rates, not accuracy and not prediction. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the jet averaging window were not set blind. The similarity forms drop terms that the measured flows keep.
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: S-A (with f_t2), k-omega 2006, SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 1b3588b4dff81c6c0ee14e4fe675b2aa0bfe8cf6224dc18c8c1d4c7681cdf712; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Rows passed at w/2 / w / 2w (wall-bounded 1-D)

| family | principle-c1 (version 1) |
|---|---|
| F1 | 10 / 21 / 24 of 35 (35 run) |
| F2 | 3 / 5 / 11 of 22 (22 run) |
| F3 | 0 / 0 / 0 of 27 (27 run) |
| F4 | 0 / 0 / 0 of 2 (0 run) |
| F5 | 0 / 0 / 0 of 13 (13 run) |
| F6 | 2 / 2 / 3 of 7 (7 run) |
| F7 | 0 / 0 / 0 of 5 (0 run) |
| F8 | 1 / 1 / 2 of 6 (6 run) |
| all | 16 / 29 / 40 of 117 (110 run) |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.plane_wake.
- 69 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- Bands set by the source against itself: cp_kkh.Retau_fixed.CP2 0.9%, cp_kkh.Retau_moving.CP2 8.4%, cp_kkh.Retau_moving.CP3 15.4%, cp_corenflos.Retau_fixed.poiseuille_type 3.9%, cp_corenflos.Retau_moving.poiseuille_type 5.6%, compressible_channel.Cf.CH3 2.3%. The two moving-wall rows catch large errors only.
- Couette-Poiseuille KKH CP2: its two walls are not independent tests. A rule that obeys the force balance passes both only if its fixed wall lands between 0 and +0.91%.
- Superpipe: the source states ± with no level, so the figure is doubled (2.2% on lambda). Rows 18f and 21f (±5.5%) separate models poorly, and their independent evidence lies on the low side only.
- Open channel at Re_tau 3009 and 6010: 0.3% is probably too tight, because independent simulations at lower Re_tau differ from this source by 0.5 to 1.2%.
- 25 centres have no second route and 13 more are checked only indirectly; they stand on the transcription alone and are marked so. The open channel centre at Re_tau 994 and the supersonic channel centres are themselves profile integrals.
- Curved channel: one-dimensional in r, with no Dean cells. The reference averages over them, so a miss may come from the missing cells as well as from the rule.
- Wilcox's roughness condition is stated up to k_s+ of about 400; the Nikuradse rows go to about 3000. A result of that condition there is an extrapolation.
- F7: calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known. A pass means inside the scatter of measured spreading rates, not accuracy and not prediction. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the jet averaging window were not set blind. The similarity forms drop terms that the measured flows keep.
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: S-A (with f_t2), k-omega 2006, SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 1b3588b4dff81c6c0ee14e4fe675b2aa0bfe8cf6224dc18c8c1d4c7681cdf712; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Rows passed, fitted rows counted apart (wall-bounded 1-D)

| family | rows | principle-c1 (version 1) |
|---|---|---|
| F1 | no label | 21 of 35 (35 run) |
| F2 | no label | 5 of 22 (22 run) |
| F3 | no label | 0 of 27 (27 run) |
| F4 | no label | 0 of 2 (0 run) |
| F5 | not fitted | 0 of 6 (6 run) |
| F5 | no label | 0 of 7 (7 run) |
| F6 | no label | 2 of 7 (7 run) |
| F7 | fitted | 0 of 5 (0 run) |
| F8 | no label | 1 of 6 (6 run) |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.plane_wake.
- 69 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- Bands set by the source against itself: cp_kkh.Retau_fixed.CP2 0.9%, cp_kkh.Retau_moving.CP2 8.4%, cp_kkh.Retau_moving.CP3 15.4%, cp_corenflos.Retau_fixed.poiseuille_type 3.9%, cp_corenflos.Retau_moving.poiseuille_type 5.6%, compressible_channel.Cf.CH3 2.3%. The two moving-wall rows catch large errors only.
- Couette-Poiseuille KKH CP2: its two walls are not independent tests. A rule that obeys the force balance passes both only if its fixed wall lands between 0 and +0.91%.
- Superpipe: the source states ± with no level, so the figure is doubled (2.2% on lambda). Rows 18f and 21f (±5.5%) separate models poorly, and their independent evidence lies on the low side only.
- Open channel at Re_tau 3009 and 6010: 0.3% is probably too tight, because independent simulations at lower Re_tau differ from this source by 0.5 to 1.2%.
- 25 centres have no second route and 13 more are checked only indirectly; they stand on the transcription alone and are marked so. The open channel centre at Re_tau 994 and the supersonic channel centres are themselves profile integrals.
- Curved channel: one-dimensional in r, with no Dean cells. The reference averages over them, so a miss may come from the missing cells as well as from the rule.
- Wilcox's roughness condition is stated up to k_s+ of about 400; the Nikuradse rows go to about 3000. A result of that condition there is an extrapolation.
- F7: calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known. A pass means inside the scatter of measured spreading rates, not accuracy and not prediction. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the jet averaging window were not set blind. The similarity forms drop terms that the measured flows keep.
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: S-A (with f_t2), k-omega 2006, SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 1b3588b4dff81c6c0ee14e4fe675b2aa0bfe8cf6224dc18c8c1d4c7681cdf712; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Solver checks 1 and 2 of SPEC section 8 (wall-bounded 1-D)

| flow | column | laminar exact solution | manufactured solution |
|---|---|---|---|
| channel | principle-c1 (version 1) | pass (validation/turbmom_b1d_v1_check.log) | pass (validation/turbmom_b1d_v1_check.log) |
| pipe | principle-c1 (version 1) | pass (validation/turbmom_b1d_v1_check.log) | pass (validation/turbmom_b1d_v1_check.log) |
| open_channel | principle-c1 (version 1) | pass (validation/turbmom_b1d_v1_check.log) | pass (validation/turbmom_b1d_v1_check.log) |
| annulus_axial | principle-c1 (version 1) | pass (validation/turbmom_b1d_v1_check.log) | pass (validation/turbmom_b1d_v1_check.log) |
| couette | principle-c1 (version 1) | pass (validation/turbmom_b1d_v1_check.log) | pass (validation/turbmom_b1d_v1_check.log) |
| couette_poiseuille | principle-c1 (version 1) | pass (validation/turbmom_b1d_v1_check.log) | pass (validation/turbmom_b1d_v1_check.log) |
| rotating_channel | principle-c1 (version 1) | pass (validation/turbmom_b1d_v1_check.log) | pass (validation/turbmom_b1d_v1_check.log) |
| rotating_pipe | principle-c1 (version 1) | pass (validation/turbmom_b1d_v1_check.log) | pass (validation/turbmom_b1d_v1_check.log) |
| curved_channel | principle-c1 (version 1) | pass (validation/turbmom_b1d_v1_check.log) | pass (validation/turbmom_b1d_v1_check.log) |
| injection_suction | principle-c1 (version 1) | not done (no log) | not done (no log) |
| rough_wall | principle-c1 (version 1) | not done (no log) | not done (no log) |
| rough_wall_transitional | principle-c1 (version 1) | not done (no log) | not done (no log) |
| compressible_channel | principle-c1 (version 1) | pass (validation/turbmom_b1d_v1_check.log) | pass (validation/turbmom_b1d_v1_check.log) |
| compressible_pipe | principle-c1 (version 1) | pass (validation/turbmom_b1d_v1_check.log) | pass (validation/turbmom_b1d_v1_check.log) |
| plane_jet | principle-c1 (version 1) | pass (validation/turbmom_b1d_v1_check.log) | pass (validation/turbmom_b1d_v1_check.log) |
| round_jet | principle-c1 (version 1) | pass (validation/turbmom_b1d_v1_check.log) | pass (validation/turbmom_b1d_v1_check.log) |
| plane_wake | principle-c1 (version 1) | pass (validation/turbmom_b1d_v1_check.log) | pass (validation/turbmom_b1d_v1_check.log) |
| mixing_layer | principle-c1 (version 1) | pass (validation/turbmom_b1d_v1_check.log) | pass (validation/turbmom_b1d_v1_check.log) |
| sink_flow | principle-c1 (version 1) | pass (validation/turbmom_b1d_v1_check.log) | pass (validation/turbmom_b1d_v1_check.log) |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.plane_wake.
- 69 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- Bands set by the source against itself: cp_kkh.Retau_fixed.CP2 0.9%, cp_kkh.Retau_moving.CP2 8.4%, cp_kkh.Retau_moving.CP3 15.4%, cp_corenflos.Retau_fixed.poiseuille_type 3.9%, cp_corenflos.Retau_moving.poiseuille_type 5.6%, compressible_channel.Cf.CH3 2.3%. The two moving-wall rows catch large errors only.
- Couette-Poiseuille KKH CP2: its two walls are not independent tests. A rule that obeys the force balance passes both only if its fixed wall lands between 0 and +0.91%.
- Superpipe: the source states ± with no level, so the figure is doubled (2.2% on lambda). Rows 18f and 21f (±5.5%) separate models poorly, and their independent evidence lies on the low side only.
- Open channel at Re_tau 3009 and 6010: 0.3% is probably too tight, because independent simulations at lower Re_tau differ from this source by 0.5 to 1.2%.
- 25 centres have no second route and 13 more are checked only indirectly; they stand on the transcription alone and are marked so. The open channel centre at Re_tau 994 and the supersonic channel centres are themselves profile integrals.
- Curved channel: one-dimensional in r, with no Dean cells. The reference averages over them, so a miss may come from the missing cells as well as from the rule.
- Wilcox's roughness condition is stated up to k_s+ of about 400; the Nikuradse rows go to about 3000. A result of that condition there is an extrapolation.
- F7: calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known. A pass means inside the scatter of measured spreading rates, not accuracy and not prediction. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the jet averaging window were not set blind. The similarity forms drop terms that the measured flows keep.
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: S-A (with f_t2), k-omega 2006, SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 1b3588b4dff81c6c0ee14e4fe675b2aa0bfe8cf6224dc18c8c1d4c7681cdf712; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Scored rows: principle-c1 (version 1) (wall-bounded 1-D)

| row | centre | band w | status | value | start 1 / start 2 | signed error | marks | side values and profile errors |
|---|---|---|---|---|---|---|---|---|
| channel.Ub.Re186 | 15.711 | 0.85% | pass | 15.5819 | 15.5819 / 15.5819 | -0.82% | second route does not test the scored number | none given |
| channel.Ub.Re547 | 18.4008 | 0.95% | pass | 18.4306 | 18.4306 / 18.4306 | +0.16% | second route does not test the scored number | none given |
| channel.Ub.Re934 | 19.8271 | 0.94% | pass | 19.8015 | 19.8015 / 19.8015 | -0.13% | second route does not test the scored number | none given |
| channel.Ub.Re2004 | 21.7482 | 1.00% | pass | 21.7333 | 21.7333 / 21.7333 | -0.07% | second route does not test the scored number | none given |
| channel.Ub.Re4179 | 23.5234 | 0.79% | pass | 23.5782 | 23.5782 / 23.5782 | +0.23% | second route does not test the scored number | none given |
| pipe.Ub.Re496 | 17.1509 | 0.74% | pass | 17.1266 | 17.1266 / 17.1266 | -0.14% |  | none given |
| pipe.Ub.Re1132 | 19.4312 | 0.95% | pass | 19.315 | 19.315 / 19.315 | -0.60% |  | none given |
| pipe.Ub.Re1972 | 20.9178 | 1.60% | pass | 20.7431 | 20.7431 / 20.7431 | -0.84% |  | none given |
| pipe.Ub.Re3027 | 21.9668 | 1.87% | pass | 21.825 | 21.825 / 21.825 | -0.65% |  | none given |
| pipe.Ub.Re6008 | 23.7188 | 1.98% | pass | 23.5522 | 23.5522 / 23.5522 | -0.70% |  | none given |
| pipe.Ub.Re12055 | 25.3845 | 1.92% | pass | 25.2891 | 25.2891 / 25.2891 | -0.38% |  | none given |
| superpipe.lambda.4af | 0.019277 | 2.88% | pass | 0.0190232 | 0.0190232 / 0.0190232 | -1.32% |  | none given |
| superpipe.lambda.8f | 0.015255 | 3.11% | pass | 0.014986 | 0.014986 / 0.014986 | -1.76% |  | none given |
| superpipe.lambda.11f | 0.013223 | 3.96% | pass | 0.012809 | 0.012809 / 0.012809 | -3.13% |  | none given |
| superpipe.lambda.14f | 0.011283 | 3.88% | pass | 0.0109029 | 0.0109029 / 0.0109029 | -3.37% |  | none given |
| superpipe.lambda.18f | 0.0093998 | 5.49% | pass | 0.00898577 | 0.00898577 / 0.00898577 | -4.40% |  | none given |
| superpipe.lambda.21f | 0.0082588 | 5.50% | pass | 0.00792533 | 0.00792533 / 0.00792533 | -4.04% |  | none given |
| open_channel.Ub.Re181 | 15.774 | 0.52% | fail | 15.5382 | 15.5382 / 15.5382 | -1.50% |  | none given |
| open_channel.Ub.Re541 | 18.4988 | 1.17% | pass | 18.4133 | 18.4133 / 18.4133 | -0.46% |  | none given |
| open_channel.Ub.Re994 | 20.1114 | 0.95% | pass | 19.978 | 19.978 / 19.978 | -0.66% |  | none given |
| open_channel.Ub.Re1996 | 21.8711 | 0.86% | pass | 21.7379 | 21.7379 / 21.7379 | -0.61% |  | none given |
| open_channel.Ub.Re3009 | 22.7986 | 0.30% | pass | 22.759 | 22.759 / 22.759 | -0.17% |  | none given |
| open_channel.Ub.Re6010 | 24.6251 | 0.30% | fail | 24.5007 | 24.5007 / 24.5007 | -0.51% | near | none given |
| annulus_axial.Cf_i.alpha0.0244 | 0.0205 | 1.00% | fail | 0.0167031 | 0.0167031 / 0.0167031 | -18.52% | no second route | none given |
| annulus_axial.Cf_i.alpha0.0476 | 0.0152 | 1.00% | fail | 0.0136894 | 0.0136894 / 0.0136894 | -9.94% | no second route | none given |
| annulus_axial.Cf_i.alpha0.111 | 0.0112 | 1.00% | fail | 0.0113909 | 0.0113909 / 0.0113909 | +1.70% | near; no second route | none given |
| annulus_axial.Cf_i.alpha0.2 | 0.00988 | 1.00% | fail | 0.0103292 | 0.0103292 / 0.0103292 | +4.55% | no second route | none given |
| annulus_axial.Cf_i.alpha0.5 | 0.00875 | 1.00% | fail | 0.00919051 | 0.00919051 / 0.00919051 | +5.03% | no second route | none given |
| annulus_axial.Cf_i.alpha0.99 | 0.0083 | 1.69% | unconverged | — | — / — | — | no second route; main start 1: the iteration did not converge on 400 intervals; tried: held solve ruled unconverged (reports/turbmom_ops/judge/b1d_v1_held_rows.md); main start 2: the iteration did not converge on 400 intervals; tried: held solve ruled unconverged (reports/turbmom_ops/judge/b1d_v1_held_rows.md) | none given |
| annulus_axial.Cf_o.alpha0.0244 | 0.0069 | 1.00% | fail | 0.00779214 | 0.00779214 / 0.00779214 | +12.93% | no second route | none given |
| annulus_axial.Cf_o.alpha0.0476 | 0.00708 | 1.00% | fail | 0.00785661 | 0.00785661 / 0.00785661 | +10.97% | no second route | none given |
| annulus_axial.Cf_o.alpha0.111 | 0.00733 | 4.97% | fail | 0.00794207 | 0.00794207 / 0.00794207 | +8.35% | near; no second route | none given |
| annulus_axial.Cf_o.alpha0.2 | 0.00755 | 1.00% | fail | 0.00802749 | 0.00802749 / 0.00802749 | +6.32% | no second route | none given |
| annulus_axial.Cf_o.alpha0.5 | 0.00788 | 1.00% | fail | 0.00827997 | 0.00827997 / 0.00827997 | +5.08% | no second route | none given |
| annulus_axial.Cf_o.alpha0.99 | 0.00829 | 1.46% | unconverged | — | — / — | — | no second route; main start 1: the iteration did not converge on 400 intervals; tried: held solve ruled unconverged (reports/turbmom_ops/judge/b1d_v1_held_rows.md); main start 2: the iteration did not converge on 400 intervals; tried: held solve ruled unconverged (reports/turbmom_ops/judge/b1d_v1_held_rows.md) | none given |
| couette.Cf.Re170 | 0.00645593 | 1.00% | fail | 0.00627407 | 0.00627407 / 0.00627407 | -2.82% | second route does not test the scored number | none given |
| couette.Cf.Re258 | 0.00579705 | 1.00% | fail | 0.00561023 | 0.00561023 / 0.00561023 | -3.22% | second route does not test the scored number | none given |
| couette.Cf.Re509 | 0.0050274 | 1.00% | fail | 0.00475895 | 0.00475895 / 0.00475895 | -5.34% | second route does not test the scored number | none given |
| couette.Cf.Re989 | 0.00430179 | 1.00% | fail | 0.00406208 | 0.00406208 / 0.00406208 | -5.57% | second route does not test the scored number | none given |
| couette.Cf.Re1033 | 0.004228 | 1.00% | fail | 0.00401984 | 0.00401984 / 0.00401984 | -4.92% | second route does not test the scored number | none given |
| couette.Cf.Re1975 | 0.00357246 | 1.00% | fail | 0.00348598 | 0.00348598 / 0.00348598 | -2.42% | second route does not test the scored number | none given |
| cp_kkh.Retau_fixed.CP1 | 148 | 0.50% | pass | 147.898 | 147.898 / 147.898 | -0.07% |  | none given |
| cp_kkh.Retau_fixed.CP2 | 152 | 0.91% | pass | 151.522 | 151.522 / 151.522 | -0.31% |  | none given |
| cp_kkh.Retau_fixed.CP3 | 154 | 0.50% | fail | 152.268 | 152.268 / 152.268 | -1.12% |  | none given |
| cp_kkh.Retau_moving.CP1 | 79 | 0.50% | pass | 79.0527 | 79.0527 / 79.0527 | +0.07% |  | none given |
| cp_kkh.Retau_moving.CP2 | 49 | 8.43% | fail | 54.4807 | 54.4807 / 54.4807 | +11.19% | near | none given |
| cp_kkh.Retau_moving.CP3 | 17.7 | 15.44% | fail | 27.474 | 27.474 / 27.474 | +55.22% |  | none given |
| cp_corenflos.Retau_fixed.poiseuille_type | 143.55 | 3.92% | fail | 153.489 | 153.489 / 153.489 | +6.92% | near; no second route | none given |
| cp_corenflos.Retau_fixed.intermediate_type | 139.59 | 1.00% | unconverged | — | — / — | — | no second route; main start 1: the iteration did not converge on 25600 intervals; tried: 200 intervals: NoSolution: no root in the search range, 400 intervals: NoSolution: no root in the search range, 800 intervals: NoSolution: no root in the search range, 1600 intervals: NoSolution: no root in the search range, 3200 intervals: NoSolution: no root in the search range, 6400 intervals: NoSolution: no root in the search range, 12800 intervals: NoSolution: no root in the search range, 25600 intervals: NoSolution: no root in the search range; main start 2: the iteration did not converge on 25600 intervals; tried: 200 intervals: NoSolution: no root in the search range, 400 intervals: NoSolution: no root in the search range, 800 intervals: NoSolution: no root in the search range, 1600 intervals: NoSolution: no root in the search range, 3200 intervals: NoSolution: no root in the search range, 6400 intervals: NoSolution: no root in the search range, 12800 intervals: NoSolution: no root in the search range, 25600 intervals: NoSolution: no root in the search range | none given |
| cp_corenflos.Retau_moving.poiseuille_type | 82.17 | 5.63% | pass | 78.2397 | 78.2397 / 78.2397 | -4.78% | no second route | none given |
| cp_cpqs.Retau_fpg.C3000a | 281.38 | 0.50% | pass | 280.459 | 280.459 / 280.459 | -0.33% |  | none given |
| cp_cpqs.Retau_fpg.C6000a | 525.698 | 0.50% | fail | 522.967 | 522.967 / 522.967 | -0.52% | near | none given |
| cp_cpqs.Retau_fpg.C6000b | 532.099 | 0.50% | fail | 527.571 | 527.571 / 527.571 | -0.85% | near | none given |
| cp_cpqs.Retau_fpg.C12000a | 979.326 | 0.50% | unconverged | — | — / — | — | main start 1: the iteration did not converge on 25600 intervals; tried: 200 intervals: NoSolution: the residual changes sign only at a jump, 400 intervals: NoSolution: the residual changes sign only at a jump, 800 intervals: NoSolution: the residual changes sign only at a jump, 1600 intervals: NoSolution: the residual changes sign only at a jump, 3200 intervals: NoSolution: the residual changes sign only at a jump, 6400 intervals: NoSolution: the residual changes sign only at a jump, 12800 intervals: NoSolution: the residual changes sign only at a jump, 25600 intervals: NoSolution: the residual changes sign only at a jump; main start 2: the iteration did not converge on 25600 intervals; tried: 200 intervals: NoSolution: the residual changes sign only at a jump, 400 intervals: NoSolution: the residual changes sign only at a jump, 800 intervals: NoSolution: the residual changes sign only at a jump, 1600 intervals: NoSolution: the residual changes sign only at a jump, 3200 intervals: NoSolution: the residual changes sign only at a jump, 6400 intervals: NoSolution: the residual changes sign only at a jump, 12800 intervals: NoSolution: the residual changes sign only at a jump, 25600 intervals: NoSolution: the residual changes sign only at a jump | none given |
| cp_cpqs.Retau_fpg.C12000b | 997.605 | 0.50% | fail | 988.75 | 988.75 / 988.75 | -0.89% | near | none given |
| cp_cheng.Retau_top.Re4000 | 304 | 0.81% | fail | 299.424 | 299.424 / 299.424 | -1.51% | near; no second route | none given |
| cp_cheng.Retau_top.Re6000 | 433 | 0.50% | fail | 428.609 | 428.609 / 428.609 | -1.01% | no second route | none given |
| rotating_channel.Retau_unstable.Reb31600.Ro0.45 | 1445 | 0.50% | fail | 1504.1 | 1504.1 / 1504.1 | +4.09% |  | none given |
| rotating_channel.Retau_unstable.Reb31600.Ro0.9 | 988 | 0.50% | fail | 1504.11 | 1504.11 / 1504.11 | +52.24% |  | none given |
| rotating_channel.Retau_unstable.Reb31600.Ro1.2 | 670 | 0.50% | fail | 1504.12 | 1504.12 / 1504.12 | +124.49% |  | none given |
| rotating_channel.Retau_unstable.Reb30000.Ro1.5 | 462 | 0.50% | fail | 1435.97 | 1435.97 / 1435.97 | +210.82% |  | none given |
| rotating_channel.Retau_unstable.Reb30000.Ro2.1 | 318 | 0.50% | fail | 1435.98 | 1435.98 / 1435.98 | +351.57% |  | none given |
| rotating_channel.Retau_unstable.Reb30000.Ro2.7 | 302 | 0.50% | fail | 1435.98 | 1435.98 / 1435.98 | +375.49% |  | none given |
| rotating_channel.Retau_stable.Reb31600.Ro0.45 | 925 | 0.50% | fail | 1504.1 | 1504.1 / 1504.1 | +62.61% |  | none given |
| rotating_channel.Retau_stable.Reb31600.Ro0.9 | 613 | 0.50% | fail | 1504.11 | 1504.11 / 1504.11 | +145.37% |  | none given |
| rotating_channel.Retau_stable.Reb31600.Ro1.2 | 428 | 0.50% | fail | 1504.12 | 1504.12 / 1504.12 | +251.43% |  | none given |
| rotating_channel.Retau_stable.Reb30000.Ro1.5 | 363 | 0.50% | fail | 1435.97 | 1435.97 / 1435.97 | +295.58% |  | none given |
| rotating_channel.Retau_stable.Reb30000.Ro2.1 | 319 | 0.50% | fail | 1435.98 | 1435.98 / 1435.98 | +350.15% |  | none given |
| rotating_channel.Retau_stable.Reb30000.Ro2.7 | 300 | 0.50% | fail | 1435.98 | 1435.98 / 1435.98 | +378.66% |  | none given |
| rotating_pipe.lambda.Re0_3020.16.N0.25.case31 | 0.0143904 | 1.00% | fail | 0.0167951 | 0.0167951 / 0.0167951 | +16.71% |  | none given |
| rotating_pipe.lambda.Re0_3020.16.N0.5.case32 | 0.0121004 | 1.00% | fail | 0.0167951 | 0.0167951 / 0.0167951 | +38.80% |  | none given |
| rotating_pipe.lambda.Re0_3020.16.N1.case33 | 0.0093645 | 1.08% | fail | 0.0167952 | 0.0167952 / 0.0167952 | +79.35% |  | none given |
| rotating_pipe.lambda.Re0_3020.16.N2.case34 | 0.0064135 | 1.00% | fail | 0.0167952 | 0.0167952 / 0.0167952 | +161.87% |  | none given |
| rotating_pipe.lambda.Re0_3020.16.N4.case35 | 0.0052243 | 1.46% | fail | 0.0167953 | 0.0167953 / 0.0167953 | +221.48% |  | none given |
| curved_channel.Cf_convex.R10.Re87000 | 0.00309051 | 1.00% | fail | 0.00399722 | 0.00399722 / 0.00399722 | +29.34% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_convex.R20.Re87000 | 0.00327786 | 1.00% | fail | 0.00411516 | 0.00411516 / 0.00411516 | +25.54% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_convex.R3.Re87000 | 0.00246334 | 1.00% | fail | 0.00347357 | 0.00347357 / 0.00347357 | +41.01% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_convex.R40.5.Re87000 | 0.00347546 | 1.00% | fail | 0.00417586 | 0.00417586 / 0.00417586 | +20.15% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_convex.R6.Re87000 | 0.00291791 | 1.00% | fail | 0.00384363 | 0.00384363 / 0.00384363 | +31.73% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R10.Re87000 | 0.00540663 | 1.00% | fail | 0.00448554 | 0.00448554 / 0.00448554 | -17.04% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R20.Re87000 | 0.00523161 | 1.00% | fail | 0.00435916 | 0.00435916 / 0.00435916 | -16.68% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R3.Re87000 | 0.00532484 | 1.00% | fail | 0.0051142 | 0.0051142 / 0.0051142 | -3.96% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R40.5.Re87000 | 0.00499308 | 1.00% | fail | 0.00429633 | 0.00429633 / 0.00429633 | -13.95% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R6.Re87000 | 0.00542209 | 1.00% | fail | 0.00465876 | 0.00465876 / 0.00465876 | -14.08% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| injection.Cf_blown | 0.00629196 | 1.00% | not run | — | — / — | — | no answer given | none given |
| injection.Cf_suction | 0.012693 | 1.00% | not run | — | — / — | — | no answer given | none given |
| rough_pipe.lambda.rk15.logRe6.006 | 0.060256 | 2.00% | cannot run | — | — / — | — | single-code; main start 1: no defined form; main start 2: no defined form | none given |
| rough_pipe.lambda.rk30.6.logRe6.000 | 0.0456037 | 2.00% | cannot run | — | — / — | — | single-code; main start 1: no defined form; main start 2: no defined form | none given |
| rough_pipe.lambda.rk60.logRe5.962 | 0.0358922 | 2.00% | cannot run | — | — / — | — | single-code; main start 1: no defined form; main start 2: no defined form | none given |
| rough_pipe.lambda.rk126.logRe5.970 | 0.028119 | 2.00% | cannot run | — | — / — | — | single-code; main start 1: no defined form; main start 2: no defined form | none given |
| rough_pipe.lambda.rk252.logRe5.991 | 0.0235288 | 2.00% | cannot run | — | — / — | — | single-code; main start 1: no defined form; main start 2: no defined form | none given |
| rough_channel.dU.Retau750.kplus75 | 7.98606 | 0.799 U+ | cannot run | — | — / — | — | single-code; second route does not test the scored number; smooth start 1: no defined form; smooth start 2: no defined form; rough start 1: no defined form; rough start 2: no defined form | none given |
| rough_channel.dU.Retau1000.kplus100 | 8.89536 | 0.890 U+ | cannot run | — | — / — | — | single-code; second route does not test the scored number; smooth start 1: no defined form; smooth start 2: no defined form; rough start 1: no defined form; rough start 2: no defined form | none given |
| compressible_channel.Cf.CH15A | 0.00778651 | 1.00% | fail | 0.00840175 | 0.00840175 / 0.00840175 | +7.90% |  | none given |
| compressible_channel.Cf.CH15B | 0.00640477 | 1.00% | fail | 0.00649 | 0.00649 / 0.00649 | +1.33% | near | none given |
| compressible_channel.Cf.CH15C | 0.00534995 | 1.00% | pass | 0.00537327 | 0.00537327 / 0.00537327 | +0.44% |  | none given |
| compressible_channel.Cf.CH3 | 0.00700144 | 2.34% | fail | 0.00775488 | 0.00775488 / 0.00775488 | +10.76% |  | none given |
| compressible_pipe.Cf.P15A | 0.00873289 | 1.00% | fail | 0.00982146 | 0.00982146 / 0.00982146 | +12.47% |  | none given |
| compressible_pipe.Cf.P15B | 0.00737838 | 1.00% | pass | 0.007344 | 0.007344 / 0.007344 | -0.47% |  | none given |
| compressible_pipe.Cf.P15C | 0.00621274 | 1.00% | fail | 0.00600063 | 0.00600063 / 0.00600063 | -3.41% |  | none given |
| sink_flow.Re_theta.K1.5e-06 | 690 | 3.00% | fail | 626.199 | 626.199 / 626.199 | -9.25% | no second route; no ambient sequence: version 1 carries no transported quantity | none given |
| sink_flow.Re_theta.K2.5e-06 | 415 | 17.87% | pass | 399.215 | 399.215 / 399.215 | -3.80% | no second route; no ambient sequence: version 1 carries no transported quantity | none given |
| sink_flow.Re_theta.K2.75e-06 | 385 | 3.00% | fail | 367.762 | 367.762 / 367.762 | -4.48% | near; no second route; no ambient sequence: version 1 carries no transported quantity | none given |
| sink_flow.H.K1.5e-06 | 1.419 | 1.00% | fail | 1.52268 | 1.52268 / 1.52268 | +7.31% | no second route; no ambient sequence: version 1 carries no transported quantity | none given |
| sink_flow.H.K2.5e-06 | 1.53 | 1.32% | fail | 1.63121 | 1.63121 / 1.63121 | +6.61% | no second route; no ambient sequence: version 1 carries no transported quantity | none given |
| sink_flow.H.K2.75e-06 | 1.54 | 1.00% | fail | 1.65353 | 1.65353 / 1.65353 | +7.37% | no second route; no ambient sequence: version 1 carries no transported quantity | none given |
| free_shear.S.plane_jet | 0.105 | 22.07% | not run | — | — / — | — | fitted; no answer given | none given |
| free_shear.S.round_jet | 0.091 | 12.95% | not run | — | — / — | — | fitted; no answer given | none given |
| free_shear.S.plane_wake | 0.0812821 | 30.32% | not run | — | — / — | — | fitted; wide band; no answer given | none given |
| free_shear.S.mixing_r0 | 0.0839068 | 20.00% | not run | — | — / — | — | fitted; no answer given | none given |
| free_shear.S.mixing_r06 | 0.0838512 | 20.08% | not run | — | — / — | — | fitted; no answer given | none given |
| rough_channel.dU_trans.barros_p05.pt06 | 0.955 | 0.150 U+ | cannot run | — | — / — | — | single-code; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; the band (0.15) equals our own digitisation error (0.15); the half-height 12.5 mm behind Re_tau and k_s/delta is from the facility's description, not the paper; smooth start 1: no defined form; smooth start 2: no defined form; rough start 1: no defined form; rough start 2: no defined form | none given |
| rough_channel.dU_trans.barros_p15.pt26 | 1.738 | 0.150 U+ | cannot run | — | — / — | — | single-code; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; the band (0.15) equals our own digitisation error (0.15); the half-height 12.5 mm behind Re_tau and k_s/delta is from the facility's description, not the paper; smooth start 1: no defined form; smooth start 2: no defined form; rough start 1: no defined form; rough start 2: no defined form | none given |
| rough_channel.dU_trans.grit.Retau180.kplus15 | 2.12 | 0.300 U+ | cannot run | — | — / — | — | single-code; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; smooth start 1: no defined form; smooth start 2: no defined form; rough start 1: no defined form; rough start 2: no defined form | none given |
| rough_channel.dU_trans.graphite.Retau90.kplus15 | 3.43 | 0.300 U+ | cannot run | — | — / — | — | single-code; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; Re_tau 90: the row also tests the model's smooth channel near relaminarisation; k_s/delta = 0.22: outer-layer similarity doubtful; smooth start 1: no defined form; smooth start 2: no defined form; rough start 1: no defined form; rough start 2: no defined form | none given |
| rough_channel.dU_trans.grit.Retau240.kplus40 | 5.28 | 0.300 U+ | cannot run | — | — / — | — | single-code; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; k_s/delta = 0.14: outer-layer similarity doubtful; smooth start 1: no defined form; smooth start 2: no defined form; rough start 1: no defined form; rough start 2: no defined form | none given |
| rough_channel.dU_trans.graphite.Retau240.kplus40 | 5.93 | 0.300 U+ | cannot run | — | — / — | — | single-code; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; k_s/delta = 0.22: outer-layer similarity doubtful; smooth start 1: no defined form; smooth start 2: no defined form; rough start 1: no defined form; rough start 2: no defined form | none given |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.plane_wake.
- 69 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- Bands set by the source against itself: cp_kkh.Retau_fixed.CP2 0.9%, cp_kkh.Retau_moving.CP2 8.4%, cp_kkh.Retau_moving.CP3 15.4%, cp_corenflos.Retau_fixed.poiseuille_type 3.9%, cp_corenflos.Retau_moving.poiseuille_type 5.6%, compressible_channel.Cf.CH3 2.3%. The two moving-wall rows catch large errors only.
- Couette-Poiseuille KKH CP2: its two walls are not independent tests. A rule that obeys the force balance passes both only if its fixed wall lands between 0 and +0.91%.
- Superpipe: the source states ± with no level, so the figure is doubled (2.2% on lambda). Rows 18f and 21f (±5.5%) separate models poorly, and their independent evidence lies on the low side only.
- Open channel at Re_tau 3009 and 6010: 0.3% is probably too tight, because independent simulations at lower Re_tau differ from this source by 0.5 to 1.2%.
- 25 centres have no second route and 13 more are checked only indirectly; they stand on the transcription alone and are marked so. The open channel centre at Re_tau 994 and the supersonic channel centres are themselves profile integrals.
- Curved channel: one-dimensional in r, with no Dean cells. The reference averages over them, so a miss may come from the missing cells as well as from the rule.
- Wilcox's roughness condition is stated up to k_s+ of about 400; the Nikuradse rows go to about 3000. A result of that condition there is an extrapolation.
- F7: calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known. A pass means inside the scatter of measured spreading rates, not accuracy and not prediction. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the jet averaging window were not set blind. The similarity forms drop terms that the measured flows keep.
- Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: S-A (with f_t2), k-omega 2006, SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 1b3588b4dff81c6c0ee14e4fe675b2aa0bfe8cf6224dc18c8c1d4c7681cdf712; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Reported rows, never counted: principle-c1 (version 1) (wall-bounded 1-D)

| row | centre | band w | status | value | start 1 / start 2 | signed error | marks | side values and profile errors |
|---|---|---|---|---|---|---|---|---|
| cp_corenflos.Retau_fixed.couette_type.typcou4 | 114.84 | 1.00% | reported | 137.136 | 137.136 / 137.136 | +19.41% | no second route | none given |
| cp_corenflos.Retau_moving.couette_type.typcou4 | 114.84 | 1.00% | reported | 145.989 | 145.989 / 145.989 | +27.12% | no second route | none given |
| free_shear.S.round_wake | 0.473 | 43.55% | not run | — | — / — | — | wide band; no answer given | none given |
| free_shear.S.mixing_r09 | 0.123702 | none | not run | — | — / — | — | fitted; no answer given | none given |

- Not blind: our code had touched the data of 106 of the 108 wall-bounded rows before the benchmark existed, and every F7 and transitional row was seen. Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in favour of the reference models.
- Not comparable with scores from SU2 or from benchmark v7.
- Classes with no data here: heated, stratified, Ekman, oscillating, Taylor-Couette. Reported, never scored: round wake, mixing layer r = 0.9, homogeneous shear, strain and rotation, isotropic decay.
- Band wider than 25% of its centre (flagged): free_shear.S.round_wake.
- 69 of the 108 wall-bounded bands are the chosen floor, not a measured uncertainty.
- Results may be called converged 1-D scores on the wall-bounded 1-D rows.
- 25 centres have no second route and 13 more are checked only indirectly; they stand on the transcription alone and are marked so. The open channel centre at Re_tau 994 and the supersonic channel centres are themselves profile integrals.
- F7: calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known. A pass means inside the scatter of measured spreading rates, not accuracy and not prediction. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the jet averaging window were not set blind. The similarity forms drop terms that the measured flows keep.
- Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be reconciled before any count is compared across families.

Reference columns of SPEC section 7 absent: S-A (with f_t2), k-omega 2006, SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 1b3588b4dff81c6c0ee14e4fe675b2aa0bfe8cf6224dc18c8c1d4c7681cdf712; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

---

## Every grid's value

Grid values and labels (SPEC section 4):
- annulus_axial.Cf_i.alpha0.0244 [v1] main start 1: 200 0.016704366, 400 0.016703058, 800 0.016702731, 1600 0.01670265, 3200 0.016702629
- annulus_axial.Cf_i.alpha0.0244 [v1] main start 2: 200 0.016704366, 400 0.016703058, 800 0.016702731, 1600 0.01670265, 3200 0.016702629
- annulus_axial.Cf_i.alpha0.0476 [v1] main start 1: 200 0.013690694, 400 0.013689441, 800 0.013689128, 1600 0.013689049, 3200 0.01368903
- annulus_axial.Cf_i.alpha0.0476 [v1] main start 2: 200 0.013690694, 400 0.013689441, 800 0.013689128, 1600 0.013689049, 3200 0.01368903
- annulus_axial.Cf_i.alpha0.111 [v1] main start 1: 200 0.01139212, 400 0.011390878, 800 0.011390567, 1600 0.01139049, 3200 0.01139047
- annulus_axial.Cf_i.alpha0.111 [v1] main start 2: 200 0.01139212, 400 0.011390878, 800 0.011390567, 1600 0.01139049, 3200 0.01139047
- annulus_axial.Cf_i.alpha0.2 [v1] main start 1: 200 0.010330452, 400 0.010329203, 800 0.010328891, 1600 0.010328813, 3200 0.010328793
- annulus_axial.Cf_i.alpha0.2 [v1] main start 2: 200 0.010330452, 400 0.010329203, 800 0.010328891, 1600 0.010328813, 3200 0.010328793
- annulus_axial.Cf_i.alpha0.5 [v1] main start 1: 200 0.0091917604, 400 0.0091905053, 800 0.0091901915, 1600 0.0091901131, 3200 0.0091900935
- annulus_axial.Cf_i.alpha0.5 [v1] main start 2: 200 0.0091917604, 400 0.0091905053, 800 0.0091901915, 1600 0.0091901131, 3200 0.0091900935
- annulus_axial.Cf_i.alpha0.99 [v1] main start 1: 200 0.0086398249, 400 0.0086385568, 800 0.0086382398, 1600 0.0086381606, 3200 0.0086381408
- annulus_axial.Cf_i.alpha0.99 [v1] main start 2: 200 0.0086398249, 400 0.0086385568, 800 0.0086382398, 1600 0.0086381606, 3200 0.0086381408
- annulus_axial.Cf_o.alpha0.0244 [v1] main start 1: 200 0.0077936503, 400 0.0077921419, 800 0.0077917649, 1600 0.0077916707, 3200 0.0077916471
- annulus_axial.Cf_o.alpha0.0244 [v1] main start 2: 200 0.0077936503, 400 0.0077921419, 800 0.0077917649, 1600 0.0077916707, 3200 0.0077916471
- annulus_axial.Cf_o.alpha0.0476 [v1] main start 1: 200 0.0078581197, 400 0.0078566083, 800 0.0078562305, 1600 0.0078561361, 3200 0.0078561125
- annulus_axial.Cf_o.alpha0.0476 [v1] main start 2: 200 0.0078581197, 400 0.0078566083, 800 0.0078562305, 1600 0.0078561361, 3200 0.0078561125
- annulus_axial.Cf_o.alpha0.111 [v1] main start 1: 200 0.0079435269, 400 0.0079420677, 800 0.007941703, 1600 0.0079416118, 3200 0.007941589
- annulus_axial.Cf_o.alpha0.111 [v1] main start 2: 200 0.0079435269, 400 0.0079420677, 800 0.007941703, 1600 0.0079416118, 3200 0.007941589
- annulus_axial.Cf_o.alpha0.2 [v1] main start 1: 200 0.0080288829, 400 0.0080274852, 800 0.0080271358, 1600 0.0080270485, 3200 0.0080270267
- annulus_axial.Cf_o.alpha0.2 [v1] main start 2: 200 0.0080288829, 400 0.0080274852, 800 0.0080271358, 1600 0.0080270485, 3200 0.0080270267
- annulus_axial.Cf_o.alpha0.5 [v1] main start 1: 200 0.0082812791, 400 0.0082799698, 800 0.0082796426, 1600 0.0082795608, 3200 0.0082795403
- annulus_axial.Cf_o.alpha0.5 [v1] main start 2: 200 0.0082812791, 400 0.0082799698, 800 0.0082796426, 1600 0.0082795608, 3200 0.0082795403
- annulus_axial.Cf_o.alpha0.99 [v1] main start 1: 200 0.0086268842, 400 0.0086256153, 800 0.0086252981, 1600 0.0086252189, 3200 0.008625199
- annulus_axial.Cf_o.alpha0.99 [v1] main start 2: 200 0.0086268842, 400 0.0086256153, 800 0.0086252981, 1600 0.0086252189, 3200 0.008625199
- channel.Ub.Re186 [v1] main start 1: 200 15.581553, 400 15.58191, 800 15.581999, 1600 15.582022, 3200 15.582027
- channel.Ub.Re186 [v1] main start 2: 200 15.581553, 400 15.58191, 800 15.581999, 1600 15.582022, 3200 15.582027
- channel.Ub.Re2004 [v1] main start 1: 200 21.732552, 400 21.733258, 800 21.733434, 1600 21.733478, 3200 21.733489
- channel.Ub.Re2004 [v1] main start 2: 200 21.732552, 400 21.733258, 800 21.733434, 1600 21.733478, 3200 21.733489
- channel.Ub.Re4179 [v1] main start 1: 200 23.577439, 400 23.578228, 800 23.578425, 1600 23.578475, 3200 23.578487
- channel.Ub.Re4179 [v1] main start 2: 200 23.577439, 400 23.578228, 800 23.578425, 1600 23.578475, 3200 23.578487
- channel.Ub.Re547 [v1] main start 1: 200 18.430035, 400 18.430576, 800 18.430711, 1600 18.430745, 3200 18.430753
- channel.Ub.Re547 [v1] main start 2: 200 18.430035, 400 18.430576, 800 18.430711, 1600 18.430745, 3200 18.430753
- channel.Ub.Re934 [v1] main start 1: 200 19.800866, 400 19.801479, 800 19.801632, 1600 19.80167, 3200 19.80168
- channel.Ub.Re934 [v1] main start 2: 200 19.800866, 400 19.801479, 800 19.801632, 1600 19.80167, 3200 19.80168
- compressible_channel.Cf.CH15A [v1] main start 1: 200 0.0084020365, 400 0.0084017515, 800 0.0084016803, 1600 0.0084016625, 3200 0.0084016581
- compressible_channel.Cf.CH15A [v1] main start 2: 200 0.0084020365, 400 0.0084017515, 800 0.0084016803, 1600 0.0084016625, 3200 0.0084016581
- compressible_channel.Cf.CH15B [v1] main start 1: 200 0.0064902397, 400 0.0064899959, 800 0.0064899349, 1600 0.0064899197, 3200 0.0064899159
- compressible_channel.Cf.CH15B [v1] main start 2: 200 0.0064902397, 400 0.0064899959, 800 0.0064899349, 1600 0.0064899197, 3200 0.0064899159
- compressible_channel.Cf.CH15C [v1] main start 1: 200 0.0053734825, 400 0.0053732738, 800 0.0053732217, 1600 0.0053732086, 3200 0.0053732054
- compressible_channel.Cf.CH15C [v1] main start 2: 200 0.0053734825, 400 0.0053732738, 800 0.0053732217, 1600 0.0053732086, 3200 0.0053732054
- compressible_channel.Cf.CH3 [v1] main start 1: 200 0.0077550241, 400 0.0077548757, 800 0.0077548386, 1600 0.0077548293, 3200 0.007754827
- compressible_channel.Cf.CH3 [v1] main start 2: 200 0.0077550241, 400 0.0077548757, 800 0.0077548386, 1600 0.0077548293, 3200 0.007754827
- compressible_pipe.Cf.P15A [v1] main start 1: 200 0.0098218368, 400 0.0098214604, 800 0.0098213663, 1600 0.0098213428, 3200 0.0098213369
- compressible_pipe.Cf.P15A [v1] main start 2: 200 0.0098218368, 400 0.0098214604, 800 0.0098213663, 1600 0.0098213428, 3200 0.0098213369
- compressible_pipe.Cf.P15B [v1] main start 1: 200 0.0073442943, 400 0.0073440005, 800 0.007343927, 1600 0.0073439086, 3200 0.007343904
- compressible_pipe.Cf.P15B [v1] main start 2: 200 0.0073442943, 400 0.0073440005, 800 0.007343927, 1600 0.0073439086, 3200 0.007343904
- compressible_pipe.Cf.P15C [v1] main start 1: 200 0.0060008702, 400 0.0060006282, 800 0.0060005677, 1600 0.0060005526, 3200 0.0060005488
- compressible_pipe.Cf.P15C [v1] main start 2: 200 0.0060008702, 400 0.0060006282, 800 0.0060005677, 1600 0.0060005526, 3200 0.0060005488
- couette.Cf.Re1033 [v1] main start 1: 200 0.0040200445, 400 0.0040198432, 800 0.0040197928, 1600 0.0040197803, 3200 0.0040197771
- couette.Cf.Re1033 [v1] main start 2: 200 0.0040200445, 400 0.0040198432, 800 0.0040197928, 1600 0.0040197803, 3200 0.0040197771
- couette.Cf.Re170 [v1] main start 1: 200 0.0062743117, 400 0.0062740658, 800 0.0062740043, 1600 0.0062739889, 3200 0.0062739851
- couette.Cf.Re170 [v1] main start 2: 200 0.0062743117, 400 0.0062740658, 800 0.0062740043, 1600 0.0062739889, 3200 0.0062739851
- couette.Cf.Re1975 [v1] main start 1: 200 0.0034861677, 400 0.0034859828, 800 0.0034859366, 1600 0.003485925, 3200 0.0034859222
- couette.Cf.Re1975 [v1] main start 2: 200 0.0034861677, 400 0.0034859828, 800 0.0034859366, 1600 0.003485925, 3200 0.0034859222
- couette.Cf.Re258 [v1] main start 1: 200 0.005610474, 400 0.005610234, 800 0.005610174, 1600 0.005610159, 3200 0.0056101553
- couette.Cf.Re258 [v1] main start 2: 200 0.005610474, 400 0.005610234, 800 0.005610174, 1600 0.005610159, 3200 0.0056101553
- couette.Cf.Re509 [v1] main start 1: 200 0.0047591746, 400 0.0047589527, 800 0.0047588973, 1600 0.0047588834, 3200 0.00475888
- couette.Cf.Re509 [v1] main start 2: 200 0.0047591746, 400 0.0047589527, 800 0.0047588973, 1600 0.0047588834, 3200 0.00475888
- couette.Cf.Re989 [v1] main start 1: 200 0.0040622826, 400 0.0040620805, 800 0.00406203, 1600 0.0040620174, 3200 0.0040620142
- couette.Cf.Re989 [v1] main start 2: 200 0.0040622826, 400 0.0040620805, 800 0.00406203, 1600 0.0040620174, 3200 0.0040620142
- cp_cheng.Retau_top.Re4000 [v1] main start 1: 200 299.43135, 400 299.42377, 800 299.42188, 1600 299.4214, 3200 299.42128
- cp_cheng.Retau_top.Re4000 [v1] main start 2: 200 299.43135, 400 299.42377, 800 299.42188, 1600 299.4214, 3200 299.42128
- cp_cheng.Retau_top.Re6000 [v1] main start 1: 200 428.62067, 400 428.60931, 800 428.60646, 1600 428.60575, 3200 428.60558
- cp_cheng.Retau_top.Re6000 [v1] main start 2: 200 428.62067, 400 428.60931, 800 428.60646, 1600 428.60575, 3200 428.60558
- cp_corenflos.Retau_fixed.couette_type.typcou4 [v1] main start 1: 200 137.14269, 400 137.13557, 800 137.13379, 1600 137.13335, 3200 137.13324
- cp_corenflos.Retau_fixed.couette_type.typcou4 [v1] main start 2: 200 137.14269, 400 137.13557, 800 137.13379, 1600 137.13335, 3200 137.13324
- cp_corenflos.Retau_fixed.intermediate_type [v1] main start 1: 200 failed, 400 failed, 800 failed, 1600 failed, 3200 failed, 6400 failed, 12800 failed, 25600 failed
  - failed: 200 intervals: NoSolution: no root in the search range
  - failed: 400 intervals: NoSolution: no root in the search range
  - failed: 800 intervals: NoSolution: no root in the search range
  - failed: 1600 intervals: NoSolution: no root in the search range
  - failed: 3200 intervals: NoSolution: no root in the search range
  - failed: 6400 intervals: NoSolution: no root in the search range
  - failed: 12800 intervals: NoSolution: no root in the search range
  - failed: 25600 intervals: NoSolution: no root in the search range
- cp_corenflos.Retau_fixed.intermediate_type [v1] main start 2: 200 failed, 400 failed, 800 failed, 1600 failed, 3200 failed, 6400 failed, 12800 failed, 25600 failed
  - failed: 200 intervals: NoSolution: no root in the search range
  - failed: 400 intervals: NoSolution: no root in the search range
  - failed: 800 intervals: NoSolution: no root in the search range
  - failed: 1600 intervals: NoSolution: no root in the search range
  - failed: 3200 intervals: NoSolution: no root in the search range
  - failed: 6400 intervals: NoSolution: no root in the search range
  - failed: 12800 intervals: NoSolution: no root in the search range
  - failed: 25600 intervals: NoSolution: no root in the search range
- cp_corenflos.Retau_fixed.poiseuille_type [v1] main start 1: 200 153.50139, 400 153.48875, 800 153.48559, 1600 153.4848, 3200 153.48461
- cp_corenflos.Retau_fixed.poiseuille_type [v1] main start 2: 200 153.50139, 400 153.48875, 800 153.48559, 1600 153.4848, 3200 153.48461
- cp_corenflos.Retau_moving.couette_type.typcou4 [v1] main start 1: 200 145.99686, 400 145.98881, 800 145.98679, 1600 145.98629, 3200 145.98616
- cp_corenflos.Retau_moving.couette_type.typcou4 [v1] main start 2: 200 145.99686, 400 145.98881, 800 145.98679, 1600 145.98629, 3200 145.98616
- cp_corenflos.Retau_moving.poiseuille_type [v1] main start 1: 200 78.243216, 400 78.239684, 800 78.238802, 1600 78.238581, 3200 78.238526
- cp_corenflos.Retau_moving.poiseuille_type [v1] main start 2: 200 78.243216, 400 78.239684, 800 78.238802, 1600 78.238581, 3200 78.238526
- cp_cpqs.Retau_fpg.C12000a [v1] main start 1: 200 failed, 400 failed, 800 failed, 1600 failed, 3200 failed, 6400 failed, 12800 failed, 25600 failed
  - failed: 200 intervals: NoSolution: the residual changes sign only at a jump
  - failed: 400 intervals: NoSolution: the residual changes sign only at a jump
  - failed: 800 intervals: NoSolution: the residual changes sign only at a jump
  - failed: 1600 intervals: NoSolution: the residual changes sign only at a jump
  - failed: 3200 intervals: NoSolution: the residual changes sign only at a jump
  - failed: 6400 intervals: NoSolution: the residual changes sign only at a jump
  - failed: 12800 intervals: NoSolution: the residual changes sign only at a jump
  - failed: 25600 intervals: NoSolution: the residual changes sign only at a jump
- cp_cpqs.Retau_fpg.C12000a [v1] main start 2: 200 failed, 400 failed, 800 failed, 1600 failed, 3200 failed, 6400 failed, 12800 failed, 25600 failed
  - failed: 200 intervals: NoSolution: the residual changes sign only at a jump
  - failed: 400 intervals: NoSolution: the residual changes sign only at a jump
  - failed: 800 intervals: NoSolution: the residual changes sign only at a jump
  - failed: 1600 intervals: NoSolution: the residual changes sign only at a jump
  - failed: 3200 intervals: NoSolution: the residual changes sign only at a jump
  - failed: 6400 intervals: NoSolution: the residual changes sign only at a jump
  - failed: 12800 intervals: NoSolution: the residual changes sign only at a jump
  - failed: 25600 intervals: NoSolution: the residual changes sign only at a jump
- cp_cpqs.Retau_fpg.C12000b [v1] main start 1: 200 988.79256, 400 988.74968, 800 988.73898, 1600 988.73631, 3200 988.73564
- cp_cpqs.Retau_fpg.C12000b [v1] main start 2: 200 988.79256, 400 988.74968, 800 988.73898, 1600 988.73631, 3200 988.73564
- cp_cpqs.Retau_fpg.C3000a [v1] main start 1: 200 280.48543, 400 280.4588, 800 280.45217, 1600 280.45051, 3200 280.4501
- cp_cpqs.Retau_fpg.C3000a [v1] main start 2: 200 280.48543, 400 280.4588, 800 280.45217, 1600 280.45051, 3200 280.4501
- cp_cpqs.Retau_fpg.C6000a [v1] main start 1: 200 523.01272, 400 522.96662, 800 522.95515, 1600 522.95229, 3200 522.95158
- cp_cpqs.Retau_fpg.C6000a [v1] main start 2: 200 523.01272, 400 522.96662, 800 522.95515, 1600 522.95229, 3200 522.95158
- cp_cpqs.Retau_fpg.C6000b [v1] main start 1: 200 527.59952, 400 527.57118, 800 527.56411, 1600 527.56234, 3200 527.5619
- cp_cpqs.Retau_fpg.C6000b [v1] main start 2: 200 527.59952, 400 527.57118, 800 527.56411, 1600 527.56234, 3200 527.5619
- cp_kkh.Retau_fixed.CP1 [v1] main start 1: 200 147.90129, 400 147.89816, 800 147.89738, 1600 147.89719, 3200 147.89714
- cp_kkh.Retau_fixed.CP1 [v1] main start 2: 200 147.90129, 400 147.89816, 800 147.89738, 1600 147.89719, 3200 147.89714
- cp_kkh.Retau_fixed.CP2 [v1] main start 1: 200 151.52443, 400 151.52152, 800 151.52079, 1600 151.5206, 3200 151.52056
- cp_kkh.Retau_fixed.CP2 [v1] main start 2: 200 151.52443, 400 151.52152, 800 151.52079, 1600 151.5206, 3200 151.52056
- cp_kkh.Retau_fixed.CP3 [v1] main start 1: 200 152.27437, 400 152.26832, 800 152.26681, 1600 152.26643, 3200 152.26634
- cp_kkh.Retau_fixed.CP3 [v1] main start 2: 200 152.27437, 400 152.26832, 800 152.26681, 1600 152.26643, 3200 152.26634
- cp_kkh.Retau_moving.CP1 [v1] main start 1: 200 79.046876, 400 79.052725, 800 79.054187, 1600 79.054553, 3200 79.054644
- cp_kkh.Retau_moving.CP1 [v1] main start 2: 200 79.046876, 400 79.052725, 800 79.054187, 1600 79.054553, 3200 79.054644
- cp_kkh.Retau_moving.CP2 [v1] main start 1: 200 54.472545, 400 54.480658, 800 54.482686, 1600 54.483193, 3200 54.483319
- cp_kkh.Retau_moving.CP2 [v1] main start 2: 200 54.472545, 400 54.480658, 800 54.482686, 1600 54.483193, 3200 54.483319
- cp_kkh.Retau_moving.CP3 [v1] main start 1: 200 27.432052, 400 27.465598, 800 27.473971, 1600 27.476063, 3200 27.476586
- cp_kkh.Retau_moving.CP3 [v1] main start 2: 200 27.432052, 400 27.465598, 800 27.473971, 1600 27.476063, 3200 27.476586
- curved_channel.Cf_concave.R10.Re87000 [v1] main start 1: 200 0.0044867102, 400 0.0044855446, 800 0.0044852533, 1600 0.0044851804, 3200 0.0044851622
- curved_channel.Cf_concave.R10.Re87000 [v1] main start 2: 200 0.0044867102, 400 0.0044855446, 800 0.0044852533, 1600 0.0044851804, 3200 0.0044851622
- curved_channel.Cf_concave.R10.Re87000 [v1] with the plain gap mean as u_b (not scored): 0.0044883568
- curved_channel.Cf_concave.R20.Re87000 [v1] main start 1: 200 0.0043602342, 400 0.0043591637, 800 0.0043588961, 1600 0.0043588292, 3200 0.0043588125
- curved_channel.Cf_concave.R20.Re87000 [v1] main start 2: 200 0.0043602342, 400 0.0043591637, 800 0.0043588961, 1600 0.0043588292, 3200 0.0043588125
- curved_channel.Cf_concave.R20.Re87000 [v1] with the plain gap mean as u_b (not scored): 0.0043598423
- curved_channel.Cf_concave.R3.Re87000 [v1] main start 1: 200 0.005115979, 400 0.0051142028, 800 0.005113759, 1600 0.0051136481, 3200 0.0051136203
- curved_channel.Cf_concave.R3.Re87000 [v1] main start 2: 200 0.005115979, 400 0.0051142028, 800 0.005113759, 1600 0.0051136481, 3200 0.0051136203
- curved_channel.Cf_concave.R3.Re87000 [v1] with the plain gap mean as u_b (not scored): 0.005152627
- curved_channel.Cf_concave.R40.5.Re87000 [v1] main start 1: 200 0.0042973583, 400 0.0042963303, 800 0.0042960734, 1600 0.0042960092, 3200 0.0042959931
- curved_channel.Cf_concave.R40.5.Re87000 [v1] main start 2: 200 0.0042973583, 400 0.0042963303, 800 0.0042960734, 1600 0.0042960092, 3200 0.0042959931
- curved_channel.Cf_concave.R40.5.Re87000 [v1] with the plain gap mean as u_b (not scored): 0.0042964931
- curved_channel.Cf_concave.R6.Re87000 [v1] main start 1: 200 0.0046600728, 400 0.0046587579, 800 0.0046584292, 1600 0.0046583471, 3200 0.0046583266
- curved_channel.Cf_concave.R6.Re87000 [v1] main start 2: 200 0.0046600728, 400 0.0046587579, 800 0.0046584292, 1600 0.0046583471, 3200 0.0046583266
- curved_channel.Cf_concave.R6.Re87000 [v1] with the plain gap mean as u_b (not scored): 0.0046669925
- curved_channel.Cf_convex.R10.Re87000 [v1] main start 1: 200 0.0039980556, 400 0.0039972172, 800 0.0039970077, 1600 0.0039969553, 3200 0.0039969422
- curved_channel.Cf_convex.R10.Re87000 [v1] main start 2: 200 0.0039980556, 400 0.0039972172, 800 0.0039970077, 1600 0.0039969553, 3200 0.0039969422
- curved_channel.Cf_convex.R10.Re87000 [v1] with the plain gap mean as u_b (not scored): 0.0039997145
- curved_channel.Cf_convex.R20.Re87000 [v1] main start 1: 200 0.0041160699, 400 0.0041151627, 800 0.004114936, 1600 0.0041148793, 3200 0.0041148652
- curved_channel.Cf_convex.R20.Re87000 [v1] main start 2: 200 0.0041160699, 400 0.0041151627, 800 0.004114936, 1600 0.0041148793, 3200 0.0041148652
- curved_channel.Cf_convex.R20.Re87000 [v1] with the plain gap mean as u_b (not scored): 0.0041158023
- curved_channel.Cf_convex.R3.Re87000 [v1] main start 1: 200 0.0034742051, 400 0.0034735727, 800 0.0034734146, 1600 0.0034733751, 3200 0.0034733652
- curved_channel.Cf_convex.R3.Re87000 [v1] main start 2: 200 0.0034742051, 400 0.0034735727, 800 0.0034734146, 1600 0.0034733751, 3200 0.0034733652
- curved_channel.Cf_convex.R3.Re87000 [v1] with the plain gap mean as u_b (not scored): 0.0034993642
- curved_channel.Cf_convex.R40.5.Re87000 [v1] main start 1: 200 0.0041768036, 400 0.0041758565, 800 0.0041756197, 1600 0.0041755605, 3200 0.0041755457
- curved_channel.Cf_convex.R40.5.Re87000 [v1] main start 2: 200 0.0041768036, 400 0.0041758565, 800 0.0041756197, 1600 0.0041755605, 3200 0.0041755457
- curved_channel.Cf_convex.R40.5.Re87000 [v1] with the plain gap mean as u_b (not scored): 0.0041760145
- curved_channel.Cf_convex.R6.Re87000 [v1] main start 1: 200 0.003844394, 400 0.00384363, 800 0.003843439, 1600 0.0038433913, 3200 0.0038433793
- curved_channel.Cf_convex.R6.Re87000 [v1] main start 2: 200 0.003844394, 400 0.00384363, 800 0.003843439, 1600 0.0038433913, 3200 0.0038433793
- curved_channel.Cf_convex.R6.Re87000 [v1] with the plain gap mean as u_b (not scored): 0.0038503842
- open_channel.Ub.Re181 [v1] main start 1: 200 15.53786, 400 15.538162, 800 15.538237, 1600 15.538256, 3200 15.538261
- open_channel.Ub.Re181 [v1] main start 2: 200 15.53786, 400 15.538162, 800 15.538237, 1600 15.538256, 3200 15.538261
- open_channel.Ub.Re1996 [v1] main start 1: 200 21.737276, 400 21.737912, 800 21.738071, 1600 21.738111, 3200 21.73812
- open_channel.Ub.Re1996 [v1] main start 2: 200 21.737276, 400 21.737912, 800 21.738071, 1600 21.738111, 3200 21.73812
- open_channel.Ub.Re3009 [v1] main start 1: 200 22.758279, 400 22.758958, 800 22.759128, 1600 22.75917, 3200 22.759181
- open_channel.Ub.Re3009 [v1] main start 2: 200 22.758279, 400 22.758958, 800 22.759128, 1600 22.75917, 3200 22.759181
- open_channel.Ub.Re541 [v1] main start 1: 200 18.412828, 400 18.413304, 800 18.413422, 1600 18.413452, 3200 18.413459
- open_channel.Ub.Re541 [v1] main start 2: 200 18.412828, 400 18.413304, 800 18.413422, 1600 18.413452, 3200 18.413459
- open_channel.Ub.Re6010 [v1] main start 1: 200 24.499975, 400 24.500731, 800 24.50092, 1600 24.500967, 3200 24.500979
- open_channel.Ub.Re6010 [v1] main start 2: 200 24.499975, 400 24.500731, 800 24.50092, 1600 24.500967, 3200 24.500979
- open_channel.Ub.Re994 [v1] main start 1: 200 19.977404, 400 19.977959, 800 19.978097, 1600 19.978132, 3200 19.978141
- open_channel.Ub.Re994 [v1] main start 2: 200 19.977404, 400 19.977959, 800 19.978097, 1600 19.978132, 3200 19.978141
- pipe.Ub.Re1132 [v1] main start 1: 200 19.314423, 400 19.314984, 800 19.315124, 1600 19.315159, 3200 19.315168
- pipe.Ub.Re1132 [v1] main start 2: 200 19.314423, 400 19.314984, 800 19.315124, 1600 19.315159, 3200 19.315168
- pipe.Ub.Re12055 [v1] main start 1: 200 25.288229, 400 25.289053, 800 25.289259, 1600 25.289311, 3200 25.289324
- pipe.Ub.Re12055 [v1] main start 2: 200 25.288229, 400 25.289053, 800 25.289259, 1600 25.289311, 3200 25.289324
- pipe.Ub.Re1972 [v1] main start 1: 200 20.742427, 400 20.743057, 800 20.743214, 1600 20.743254, 3200 20.743264
- pipe.Ub.Re1972 [v1] main start 2: 200 20.742427, 400 20.743057, 800 20.743214, 1600 20.743254, 3200 20.743264
- pipe.Ub.Re3027 [v1] main start 1: 200 21.824311, 400 21.824988, 800 21.825158, 1600 21.8252, 3200 21.825211
- pipe.Ub.Re3027 [v1] main start 2: 200 21.824311, 400 21.824988, 800 21.825158, 1600 21.8252, 3200 21.825211
- pipe.Ub.Re496 [v1] main start 1: 200 17.126182, 400 17.126628, 800 17.126739, 1600 17.126767, 3200 17.126774
- pipe.Ub.Re496 [v1] main start 2: 200 17.126182, 400 17.126628, 800 17.126739, 1600 17.126767, 3200 17.126774
- pipe.Ub.Re6008 [v1] main start 1: 200 23.551491, 400 23.552244, 800 23.552432, 1600 23.552479, 3200 23.552491
- pipe.Ub.Re6008 [v1] main start 2: 200 23.551491, 400 23.552244, 800 23.552432, 1600 23.552479, 3200 23.552491
- rotating_channel.Retau_stable.Reb30000.Ro1.5 [v1] main start 1: 200 1436.077, 400 1435.971, 800 1435.9445, 1600 1435.9379, 3200 1435.9363
- rotating_channel.Retau_stable.Reb30000.Ro1.5 [v1] main start 2: 200 1436.077, 400 1435.971, 800 1435.9445, 1600 1435.9379, 3200 1435.9363
- rotating_channel.Retau_stable.Reb30000.Ro2.1 [v1] main start 1: 200 1436.1043, 400 1435.9778, 800 1435.9462, 1600 1435.9383, 3200 1435.9364
- rotating_channel.Retau_stable.Reb30000.Ro2.1 [v1] main start 2: 200 1436.1043, 400 1435.9778, 800 1435.9462, 1600 1435.9383, 3200 1435.9364
- rotating_channel.Retau_stable.Reb30000.Ro2.7 [v1] main start 1: 200 1436.1104, 400 1435.9794, 800 1435.9466, 1600 1435.9384, 3200 1435.9364
- rotating_channel.Retau_stable.Reb30000.Ro2.7 [v1] main start 2: 200 1436.1104, 400 1435.9794, 800 1435.9466, 1600 1435.9384, 3200 1435.9364
- rotating_channel.Retau_stable.Reb31600.Ro0.45 [v1] main start 1: 200 1504.1529, 400 1504.1017, 800 1504.0889, 1600 1504.0857, 3200 1504.0849
- rotating_channel.Retau_stable.Reb31600.Ro0.45 [v1] main start 2: 200 1504.1529, 400 1504.1017, 800 1504.0889, 1600 1504.0857, 3200 1504.0849
- rotating_channel.Retau_stable.Reb31600.Ro0.9 [v1] main start 1: 200 1504.1777, 400 1504.1079, 800 1504.0905, 1600 1504.0861, 3200 1504.085
- rotating_channel.Retau_stable.Reb31600.Ro0.9 [v1] main start 2: 200 1504.1777, 400 1504.1079, 800 1504.0905, 1600 1504.0861, 3200 1504.085
- rotating_channel.Retau_stable.Reb31600.Ro1.2 [v1] main start 1: 200 1504.2089, 400 1504.1157, 800 1504.0924, 1600 1504.0866, 3200 1504.0852
- rotating_channel.Retau_stable.Reb31600.Ro1.2 [v1] main start 2: 200 1504.2089, 400 1504.1157, 800 1504.0924, 1600 1504.0866, 3200 1504.0852
- rotating_channel.Retau_unstable.Reb30000.Ro1.5 [v1] main start 1: 200 1436.077, 400 1435.971, 800 1435.9445, 1600 1435.9379, 3200 1435.9363
- rotating_channel.Retau_unstable.Reb30000.Ro1.5 [v1] main start 2: 200 1436.077, 400 1435.971, 800 1435.9445, 1600 1435.9379, 3200 1435.9363
- rotating_channel.Retau_unstable.Reb30000.Ro2.1 [v1] main start 1: 200 1436.1043, 400 1435.9778, 800 1435.9462, 1600 1435.9383, 3200 1435.9364
- rotating_channel.Retau_unstable.Reb30000.Ro2.1 [v1] main start 2: 200 1436.1043, 400 1435.9778, 800 1435.9462, 1600 1435.9383, 3200 1435.9364
- rotating_channel.Retau_unstable.Reb30000.Ro2.7 [v1] main start 1: 200 1436.1104, 400 1435.9794, 800 1435.9466, 1600 1435.9384, 3200 1435.9364
- rotating_channel.Retau_unstable.Reb30000.Ro2.7 [v1] main start 2: 200 1436.1104, 400 1435.9794, 800 1435.9466, 1600 1435.9384, 3200 1435.9364
- rotating_channel.Retau_unstable.Reb31600.Ro0.45 [v1] main start 1: 200 1504.1529, 400 1504.1017, 800 1504.0889, 1600 1504.0857, 3200 1504.0849
- rotating_channel.Retau_unstable.Reb31600.Ro0.45 [v1] main start 2: 200 1504.1529, 400 1504.1017, 800 1504.0889, 1600 1504.0857, 3200 1504.0849
- rotating_channel.Retau_unstable.Reb31600.Ro0.9 [v1] main start 1: 200 1504.1777, 400 1504.1079, 800 1504.0905, 1600 1504.0861, 3200 1504.085
- rotating_channel.Retau_unstable.Reb31600.Ro0.9 [v1] main start 2: 200 1504.1777, 400 1504.1079, 800 1504.0905, 1600 1504.0861, 3200 1504.085
- rotating_channel.Retau_unstable.Reb31600.Ro1.2 [v1] main start 1: 200 1504.2089, 400 1504.1157, 800 1504.0924, 1600 1504.0866, 3200 1504.0852
- rotating_channel.Retau_unstable.Reb31600.Ro1.2 [v1] main start 2: 200 1504.2089, 400 1504.1157, 800 1504.0924, 1600 1504.0866, 3200 1504.0852
- rotating_pipe.lambda.Re0_3020.16.N0.25.case31 [v1] main start 1: 200 0.016796187, 400 0.01679508, 800 0.016794803, 1600 0.016794734, 3200 0.016794716
- rotating_pipe.lambda.Re0_3020.16.N0.25.case31 [v1] main start 2: 200 0.016796187, 400 0.01679508, 800 0.016794803, 1600 0.016794734, 3200 0.016794716
- rotating_pipe.lambda.Re0_3020.16.N0.5.case32 [v1] main start 1: 200 0.016796299, 400 0.016795107, 800 0.01679481, 1600 0.016794735, 3200 0.016794716
- rotating_pipe.lambda.Re0_3020.16.N0.5.case32 [v1] main start 2: 200 0.016796299, 400 0.016795107, 800 0.01679481, 1600 0.016794735, 3200 0.016794716
- rotating_pipe.lambda.Re0_3020.16.N1.case33 [v1] main start 1: 200 0.016796482, 400 0.016795156, 800 0.016794824, 1600 0.016794741, 3200 0.01679472
- rotating_pipe.lambda.Re0_3020.16.N1.case33 [v1] main start 2: 200 0.016796482, 400 0.016795156, 800 0.016794824, 1600 0.016794741, 3200 0.01679472
- rotating_pipe.lambda.Re0_3020.16.N2.case34 [v1] main start 1: 200 0.016796781, 400 0.016795228, 800 0.01679484, 1600 0.016794743, 3200 0.016794719
- rotating_pipe.lambda.Re0_3020.16.N2.case34 [v1] main start 2: 200 0.016796781, 400 0.016795228, 800 0.01679484, 1600 0.016794743, 3200 0.016794719
- rotating_pipe.lambda.Re0_3020.16.N4.case35 [v1] main start 1: 200 0.016796964, 400 0.016795274, 800 0.016794852, 1600 0.016794746, 3200 0.01679472
- rotating_pipe.lambda.Re0_3020.16.N4.case35 [v1] main start 2: 200 0.016796964, 400 0.016795274, 800 0.016794852, 1600 0.016794746, 3200 0.01679472
- sink_flow.H.K1.5e-06 [v1] main start 1: 200 1.5228375, 400 1.5226809, 800 1.5226417, 1600 1.5226319, 3200 1.5226295
- sink_flow.H.K1.5e-06 [v1] main start 2: 200 1.5228375, 400 1.5226809, 800 1.5226417, 1600 1.5226319, 3200 1.5226295
- sink_flow.H.K2.5e-06 [v1] main start 1: 200 1.6314028, 400 1.6312053, 800 1.6311559, 1600 1.6311435, 3200 1.6311405
- sink_flow.H.K2.5e-06 [v1] main start 2: 200 1.6314028, 400 1.6312053, 800 1.6311559, 1600 1.6311435, 3200 1.6311405
- sink_flow.H.K2.75e-06 [v1] main start 1: 200 1.6537344, 400 1.6535307, 800 1.6534798, 1600 1.6534671, 3200 1.6534639
- sink_flow.H.K2.75e-06 [v1] main start 2: 200 1.6537344, 400 1.6535307, 800 1.6534798, 1600 1.6534671, 3200 1.6534639
- sink_flow.Re_theta.K1.5e-06 [v1] main start 1: 200 626.08139, 400 626.19929, 800 626.22877, 1600 626.23614, 3200 626.23798
- sink_flow.Re_theta.K1.5e-06 [v1] main start 2: 200 626.08139, 400 626.19929, 800 626.22877, 1600 626.23614, 3200 626.23798
- sink_flow.Re_theta.K2.5e-06 [v1] main start 1: 200 399.14664, 400 399.21463, 800 399.23163, 1600 399.23588, 3200 399.23694
- sink_flow.Re_theta.K2.5e-06 [v1] main start 2: 200 399.14664, 400 399.21463, 800 399.23163, 1600 399.23588, 3200 399.23694
- sink_flow.Re_theta.K2.75e-06 [v1] main start 1: 200 367.70083, 400 367.76183, 800 367.77708, 1600 367.78089, 3200 367.78184
- sink_flow.Re_theta.K2.75e-06 [v1] main start 2: 200 367.70083, 400 367.76183, 800 367.77708, 1600 367.78089, 3200 367.78184
- superpipe.lambda.11f [v1] main start 1: 200 0.012809836, 400 0.012809017, 800 0.012808813, 1600 0.012808762, 3200 0.012808749
- superpipe.lambda.11f [v1] main start 2: 200 0.012809836, 400 0.012809017, 800 0.012808813, 1600 0.012808762, 3200 0.012808749
- superpipe.lambda.14f [v1] main start 1: 200 0.010903579, 400 0.010902869, 800 0.010902691, 1600 0.010902647, 3200 0.010902635
- superpipe.lambda.14f [v1] main start 2: 200 0.010903579, 400 0.010902869, 800 0.010902691, 1600 0.010902647, 3200 0.010902635
- superpipe.lambda.18f [v1] main start 1: 200 0.0089863604, 400 0.008985765, 800 0.0089856162, 1600 0.008985579, 3200 0.0089855697
- superpipe.lambda.18f [v1] main start 2: 200 0.0089863604, 400 0.008985765, 800 0.0089856162, 1600 0.008985579, 3200 0.0089855697
- superpipe.lambda.21f [v1] main start 1: 200 0.0079258613, 400 0.007925329, 800 0.0079251959, 1600 0.0079251627, 3200 0.0079251544
- superpipe.lambda.21f [v1] main start 2: 200 0.0079258613, 400 0.007925329, 800 0.0079251959, 1600 0.0079251627, 3200 0.0079251544
- superpipe.lambda.4af [v1] main start 1: 200 0.019024328, 400 0.019023194, 800 0.01902291, 1600 0.019022839, 3200 0.019022822
- superpipe.lambda.4af [v1] main start 2: 200 0.019024328, 400 0.019023194, 800 0.01902291, 1600 0.019022839, 3200 0.019022822
- superpipe.lambda.8f [v1] main start 1: 200 0.014986945, 400 0.014986006, 800 0.014985772, 1600 0.014985713, 3200 0.014985698
- superpipe.lambda.8f [v1] main start 2: 200 0.014986945, 400 0.014986006, 800 0.014985772, 1600 0.014985713, 3200 0.014985698

## Every publish call

- 2026-12-22T13:23:15+00:00: sa, kw at f093d80fa7bb5bbdb30d21d9d3dd1dd2907defd7: done
- 2026-12-22T18:02:19+00:00: sst at be45a51dbc6b9d2978389fa22d7dcd3ab41a61d0: done
- 2026-12-22T18:43:57+00:00: v1 at 3cfe9737a88bb20278f8f77dee3042aab79e4ea8: done
