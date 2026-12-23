# principle-c1 (version 1): all rows run

**30 of 115 rows passed, final check (2 injection/suction rows) not run.** 13 rough-wall rows cannot run and count as misses. Wall rows are run 3's published answers, unchanged; the free-shear rows are one later run with the same solver files.

| Rows | Passed |
|---|---|
| Its own calibration rows | 19 of 50 |
| All other rows | 11 of 65 |
| Wall rows (run 3) | 29 of 110 |
| Free-shear rows | 1 of 5 |
| S-A, on the same rows | 27 of 115 |
| k-omega 2006, on the same rows | 29 of 115 |
| SST, on the same rows | 22 of 115 |
| First edition of the limits, same answers | 27 of 117 |
| Rows that at least one standard model misses | 24 of 108 |
| Rows that all three standard models miss | 5 of 63 |

Free-shear scored rows: mixing_r0 fail; mixing_r06 fail; plane_jet fail; plane_wake pass; round_jet fail.

## What the free-shear scores are

- All five are calibration rows of version 1, solved before with their outcomes in view: a consistency score, **no evidence for the rule**.
- The solution is the upper branch, set by the start. Others are on record (Result 50 amendment 3).
- The two starts are the same iteration, so their agreement says nothing about uniqueness.
- The doubled-domain value is equal by construction; it is no test.
- The rule carries no k, omega or transported quantity. On the 42 checked states l is positive where it is used and nu_t is not negative (smallest l 1.1e-04, smallest S w (jets and wakes) 0.0e+00, smallest stress^1/2 (mixing) -4.7e-17).

> Second edition. 67 of the 106 scored wall-bounded limits are the chosen floor, not a measured uncertainty; 20 of the
> 106 scored centres have no second route. These replace the figures 69 of 108 and 25 printed below. Limits not
> confirmed: curved channel convex R 3, 10, 20 and 40.5; rotating pipe N 4; supersonic CH15A; rough pipe r/k 30.6 and
> 60; all six transitional rows. A verdict on rough pipe r/k 126 that a 0.46% lower centre would flip is undecided.

Two rows, both walls of the annulus at radius ratio 0.99, count as misses because the correction test gave no number for at least one of their solves. Both starts had an accepted grid pair and no finer-grid label. This is not evidence that the rule misses the measured values there. ([ruling](../../judge/b1d_v1_held_rows.md))

One version scored; M = 440 logged screens (counted from 2026-12-22 only), all for later versions ([versions.md](../versions.md)). Not blind. No ranking on small differences.

Version 1's notes:

- 13 rows of F5 have no defined form ("cannot run"), so version 1 cannot pass all 117.
- Free shear: Result 50 amendment 3 records other self-consistent solutions, reached from other starting edges: plane jet 0.181 or 0.111, round jet 0.124, 0.105 or 0.072, plane wake 0.069 or 0.049 (that code, its grids). Version 1 is the upper branch.
- Curved channel: the mean velocity held at 1 is the r-weighted mean (SPEC section 4); the value with the plain gap mean is printed beside and never scored.
- Mixing layer, SPEC section 8 item 1: the exact-solution check is against a high-accuracy numerical reference, not a closed form; the judge accepted it as a numerical reference. The frozen scorer's table prints a plain "pass" under "laminar exact solution".
- Calibration rows of principle-c1 (50) are listed here; the row files label only the free-shear ones.
- Second starts: free shear has none that can differ (identical by construction), so "starts agree" says nothing about uniqueness there.
- Free shear: the doubled-domain value in the records is equal by construction. It is not a test of the domain.

## The free-shear states on the unclipped equations

