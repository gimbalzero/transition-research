# Box E: what is left on the machine that ran it (Marisol, 31 December)

The files of the run were still there at this check; nothing was deleted. `runs/` is not in git, so what is listed here goes when the machine goes.
Pushed: `data/` (averages, budgets, pairs, spectra, the words) and `data/E_series/` (all 94 series files, run.json, the run's logs).

**Making it again.** The committed program (commit of the run: cfd8419) and `start_E.xz`, seed 13, by the commands of `amendment_E.md`:
about 15.5 h on 4 threads for the run (40057 steps at 1.396 s), then about half an hour of averaging. The same bits on another machine have not been checked.

## Large files

- `ckpt.npz`: the final state in double precision. Only by running E again.
- `E0.npz`: the start state. In seconds: `chdns_tile.py` on A40.npz, seed 13.
- `A40.npz`: A at t = 40, rounded. In seconds: `chdns_pack.py unpack` of the committed `start_E.xz`.
- `E_spectra.npz`: nothing lost. Pushed as `data/E_spectra.npz`, repacked with LZMA (np.load reads it), every array equal (so another hash).

| file | bytes | sha256 |
|---|---|---|
| `runs/chdns/E/ckpt.npz` | 97664296 | 4897d19f8dcd6294069ae6d2ed52114cffb840b764b5f2a1fc3d5ab397748cbe |
| `runs/chdns/E0.npz` | 97664296 | 8b82e8aaf456f4bd822ba9b4415fdc4f3ee81af6163ec3573bf71b90c1606ffe |
| `runs/chdns/A40.npz` | 24324392 | fed82f47b2fe1acd0943230de0d7a4bfd623d21078748c1771138200cc6280c7 |
| `runs/chdns/out/E_spectra.npz` | 5075040 | de66d891a496d1046c29ec3384e628f15382922dad06c3581aad5042e45f3b57 |

## The 200 snapshots (single precision, one every 0.25 from t = 0.25 to 50)

Made again only by running E again. All concatenated in name order: sha256 a60dee3897238ac61789d1e1fdb607e2d26bf6f01f275dcfde431dc36c988904.

| file | bytes | sha256 |
|---|---|---|
| `runs/chdns/E/snap_00001.npz` | 48834856 | c6f5f7f95f8db93579d443a7aaad7244bb0f33de1f722c5f45b4b592ea90602e |
| `runs/chdns/E/snap_00002.npz` | 48834856 | 0ef670e3c6c2ae02bcbbd2ae5fc22b208201b80d1a17666889d1c8f2c6f912a2 |
| `runs/chdns/E/snap_00003.npz` | 48834856 | b6c323c69d2bf6b963b20df2086617b7ecfb24a5e531a1779ae1a27a0c7c078c |
| `runs/chdns/E/snap_00004.npz` | 48834856 | 0cdf7377ca9c52b14ee54982f7aae4b61116f23c6b6a430faa1dc23fb9769bd6 |
| `runs/chdns/E/snap_00005.npz` | 48834856 | 62b2d74c3329ad86aca068f9d8ef5c63ec85fa60d503b173e108714e73b12f3f |
| `runs/chdns/E/snap_00006.npz` | 48834856 | c37498464e84bc29e5392b7895904faf7ea66b5fe936b459368ddddc6cf1a0af |
| `runs/chdns/E/snap_00007.npz` | 48834856 | 5c5e0c0565ee44259ae3e787ce7076611453b46cc0b1b66da545f921b1c6dd4f |
| `runs/chdns/E/snap_00008.npz` | 48834856 | 54b470a8db3000f689fa53a19b75c4dadd5252b2a2365d6b109e177da38fa038 |
| `runs/chdns/E/snap_00009.npz` | 48834856 | 572cb3815043d4b5daa33eee758f70c367e0078f08a5a378d3a6359c99ba65b6 |
| `runs/chdns/E/snap_00010.npz` | 48834856 | e783b3a054ca471a75e0505933de823e6bb36da93c1fc91b0b81b9b7b790fc46 |
| `runs/chdns/E/snap_00011.npz` | 48834856 | d828de400d57107ec909bfc23006154562cac3967ace768976832b63c22a9560 |
| `runs/chdns/E/snap_00012.npz` | 48834856 | a94f55ecf60557a1d2254c4e74e27a551dbca423644560fbc8e5c2472a845735 |
| `runs/chdns/E/snap_00013.npz` | 48834856 | 3467a0a810af9818afe996471f8fd767632bd2d138befb9dd9f8f529d7203e47 |
| `runs/chdns/E/snap_00014.npz` | 48834856 | 4fbc5b3ef6bca39f7681341f49e804a7851a8a66be50ecb6af068dfd75885c12 |
| `runs/chdns/E/snap_00015.npz` | 48834856 | 910c0240c83e489e693516ad1e86522e618125bd71e1db56194df89a981dfda0 |
| `runs/chdns/E/snap_00016.npz` | 48834856 | cabca70643a24158b74d028e750025bdaedbf7f6d7d9b99443c546eae9016812 |
| `runs/chdns/E/snap_00017.npz` | 48834856 | 19df98069acdd254efa14ba3378f7059de35aacd551ef289571eed434353ffed |
| `runs/chdns/E/snap_00018.npz` | 48834856 | 359803e8678bf991bd0d106da5d964a7129394408ec8f1657762a3e577a18dad |
| `runs/chdns/E/snap_00019.npz` | 48834856 | a9cb98519a4f3dc51ef75cb2c5a71e9693ce5206fabcfcb3dc2f93bca4dd62ab |
| `runs/chdns/E/snap_00020.npz` | 48834856 | 058c8a02a426ac78d23e775d1451d80ef75b6726dd867bfde23d185066ce8957 |
| `runs/chdns/E/snap_00021.npz` | 48834856 | a06d8479a3cc72829db35b7a667c59a1d30480a2ad5b57abf5b461bc3206b3d0 |
| `runs/chdns/E/snap_00022.npz` | 48834856 | 9dd530b9e878fba2563734e9706f6c8473920800cee97528b7287b7435dc2cb5 |
| `runs/chdns/E/snap_00023.npz` | 48834856 | 733989f89fe358dc4069641542aa264b7b4804098a897ae893bb03e972a3a8a3 |
| `runs/chdns/E/snap_00024.npz` | 48834856 | f0b34ccd4704d7f27eed0c70e9ecc11c81f78806ad5e7834163977b11d06a44e |
| `runs/chdns/E/snap_00025.npz` | 48834856 | 68899171d8f63fe8731d3cdd06fe914b87971824adf62ca1d36104da96eb3ab2 |
| `runs/chdns/E/snap_00026.npz` | 48834856 | 9e13e6a7c84acae2ed2bdfa4480a841de02e660de088331fd55a6462f0cafd41 |
| `runs/chdns/E/snap_00027.npz` | 48834856 | d1e77012812ad54f5d770295c021aa2ad366cf0ed67a45c478395f3e4dfc079f |
| `runs/chdns/E/snap_00028.npz` | 48834856 | 0d6f8701f2b21e022758a0b4e552b4273c06bf38645ba054716e762e0164e0e8 |
| `runs/chdns/E/snap_00029.npz` | 48834856 | ea20f8ca3f025ca3dc0d0fdb91ba8027ad089e0d4b3f5cdc761bc13a2e1bce04 |
| `runs/chdns/E/snap_00030.npz` | 48834856 | e9d825ad2536f4701d49ad42d28753daffe25e664c1287120c8f601e66b73d77 |
| `runs/chdns/E/snap_00031.npz` | 48834856 | fb69b414756f31212a3c9816093e677fcccfeca75f5d4987068089d03bfe3551 |
| `runs/chdns/E/snap_00032.npz` | 48834856 | c2745d41ea268c5838126b930cd7dd1165eab51bb8fa4c13cb1749f06d858bf2 |
| `runs/chdns/E/snap_00033.npz` | 48834856 | 409d04d174a29c6ebc56711969f4ac26683503cfb6c668436d87924b92813de4 |
| `runs/chdns/E/snap_00034.npz` | 48834856 | ff400113e747ac86eb139004dac743c76e837c860e6c74ddd7c9ab82d8c69f03 |
| `runs/chdns/E/snap_00035.npz` | 48834856 | 5931b26a7b8a29e1a53a21c99b527d360b25de3d7e3ca7884bc7a9dfa60b60f9 |
| `runs/chdns/E/snap_00036.npz` | 48834856 | b209ebff354b81bc0be9cd5964a97879bad50965e13fb58f8b467bb127c0e5f6 |
| `runs/chdns/E/snap_00037.npz` | 48834856 | 0dede0f744f5c734619e1843230948901cd3aca5c35d67ef00e28b368b727365 |
| `runs/chdns/E/snap_00038.npz` | 48834856 | 8244a807b51358a4ebee1c4a8dffded78bef6f6ba66703953853cedef9ce7f16 |
| `runs/chdns/E/snap_00039.npz` | 48834856 | 1295ebf590aa7dbe07f30f6c7e75ca5b49b12fc036d1b3fc044c1b2c6eaba98c |
| `runs/chdns/E/snap_00040.npz` | 48834856 | 74ece8d87cc822a84a04d877ca7ddfc4122b44b1f9ab6ec3349589f0c91ce376 |
| `runs/chdns/E/snap_00041.npz` | 48834856 | a834b3361813f6dfcfdc705f83400010b07ee04c9ad6cf508620146c0c5004c1 |
| `runs/chdns/E/snap_00042.npz` | 48834856 | 621588feb946e6b48a2302f9e59b38457141f897000d695311cd0828e640be72 |
| `runs/chdns/E/snap_00043.npz` | 48834856 | f638f5028655e33165deaa357fd78690ce92fce6517522bec121c91a92b9c064 |
| `runs/chdns/E/snap_00044.npz` | 48834856 | 953e20feb4671b58ac744bdf20997e27c8a781d178f4ac7220995317600368be |
| `runs/chdns/E/snap_00045.npz` | 48834856 | caa994ec0f83b67c8fe82ff278c51bd99d1066bc41971b0701a61af2129c3ce7 |
| `runs/chdns/E/snap_00046.npz` | 48834856 | 178e62518a2b4226d6784075e479000190045ec029b7cb1d905ebe09f90075ef |
| `runs/chdns/E/snap_00047.npz` | 48834856 | 5d17220420666e77ee5cb217eb27a91643c0e98efa33ca4b4bc8357af6e4e7ea |
| `runs/chdns/E/snap_00048.npz` | 48834856 | 64deec3b1ca851447893fee2ba82bdd57a080f57b08b5b6800165405ccd6406b |
| `runs/chdns/E/snap_00049.npz` | 48834856 | 0cc4ddc4ea557af7573975ea24ecd0d1bce1b65eaee5a98de3fc7bec907a92b4 |
| `runs/chdns/E/snap_00050.npz` | 48834856 | 239b75b27934031fb1468c8736ee7d749512dab7086437b7e8769f440bee248a |
| `runs/chdns/E/snap_00051.npz` | 48834856 | 078517d394638aa27d2b19082e853cbf3969afad207351459d6fd880dd888926 |
| `runs/chdns/E/snap_00052.npz` | 48834856 | 5aaf15db5f39fad4bc438efa8858624034af8bbff145c09fe8aa4554a1ae2440 |
| `runs/chdns/E/snap_00053.npz` | 48834856 | a8a2c7a3f58d6c66c9b0fd723811128cea6b99d52a7f7e8b509e5e51f2f68312 |
| `runs/chdns/E/snap_00054.npz` | 48834856 | 3a9487ecb8963558a3136b3dc611437a90aba1ca777ce34c98a64105a23ed807 |
| `runs/chdns/E/snap_00055.npz` | 48834856 | cbd3ba952e42f6087390d32109af6993c3daad95737fdc8dbffeed76ed55f3c5 |
| `runs/chdns/E/snap_00056.npz` | 48834856 | c0fa14ddf960b5b1556e457499b848f186a20b054fd0b2e76c95c2fb286bb9da |
| `runs/chdns/E/snap_00057.npz` | 48834856 | 57ce800d67c7a133567ab9fcd3205f9fc5ac6517fa60c7dfd3aa0602efcfb489 |
| `runs/chdns/E/snap_00058.npz` | 48834856 | e1aa25f9b659c0ac1211da6ff6220c4e4cc4d8272bb760961a38fd66c1551b3d |
| `runs/chdns/E/snap_00059.npz` | 48834856 | fcedbcf1a73cda727686894eb0a896b1994579fa34136eeff13fbefad044072b |
| `runs/chdns/E/snap_00060.npz` | 48834856 | d95baedc6d49a9e60e34b540649546c7cf95dd0978105cbf9eca1f8e5a26f6dc |
| `runs/chdns/E/snap_00061.npz` | 48834856 | b047d8d678460fbd85a31a5cf74fae3b5d2ba2c73d0e06ea16d18e6c3942d96c |
| `runs/chdns/E/snap_00062.npz` | 48834856 | b6169168f165394ef519d6eac7dd5dc204160c18719c5bfa39dcc34cef0c2e91 |
| `runs/chdns/E/snap_00063.npz` | 48834856 | 74d89c81a0400367d4d1a6af9b04fa89333a8c8d4f486b36c86c225858349238 |
| `runs/chdns/E/snap_00064.npz` | 48834856 | 913608f371c3a0e53782b4e24e0fdff4e10e963b336a9c0c5fce1210262b0d1d |
| `runs/chdns/E/snap_00065.npz` | 48834856 | 6dd9e6c7b1a13e33d66eff08afd21e9ba8457e27661376df0b514a7069757b8b |
| `runs/chdns/E/snap_00066.npz` | 48834856 | 6f4086ffbd5e1f4785140aa8e89d8f029692f39067df56b1411493a5063fcc50 |
| `runs/chdns/E/snap_00067.npz` | 48834856 | 9451369230f8fc8779b85886668d9e2f713eabd9aa4da09e16828f4282903574 |
| `runs/chdns/E/snap_00068.npz` | 48834856 | 9064b6593e34c64c59f2e39434317215f55f24ee37b26485809a077a9df3a095 |
| `runs/chdns/E/snap_00069.npz` | 48834856 | 9b0b9e6ee5bc7063de492aaed9ccdd0c6d0785f9455244619bb3f0069e7f508b |
| `runs/chdns/E/snap_00070.npz` | 48834856 | 58a0d2ff3a1b7573c6ba5c84fd6e042f86183f37e66333f652fa97aa307f27f9 |
| `runs/chdns/E/snap_00071.npz` | 48834856 | c071bf9ea15d19cd4811a1ed7c124afd948ba2ae30d0cf6437364c24838e4bc2 |
| `runs/chdns/E/snap_00072.npz` | 48834856 | 8e1ee4f1c936eeb56c1145ce40099a1c588ff4576f89f01a93cbe780ae69e6b8 |
| `runs/chdns/E/snap_00073.npz` | 48834856 | de239787a4e268f30407ed8a327cc13fad5ee0dc9960feb2cc1142b1b94acbb3 |
| `runs/chdns/E/snap_00074.npz` | 48834856 | b11e610ebe8933934a47d33c9cd80815b5c7c005d20644a09a0064b6c2997013 |
| `runs/chdns/E/snap_00075.npz` | 48834856 | f09fc5206505e7f178fe734ca4f77ba2800d0ba2f7cdeef1fd94b3f71e74c133 |
| `runs/chdns/E/snap_00076.npz` | 48834856 | d1754ddca3a05b74108202715eac473a73566cd79e6d101ced415ad765957cc0 |
| `runs/chdns/E/snap_00077.npz` | 48834856 | ec745664a1eebd4440353ba972e18d5ef0673c7b4e3dea9da58fd62a24152d9c |
| `runs/chdns/E/snap_00078.npz` | 48834856 | 14587437aa3d3a4b4321150c9ec1c66265c64c133957a376c5459d8536fecda7 |
| `runs/chdns/E/snap_00079.npz` | 48834856 | 203934cb677b49c0d5f78e64d10b01263dc1a6ab0d4b4865e1a1aea1716d5078 |
| `runs/chdns/E/snap_00080.npz` | 48834856 | 2a969d4e5fdcd728216847a6e69abc8630315e2911dcd36204919cb5e4428ff2 |
| `runs/chdns/E/snap_00081.npz` | 48834856 | c524f511503918068cb1660a425a4221bc75905f4ff20dacb8bbb7da4cdb2463 |
| `runs/chdns/E/snap_00082.npz` | 48834856 | 1a293fce176785a8285633d40ebac8bbadf2af53f2116c6302af055f66aef97c |
| `runs/chdns/E/snap_00083.npz` | 48834856 | fa0051afb24cf0b2da45b07b54a38920278e2c99bc5b6b6281dd7c6cb8e88c60 |
| `runs/chdns/E/snap_00084.npz` | 48834856 | 584872a250ca237a7d99e5ae7aa02a6082d11d262420a8f1cd0d3919ca8a46f9 |
| `runs/chdns/E/snap_00085.npz` | 48834856 | d01be7cd4d7aca68bddc3b1498e619c3a55814104814a7f1a57a3c33973044e0 |
| `runs/chdns/E/snap_00086.npz` | 48834856 | c7ebcb0a31060cd3aff7b98239395270f8acba828c365a7c1e7d07b42e1f2658 |
| `runs/chdns/E/snap_00087.npz` | 48834856 | 23411898e27b5829d0cb23ed7de733df57c9fdb628cc10492527e3b8100cb29c |
| `runs/chdns/E/snap_00088.npz` | 48834856 | 585f3a1961699675a50feb4f065dd21f27ee0660f6b8d7f146fee898822707e6 |
| `runs/chdns/E/snap_00089.npz` | 48834856 | 7f85cd241f8dfa6747256d066e1e688fa3b7657d667c24e3d98684638f63e2f9 |
| `runs/chdns/E/snap_00090.npz` | 48834856 | 652904b182c3bdd0675bdf56a94fd3fea7271a299af49c34ba36fbd1809307bc |
| `runs/chdns/E/snap_00091.npz` | 48834856 | 9acfc9e0e31cbff264dcb799899a74b71745e656c0adcbe1bda46774ce4fdf67 |
| `runs/chdns/E/snap_00092.npz` | 48834856 | ba476ebe718c505ec4de800313bc7b116ffe94f314c311678803b6fd9e46a1e7 |
| `runs/chdns/E/snap_00093.npz` | 48834856 | 49dc61cee20f8c8e56a1490a3d4481c52774f1670ef5f9ab276d9ba162febc80 |
| `runs/chdns/E/snap_00094.npz` | 48834856 | 1e38a0fdef268abbc1d92e8b471c668e65c116b4893f29b775b14abfe0171296 |
| `runs/chdns/E/snap_00095.npz` | 48834856 | ae6661a5e66f7dad83d48a4ff3e916ef4835e115d08d258f4ea9dc1c162b3ebd |
| `runs/chdns/E/snap_00096.npz` | 48834856 | 822bdc8d9f84d8661a8d29c76af0d7de8affacb8d5e01e1ace346453a4c41be0 |
| `runs/chdns/E/snap_00097.npz` | 48834856 | 1074fa0fe79146c4d8167a3fcb6c60324302c32aac3a2796798c8f7545e3aaa5 |
| `runs/chdns/E/snap_00098.npz` | 48834856 | a5125e91fe823a987da30209e2aede89bfa909d1e581fecfb156b8bc31908b91 |
| `runs/chdns/E/snap_00099.npz` | 48834856 | 7c11353cb21657cf55831c9558a737a55204146b4ed09c14a1f453beb739913f |
| `runs/chdns/E/snap_00100.npz` | 48834856 | fc1cd780b9dc8adcd47341fc7eb75691c2dcd13f463070e3724947a08be2b1ee |
| `runs/chdns/E/snap_00101.npz` | 48834856 | 3247403ebc09a6acd0f4926c05539419fd4456fee5c3e51a8db052506e9e9417 |
| `runs/chdns/E/snap_00102.npz` | 48834856 | b88a5f11c4150771f16c3537442937e8c839499c51c6bafcf0b5bbf9f0fb8ea1 |
| `runs/chdns/E/snap_00103.npz` | 48834856 | 28a929a3a24d7ea48f348b9c7201fe6b77554b7bebd29f1891f331c782eeed81 |
| `runs/chdns/E/snap_00104.npz` | 48834856 | e47c4d0ea7b4a6e141b4f92ee95198eba3624f727ee9578a1bbccdba89826db4 |
| `runs/chdns/E/snap_00105.npz` | 48834856 | 9fb1d44f5e8730299ce113ffb9c6125088e7510156556adb4e8b429695aa2470 |
| `runs/chdns/E/snap_00106.npz` | 48834856 | 24a463e3eacd1d4ae8ed6101f56ae8e8f70751bbe719f4744972ee2b82fe400f |
| `runs/chdns/E/snap_00107.npz` | 48834856 | 742e22e29957050f8ee707ef80a1e8c8f41cc7bcdd4a980c3288395787a6796d |
| `runs/chdns/E/snap_00108.npz` | 48834856 | e57bc7132cfd03a03267ebc0c7a68ec89e3a4e985b2ab3382e6e4925729870f2 |
| `runs/chdns/E/snap_00109.npz` | 48834856 | 54a87a9a83be96fb42d208a6c1828d08ba638eb9ddd1d3b11838dbd9eff0a737 |
| `runs/chdns/E/snap_00110.npz` | 48834856 | bf2e639ba0b1c7715f8ca8abda6d0baec8fd69cbf6daffe9a81c733923dceed2 |
| `runs/chdns/E/snap_00111.npz` | 48834856 | 26b418cfbdf2668692b32ac119e150f056b0995bb9933a829ff83c57c9a8decb |
| `runs/chdns/E/snap_00112.npz` | 48834856 | a7fe233a9ba3638ddc2f521626bc3668293ba80171c1cba7e97e415c5a168ccf |
| `runs/chdns/E/snap_00113.npz` | 48834856 | 1888e65c50bef61d547f824ab361a144435c2fd9a6a014fe0f968c36407f92d6 |
| `runs/chdns/E/snap_00114.npz` | 48834856 | 38de3907ce0ad175f53f4e122d30d064bdda4e5149e179b476540315e0391693 |
| `runs/chdns/E/snap_00115.npz` | 48834856 | 435606a32f9379d704ba4ed6f9bf6d1b45dc556f0b6118f7f5a10fa9daaa8f59 |
| `runs/chdns/E/snap_00116.npz` | 48834856 | fa960db4a749e09516a9e13e74a845a41a679065ff24448ce7ccd430d396f5d5 |
| `runs/chdns/E/snap_00117.npz` | 48834856 | ee908f4391392575144c1787e1c16f6d7fe6b14e50128ad2cff33ec0ea725648 |
| `runs/chdns/E/snap_00118.npz` | 48834856 | 007c8b450aa01c108bf26aafdb37a8a2ac2f0c34ab0a87b07421c4a9840cb321 |
| `runs/chdns/E/snap_00119.npz` | 48834856 | 831d4c726d785a00d60020b44e58fc48584068f51fb4791807b3afaf78bdbe16 |
| `runs/chdns/E/snap_00120.npz` | 48834856 | 39941c600edcaf0d07fd684bffc578cca01dc3556e8cd02c8b1ae44d2cfe955b |
| `runs/chdns/E/snap_00121.npz` | 48834856 | 063e46777d5b065d35d9726cf9ada74f911e09e28ce5761fc7f9b2b39a443133 |
| `runs/chdns/E/snap_00122.npz` | 48834856 | c33ff74aff846449f0caf40fa6d878d5425e1540f512568c1d34e8c6443cbed5 |
| `runs/chdns/E/snap_00123.npz` | 48834856 | ca34ab6d3b9de5d61d7b628baa432d64a552f55a057123d4e7c226fa9d945723 |
| `runs/chdns/E/snap_00124.npz` | 48834856 | 0dde6cdf8a82af6b38d082e493fab4199a49596a3bd4e2c43763281523e4512b |
| `runs/chdns/E/snap_00125.npz` | 48834856 | c570a69193be4ab22d593725aa24d5a299680721eba879e48b63ad7997517356 |
| `runs/chdns/E/snap_00126.npz` | 48834856 | a9306b6bdfbf4e79d5311352c5d62d700ee6c7fd60d10074efa9c93fa164256c |
| `runs/chdns/E/snap_00127.npz` | 48834856 | 14d0987cd20422093d0a9dcf74b6b2f22ea73cdf985663caa5051c20eecb110d |
| `runs/chdns/E/snap_00128.npz` | 48834856 | f1fb52effdf743e539c4d2f62797caef91dd955419a3476bdf4fd2f8cefc08dc |
| `runs/chdns/E/snap_00129.npz` | 48834856 | 9213d7af236a5f5626fbc13349ba4cfdfd53062de60ed8e3016084305ff33b49 |
| `runs/chdns/E/snap_00130.npz` | 48834856 | e557e04310b9286d69c3b888d91838d1ba70cc66792a2ccf235879163b2d2c13 |
| `runs/chdns/E/snap_00131.npz` | 48834856 | a1320d8bacd9eedf7d152ee29c708ac134699d68afb03ed23666b13301eee660 |
| `runs/chdns/E/snap_00132.npz` | 48834856 | ce4b4f22be7859833f64d8718ac0e33a070f497b3f3125c85860e2a9c9142c2a |
| `runs/chdns/E/snap_00133.npz` | 48834856 | 655a9d5c852c18ff0788d0020c4e6aa0fc2da80465e4e5695aadb954f107154f |
| `runs/chdns/E/snap_00134.npz` | 48834856 | 4a2b67dbc4f6d126cb4fd441b7845d4ee369d02d87a3989e7e8e6ed019373e5d |
| `runs/chdns/E/snap_00135.npz` | 48834856 | 2a18c4120d5ff6c991f51ed061b6c0827540eb2689b3d947fa1ee4b7fb771647 |
| `runs/chdns/E/snap_00136.npz` | 48834856 | 624cb7017a3de9cd93109cf8f5c2fbb6c1896b692f23a77eefcbba557c2f38be |
| `runs/chdns/E/snap_00137.npz` | 48834856 | f5c16168d962d63d3b1acf587c230d2152da5609230b6f0846dc159c31cd6340 |
| `runs/chdns/E/snap_00138.npz` | 48834856 | cff064394c927e40caaf0a3b25b701212753a7bbb0032d3436c30adf2e2d3e10 |
| `runs/chdns/E/snap_00139.npz` | 48834856 | 8c33f2f66941e531b6ca7f0d38dc05906eea401d97bbec2cfce05daef858034c |
| `runs/chdns/E/snap_00140.npz` | 48834856 | 7a94d1d37c3e5ba932031b24032c717ae5fd603105ab0c66e4b28fcdb8279e74 |
| `runs/chdns/E/snap_00141.npz` | 48834856 | 8395a2231356f266ae1f9c85ed5a8c85b1a69865495cfd565ac51fecd8433c91 |
| `runs/chdns/E/snap_00142.npz` | 48834856 | 7f423c3a358c6c44d03a770a41d4f7e95b1b7241d74ac3691dbe7db007cbef04 |
| `runs/chdns/E/snap_00143.npz` | 48834856 | 5ae107d21349068f060d20174d1e4c3e04c24de5a4cc654b18a818ea0d9d9f37 |
| `runs/chdns/E/snap_00144.npz` | 48834856 | 6edd829b5da5bd24868b37c4ada088d6367af693c9f6e98965b70e80f3f86106 |
| `runs/chdns/E/snap_00145.npz` | 48834856 | f84fbe10f4a5c2a4eebab8b93860db3bfcd8f44df6b21245d9df80a3da40c044 |
| `runs/chdns/E/snap_00146.npz` | 48834856 | eb2485d2ac943c0178c739e3ce8d1b48d73a645f715afb3386539f82a03424c9 |
| `runs/chdns/E/snap_00147.npz` | 48834856 | b7a0c29957a1adb82793ae995136eb0e6ee26b79a7bbfd9876a435b0cb56bc2d |
| `runs/chdns/E/snap_00148.npz` | 48834856 | 415e696054e26151cc004a14bd9503228c67c48d15d797b16307632f1de3adca |
| `runs/chdns/E/snap_00149.npz` | 48834856 | 70239ca8a007d28415cfa1c74bec46e3bcb9118c54ac3d7b0b0f08d33ab14e5e |
| `runs/chdns/E/snap_00150.npz` | 48834856 | d04087dedc9ac6f50e62c8a9c57e2f5f9439c631bea740c63350214fa9708888 |
| `runs/chdns/E/snap_00151.npz` | 48834856 | e36ce733083248a05af613b323bdf50ecdb4d0a90b0710b921bec795eca81c01 |
| `runs/chdns/E/snap_00152.npz` | 48834856 | 43c2df6a8073027dcf9b07ec263af051492b68f51cf198cb405d22bf6127e513 |
| `runs/chdns/E/snap_00153.npz` | 48834856 | 5cc161a7f7b9616c22662a718af33e34a9fd84610af1450e98ae5541a5bbaac7 |
| `runs/chdns/E/snap_00154.npz` | 48834856 | e97e0090a8479cedb7e7feb4abd5dbbd1adb615b4fec9893e375a04e4d10d417 |
| `runs/chdns/E/snap_00155.npz` | 48834856 | 8b1cd15a0e4183154b622cab4bff5f5135d75d4cd84f2a67e022fadc5a51a685 |
| `runs/chdns/E/snap_00156.npz` | 48834856 | 3ab861a5db70d55c5a3ed6c89b353a9843620db8b762f0be005d7d0b50837f2e |
| `runs/chdns/E/snap_00157.npz` | 48834856 | 65a8b3fae11dee7fc9ec4b5a75659095f5e8bf195646142e0d83f1a5bcf1d06a |
| `runs/chdns/E/snap_00158.npz` | 48834856 | 668ab03a0fc8d8f65452919696e8ab0da538428e00725ef9f4425b1993f0af8f |
| `runs/chdns/E/snap_00159.npz` | 48834856 | d83fac87b936755ee144a357b11ffef6f980663151cf46de077e2b9c66f5025c |
| `runs/chdns/E/snap_00160.npz` | 48834856 | e7d4a6ef29c27fb950882a3c6f347d87fb413b900a5edca30d703d1cc74399eb |
| `runs/chdns/E/snap_00161.npz` | 48834856 | d33d8782ee943331e11010b8abd96eaff9d6d3ee4d53c4d7f25db2b0ee44516b |
| `runs/chdns/E/snap_00162.npz` | 48834856 | e7f589f0dd909723a9b5fb6d46ad3eb3bac1bb2bf9844605f57b070ea1ca5e3c |
| `runs/chdns/E/snap_00163.npz` | 48834856 | 0da9660d1791d8771f3e50d5dcc303af26cfb825178997ad75400236fc5fb6ac |
| `runs/chdns/E/snap_00164.npz` | 48834856 | 6869d47588d8ad848d94dbc34bcd5d614e2998b7c1c21b2fd16d7abbc4123fca |
| `runs/chdns/E/snap_00165.npz` | 48834856 | b0efd519fcd884fb70d76275551c98f2a296f84bf2af02fa4f7bd4abc9068a5a |
| `runs/chdns/E/snap_00166.npz` | 48834856 | 19e18965c4996b47be7140f5a84eccaae861a26cb23ea268501bef991e69ba9e |
| `runs/chdns/E/snap_00167.npz` | 48834856 | dd5e9278788edddd06abbc744ade93a90b63cbbed2f22b4ced658770ea6b3682 |
| `runs/chdns/E/snap_00168.npz` | 48834856 | 905db08674a13b48356347c2682d708e38a28b43214115b9ff4a38f34484a21d |
| `runs/chdns/E/snap_00169.npz` | 48834856 | e12c4f12213d1416de0095593bca1b9765439aa08487e56f442281e90e96aae1 |
| `runs/chdns/E/snap_00170.npz` | 48834856 | 465fbc0d1dc0dc645b468a72de75f5f09a41bad91a9b528ede8737c12be0d40e |
| `runs/chdns/E/snap_00171.npz` | 48834856 | e4a412a8ae9a3952fbd79413d079402e07fc96cc21a75cfb6896886f6edac3d7 |
| `runs/chdns/E/snap_00172.npz` | 48834856 | 5cb171cc1bb775cd7ce2c347a99b5f041c62c7dc64c8e8377215a711a65759f5 |
| `runs/chdns/E/snap_00173.npz` | 48834856 | c96c21e5c3874440cc64b7caec2b017f1e222f0fb29389adc523afedda7fe232 |
| `runs/chdns/E/snap_00174.npz` | 48834856 | 8b822463a93cfe4ba7239772e5eacd7f9a8eb73acb1abe6768d2dcfd65187acd |
| `runs/chdns/E/snap_00175.npz` | 48834856 | dffe9387311bfde561e64b91c48c8510a588eb59bdeeb07a5b73e46c0fc1652d |
| `runs/chdns/E/snap_00176.npz` | 48834856 | d4391e8e7f5f214653398a1573008d9c701b6b75a1b4c1dc790dcdcdee38288a |
| `runs/chdns/E/snap_00177.npz` | 48834856 | 390c6bcab1452720c5e61faf14d8937d82a9238783a6db6e01ff2af8bcfb91c0 |
| `runs/chdns/E/snap_00178.npz` | 48834856 | 3834159324eb76f7494ec91b146825609b4dbf2c2412d21b4b59a3d49f16709c |
| `runs/chdns/E/snap_00179.npz` | 48834856 | 47514cdbaf0a2adec7abeddf621b2fd131d4add2e36df80d01f470bff4fde9b1 |
| `runs/chdns/E/snap_00180.npz` | 48834856 | a3686cc77546dcdafab6d87d0f1bcd0f498ecbc2d9326c7a10d4d3c81651acce |
| `runs/chdns/E/snap_00181.npz` | 48834856 | b0f791423adaf0b20323d2f7c2eaf9736c6798926776108a7272ab09dfe84743 |
| `runs/chdns/E/snap_00182.npz` | 48834856 | 0e2ef34141f8ce304e8916cff76bce3e7e8a58ed9321afd077c15b6b8fda965f |
| `runs/chdns/E/snap_00183.npz` | 48834856 | b308a8c3fb43b5f5b89ebbc19bd3e73218b3775b58545ccb688dbc16a6fdaa32 |
| `runs/chdns/E/snap_00184.npz` | 48834856 | 738a115f54e76a567325cac4ab9d8a4f0b509ee177e12cc6a6c0650c416404a7 |
| `runs/chdns/E/snap_00185.npz` | 48834856 | 30707162db55b4a8390bbc1408ee0a86db11252211a3b128c2f5e9a52014800b |
| `runs/chdns/E/snap_00186.npz` | 48834856 | c0b885f5b50bece01959aa723e944ce8cc9c35fda397cca10d352146eac64c19 |
| `runs/chdns/E/snap_00187.npz` | 48834856 | 5f5ea23573a7fa8db7e8a88dfc92159f3a59b5f6a2f2e7b0adb03ee86bbd42df |
| `runs/chdns/E/snap_00188.npz` | 48834856 | c48879342a2d9e84133f057e2dd59686a9c498ee95db49fe08f9dbb015161eb2 |
| `runs/chdns/E/snap_00189.npz` | 48834856 | 17d6dde30e30e03c5e1cd9a0be5c5807f412cffcdc3fc43ed4d93937d4a4e68c |
| `runs/chdns/E/snap_00190.npz` | 48834856 | b6d1bcdbf6c5addddb46dd561429d4b0acde8a67c2068d6cd63b4c296d68d086 |
| `runs/chdns/E/snap_00191.npz` | 48834856 | 2d0a04566044048ecac547fb165cda32a5295eae8be1eafb7e00691926ca0332 |
| `runs/chdns/E/snap_00192.npz` | 48834856 | 75002b81865f492615e9dd8511afa0fc67f22f51aac5d773bea4105e8b803ddc |
| `runs/chdns/E/snap_00193.npz` | 48834856 | bdd0ea8e599de44f28a8a2cfe2b288d03b667da95b9a747dafcb7e7cd1079c4a |
| `runs/chdns/E/snap_00194.npz` | 48834856 | 2abb413eb246753ef3d338a5ab9262df71a8d5fca1dcc874d1960280d27090ea |
| `runs/chdns/E/snap_00195.npz` | 48834856 | 7efca903692c5731bb250874b1363b956ef70ebbeb278106ccc7d3e5bf680fa2 |
| `runs/chdns/E/snap_00196.npz` | 48834856 | b6a128f34503cfa467d17da2d81b2da83f80a67fd30ad6768eeeba5498c8618c |
| `runs/chdns/E/snap_00197.npz` | 48834856 | e3ed2f2e818bf62cf7aa97e95b9b1e0cceca28f473646c8c71f627f9517ebaa2 |
| `runs/chdns/E/snap_00198.npz` | 48834856 | b2bf9a398b4e726066410bacfe091be4060503f32befd142efbf15e712480365 |
| `runs/chdns/E/snap_00199.npz` | 48834856 | 1254cc4fcb3b9fc6330558b09449d68a497b46a67927975230fcc8183a4399af |
| `runs/chdns/E/snap_00200.npz` | 48834856 | b2e0d7407c7408e618252984161ec930df9b8bf419ad63f7c91f14e9baab80be |
