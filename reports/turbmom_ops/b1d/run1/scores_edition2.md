# Run 1 scored again on the second edition of the limits (S-A and k-ω 2006, wall flows; 2026-12-22)

No row was solved again: the same `answers.json`, two editions of the rows. [scores.md](scores.md) (first edition) stays as published.
Read with [README.md](README.md), whose limits on what a count means hold here too.

| | S-A | k-ω 2006 |
|---|---|---|
| First edition (119 rows, 114 run) | 22 | 20 |
| Second edition (117 rows, 112 run) | 26 | 25 |

- **All nine changed verdicts go from fail to pass**, because all 14 changed limits were widened. The centres are unchanged.
  - S-A: channel Re_τ 934, pipe Re_τ 496, annulus outer wall at ratio 0.111, Corenflos Poiseuille-type fixed wall.
  - k-ω: pipe Re_τ 1972, 3027 and 6008, Superpipe 11f, Corenflos Poiseuille-type moving wall.
- The two Corenflos Couette-type rows left the score; both models had failed both.
- **When the limits were changed.** Run 1's scores were already public. The criteria were committed before the values, and the changes come from
  comparing sources with each other, no model entering; but a judge and the helper had seen run 1's two counts in a commit title. So
  the second edition can't be called blind to run 1 ([rulings](../../judge/b1d_limits_rulings.md),
  [difference check](../../judge/b1d_edition2_diffcheck.md)).
- Rough pipe r/k 126: a 0.46% lower centre flips neither model's verdict, so neither is undecided.
- Later models (SST onward) are scored on the second edition only; compare them with the second line.
- Remade with `python tools/b1d_score.py reports/turbmom_ops/b1d/run1/answers.json`; first edition with `tools/b1d_score_edition1.py score`.

> Second edition. 67 of the 106 scored wall-bounded limits are the chosen floor, not a measured uncertainty; 20 of the
> 106 scored centres have no second route. These replace the figures 69 of 108 and 25 printed below. Limits not
> confirmed: curved channel convex R 3, 10, 20 and 40.5; rotating pipe N 4; supersonic CH15A; rough pipe r/k 30.6 and
> 60; all six transitional rows. A verdict on rough pipe r/k 126 that a 0.46% lower centre would flip is undecided.

# B1D scores (wall-bounded 1-D), partial: F7 left out