| Row | node equations | stage cuts: steps, largest residual, largest f at start | last step set to zero: largest f at start, largest removed in f^1/2 | equation from f alone, coarse and fine grid | second code |
|---|---|---|---|---|---|
| free_shear.S.mixing_r0 | 0.0e+00 | none | none | 3.4e-04, 8.5e-05 | 1.1e-04 |
| free_shear.S.mixing_r06 | 0.0e+00 | none | none | 3.7e-04, 9.2e-05 | 2.5e-04 |
| free_shear.S.mixing_r09 | 0.0e+00 | none | none | 3.8e-04, 9.4e-05 | 2.5e-04 |
| free_shear.S.plane_jet | 0.0e+00 | 0, 0.0e+00, 0.0e+00 | 8.9e-05, 1.5e-02 | 1.6e-04, 4.0e-05 | 1.0e-07 |
| free_shear.S.plane_wake | 0.0e+00 | 0, 0.0e+00, 0.0e+00 | 2.0e-04, 1.0e-02 | 2.3e-04, 5.8e-05 | 9.4e-08 |
| free_shear.S.round_jet | 0.0e+00 | 0, 0.0e+00, 0.0e+00 | 2.8e-04, 8.0e-03 | 1.4e-04, 3.5e-05 | 6.8e-07 |
| free_shear.S.round_wake | 0.0e+00 | 0, 0.0e+00, 0.0e+00 | 1.6e-04, 1.3e-02 | 3.1e-04, 7.7e-05 | 3.9e-08 |

---

# B1D scores (1-D), partial: F4 left out

- Column **principle-c1 (version 1)**: fitted-row labels principle-c1; tools/b1d_run_rows.py record sha256:b3b03955a9a30138742bb66ef4592907f8c35531db506f3f411b42c8a04f7608; tools/b1d_adapter.py sha256:47d185ed1f43ce378c405be8d18ae359afde6165ca5e2aee268b78c36ee420a3; tools/b1d_publish.py sha256:90592110cda18bd10313cb827a5afe1f547cb19d055a944c10905cb9a4b969b3 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:58b446477d665578659b4f87c1c82e654a316339f8fcd892729c8175a20d9c21 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:9f0d8d29f82a2cb564ec39a52ec3333fdcdd7442772b54f28aee1954f77e1051 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:b1e1dee2321d6ea43e8bbd85ebeabcd5ccc463e84b9baba4364f2f21d961c6c1 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:b5c47282fb736a5598de24c9e9778ff436c059011dfe14792d89c11db185703c @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:9589ac36d2f15633ea25045693d0039b07da049f2b284730c923496ec7847f2f @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:6e8fde31999e7baf57a4c92b56f2240fa8e831e2014051452cd48258608c7ad5 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:4255b6494be7a8f3717dc79fb5bfa6df8a6b59bc3da648bb07083520b6d6ca4f @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:085d60a918f16c560df107037f8d75d1382fe361f52fffdd57586fde7c8a8655 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:2a94949f57b0eb0285d454a8df9cf2e7672b60d18143a60a865f1fab315ddb29 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:5e4c5ae102efaabf471be6a5980a53ad9b1f7edd6c20b6032d1f417c79f9b40a @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:33a0b0f20d9f105794d914f435e95ba3bad63755a0b4cd95099c440201dad91d @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:ec388da4b1f84cccf85db4b876b6c282affd2d1f21145e9a8e11c342e7160fae @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:4e23dc727cd1cf5db468093b308a2c0b195bae9d5d70fe1cf9587ccd7482dcd7 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:26e9629607ed088c12b6ec94ab6e6d227fdc74c3cbe47bc66358669757699329 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:b296437d6ec47cfbb69aa2e701db0400a726e609f4a5e135346a0b953f237fdc @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:86c6950ee17bde0f7d66df508d3bcf157f3650427fd985779b5b016f661091bd @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:c9c23c76842a65bd43e2a0f3433ed1c3683ad8c05f740189444d08a3017484ed @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:e5b8b130c84a74459702d1f30980dad2c6f4ca38952d8c574ca96123c01e7d6c @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:f75721747c1d40124457a84c8a5efc68bb69af26c5d831cfb2d4cb4e82a7bb9f @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:d56d733774f6d187dcdc2736b219be9366a58198645d694466f9823fc8c3304e @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:fa7438bc002c741ea6eb98b2724d51658ed15d712c7d74cf4a6fc362aea82c63 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:e62e88762a859908a0036892a86a1cada4bf3a768d3c46754be84ed7c192d80c @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:933492ecdd1fd5333e6dee8e3e5f4a482aa96d32f0ff636f390be01ab00cfce3 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:e84c3d17e35ac0e3d5720007f8ab0125b71f32b3af5e442608f2a6a591c63135 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:67bd07f7fde2a5d6e4c5bf260f1bc4c39316c56d409ebc7ccba8db5801ec9a63 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:8a57f5ef793397ab3e1c2ad6fd773f00969c2eadecc3f0b5ce4961a651fb5cdf @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:16091f54f88c2076e72e95b1e9eaa0754d2174866eaf97f60dd588a3bb7f3d91 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:3c1c5ebed0957497aea4c02e5d836692ac77b25e12cce805f04d523b7968ce4d @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:d8669a9d1e7253f3503c0a6d5a14e06f5bf1a232fb10b3277d9f064d484dd109 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:1864a64ec226268b51fc007109a47b8554d69502e5a78026fda43b0a81e4d746 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:2b1f0e70e86c8f9cc87cc59a17c18c22b81d8298f5d79a62eea03e24b10e3fdc @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:a397b7c1caed6dc8286a9006197b17235107bf1a4f099ab1bcf9785d50829061 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:50201d7fe3cf112d9f660f4863b94e777dcc945450b0d4fd590cabbed5c2a1ad @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:d84185d6454c96d42c3843c6d8561e62e1600d32a50d40220d02659dcfe45369 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:ab0e88e3bee7534790ad8a38294db3b6ebe453e2af1db740860bab5dfe9221b2 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:35f0454191072f95124b540ab3bc220eb5027dba89059431a41b8f1f905c97b5 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:c82ba83a058921ded51652f9d1c9d7257d567d9cd5ad17b26b1c1308573e1519 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:cf85c18c4b92c1f672bbdd9c39b8747d818ea7ae68933d5f5ca9d7d1046e38e3 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:92e1626dcd5ecbc8a5e73999c25e9214f7642916b2d64772ce04001519aed524 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:2e4eca793f123f893faac9ed25dfbe365fd63ea06f093db7fee655b1d542ee09 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:3fdac8f1d72af3579611a48250397808d33f5dcdb6c3f755715549cb5a0efd8a @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:4cf5019ccc79b1edbb5ba1dfc02883a7835487698b6974eca9720865e2bf52f4 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:15994733517fc5c521ba1b1fab8248d2f4ccc01557057ea9a32b0eb9f71ab10b @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:8e2f46542fac0ec9d903ab17a4e28d412049f55949043070ab71c43a20e0d4b8 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:9e962847c4a3e7568303091c292b88cbdf061e67db3c8e500a630949bacba6f6 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:0e5bc9b755dfb22fc4a66928d2785e4bf874cc72a758fb85b5386ed5a0ca358b @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:826380243261a8a6e8320b8a2c452b90c0c6565d873e6f8913e708eb2e00267e @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:e35a29f28d7ce74d0bddee2df1a6d8ea6b15a08366d666c16991c8b0b41aceeb @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:c2d43d41502c5fa1f1f18629ebe6d88e05826014e526a03b084d717c45fa0b9c @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:e63de99880d46f957fe7dc005e5e93803a3f2846b0c2b7078e29721d01e3ab31 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:01cb09c24bce9384ec2fbe871d30e8ed96fa3b68aa7ec0e4e33d002a3f23b196 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:ad0caf5fb72cc2a2c3c2687d2fcf6a9f668dbbc9aedd0e5913b5a1b0d4ad6d7d @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:8a9fd68c31fa8dd3c0ce043e03a0cd92da01e819883a33aa0b09e2d26495655f @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:c258a0babc1fbb305236ef0223b0d26bc7700a2f1d94ee33b61d2b85430aed30 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:31f0c46579265a3e04214a07111b5eb10b1f8e4e3125161c274fb88100153798 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:6aa29b336d9fea4ae3e74da1a28c21844b7eadbb0c191b8db3abe74bc30870b9 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:99a856278ed5520c341387026a5dd8b0a89c47a24528db3f0421315e05833e00 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:60604a95593746354b80c4262836f34380fe3c6c7be1879131b4d92e8dee4e21 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:7d589fa70073c6c5fc094896369275bcc61a0ad41e47b511a778b5b112239bd8 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:71b7b3516e3f8dd9feb564ff458ee99365e38bd05a206e61511ee4432ef98066 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:51c4b868a886393b65ff8326e8c033333909f8c791674fd8ab3faeee0a715739 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:1c844bb376e43d8fe0a5b9de11ed45483fd7e75d1a9ec6828213df42a0d3820e @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:87035474cc1d3950d2418ca5b346ca10575a096bbd0076283ac4760e726c6a5c @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:00930576536f1f75335475c0c50d8192bb6c6f793d88c8e89e35a26b20af4ae2 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:778d9e8a7421fa0d939c01e13522f8b8f566e842c53278682bcf1aef73994818 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:55e4db0546edf49352417f71090cd6c9c0bd1e67a371e8a8ae7d36a34501b055 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:d0fed0cc28aecb83eacd9ea8400ff79e1466fa94a777573cf3d9512d7bcb8a1b @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:0467be900d17c034edb4c5a5924f444c7f58b0896e1982a8686c61ee0f5be8d4 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:dca41dca70f54520b063dacc2a8a249173eaa18376b3c9864a8ac485fdeee162 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:28dbfa3914a7e66f6f684456ae571382f4f3f659c73659ac1abaf8ecabc07084 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:9d5cdd8d309696003660a974086324ec5ec19bfee0d9797a6a39b1d44127f767 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:a745631111158fa6217406281e0dc7cf13135b41a2d20465b6aa87141c961689 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:d57c1b7a9a4503ea2be2cc7709afd0ded00fcbde28786707293e3cf1cad8b9c5 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:70e6f5bae96c5ddefaabac70438b7721682b1f0dfb6b3b7b302327dc4413ea52 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:0457d13908160a7f8b4e0980ce6bf67f7a20a8683a9201d0d3df46f982b22694 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:e8959f2b0c56d831032404ebc3e9ab89851bd5bda3aebd0a777b2306464b3851 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:0a3080ee61acc2d85eeb6d1d029b9ce8b8523e621926bcd3a7dd0d873430a50a @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:c39a6d9a644e866e7085ce32cb9f9e7c702242b4ecc20b9a587b2f37ff78c854 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:971399f2cecd00d1c2c60b2bddb1921cb47427f8221c09e0346ec118a64e5e0e @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:2e2b76897cfc7c6fdff31eea3948c5d320e229710c0e9db3aafc7d8ab93bf1ba @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:d53cbe7ff6e04f47c7f71b97063458efa889656ca515622a82005df6cf473260 @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:04a27ad5a1fa194c98644451a897049f87a1c217868e9f2d0be44152d102104f @ 19a3702dd3abddfa2d72a301f8e77e73cf825bd4; tools/b1d_run_rows.py record sha256:c4e8a2c90eb6ed9cd3056b258fed091921850e3e6a55cd2cf3920a13c0151c36; tools/b1d_adapter.py sha256:47d185ed1f43ce378c405be8d18ae359afde6165ca5e2aee268b78c36ee420a3; tools/b1d_publish.py sha256:90592110cda18bd10313cb827a5afe1f547cb19d055a944c10905cb9a4b969b3 @ 02e32b43886211952883c2d4b63f585cc50b33d9; tools/b1d_run_rows.py record sha256:41ef427a44be54440050d742d8a9ee90414af767dac8b4914f34b63faefdc6c3 @ 02e32b43886211952883c2d4b63f585cc50b33d9; tools/b1d_run_rows.py record sha256:23e434cb20f2eaf7c7209e65ec64b55ec9535638b066413a8b4814f3a9935326 @ 02e32b43886211952883c2d4b63f585cc50b33d9; tools/b1d_run_rows.py record sha256:9cbeac2028bccd01a6e9002f15913bc5f7abe0ed19290e3504e722ae24bb9a67 @ 02e32b43886211952883c2d4b63f585cc50b33d9; tools/b1d_run_rows.py record sha256:b2b6f692f20688b21cd520de5b866a7a59fab2f8ca2719f35eba90c029340503 @ 02e32b43886211952883c2d4b63f585cc50b33d9; tools/b1d_run_rows.py record sha256:65fd261d68665e4dac0cda89e865cd2723ba0ad371cad668f00d7bb05d208c53 @ 02e32b43886211952883c2d4b63f585cc50b33d9; tools/b1d_run_rows.py record sha256:b3e4722870cf994276736e7e41a3fe5750340b632396bec3bb9efb53163c9fa6 @ 02e32b43886211952883c2d4b63f585cc50b33d9.