- Column **S-A**: fitted-row labels S-A; tools/b1d_run_rows.py record sha256:50e15648f2af8c3a163aa6fb0c1a0603f20a2d4d53daec17947d7d52624893fb; tools/b1d_adapter.py sha256:47d185ed1f43ce378c405be8d18ae359afde6165ca5e2aee268b78c36ee420a3; tools/b1d_publish.py sha256:90592110cda18bd10313cb827a5afe1f547cb19d055a944c10905cb9a4b969b3 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:0d824f33dbe792ef69857899ea6cdcdfae59a8adb1641808f9f7c4eb529f4dc1 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:8ff2384f3b20108bcef2c5ee03137b56ff5a690871194e734404d4c22dadf2d9 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:d9cc1a5a227fa54bd182abb9aac4d38f4fde8085f9c7e95ae2acedb24b74b642 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:debb57f040e07ff9d32b8cc266c57f33db0f1333a1e15074e38c5bf127fc212c @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:95c92521bd74567c61173f5e9cf575ce310e628563633f1f9dbb4efb49987005 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:ff49c20ca7ec3f9ae74f9dc8acd31402b3333f6c7936864020daa9810c392734 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:00c9f9e96dc5a283f677b9a41f9916c105865e0f0111b283f5ed48377ab21371 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:c111f4a8e71a99a6655273c3d4447563f9e8d21acc3c9ce74b895bf49eb2e715 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:0215fc73e18df5707ca2d468ee038fa4d3821c4fb2da493b726810d52c90d140 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:bc83e6b654c78a7e99c32f2de768cc602fcfbe639bea8eb949fc5f11471ac8c5 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:2a2c8770024aa9eb56b88b103c30dc8005f6d0871a4091c61f33e506092fbefb @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:7113a277b66891726f2288270306b68507f8056b14a8a010130237f91f555a7d @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:d0fd0c5a116d0d4fa5894ad3d18434aa3842de6ef4e0fa7217574413d9dcb4dc @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:3180692e82cc36f5eb6f87172d8f52ed92f66164857eab520b622623b906095e @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:b0ed893409572497c64126c68c809a27f466e6b59929a0b2916b2a6a51346f78 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:f185ed976a722fdc1637a05f7d2364c217994a6a25e215a10bf4de197c039c09 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:f564f9201f942d3526eef459ee5bd188da9cf0773e3d9e91e5182db577e9c815 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:5a5df672bd1d574ac6c150bf6b400b9ce704080eed61441e2b69745340eb20c9 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:4a7ea2a996d0fff5c664baf1abead9223f1104d498a8a79a04f3ef7da5cf24a1 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:0b17607f32a43adb9b6f1268bfea9c746df878c4cceeba2adc28e469d5636740 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:c2622e005870d3e87d043132c5af9fb0e8f3faa1a0e0844655cc5b3b45e77498 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:6936562d8b280562ecb07223c49253e17bb5059ff3d215fec0749760c8192293 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:6e556ed917b8db668143222589692ce035e5bb3a2ca7a8ac7818672a22ae719b @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:727523b74c0f0b06dafaff5689138d67a4ec4132ce2e8bb394eff252f847042a @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:872f25189e4a7bb4c6f3449c756b2ff1e1825c841a7601cfab9a86dcb8015595 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:8aa9c583a02462cedfdf748034a1d6b6453d9459b5b08e5c64f3316442da3716 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:24a22bdb791ab12e0c1ac8fa4fd8a901b1d4cb889e92cf8e261873ff68805d45 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:f0c194affb2787e75dbb5185074343f9d8369f74be8825b216176197161ac7b2 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:a266159030e0223d6b0c6605a253c9f55d17a9922512597fb6418c69c991dea3 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:250101868bee41d0425caaea26c298120a4991501c59e6627598bcda02f5f297 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:549650a83bed2a8c6cb2059dded00227c75a2794e5ab87a5a97669039ae9b62b @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:4b5fa846bb8aeb3e8d4440a8ce273cb6bc33120732e3db6353f74fa6a26cad05 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:7c6e06cfbdaf4fba269d8a6f3de8522f769cd8ee23b1337e427159dd228e5711 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:002e5be775b52a2d4b39c7636c9f308f54a974e4dcf8586aac743d9330f715c4 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:19dc78378a30ebacf1ddf698f1585e3e429afff7139f9732e48d2d8c934a466a @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:e52adc1e646fd1ffd0c013e1cb6c4f8ebd8d36f8705fab4c49d1b2fa99d2f786 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:caa4e6421f59c0df90996bee219e1664d504bcec5e566146604fe4f56f8dfa56 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:f682e43e6370e98dc3be49e9f6cd2b0bf3ffe6573fc60a23f93ce1a83afcd8c0 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:768d050eb905a52663c9c1f253a531f7754887caf800d4e0406193bb0cad768b @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:258d52172bb452a7b9be9bd8bb0ef9a4e3cd62af64b19dd28511afe9dbadf013 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:1db2532db89aed4bcf866f924fb7bdd77279691b3d6b77682279e96ea751af28 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:fb277300a606a470bd4b61885698e7242fec52a5b49c43179bcf07e64e760a89 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:d0f07aae986253f2db275a6b4aaf7d33bfa0b7813aca50e41f634aa290ea46a0 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:b9645c34a9514b4043aea273760c37b9e6a8f25d5433631193f5d6b12c006f0b @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:18e22c437438957fe0832dd6c1b95042875e48090a77057b392dde30d4bad243 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:18d6475f63e97fa32496b7778a4dadd091a8ee19b53c85c7cb30f53ac1d8ac35 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:3e25e00143626191d26256938c3d96eeeb1b78e315ee6d28f7d830678e3c54ba @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:8abb2c9be24834703e47b5625f6a0cba90a7b0ebbdd55534b7e569f21e7181f1 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:2fdd80c70b2f4ce77016de403a2ac7e8a8b3e3b2faea6e5623ec8c0896d60b83 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:a022dcf8b46a363cd971df5c02d974d60fdec129807e862c81710da023c0750c @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:26dd73708a7e1911b8da913278d0c56ed53b8ce0270d63499aaebdf4af956d7d @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:15e3f4af452228de46bb26c271b3e0a54070893305d431d821dc2a82350633e5 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:af279fc0b2115e8ace63e6283e9e35e7dfcab931e9ebe44ead440168835fe623 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:a7b4d88b0478b90e31e2d47c2954708105b59a764448bae5bb628f5762be90a0 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:3dd15712ef033448da12b26ef8f4ccde87a343bff45dc02ce64fe417cc8ee790 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:07c5f83698959836160ac14c26a0b68a197b128511a263a63b09e82be1898721 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:042c12c6cca3c0944a2f7b6cf81c33d057c175cf3ee060da9cefbce1eca5e21d @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:ff70fd31893ee4ca323cf5be3152c765ef8e8cf324a15a28a3e67ea2ae9c76f9 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:148e002bde163a6004ab67f8d87d36ce1bc4bb74f04e324a56c6178548260472 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:9786277f7b4dfa92822dfc356ae24e7c17c33e6b859841799f71968fd98fd63c @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:f0bd64c75d3a540757cc3ca2a9e9ee7c13d616fc68805adca30c70ca575be4f0 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:93f010e2ac29348b292b889677d7a7a5d78bdea669b1388acd49fbf6a0828081 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:ed0d66ceb99c674944723918516789d63224eea4d1e1bb7c7b37425be1866406 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:69bf37212f8ad9b168476730aab25dcbfdd330e94d7041d3b3552ca80b4b95b9 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:7c5ea91da8ecc86f8e6089477869d2eecec7a8bb0aad227efa0b8c3267451b2c @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:80948af28e34bd631afea5b1977240980be6eeee9fd5dd6cf20aa86fc5f58597 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:9767ef760dc2477e8bed71df3719ae3adc2d7632f942f5e95fb9edb7c36914bb @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:872c8b9f3639b62c35c2fb3a3aa2e588776540ff788b50d5ec934c98628638ed @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:5fc1b3c442cc60bf046fdb47cedb1c178f774e94bce244b9029f9805a9c48090 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:7fec937456f93c44514ce15ce9972ca77363f9a1364a949a7769f0dfb5225ad5 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:95ba7bbef84437803fd9c366044ff7bdbc5a0ad0b5fdd9366e24c977ba72fec9 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:413feb062813c0ce8e0e19f8515a22d1d102bc2f32cf80285ddf0f5e5d55bdae @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:026fd4c8624480ff59b0592bf8d964a6da7afc2856595592b881d3503c819007 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:efb0c86184e538d6a32da446bbe7deb2c1ee0cadabec4330461ee8d0516d1c2a @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:4cf53521bd0952f4df16bd425d0d33359a64914de5cac3508d745a308b1e5455 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:952018385f45d5cf04aea500580415217f9d4ac9e9f032d52bf86728d195fa05 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:98b392b13dfbb8bcc8e79e18edf6dbc6c490d36ab4900a5946f73e61ec6e7d21 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:2c8c8f678709f216d7b8fb6f4b7121a3e01ee3cf5e97952c1a7a79889865fa65 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:faa17ef481ed9368e88029cd73ad88b8ca73fe79a278cf5e9eedc9da971652af @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:c9e71ee7ac1b3a9e4eb659c949db110faaff1c8375c86c3d895fa87440afd0da @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:0f8731c1f4a553bf6ada7c01c67385360d1ba7affd5f768e2199c9bf98494752 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:a1b971535528f27e6610072034bad95726cea6920c518af22a2abc7c64ed1ab3 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:4f7af8fd3081f2338bd37cdea1e7253a87df10fc983307c91dbeb12a770f66d2 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:e807f2ecca66d002e0b36d3e75517fb1e00f54e07d776cc2752f63eba3e21609 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:e74f391e496c0077e4f35d26d8a448945c5e07902e05d3e8d15c0593be557601 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:67ac60605ad85a8e65b47758d74bd9864572fd3b005d99ad0fa0fd9fa7818267 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:25e0ba57d96b7c836646b8db03fb05b40fb212bdb8654cc3d773603ea9e4282b @ 97c94d423c6fc5e996f58c3a3a728a584b890143.
- Column **k-omega 2006**: fitted-row labels k-omega-2006; tools/b1d_run_rows.py record sha256:2c659cd2262649f03fcdac596be4b1890c209b1c76b761bdeb2ab91a6660618a; tools/b1d_adapter.py sha256:47d185ed1f43ce378c405be8d18ae359afde6165ca5e2aee268b78c36ee420a3; tools/b1d_publish.py sha256:90592110cda18bd10313cb827a5afe1f547cb19d055a944c10905cb9a4b969b3 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:1122efff836e0e87f6c6ce719e661c9dbf627cd79d22b71575395cfccf8f83f7 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:51c2be502bd6b10149fec2417845eb0a94c9531744650c67b39968ecee1d4bec @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:ae4deff7eb69e93d5febab1689a68c83b89df8de5816c902a121657edf8be596 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:58f3b08ba5de27da68cd505460fbb5e7e3d48485b3af7b1cf5545b3097f26ec3 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:f4ed03c17d0fea0713c5e368abac8c5dbc789625ac9d1415aed9d781d99ea25f @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:03fa9fc091165e6277629c05cd660ea0067649e4049af561fc7c9a18f18eb31a @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:df653267bd2c4d8cd5c53b2c33fc7d6f0da7b29818a845263b687a4bee8eb14f @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:52a190e66afa84fce112e370c717b7559eeed38f1ea9aa5ae9b34bd6492e08ab @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:94b726e3bbcc49354c413c8599c0f41f838758f5dea8e3dfd8ea7e6f14e7d89c @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:d16614858c088d1daa312c638be329dcb790621b0ec746e63c26a947860b6a2b @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:cf63775918e2a022da8a287b9b7ee9e58963b22553b897a5c43d652d885aad6b @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:f6af35e5c6965ea4e0f957c629cfbc9e94ce88c42c9db97c3618c66bfe9c702f @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:ad9c577a867b26fde3fca11fa2381b898b90d6e6b5ae35b74fb85bdec0521510 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:5a0638696a096b1b58622d19a6cb432d825ef406ceda7298577cfc1fbc2fd3b1 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:e33980f2f6a025386e9b48fff103496f4f1eeb6fa3712552fb9047fd34872dfe @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:5f2be7836c930a761b7a32d1c9d9ef2120efbf60bcb896ffb8e6e6da719154a7 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:7e7f32269a738237bb3a4d00b2449eeaa35be45b37d91ef0a9c8e68ad6beb9ea @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:6e97a844295d7ecbc158de0b64b41e4a109445c7930521b3d824c5a120ebe38e @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:c9345b6bf4ce2662d8059aff4b280fb0aa4d01a770673a6dddb1aca5e766f125 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:0e804475bd002e92561158991000a90c9f2233b6831cb323116a30774e9b537a @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:22204fc4403b64584aea6b4c8120e1325cce4d8399ca3d4dcddbf69ee95f2ccf @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:34d4fc6b4c182c914b6849491e2550a9167361b691e2c967a5ff0d2a82813b5c @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:d57dc39d742f0ddf11fcb04e73d035229f80c29ff74fb7c19272bc48909e53ba @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:bda92c9209017c908489ed195b7edf22909de4732b4af1196a9903ebcae7e48f @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:0f8c888b64ad9d51ed225fef9563b788bf3be9c9780c55bab9631229147cbaa2 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:6717ff89baeffe39333c5c464aca0239813d8241d14966687bd25501546621f8 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:852dc76d13fb1ce8257e22aa6f2cf455867aae98d8e36334809a3dc5e0891bcd @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:07648d45ef793cbeb45636adc15f6f260ce2a26c3991475d1387036e19f2d12d @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:8e9623e0d5be544e7774ea506e5433a7ec1fa1ec2dba3b685fc5d3f8ef2f4b84 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:5dc237c957d57a4fcd7ff13bfcdc16dd9e233961d6b67e5bcb8d427cf092edcb @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:6ea929ed794d610cfc91f39cdc2455e10502044275f3199e15abe825960aa650 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:2a480079d630b5250049df935cd5960b8f8d4ee73780d3ab7098fb6391856ebf @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:afe84c822df7b668c5eb85396a8c8f1cde87130670456ce9c36bb89a10793001 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:15ae2b77ae3a294572b3f5c96d1a71a98851cc0b891bc9478d6b846b3a0e2aab @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:b56bd8c1af0b0774b5ce5fe2d672427489dacf848643944194d7d479bf446abe @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:cd62e4fd57c809a3617928709c3bd32fdf6aab46d849368fcee295a242d8ec87 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:6efb7256f725889fc6545f98b7763974b5123c94d192b244fec37849b5a63077 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:f206b75ca012612d4666c91f481146109e54f57d314840e0dd57b284e610d407 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:a156d398edd94c22227c90e484af4821f69d1ac544a8045e7c7a37ddc85814b2 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:29b3e789f1725df2aa647097daa8a456ac6c411db97a904c36f99132d2d28a9f @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:42023999cb9fd0dcb6c9277326cc49bb48ccfd62d95870814cc281d42edc0fbb @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:c956d24290c038e3bb11934b85138ae05fac4cb3dedd687f5739079036ab7dc9 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:9fa0ce4729f0f71d0e54255328a9a8fe711fee1ff08926995ec3c353c3f376e7 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:fbdae3d0472f0b71a4e68032d4f4e49a12d5cea7a2fce178a2fe3684e29b87e7 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:7956a51d291ec9c12626573c243a9f7ec0ae939477bf3ff7f4ae07c1d90a2226 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:11e54eed06ea13b0ecd72fdaaafc68399b92f5bbec738aa66568eed2bb7cafed @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:4c8275df79c11db0a23b450d0da74e9907ad7b4f379c6b69bb7465003e408675 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:c84db2ffbcdbf1c17c6be7d3b05ce28e81e3e0ad4b3c9db81ae22b4391f87d95 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:61819b22a91677801fe24f0223b85437e52490e222bac59ca80410879518736f @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:c1e8f3bf3c58603b2c003ca223f27d50205924cb30c745641d65737db521ada8 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:49b9868159c9a3e7db56d9b63ea3184b7a961fbf40aa6f930e2342e1e2c348b0 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:59db150445f83316be245c4d66db2a7e5bd31826a2f9d03d6b75694329b3b78b @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:83964026d70f4ff167368674b4dc17703c4f26f4361d5f7511e961223c721844 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:c04d33c1144f9ba0248c10b1dec4b79e8f7e3ed2d730f3c90a0f7fecc228fc8e @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:2f34441e5546dfbb0d4212c037e22f27d0d80e684609a16a78d3ebdc5abf3c16 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:b1001d04c36024dd1fc19249e1dc7c82868b226e0953e9f28185d48db81e2d1d @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:e0aa2187b50f2397141155bcbcb0cf9a4320f91684ddbe4c035872563dd18130 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:9e4f6c3c91542212ffccacd6da25a92d41036a1806eccd9fc2c2cc7f30b0ba79 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:135d0aa9e1b6ff0b63065b40698d94a0f3e66d5866a96d28d935a2ad900b14e6 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:19332253c10769220c3c23ca456fcc344c0732af39dfd5d74441d6cc7c5521c4 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:7d1a263ef546fa6dbcc53484123cca8af73d9843c751b36bb4eeab3932992d01 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:d7592026cce3557be3924c1a193334fd6108e90debdcb8db92f7c42852d12c67 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:1c168bbf42c10848479bc418f69f76202629f633c4cd280371251edaa08f41d5 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:9be96690a4d210b1a1add529d3048acc9f9488b7d107fd8eb516839e2e770704 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:511abffd202df4674259ca29667ed218712eb49a762b83cf8b5b021e796341c8 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:30963d14231468c9a39c5b6add05d69bc13c487488e514e157e9a4a7646526e4 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:c5827c9ad29d3c7130fb6a8d285bd3134b7db4c6f0c78699e66201229183defb @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:ad3007396ec28c8ed92f205075cd6ace858683812a2c1f2d6ca66341c7e22f76 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:099049a7319e69251c5fda13e6cf8d5478be5dbd1a43252df6e2fe0a70c8b608 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:714ff0ff91c29f616c4425486490f017196d9cbc68f5da634d05b50d42000dfd @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:8ecb3ae96a65560522b306dd304605ecdc1ba0274cbe74b4300a3d5ed2e3b869 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:10d7e831767d4374ddbbe2dd71aec02b16e86cadf4ce87626f1893a9368a6870 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:8b80de2f7f2f8ec46ea124b59ab8366fb8ae554f437f28480cdd0b9f39b957d5 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:eb795cd0e7567497d91d89c9981543553e7bd72084e27a38c7fee7c4cbb44b35 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:8b3105fcb8043fc6c850e436a67e1b6c8e0288d53ec7ba03027c27c83fdff3e5 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:b51cfbb0a762f5220a676e38fcd39bf196a64fc517c10cbddfdce51b6f2a0390 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:0a4784e2e655e990cb786f47ca2cc1f989cc4225a899052c181ea0ab593dc1c7 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:0ad607ddebc0275bfb3bad58e700c8545a6e8d73d170c761fae0a098cb26cb2c @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:093f1c8474a43171f3b90d200ad7c7074b0d1a1c0d782a16530b129537f1517c @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:0c03f42b194a988d202321ab38581b1e3bea1d1117e48ba777a738c7147ce5f8 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:5a25e5b7ebde752f4f90f526e24acabd63dd5072e443f03e4efc5ef54bed6a5d @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:9b1e31d72d622c3d98d3128cde0345243309c82687342a079c3bd9d7b05bd750 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:e95147c86e7fb6642f50474d643717ff1374c5039eb57439f02f4f2b79d870a5 @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:4f26504c1856358148ca3bb2e39911efd7da7f95bd4de4fe727966acb06bd42f @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:9a6c3204137edf1f8768541e812ade69679741a51c9ec9d1dd889ba2336d8b9e @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:cc99bcadd6288a9878946ad1fd6b4fb66f2435b51205bacc79af714adfd264eb @ 97c94d423c6fc5e996f58c3a3a728a584b890143; tools/b1d_run_rows.py record sha256:6f65c683162797f26d382541724260dcaa253809d904cb2655fac4586bf64f03 @ 97c94d423c6fc5e996f58c3a3a728a584b890143.