## Headline with F7: mean of F1, F2, F3, F5, F6, F7, F8 (7 of 8 families), partial: F4 left out (1-D)

| column | headline | rows passed in these families |
|---|---|---|
| principle-c1 (version 1) | 21.9% (single-code) | 30 of 115 |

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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 7116c0db44a022ba92f86c87c8234be1aa704442c88958263a7a2562f3f4f37b; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 7116c0db44a022ba92f86c87c8234be1aa704442c88958263a7a2562f3f4f37b; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Family scores [rows passed] (1-D)

| family | principle-c1 (version 1) |
|---|---|
| F1 pressure-driven | 66.7% [21/35] |
| F2 shear-driven | 15.6% [5/22] |
| F3 rotation, curvature | 0.0% [0/27] |
| F4 transpiration | — [0/2] |
| F5 roughness | 0.0% (single-code) [0/13] |
| F6 supersonic | 29.2% [2/7] |
| F7 free shear [calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known] | 25.0% [1/5] |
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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 7116c0db44a022ba92f86c87c8234be1aa704442c88958263a7a2562f3f4f37b; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Flow scores [rows passed] (1-D)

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
| F7 | plane_jet | 0.0% [0/1] |
| F7 | round_jet | 0.0% [0/1] |
| F7 | plane_wake | 100.0% [1/1] |
| F7 | mixing_layer | 0.0% [0/2] |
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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 7116c0db44a022ba92f86c87c8234be1aa704442c88958263a7a2562f3f4f37b; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Rows passed at w/2 / w / 2w (1-D)

| family | principle-c1 (version 1) |
|---|---|
| F1 | 10 / 21 / 24 of 35 (35 run) |
| F2 | 3 / 5 / 11 of 22 (22 run) |
| F3 | 0 / 0 / 0 of 27 (27 run) |
| F4 | 0 / 0 / 0 of 2 (0 run) |
| F5 | 0 / 0 / 0 of 13 (13 run) |
| F6 | 2 / 2 / 3 of 7 (7 run) |
| F7 | 1 / 1 / 3 of 5 (5 run) |
| F8 | 1 / 1 / 2 of 6 (6 run) |
| all | 17 / 30 / 43 of 117 (115 run) |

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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 7116c0db44a022ba92f86c87c8234be1aa704442c88958263a7a2562f3f4f37b; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Rows passed, fitted rows counted apart (1-D)

| family | rows | principle-c1 (version 1) |
|---|---|---|
| F1 | no label | 21 of 35 (35 run) |
| F2 | no label | 5 of 22 (22 run) |
| F3 | no label | 0 of 27 (27 run) |
| F4 | no label | 0 of 2 (0 run) |
| F5 | not fitted | 0 of 6 (6 run) |
| F5 | no label | 0 of 7 (7 run) |
| F6 | no label | 2 of 7 (7 run) |
| F7 | fitted | 1 of 5 (5 run) |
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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 7116c0db44a022ba92f86c87c8234be1aa704442c88958263a7a2562f3f4f37b; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Solver checks 1 and 2 of SPEC section 8 (1-D)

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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 7116c0db44a022ba92f86c87c8234be1aa704442c88958263a7a2562f3f4f37b; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Scored rows: principle-c1 (version 1) (1-D)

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
| free_shear.S.plane_jet | 0.105 | 22.07% | fail | 0.181372 | 0.181372 / 0.181372 | +72.73% | fitted | none given |
| free_shear.S.round_jet | 0.091 | 12.95% | fail | 0.123898 | 0.123898 / 0.123898 | +36.15% | fitted | none given |
| free_shear.S.plane_wake | 0.0812821 | 30.32% | pass | 0.0694572 | 0.0694572 / 0.0694572 | -14.55% | fitted; wide band | none given |
| free_shear.S.mixing_r0 | 0.0839068 | 20.00% | fail | 0.0639488 | 0.0639488 / 0.0639488 | -23.79% | near; fitted | none given |
| free_shear.S.mixing_r06 | 0.0838512 | 20.08% | fail | 0.0583905 | 0.0583905 / 0.0583905 | -30.36% | near; fitted | none given |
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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 7116c0db44a022ba92f86c87c8234be1aa704442c88958263a7a2562f3f4f37b; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Reported rows, never counted: principle-c1 (version 1) (1-D)