## Headline with F7: not available, partial: F7 left out

F7 does not enter: not all its rows are run for every column.

## Headline without F7: mean of F1, F2, F3, F4, F5, F6, F8 (7 of 8 families) (wall-bounded 1-D)

| column | headline | rows passed in these families |
|---|---|---|
| S-A | 19.3% | 26 of 112 |
| k-omega 2006 | 13.7% | 25 of 112 |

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

Reference columns of SPEC section 7 absent: SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 34bb78581ed845b3b685489ecfca46fd59cf5ccd6e542893c70f98474c227e8c; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Family scores [rows passed] (wall-bounded 1-D)

| family | S-A | k-omega 2006 |
|---|---|---|
| F1 pressure-driven | 41.2% [16/35] | 61.7% [19/35] |
| F2 shear-driven | 3.1% [1/22] | 9.4% [3/22] |
| F3 rotation, curvature | 0.0% [0/27] | 0.0% [0/27] |
| F4 transpiration | 0.0% [0/2] | 0.0% [0/2] |
| F5 roughness | 45.2% [6/13] | 25.0% [3/13] |
| F6 supersonic | 29.2% [2/7] | 0.0% [0/7] |
| F7 free shear [calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known] | — [0/5] | — [0/5] |
| F8 accelerating layer | 16.7% [1/6] | 0.0% [0/6] |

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

Reference columns of SPEC section 7 absent: SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 34bb78581ed845b3b685489ecfca46fd59cf5ccd6e542893c70f98474c227e8c; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Flow scores [rows passed] (wall-bounded 1-D)

| family | flow | S-A | k-omega 2006 |
|---|---|---|---|
| F1 | channel | 40.0% [2/5] | 80.0% [4/5] |
| F1 | pipe | 58.3% [7/12] | 83.3% [10/12] |
| F1 | open_channel | 16.7% [1/6] | 83.3% [5/6] |
| F1 | annulus_axial | 50.0% [6/12] | 0.0% [0/12] |
| F2 | couette | 0.0% [0/6] | 0.0% [0/6] |
| F2 | couette_poiseuille | 6.2% [1/16] | 18.8% [3/16] |
| F3 | rotating_channel | 0.0% [0/12] | 0.0% [0/12] |
| F3 | rotating_pipe | 0.0% [0/5] | 0.0% [0/5] |
| F3 | curved_channel | 0.0% [0/10] | 0.0% [0/10] |
| F4 | injection_suction | 0.0% [0/2] | 0.0% [0/2] |
| F5 | rough_wall | 57.1% [4/7] | 0.0% [0/7] |
| F5 | rough_wall_transitional | 33.3% [2/6] | 50.0% [3/6] |
| F6 | compressible_channel | 25.0% [1/4] | 0.0% [0/4] |
| F6 | compressible_pipe | 33.3% [1/3] | 0.0% [0/3] |
| F7 | plane_jet | — [0 of 1 run] | — [0 of 1 run] |
| F7 | round_jet | — [0 of 1 run] | — [0 of 1 run] |
| F7 | plane_wake | — [0 of 1 run] | — [0 of 1 run] |
| F7 | mixing_layer | — [0 of 2 run] | — [0 of 2 run] |
| F8 | sink_flow | 16.7% [1/6] | 0.0% [0/6] |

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

Reference columns of SPEC section 7 absent: SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 34bb78581ed845b3b685489ecfca46fd59cf5ccd6e542893c70f98474c227e8c; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Rows passed at w/2 / w / 2w (wall-bounded 1-D)

| family | S-A | k-omega 2006 |
|---|---|---|
| F1 | 7 / 16 / 27 of 35 (35 run) | 8 / 19 / 21 of 35 (35 run) |
| F2 | 0 / 1 / 5 of 22 (22 run) | 2 / 3 / 9 of 22 (22 run) |
| F3 | 0 / 0 / 0 of 27 (27 run) | 0 / 0 / 0 of 27 (27 run) |
| F4 | 0 / 0 / 0 of 2 (2 run) | 0 / 0 / 0 of 2 (2 run) |
| F5 | 2 / 6 / 8 of 13 (13 run) | 1 / 3 / 5 of 13 (13 run) |
| F6 | 1 / 2 / 4 of 7 (7 run) | 0 / 0 / 0 of 7 (7 run) |
| F7 | 0 / 0 / 0 of 5 (0 run) | 0 / 0 / 0 of 5 (0 run) |
| F8 | 0 / 1 / 1 of 6 (6 run) | 0 / 0 / 1 of 6 (6 run) |
| all | 10 / 26 / 45 of 117 (112 run) | 11 / 25 / 36 of 117 (112 run) |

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

Reference columns of SPEC section 7 absent: SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 34bb78581ed845b3b685489ecfca46fd59cf5ccd6e542893c70f98474c227e8c; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Rows passed, fitted rows counted apart (wall-bounded 1-D)

| family | rows | S-A | k-omega 2006 |
|---|---|---|---|
| F1 | not known | 16 of 35 (35 run) | 19 of 35 (35 run) |
| F2 | not known | 1 of 22 (22 run) | 3 of 22 (22 run) |
| F3 | not known | 0 of 27 (27 run) | 0 of 27 (27 run) |
| F4 | not known | 0 of 2 (2 run) | 0 of 2 (2 run) |
| F5 | fitted | — | 3 of 13 (13 run) |
| F5 | not known | 6 of 13 (13 run) | — |
| F6 | not known | 2 of 7 (7 run) | 0 of 7 (7 run) |
| F7 | fitted | 0 of 5 (0 run) | 0 of 5 (0 run) |
| F8 | not known | 1 of 6 (6 run) | 0 of 6 (6 run) |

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

Reference columns of SPEC section 7 absent: SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 34bb78581ed845b3b685489ecfca46fd59cf5ccd6e542893c70f98474c227e8c; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Solver checks 1 and 2 of SPEC section 8 (wall-bounded 1-D)

| flow | column | laminar exact solution | manufactured solution |
|---|---|---|---|
| channel | S-A | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| channel | k-omega 2006 | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| pipe | S-A | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| pipe | k-omega 2006 | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| open_channel | S-A | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| open_channel | k-omega 2006 | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| annulus_axial | S-A | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| annulus_axial | k-omega 2006 | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| couette | S-A | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| couette | k-omega 2006 | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| couette_poiseuille | S-A | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| couette_poiseuille | k-omega 2006 | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| rotating_channel | S-A | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| rotating_channel | k-omega 2006 | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| rotating_pipe | S-A | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| rotating_pipe | k-omega 2006 | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| curved_channel | S-A | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| curved_channel | k-omega 2006 | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| injection_suction | S-A | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| injection_suction | k-omega 2006 | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| rough_wall | S-A | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| rough_wall | k-omega 2006 | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| rough_wall_transitional | S-A | pass (validation/turbmom_b1d_solver_f5t.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| rough_wall_transitional | k-omega 2006 | pass (validation/turbmom_b1d_solver_f5t.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| compressible_channel | S-A | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| compressible_channel | k-omega 2006 | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| compressible_pipe | S-A | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| compressible_pipe | k-omega 2006 | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| plane_jet | S-A | not done (no log) | not done (no log) |
| plane_jet | k-omega 2006 | not done (no log) | not done (no log) |
| round_jet | S-A | not done (no log) | not done (no log) |
| round_jet | k-omega 2006 | not done (no log) | not done (no log) |
| plane_wake | S-A | not done (no log) | not done (no log) |
| plane_wake | k-omega 2006 | not done (no log) | not done (no log) |
| mixing_layer | S-A | not done (no log) | not done (no log) |
| mixing_layer | k-omega 2006 | not done (no log) | not done (no log) |
| sink_flow | S-A | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |
| sink_flow | k-omega 2006 | pass (validation/turbmom_b1d_solver_laminar.log) | pass (validation/turbmom_b1d_solver_mms.log) |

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

Reference columns of SPEC section 7 absent: SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 34bb78581ed845b3b685489ecfca46fd59cf5ccd6e542893c70f98474c227e8c; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Scored rows: S-A (wall-bounded 1-D)

| row | centre | band w | status | value | start 1 / start 2 | signed error | marks | side values and profile errors |
|---|---|---|---|---|---|---|---|---|
| channel.Ub.Re186 | 15.711 | 0.85% | fail | 15.9509 | 15.9509 / 15.9509 | +1.53% | near; second route does not test the scored number | none given |
| channel.Ub.Re547 | 18.4008 | 0.95% | pass | 18.4065 | 18.4065 / 18.4065 | +0.03% | second route does not test the scored number | none given |
| channel.Ub.Re934 | 19.8271 | 0.94% | pass | 19.681 | 19.681 / 19.681 | -0.74% | second route does not test the scored number | none given |
| channel.Ub.Re2004 | 21.7482 | 1.00% | fail | 21.5266 | 21.5266 / 21.5266 | -1.02% | near; second route does not test the scored number | none given |
| channel.Ub.Re4179 | 23.5234 | 0.79% | fail | 23.3134 | 23.3134 / 23.3134 | -0.89% | near; second route does not test the scored number | none given |
| pipe.Ub.Re496 | 17.1509 | 0.74% | pass | 17.0359 | 17.0359 / 17.0359 | -0.67% |  | none given |
| pipe.Ub.Re1132 | 19.4312 | 0.95% | fail | 19.0597 | 19.0597 / 19.0597 | -1.91% |  | none given |
| pipe.Ub.Re1972 | 20.9178 | 1.60% | fail | 20.4209 | 20.4209 / 20.4209 | -2.38% | near | none given |
| pipe.Ub.Re3027 | 21.9668 | 1.87% | fail | 21.4633 | 21.4633 / 21.4633 | -2.29% | near | none given |
| pipe.Ub.Re6008 | 23.7188 | 1.98% | fail | 23.1383 | 23.1383 / 23.1383 | -2.45% | near | none given |
| pipe.Ub.Re12055 | 25.3845 | 1.92% | fail | 24.8295 | 24.8295 / 24.8295 | -2.19% | near | none given |
| superpipe.lambda.4af | 0.019277 | 2.88% | pass | 0.0196164 | 0.0196164 / 0.0196164 | +1.76% |  | none given |
| superpipe.lambda.8f | 0.015255 | 3.11% | pass | 0.0155205 | 0.0155205 / 0.0155205 | +1.74% |  | none given |
| superpipe.lambda.11f | 0.013223 | 3.96% | pass | 0.0132818 | 0.0132818 / 0.0132818 | +0.44% |  | none given |
| superpipe.lambda.14f | 0.011283 | 3.88% | pass | 0.0113161 | 0.0113161 / 0.0113161 | +0.29% |  | none given |
| superpipe.lambda.18f | 0.0093998 | 5.49% | pass | 0.00933394 | 0.00933394 / 0.00933394 | -0.70% |  | none given |
| superpipe.lambda.21f | 0.0082588 | 5.50% | pass | 0.00823592 | 0.00823592 / 0.00823592 | -0.28% |  | none given |
| open_channel.Ub.Re181 | 15.774 | 0.52% | fail | 15.8682 | 15.8682 / 15.8682 | +0.60% | near | none given |
| open_channel.Ub.Re541 | 18.4988 | 1.17% | pass | 18.3933 | 18.3933 / 18.3933 | -0.57% |  | none given |
| open_channel.Ub.Re994 | 20.1114 | 0.95% | fail | 19.8618 | 19.8618 / 19.8618 | -1.24% | near | none given |
| open_channel.Ub.Re1996 | 21.8711 | 0.86% | fail | 21.5519 | 21.5519 / 21.5519 | -1.46% | near | none given |
| open_channel.Ub.Re3009 | 22.7986 | 0.30% | fail | 22.5416 | 22.5416 / 22.5416 | -1.13% |  | none given |
| open_channel.Ub.Re6010 | 24.6251 | 0.30% | fail | 24.237 | 24.237 / 24.237 | -1.58% |  | none given |
| annulus_axial.Cf_i.alpha0.0244 | 0.0205 | 1.00% | fail | 0.0174452 | 0.0174452 / 0.0174452 | -14.90% | no second route | none given |
| annulus_axial.Cf_i.alpha0.0476 | 0.0152 | 1.00% | fail | 0.0140863 | 0.0140863 / 0.0140863 | -7.33% | no second route | none given |
| annulus_axial.Cf_i.alpha0.111 | 0.0112 | 1.00% | fail | 0.0114012 | 0.0114012 / 0.0114012 | +1.80% | near; no second route | none given |
| annulus_axial.Cf_i.alpha0.2 | 0.00988 | 1.00% | fail | 0.0101366 | 0.0101366 / 0.0101366 | +2.60% | no second route | none given |
| annulus_axial.Cf_i.alpha0.5 | 0.00875 | 1.00% | pass | 0.00882006 | 0.00882006 / 0.00882006 | +0.80% | no second route | none given |
| annulus_axial.Cf_i.alpha0.99 | 0.0083 | 1.69% | pass | 0.0082225 | 0.0082225 / 0.0082225 | -0.93% | no second route | none given |
| annulus_axial.Cf_o.alpha0.0244 | 0.0069 | 1.00% | fail | 0.00747969 | 0.00747969 / 0.00747969 | +8.40% | no second route | none given |
| annulus_axial.Cf_o.alpha0.0476 | 0.00708 | 1.00% | fail | 0.00751702 | 0.00751702 / 0.00751702 | +6.17% | no second route | none given |
| annulus_axial.Cf_o.alpha0.111 | 0.00733 | 4.97% | pass | 0.00756234 | 0.00756234 / 0.00756234 | +3.17% | no second route | none given |
| annulus_axial.Cf_o.alpha0.2 | 0.00755 | 1.00% | pass | 0.00762045 | 0.00762045 / 0.00762045 | +0.93% | no second route | none given |
| annulus_axial.Cf_o.alpha0.5 | 0.00788 | 1.00% | pass | 0.00784948 | 0.00784948 / 0.00784948 | -0.39% | no second route | none given |
| annulus_axial.Cf_o.alpha0.99 | 0.00829 | 1.46% | pass | 0.00820879 | 0.00820879 / 0.00820879 | -0.98% | no second route | none given |
| couette.Cf.Re170 | 0.00645593 | 1.00% | fail | 0.00548442 | 0.00548442 / 0.00548442 | -15.05% | second route does not test the scored number | none given |
| couette.Cf.Re258 | 0.00579705 | 1.00% | fail | 0.00498617 | 0.00498617 / 0.00498617 | -13.99% | second route does not test the scored number | none given |
| couette.Cf.Re509 | 0.0050274 | 1.00% | fail | 0.00429835 | 0.00429835 / 0.00429835 | -14.50% | second route does not test the scored number | none given |
| couette.Cf.Re989 | 0.00430179 | 1.00% | fail | 0.00371066 | 0.00371066 / 0.00371066 | -13.74% | second route does not test the scored number | none given |
| couette.Cf.Re1033 | 0.004228 | 1.00% | fail | 0.00367455 | 0.00367455 / 0.00367455 | -13.09% | second route does not test the scored number | none given |
| couette.Cf.Re1975 | 0.00357246 | 1.00% | fail | 0.00321409 | 0.00321409 / 0.00321409 | -10.03% | second route does not test the scored number | none given |
| cp_kkh.Retau_fixed.CP1 | 148 | 0.50% | fail | 146.759 | 146.759 / 146.759 | -0.84% | near | none given |
| cp_kkh.Retau_fixed.CP2 | 152 | 0.91% | fail | 150.025 | 150.025 / 150.025 | -1.30% | near | none given |
| cp_kkh.Retau_fixed.CP3 | 154 | 0.50% | fail | 148.619 | 148.619 / 148.619 | -3.49% |  | none given |
| cp_kkh.Retau_moving.CP1 | 79 | 0.50% | fail | 81.1488 | 81.1488 / 81.1488 | +2.72% |  | none given |
| cp_kkh.Retau_moving.CP2 | 49 | 8.43% | fail | 58.4765 | 58.4765 / 58.4765 | +19.34% |  | none given |
| cp_kkh.Retau_moving.CP3 | 17.7 | 15.44% | fail | 43.0513 | 43.0513 / 43.0513 | +143.23% |  | none given |
| cp_corenflos.Retau_fixed.poiseuille_type | 143.55 | 3.92% | pass | 148.268 | 148.268 / 148.268 | +3.29% | no second route | none given |
| cp_corenflos.Retau_fixed.intermediate_type | 139.59 | 1.00% | fail | 141.892 | 141.892 / 141.892 | +1.65% | near; no second route | none given |
| cp_corenflos.Retau_moving.poiseuille_type | 82.17 | 5.63% | fail | 76.8247 | 76.8247 / 76.8247 | -6.51% | near; no second route | none given |
| cp_cpqs.Retau_fpg.C3000a | 281.38 | 0.50% | fail | 274.553 | 274.553 / 274.553 | -2.43% |  | none given |
| cp_cpqs.Retau_fpg.C6000a | 525.698 | 0.50% | fail | 515.197 | 515.197 / 515.197 | -2.00% |  | none given |
| cp_cpqs.Retau_fpg.C6000b | 532.099 | 0.50% | fail | 521.834 | 521.834 / 521.834 | -1.93% |  | none given |
| cp_cpqs.Retau_fpg.C12000a | 979.326 | 0.50% | fail | 961.059 | 961.059 / 961.059 | -1.87% |  | none given |
| cp_cpqs.Retau_fpg.C12000b | 997.605 | 0.50% | fail | 980.838 | 980.838 / 980.838 | -1.68% |  | none given |
| cp_cheng.Retau_top.Re4000 | 304 | 0.81% | fail | 284.915 | 284.915 / 284.915 | -6.28% | no second route | none given |
| cp_cheng.Retau_top.Re6000 | 433 | 0.50% | fail | 410.94 | 410.94 / 410.94 | -5.09% | no second route | none given |
| rotating_channel.Retau_unstable.Reb31600.Ro0.45 | 1445 | 0.50% | fail | 1515.68 | 1515.68 / 1515.68 | +4.89% |  | inertial frame 1531.24 (not scored) |
| rotating_channel.Retau_unstable.Reb31600.Ro0.9 | 988 | 0.50% | fail | 1515.76 | 1515.76 / 1515.76 | +53.42% |  | inertial frame 1660.66 (not scored) |
| rotating_channel.Retau_unstable.Reb31600.Ro1.2 | 670 | 0.50% | fail | 1515.92 | 1515.92 / 1515.92 | +126.26% |  | inertial frame 1734.44 (not scored) |
| rotating_channel.Retau_unstable.Reb30000.Ro1.5 | 462 | 0.50% | fail | 1446.71 | 1446.71 / 1446.71 | +213.14% |  | inertial frame 1719.71 (not scored) |
| rotating_channel.Retau_unstable.Reb30000.Ro2.1 | 318 | 0.50% | fail | 1446.79 | 1446.79 / 1446.79 | +354.97% |  | inertial frame 1837.3 (not scored) |
| rotating_channel.Retau_unstable.Reb30000.Ro2.7 | 302 | 0.50% | fail | 1446.81 | 1446.81 / 1446.81 | +379.08% |  | inertial frame 1946.76 (not scored) |
| rotating_channel.Retau_stable.Reb31600.Ro0.45 | 925 | 0.50% | fail | 1515.68 | 1515.68 / 1515.68 | +63.86% |  | inertial frame 1696.41 (not scored) |
| rotating_channel.Retau_stable.Reb31600.Ro0.9 | 613 | 0.50% | fail | 1515.76 | 1515.76 / 1515.76 | +147.27% |  | inertial frame 1799.82 (not scored) |
| rotating_channel.Retau_stable.Reb31600.Ro1.2 | 428 | 0.50% | fail | 1515.92 | 1515.92 / 1515.92 | +254.19% |  | inertial frame 1854.56 (not scored) |
| rotating_channel.Retau_stable.Reb30000.Ro1.5 | 363 | 0.50% | fail | 1446.71 | 1446.71 / 1446.71 | +298.54% |  | inertial frame 1821.06 (not scored) |
| rotating_channel.Retau_stable.Reb30000.Ro2.1 | 319 | 0.50% | fail | 1446.79 | 1446.79 / 1446.79 | +353.54% |  | inertial frame 1916.49 (not scored) |
| rotating_channel.Retau_stable.Reb30000.Ro2.7 | 300 | 0.50% | fail | 1446.81 | 1446.81 / 1446.81 | +382.27% |  | inertial frame 2010.04 (not scored) |
| rotating_pipe.lambda.Re0_3020.16.N0.25.case31 | 0.0143904 | 1.00% | fail | 0.0173661 | 0.0173661 / 0.0173661 | +20.68% |  | inertial frame 0.019276 (not scored) |
| rotating_pipe.lambda.Re0_3020.16.N0.5.case32 | 0.0121004 | 1.00% | fail | 0.0173663 | 0.0173663 / 0.0173663 | +43.52% |  | inertial frame 0.0211787 (not scored) |
| rotating_pipe.lambda.Re0_3020.16.N1.case33 | 0.0093645 | 1.08% | fail | 0.0173624 | 0.0173624 / 0.0173624 | +85.41% |  | inertial frame 0.024615 (not scored) |
| rotating_pipe.lambda.Re0_3020.16.N2.case34 | 0.0064135 | 1.00% | fail | 0.0173627 | 0.0173627 / 0.0173627 | +170.72% |  | inertial frame 0.0310918 (not scored) |
| rotating_pipe.lambda.Re0_3020.16.N4.case35 | 0.0052243 | 1.46% | fail | 0.0173628 | 0.0173628 / 0.0173628 | +232.35% |  | inertial frame 0.0444502 (not scored) |
| curved_channel.Cf_convex.R10.Re87000 | 0.00309051 | 1.00% | fail | 0.00437452 | 0.00437452 / 0.00437452 | +41.55% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_convex.R20.Re87000 | 0.00327786 | 1.00% | fail | 0.00434246 | 0.00434246 / 0.00434246 | +32.48% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_convex.R3.Re87000 | 0.00246334 | 1.00% | fail | 0.00430128 | 0.00430128 / 0.00430128 | +74.61% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_convex.R40.5.Re87000 | 0.00347546 | 1.00% | fail | 0.00432528 | 0.00432528 / 0.00432528 | +24.45% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_convex.R6.Re87000 | 0.00291791 | 1.00% | fail | 0.00440114 | 0.00440114 / 0.00440114 | +50.83% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R10.Re87000 | 0.00540663 | 1.00% | fail | 0.00426629 | 0.00426629 / 0.00426629 | -21.09% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R20.Re87000 | 0.00523161 | 1.00% | fail | 0.00427995 | 0.00427995 / 0.00427995 | -18.19% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R3.Re87000 | 0.00532484 | 1.00% | fail | 0.00467448 | 0.00467448 / 0.00467448 | -12.21% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R40.5.Re87000 | 0.00499308 | 1.00% | fail | 0.00429342 | 0.00429342 / 0.00429342 | -14.01% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R6.Re87000 | 0.00542209 | 1.00% | fail | 0.0042922 | 0.0042922 / 0.0042922 | -20.84% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| injection.Cf_blown | 0.00629196 | 1.00% | fail | 0.00548945 | 0.00548945 / 0.00548945 | -12.75% |  | none given |
| injection.Cf_suction | 0.012693 | 1.00% | fail | 0.0134996 | 0.0134996 / 0.0134996 | +6.35% |  | none given |
| rough_pipe.lambda.rk15.logRe6.006 | 0.060256 | 2.00% | fail | 0.0556214 | 0.0556214 / 0.0556214 | -7.69% |  | none given |
| rough_pipe.lambda.rk30.6.logRe6.000 | 0.0456037 | 2.00% | fail | 0.0430847 | 0.0430847 / 0.0430847 | -5.52% |  | none given |
| rough_pipe.lambda.rk60.logRe5.962 | 0.0358922 | 2.00% | fail | 0.0349335 | 0.0349335 / 0.0349335 | -2.67% | near | none given |
| rough_pipe.lambda.rk126.logRe5.970 | 0.028119 | 2.00% | pass | 0.028309 | 0.028309 / 0.028309 | +0.68% |  | none given |
| rough_pipe.lambda.rk252.logRe5.991 | 0.0235288 | 2.00% | pass | 0.0232981 | 0.0232981 / 0.0232981 | -0.98% |  | none given |
| rough_channel.dU.Retau750.kplus75 | 7.98606 | 0.799 U+ | pass | 7.32434 | 7.32434 / 7.32434 | -0.662 U+ | second route does not test the scored number | none given |
| rough_channel.dU.Retau1000.kplus100 | 8.89536 | 0.890 U+ | pass | 8.13715 | 8.13715 / 8.13715 | -0.758 U+ | second route does not test the scored number | none given |
| compressible_channel.Cf.CH15A | 0.00778651 | 1.00% | fail | 0.00795442 | 0.00795442 / 0.00795442 | +2.16% |  | none given |
| compressible_channel.Cf.CH15B | 0.00640477 | 1.00% | pass | 0.00642147 | 0.00642147 / 0.00642147 | +0.26% |  | none given |
| compressible_channel.Cf.CH15C | 0.00534995 | 1.00% | fail | 0.00541112 | 0.00541112 / 0.00541112 | +1.14% | near | none given |
| compressible_channel.Cf.CH3 | 0.00700144 | 2.34% | fail | 0.00733873 | 0.00733873 / 0.00733873 | +4.82% |  | none given |
| compressible_pipe.Cf.P15A | 0.00873289 | 1.00% | fail | 0.00935131 | 0.00935131 / 0.00935131 | +7.08% |  | none given |
| compressible_pipe.Cf.P15B | 0.00737838 | 1.00% | pass | 0.00731244 | 0.00731244 / 0.00731244 | -0.89% |  | none given |
| compressible_pipe.Cf.P15C | 0.00621274 | 1.00% | fail | 0.00610286 | 0.00610286 / 0.00610286 | -1.77% | near | none given |
| sink_flow.Re_theta.K1.5e-06 | 690 | 3.00% | fail | 756.736 | 756.736 / 756.736 | +9.67% | no second route; no ambient sequence: S-A keeps nu~ = 3 nu, self-similar | none given |
| sink_flow.Re_theta.K2.5e-06 | 415 | 17.87% | pass | 484.463 | 484.463 / 484.463 | +16.74% | no second route; no ambient sequence: S-A keeps nu~ = 3 nu, self-similar | none given |
| sink_flow.Re_theta.K2.75e-06 | 385 | 3.00% | fail | 445.205 | 445.205 / 445.205 | +15.64% | no second route; no ambient sequence: S-A keeps nu~ = 3 nu, self-similar | none given |
| sink_flow.H.K1.5e-06 | 1.419 | 1.00% | fail | 1.35583 | 1.35583 / 1.35583 | -4.45% | no second route; no ambient sequence: S-A keeps nu~ = 3 nu, self-similar | none given |
| sink_flow.H.K2.5e-06 | 1.53 | 1.32% | fail | 1.42799 | 1.42799 / 1.42799 | -6.67% | no second route; no ambient sequence: S-A keeps nu~ = 3 nu, self-similar | none given |
| sink_flow.H.K2.75e-06 | 1.54 | 1.00% | fail | 1.44541 | 1.44541 / 1.44541 | -6.14% | no second route; no ambient sequence: S-A keeps nu~ = 3 nu, self-similar | none given |
| free_shear.S.plane_jet | 0.105 | 22.07% | not run | — | — / — | — | fitted; no answer given | none given |
| free_shear.S.round_jet | 0.091 | 12.95% | not run | — | — / — | — | fitted; no answer given | none given |
| free_shear.S.plane_wake | 0.0812821 | 30.32% | not run | — | — / — | — | fitted; wide band; no answer given | none given |
| free_shear.S.mixing_r0 | 0.0839068 | 20.00% | not run | — | — / — | — | fitted; no answer given | none given |
| free_shear.S.mixing_r06 | 0.0838512 | 20.08% | not run | — | — / — | — | fitted; no answer given | none given |
| rough_channel.dU_trans.barros_p05.pt06 | 0.955 | 0.150 U+ | fail | 0.650704 | 0.650704 / 0.650704 | -0.304 U+ | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; the band (0.15) equals our own digitisation error (0.15); the half-height 12.5 mm behind Re_tau and k_s/delta is from the facility's description, not the paper | none given |
| rough_channel.dU_trans.barros_p15.pt26 | 1.738 | 0.150 U+ | fail | 1.09255 | 1.09255 / 1.09255 | -0.645 U+ | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; the band (0.15) equals our own digitisation error (0.15); the half-height 12.5 mm behind Re_tau and k_s/delta is from the facility's description, not the paper | none given |
| rough_channel.dU_trans.grit.Retau180.kplus15 | 2.12 | 0.300 U+ | pass | 1.84912 | 1.84912 / 1.84912 | -0.271 U+ | k_s from the same surface at higher k_s+: the row tests the shape of the transition only | none given |
| rough_channel.dU_trans.graphite.Retau90.kplus15 | 3.43 | 0.300 U+ | fail | 2.84025 | 2.84025 / 2.84025 | -0.590 U+ | near; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; Re_tau 90: the row also tests the model's smooth channel near relaminarisation; k_s/delta = 0.22: outer-layer similarity doubtful | none given |
| rough_channel.dU_trans.grit.Retau240.kplus40 | 5.28 | 0.300 U+ | fail | 4.65865 | 4.65865 / 4.65865 | -0.621 U+ | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; k_s/delta = 0.14: outer-layer similarity doubtful | none given |
| rough_channel.dU_trans.graphite.Retau240.kplus40 | 5.93 | 0.300 U+ | pass | 6.13223 | 6.13223 / 6.13223 | +0.202 U+ | k_s from the same surface at higher k_s+: the row tests the shape of the transition only; k_s/delta = 0.22: outer-layer similarity doubtful | none given |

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

Reference columns of SPEC section 7 absent: SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 34bb78581ed845b3b685489ecfca46fd59cf5ccd6e542893c70f98474c227e8c; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Reported rows, never counted: S-A (wall-bounded 1-D)

| row | centre | band w | status | value | start 1 / start 2 | signed error | marks | side values and profile errors |
|---|---|---|---|---|---|---|---|---|
| cp_corenflos.Retau_fixed.couette_type.typcou4 | 114.84 | 1.00% | reported | 127.758 | 127.758 / 127.758 | +11.25% | no second route | none given |
| cp_corenflos.Retau_moving.couette_type.typcou4 | 114.84 | 1.00% | reported | 136.411 | 136.411 / 136.411 | +18.78% | no second route | none given |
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

Reference columns of SPEC section 7 absent: SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 34bb78581ed845b3b685489ecfca46fd59cf5ccd6e542893c70f98474c227e8c; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Scored rows: k-omega 2006 (wall-bounded 1-D)

| row | centre | band w | status | value | start 1 / start 2 | signed error | marks | side values and profile errors |
|---|---|---|---|---|---|---|---|---|
| channel.Ub.Re186 | 15.711 | 0.85% | fail | 15.2174 | 15.2174 / 15.2174 | -3.14% | second route does not test the scored number | none given |
| channel.Ub.Re547 | 18.4008 | 0.95% | pass | 18.3135 | 18.3135 / 18.3135 | -0.47% | second route does not test the scored number | none given |
| channel.Ub.Re934 | 19.8271 | 0.94% | pass | 19.7631 | 19.7631 / 19.7631 | -0.32% | second route does not test the scored number | none given |
| channel.Ub.Re2004 | 21.7482 | 1.00% | pass | 21.7715 | 21.7715 / 21.7715 | +0.11% | second route does not test the scored number | none given |
| channel.Ub.Re4179 | 23.5234 | 0.79% | pass | 23.6636 | 23.6636 / 23.6636 | +0.60% | second route does not test the scored number | none given |
| pipe.Ub.Re496 | 17.1509 | 0.74% | fail | 16.9245 | 16.9245 / 16.9245 | -1.32% | near | none given |
| pipe.Ub.Re1132 | 19.4312 | 0.95% | fail | 19.2152 | 19.2152 / 19.2152 | -1.11% | near | none given |
| pipe.Ub.Re1972 | 20.9178 | 1.60% | pass | 20.6955 | 20.6955 / 20.6955 | -1.06% |  | none given |
| pipe.Ub.Re3027 | 21.9668 | 1.87% | pass | 21.809 | 21.809 / 21.809 | -0.72% |  | none given |
| pipe.Ub.Re6008 | 23.7188 | 1.98% | pass | 23.5744 | 23.5744 / 23.5744 | -0.61% |  | none given |
| pipe.Ub.Re12055 | 25.3845 | 1.92% | pass | 25.3379 | 25.3379 / 25.3379 | -0.18% |  | none given |
| superpipe.lambda.4af | 0.019277 | 2.88% | pass | 0.0191263 | 0.0191263 / 0.0191263 | -0.78% |  | none given |
| superpipe.lambda.8f | 0.015255 | 3.11% | pass | 0.0149685 | 0.0149685 / 0.0149685 | -1.88% |  | none given |
| superpipe.lambda.11f | 0.013223 | 3.96% | pass | 0.0127631 | 0.0127631 / 0.0127631 | -3.48% |  | none given |
| superpipe.lambda.14f | 0.011283 | 3.88% | pass | 0.0108484 | 0.0108484 / 0.0108484 | -3.85% |  | none given |
| superpipe.lambda.18f | 0.0093998 | 5.49% | pass | 0.00893354 | 0.00893354 / 0.00893354 | -4.96% |  | none given |
| superpipe.lambda.21f | 0.0082588 | 5.50% | pass | 0.00787751 | 0.00787751 / 0.00787751 | -4.62% |  | none given |
| open_channel.Ub.Re181 | 15.774 | 0.52% | fail | 15.2303 | 15.2303 / 15.2303 | -3.45% |  | none given |
| open_channel.Ub.Re541 | 18.4988 | 1.17% | pass | 18.3104 | 18.3104 / 18.3104 | -1.02% |  | none given |
| open_channel.Ub.Re994 | 20.1114 | 0.95% | pass | 19.9516 | 19.9516 / 19.9516 | -0.79% |  | none given |
| open_channel.Ub.Re1996 | 21.8711 | 0.86% | pass | 21.7722 | 21.7722 / 21.7722 | -0.45% |  | none given |
| open_channel.Ub.Re3009 | 22.7986 | 0.30% | pass | 22.8191 | 22.8191 / 22.8191 | +0.09% |  | none given |
| open_channel.Ub.Re6010 | 24.6251 | 0.30% | pass | 24.5934 | 24.5934 / 24.5934 | -0.13% |  | none given |
| annulus_axial.Cf_i.alpha0.0244 | 0.0205 | 1.00% | fail | 0.0199123 | 0.0199123 / 0.0199123 | -2.87% | no second route | none given |
| annulus_axial.Cf_i.alpha0.0476 | 0.0152 | 1.00% | fail | 0.0159886 | 0.0159886 / 0.0159886 | +5.19% | no second route | none given |
| annulus_axial.Cf_i.alpha0.111 | 0.0112 | 1.00% | fail | 0.0127676 | 0.0127676 / 0.0127676 | +14.00% | no second route | none given |
| annulus_axial.Cf_i.alpha0.2 | 0.00988 | 1.00% | fail | 0.0112626 | 0.0112626 / 0.0112626 | +13.99% | no second route | none given |
| annulus_axial.Cf_i.alpha0.5 | 0.00875 | 1.00% | fail | 0.00972394 | 0.00972394 / 0.00972394 | +11.13% | no second route | none given |
| annulus_axial.Cf_i.alpha0.99 | 0.0083 | 1.69% | fail | 0.00902734 | 0.00902734 / 0.00902734 | +8.76% | no second route | none given |
| annulus_axial.Cf_o.alpha0.0244 | 0.0069 | 1.00% | fail | 0.00801748 | 0.00801748 / 0.00801748 | +16.20% | no second route | none given |
| annulus_axial.Cf_o.alpha0.0476 | 0.00708 | 1.00% | fail | 0.00808791 | 0.00808791 / 0.00808791 | +14.24% | no second route | none given |
| annulus_axial.Cf_o.alpha0.111 | 0.00733 | 4.97% | fail | 0.00818598 | 0.00818598 / 0.00818598 | +11.68% | no second route | none given |
| annulus_axial.Cf_o.alpha0.2 | 0.00755 | 1.00% | fail | 0.00828785 | 0.00828785 / 0.00828785 | +9.77% | no second route | none given |
| annulus_axial.Cf_o.alpha0.5 | 0.00788 | 1.00% | fail | 0.00859102 | 0.00859102 / 0.00859102 | +9.02% | no second route | none given |
| annulus_axial.Cf_o.alpha0.99 | 0.00829 | 1.46% | fail | 0.0090114 | 0.0090114 / 0.0090114 | +8.70% | no second route | none given |
| couette.Cf.Re170 | 0.00645593 | 1.00% | fail | 0.00591566 | 0.00591566 / 0.00591566 | -8.37% | second route does not test the scored number | none given |
| couette.Cf.Re258 | 0.00579705 | 1.00% | fail | 0.00527397 | 0.00527397 / 0.00527397 | -9.02% | second route does not test the scored number | none given |
| couette.Cf.Re509 | 0.0050274 | 1.00% | fail | 0.004468 | 0.004468 / 0.004468 | -11.13% | second route does not test the scored number | none given |
| couette.Cf.Re989 | 0.00430179 | 1.00% | fail | 0.0038178 | 0.0038178 / 0.0038178 | -11.25% | second route does not test the scored number | none given |
| couette.Cf.Re1033 | 0.004228 | 1.00% | fail | 0.00377857 | 0.00377857 / 0.00377857 | -10.63% | second route does not test the scored number | none given |
| couette.Cf.Re1975 | 0.00357246 | 1.00% | fail | 0.00328369 | 0.00328369 / 0.00328369 | -8.08% | second route does not test the scored number | none given |
| cp_kkh.Retau_fixed.CP1 | 148 | 0.50% | pass | 147.594 | 147.594 / 147.594 | -0.27% |  | none given |
| cp_kkh.Retau_fixed.CP2 | 152 | 0.91% | pass | 151.92 | 151.92 / 151.92 | -0.05% |  | none given |
| cp_kkh.Retau_fixed.CP3 | 154 | 0.50% | fail | 151.696 | 151.696 / 151.695 | -1.50% |  | none given |
| cp_kkh.Retau_moving.CP1 | 79 | 0.50% | fail | 79.6189 | 79.6189 / 79.6189 | +0.78% | near | none given |
| cp_kkh.Retau_moving.CP2 | 49 | 8.43% | fail | 53.358 | 53.358 / 53.358 | +8.89% | near | none given |
| cp_kkh.Retau_moving.CP3 | 17.7 | 15.44% | fail | 30.4685 | 30.4685 / 30.4717 | +72.14% |  | none given |
| cp_corenflos.Retau_fixed.poiseuille_type | 143.55 | 3.92% | fail | 155.148 | 155.148 / 155.148 | +8.08% | no second route | none given |
| cp_corenflos.Retau_fixed.intermediate_type | 139.59 | 1.00% | fail | 149.053 | 149.053 / 149.053 | +6.78% | no second route | none given |
| cp_corenflos.Retau_moving.poiseuille_type | 82.17 | 5.63% | pass | 80.6399 | 80.6399 / 80.6399 | -1.86% | no second route | none given |
| cp_cpqs.Retau_fpg.C3000a | 281.38 | 0.50% | fail | 278.483 | 278.483 / 278.483 | -1.03% |  | none given |
| cp_cpqs.Retau_fpg.C6000a | 525.698 | 0.50% | fail | 520.73 | 520.73 / 520.73 | -0.95% | near | none given |
| cp_cpqs.Retau_fpg.C6000b | 532.099 | 0.50% | fail | 526.934 | 526.934 / 526.934 | -0.97% | near | none given |
| cp_cpqs.Retau_fpg.C12000a | 979.326 | 0.50% | fail | 969.926 | 969.926 / 969.926 | -0.96% | near | none given |
| cp_cpqs.Retau_fpg.C12000b | 997.605 | 0.50% | fail | 988.332 | 988.332 / 988.332 | -0.93% | near | none given |
| cp_cheng.Retau_top.Re4000 | 304 | 0.81% | fail | 295.87 | 295.87 / 295.87 | -2.67% | no second route | none given |
| cp_cheng.Retau_top.Re6000 | 433 | 0.50% | fail | 423.688 | 423.688 / 423.688 | -2.15% | no second route | none given |
| rotating_channel.Retau_unstable.Reb31600.Ro0.45 | 1445 | 0.50% | fail | 1503.27 | 1503.27 / 1503.27 | +4.03% |  | inertial frame 1503.46 (not scored) |
| rotating_channel.Retau_unstable.Reb31600.Ro0.9 | 988 | 0.50% | fail | 1503.34 | 1503.34 / 1503.34 | +52.16% |  | inertial frame 1503.54 (not scored) |
| rotating_channel.Retau_unstable.Reb31600.Ro1.2 | 670 | 0.50% | fail | 1503.5 | 1503.5 / 1503.5 | +124.40% |  | inertial frame 1503.28 (not scored) |
| rotating_channel.Retau_unstable.Reb30000.Ro1.5 | 462 | 0.50% | fail | 1435.42 | 1435.42 / 1435.42 | +210.70% |  | inertial frame 1435.48 (not scored) |
| rotating_channel.Retau_unstable.Reb30000.Ro2.1 | 318 | 0.50% | fail | 1435.5 | 1435.5 / 1435.5 | +351.42% |  | inertial frame 1435.56 (not scored) |
| rotating_channel.Retau_unstable.Reb30000.Ro2.7 | 302 | 0.50% | fail | 1435.52 | 1435.52 / 1435.52 | +375.34% |  | inertial frame 1435.58 (not scored) |
| rotating_channel.Retau_stable.Reb31600.Ro0.45 | 925 | 0.50% | fail | 1503.27 | 1503.27 / 1503.27 | +62.52% |  | inertial frame 1503.46 (not scored) |
| rotating_channel.Retau_stable.Reb31600.Ro0.9 | 613 | 0.50% | fail | 1503.34 | 1503.34 / 1503.34 | +145.24% |  | inertial frame 1503.54 (not scored) |
| rotating_channel.Retau_stable.Reb31600.Ro1.2 | 428 | 0.50% | fail | 1503.5 | 1503.5 / 1503.5 | +251.28% |  | inertial frame 1503.28 (not scored) |
| rotating_channel.Retau_stable.Reb30000.Ro1.5 | 363 | 0.50% | fail | 1435.42 | 1435.42 / 1435.42 | +295.43% |  | inertial frame 1435.48 (not scored) |
| rotating_channel.Retau_stable.Reb30000.Ro2.1 | 319 | 0.50% | fail | 1435.5 | 1435.5 / 1435.5 | +350.00% |  | inertial frame 1435.56 (not scored) |
| rotating_channel.Retau_stable.Reb30000.Ro2.7 | 300 | 0.50% | fail | 1435.52 | 1435.52 / 1435.52 | +378.51% |  | inertial frame 1435.58 (not scored) |
| rotating_pipe.lambda.Re0_3020.16.N0.25.case31 | 0.0143904 | 1.00% | fail | 0.0168199 | 0.0168199 / 0.0168199 | +16.88% |  | inertial frame 0.0168199 (not scored) |
| rotating_pipe.lambda.Re0_3020.16.N0.5.case32 | 0.0121004 | 1.00% | fail | 0.0168201 | 0.0168201 / 0.0168201 | +39.00% |  | inertial frame 0.0168201 (not scored) |
| rotating_pipe.lambda.Re0_3020.16.N1.case33 | 0.0093645 | 1.08% | fail | 0.0168206 | 0.0168206 / 0.0168206 | +79.62% |  | inertial frame 0.0168206 (not scored) |
| rotating_pipe.lambda.Re0_3020.16.N2.case34 | 0.0064135 | 1.00% | fail | 0.0168213 | 0.0168213 / 0.0168213 | +162.28% |  | inertial frame 0.0168213 (not scored) |
| rotating_pipe.lambda.Re0_3020.16.N4.case35 | 0.0052243 | 1.46% | fail | 0.0168219 | 0.0168219 / 0.0168219 | +221.99% |  | inertial frame 0.0168219 (not scored) |
| curved_channel.Cf_convex.R10.Re87000 | 0.00309051 | 1.00% | fail | 0.0040193 | 0.0040193 / 0.0040193 | +30.05% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_convex.R20.Re87000 | 0.00327786 | 1.00% | fail | 0.00411941 | 0.00411941 / 0.00411941 | +25.67% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_convex.R3.Re87000 | 0.00246334 | 1.00% | fail | 0.00358108 | 0.00358108 / 0.00358108 | +45.38% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_convex.R40.5.Re87000 | 0.00347546 | 1.00% | fail | 0.00417104 | 0.00417104 / 0.00417104 | +20.01% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_convex.R6.Re87000 | 0.00291791 | 1.00% | fail | 0.00388954 | 0.00388954 / 0.00388954 | +33.30% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R10.Re87000 | 0.00540663 | 1.00% | fail | 0.00443539 | 0.00443539 / 0.00443539 | -17.96% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R20.Re87000 | 0.00523161 | 1.00% | fail | 0.00432738 | 0.00432738 / 0.00432738 | -17.28% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R3.Re87000 | 0.00532484 | 1.00% | fail | 0.00497365 | 0.00497365 / 0.00497365 | -6.60% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R40.5.Re87000 | 0.00499308 | 1.00% | fail | 0.00427374 | 0.00427374 / 0.00427374 | -14.41% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| curved_channel.Cf_concave.R6.Re87000 | 0.00542209 | 1.00% | fail | 0.0045836 | 0.0045836 / 0.0045836 | -15.46% | no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule | none given |
| injection.Cf_blown | 0.00629196 | 1.00% | fail | 0.00579294 | 0.00579294 / 0.00579294 | -7.93% |  | none given |
| injection.Cf_suction | 0.012693 | 1.00% | fail | 0.0150086 | 0.0150086 / 0.0150086 | +18.24% |  | none given |
| rough_pipe.lambda.rk15.logRe6.006 | 0.060256 | 2.00% | fail | 0.027101 | 0.027101 / 0.027101 | -55.02% | fitted; extrapolation of the roughness condition | none given |
| rough_pipe.lambda.rk30.6.logRe6.000 | 0.0456037 | 2.00% | fail | 0.0272157 | 0.0272157 / 0.0272157 | -40.32% | fitted; extrapolation of the roughness condition | none given |
| rough_pipe.lambda.rk60.logRe5.962 | 0.0358922 | 2.00% | fail | 0.0262727 | 0.0262727 / 0.0262727 | -26.80% | fitted; extrapolation of the roughness condition | none given |
| rough_pipe.lambda.rk126.logRe5.970 | 0.028119 | 2.00% | fail | 0.0237082 | 0.0237082 / 0.0237082 | -15.69% | fitted | none given |
| rough_pipe.lambda.rk252.logRe5.991 | 0.0235288 | 2.00% | fail | 0.0208621 | 0.0208621 / 0.0208621 | -11.33% | fitted | none given |
| rough_channel.dU.Retau750.kplus75 | 7.98606 | 0.799 U+ | fail | 6.93993 | 6.93993 / 6.93993 | -1.046 U+ | near; fitted; second route does not test the scored number | none given |
| rough_channel.dU.Retau1000.kplus100 | 8.89536 | 0.890 U+ | fail | 7.5434 | 7.5434 / 7.5434 | -1.352 U+ | near; fitted; second route does not test the scored number | none given |
| compressible_channel.Cf.CH15A | 0.00778651 | 1.00% | fail | 0.00945242 | 0.00945242 / 0.00945242 | +21.39% |  | none given |
| compressible_channel.Cf.CH15B | 0.00640477 | 1.00% | fail | 0.00711142 | 0.00711142 / 0.00711142 | +11.03% |  | none given |
| compressible_channel.Cf.CH15C | 0.00534995 | 1.00% | fail | 0.00578614 | 0.00578614 / 0.00578614 | +8.15% |  | none given |
| compressible_channel.Cf.CH3 | 0.00700144 | 2.34% | fail | 0.00979599 | 0.00979599 / 0.00979599 | +39.91% |  | none given |
| compressible_pipe.Cf.P15A | 0.00873289 | 1.00% | fail | 0.0110812 | 0.0110812 / 0.0110812 | +26.89% |  | none given |
| compressible_pipe.Cf.P15B | 0.00737838 | 1.00% | fail | 0.00814189 | 0.00814189 / 0.00814189 | +10.35% |  | none given |
| compressible_pipe.Cf.P15C | 0.00621274 | 1.00% | fail | 0.00654223 | 0.00654223 / 0.00654223 | +5.30% |  | none given |
| sink_flow.Re_theta.K1.5e-06 | 690 | 3.00% | fail | 765.563 | 765.563 / 765.563 | +10.95% | no second route | none given |
| sink_flow.Re_theta.K2.5e-06 | 415 | 17.87% | fail | 505.498 | 505.498 / 505.498 | +21.81% | near; no second route | none given |
| sink_flow.Re_theta.K2.75e-06 | 385 | 3.00% | fail | 468.018 | 468.018 / 468.018 | +21.56% | no second route | none given |
| sink_flow.H.K1.5e-06 | 1.419 | 1.00% | fail | 1.37394 | 1.37394 / 1.37394 | -3.18% | no second route | none given |
| sink_flow.H.K2.5e-06 | 1.53 | 1.32% | fail | 1.4324 | 1.4324 / 1.4324 | -6.38% | no second route | none given |
| sink_flow.H.K2.75e-06 | 1.54 | 1.00% | fail | 1.44486 | 1.44486 / 1.44486 | -6.18% | no second route | none given |
| free_shear.S.plane_jet | 0.105 | 22.07% | not run | — | — / — | — | fitted; no answer given | none given |
| free_shear.S.round_jet | 0.091 | 12.95% | not run | — | — / — | — | fitted; no answer given | none given |
| free_shear.S.plane_wake | 0.0812821 | 30.32% | not run | — | — / — | — | fitted; wide band; no answer given | none given |
| free_shear.S.mixing_r0 | 0.0839068 | 20.00% | not run | — | — / — | — | fitted; no answer given | none given |
| free_shear.S.mixing_r06 | 0.0838512 | 20.08% | not run | — | — / — | — | fitted; no answer given | none given |
| rough_channel.dU_trans.barros_p05.pt06 | 0.955 | 0.150 U+ | fail | 0.237027 | 0.237027 / 0.237027 | -0.718 U+ | fitted; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; the band (0.15) equals our own digitisation error (0.15); the half-height 12.5 mm behind Re_tau and k_s/delta is from the facility's description, not the paper | none given |
| rough_channel.dU_trans.barros_p15.pt26 | 1.738 | 0.150 U+ | fail | 1.40829 | 1.40829 / 1.40829 | -0.330 U+ | fitted; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; the band (0.15) equals our own digitisation error (0.15); the half-height 12.5 mm behind Re_tau and k_s/delta is from the facility's description, not the paper | none given |
| rough_channel.dU_trans.grit.Retau180.kplus15 | 2.12 | 0.300 U+ | fail | 3.11223 | 3.11223 / 3.11223 | +0.992 U+ | fitted; k_s from the same surface at higher k_s+: the row tests the shape of the transition only | none given |
| rough_channel.dU_trans.graphite.Retau90.kplus15 | 3.43 | 0.300 U+ | pass | 3.66091 | 3.66091 / 3.66091 | +0.231 U+ | fitted; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; Re_tau 90: the row also tests the model's smooth channel near relaminarisation; k_s/delta = 0.22: outer-layer similarity doubtful | none given |
| rough_channel.dU_trans.grit.Retau240.kplus40 | 5.28 | 0.300 U+ | pass | 5.10236 | 5.10236 / 5.10236 | -0.178 U+ | fitted; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; k_s/delta = 0.14: outer-layer similarity doubtful | none given |
| rough_channel.dU_trans.graphite.Retau240.kplus40 | 5.93 | 0.300 U+ | pass | 6.03912 | 6.03912 / 6.03912 | +0.109 U+ | fitted; k_s from the same surface at higher k_s+: the row tests the shape of the transition only; k_s/delta = 0.22: outer-layer similarity doubtful | none given |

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

Reference columns of SPEC section 7 absent: SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 34bb78581ed845b3b685489ecfca46fd59cf5ccd6e542893c70f98474c227e8c; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d

## Reported rows, never counted: k-omega 2006 (wall-bounded 1-D)

| row | centre | band w | status | value | start 1 / start 2 | signed error | marks | side values and profile errors |
|---|---|---|---|---|---|---|---|---|
| cp_corenflos.Retau_fixed.couette_type.typcou4 | 114.84 | 1.00% | reported | 133.683 | 133.683 / 133.683 | +16.41% | no second route | none given |
| cp_corenflos.Retau_moving.couette_type.typcou4 | 114.84 | 1.00% | reported | 142.24 | 142.24 / 142.24 | +23.86% | no second route | none given |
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

Reference columns of SPEC section 7 absent: SST 1994.

SHA-256: rows.json c5abb3beecd5e9ff09226bf354e2e41ed369aa8690c2bd58cde86ff3b2041f46; rows_f7_f5t.json 4277906810c80b74f335c05dd66fac7cc97455f5298dc8d92b9d2b368e18a58f; answers 34bb78581ed845b3b685489ecfca46fd59cf5ccd6e542893c70f98474c227e8c; b1d_score.py 64b34a733c87ced98f7727d13f9827b9eb5817305ec7b6c03fe12c5cb8a9f99d