| row | centre | band w | status | value | start 1 / start 2 | signed error | marks | side values and profile errors |
|---|---|---|---|---|---|---|---|---|
| cp_corenflos.Retau_fixed.couette_type.typcou4 | 114.84 | 1.00% | reported | 137.136 | 137.136 / 137.136 | +19.41% | no second route | none given |
| cp_corenflos.Retau_moving.couette_type.typcou4 | 114.84 | 1.00% | reported | 145.989 | 145.989 / 145.989 | +27.12% | no second route | none given |
| free_shear.S.round_wake | 0.473 | 43.55% | reported | 0.038112 | 0.038112 / 0.038112 | -91.94% | wide band | none given |
| free_shear.S.mixing_r09 | 0.123702 | none | reported | 0.0581019 | 0.0581019 / 0.0581019 | -53.03% | fitted | none given |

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

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 7116c0db44a022ba92f86c87c8234be1aa704442c88958263a7a2562f3f4f37b; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

---

## Free-shear grid values

Grid values and labels (SPEC section 4):
- free_shear.S.mixing_r0 [v1] main start 1: 200 0.063958246, 400 0.063948831, 800 0.063944608, 1600 0.063942613, 3200 0.063942122
- free_shear.S.mixing_r0 [v1] main start 2: 200 0.063958246, 400 0.063948831, 800 0.063944608, 1600 0.063942613, 3200 0.063942122
- free_shear.S.mixing_r06 [v1] main start 1: 200 0.058417812, 400 0.058390541, 800 0.058378332, 1600 0.058376907, 3200 0.058376301
- free_shear.S.mixing_r06 [v1] main start 2: 200 0.058417812, 400 0.058390541, 800 0.058378332, 1600 0.058376907, 3200 0.058376301
- free_shear.S.mixing_r09 [v1] main start 1: 200 0.058130004, 400 0.058101888, 800 0.058089341, 1600 0.058088133, 3200 0.058087499
- free_shear.S.mixing_r09 [v1] main start 2: 200 0.058130004, 400 0.058101888, 800 0.058089341, 1600 0.058088133, 3200 0.058087499
- free_shear.S.plane_jet [v1] main start 1: 200 0.18137154, 400 0.18137152, 800 0.18137152, 1600 0.18137152, 3200 0.18137152
- free_shear.S.plane_jet [v1] main start 2: 200 0.18137154, 400 0.18137152, 800 0.18137152, 1600 0.18137152, 3200 0.18137152
- free_shear.S.plane_wake [v1] main start 1: 200 0.069457203, 400 0.069457204, 800 0.069457204, 1600 0.069457204, 3200 0.069457204
- free_shear.S.plane_wake [v1] main start 2: 200 0.069457203, 400 0.069457204, 800 0.069457204, 1600 0.069457204, 3200 0.069457204
- free_shear.S.round_jet [v1] main start 1: 200 0.12389859, 400 0.12389829, 800 0.12389823, 1600 0.12389822, 3200 0.12389822
- free_shear.S.round_jet [v1] main start 2: 200 0.12389859, 400 0.12389829, 800 0.12389823, 1600 0.12389822, 3200 0.12389822
- free_shear.S.round_wake [v1] main start 1: 200 0.038111995, 400 0.038112001, 800 0.038112002, 1600 0.038112002, 3200 0.038112002
- free_shear.S.round_wake [v1] main start 2: 200 0.038111995, 400 0.038112001, 800 0.038112002, 1600 0.038112002, 3200 0.038112002
