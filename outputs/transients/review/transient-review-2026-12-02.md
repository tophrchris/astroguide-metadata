# TNS transient opportunity review — 2026-12-02

> Review queue only. Nothing in this report is published as app-facing metadata or a notification.

AstroGuide catalog proximity is a smart-scope relevance filter. A **near-field match** is angular proximity only; it is not a host or physical association unless TNS explicitly supplies matching host evidence.

**Review evidence hash:** `64895da5ee2d885f`. This dated queue remains immutable evidence and keeps `reviewDecision` pending. Curated status lives in `transient-review-decisions-v1.json`; changed evidence resets an existing decision to pending. The generated runtime package includes only still-active approved decisions, so merging a synchronized review PR publishes that approved set through dynamic metadata.

## Summary

- 432 review opportunities: 22 urgent, 410 watch, 0 expired
- Recommendations: 21 approve, 411 hold, 0 reject
- 432 eligible opportunities retained; requested summary limit: all (no candidate truncation)
- 931 staged rows collapsed to 865 unique TNS objects (66 duplicate/change rows)
- 2 known contaminants rejected before cross-match

## Review queue

| Priority | Candidate | Type | Age | Disc. mag | AstroGuide subject | Separation | Relationship | Score | Action |
|---|---|---|---:|---:|---|---:|---|---:|---|
| urgent | [SN2026ajxw](https://www.wis-tns.org/object/2026ajxw) | SN II | 17 | 18.22 | IC750 (Galaxy) | 0.12312° | near-field match | 100 | approve |
| urgent | [SN2026aktu](https://www.wis-tns.org/object/2026aktu) | SN Ia | 8 | 15.64 | NGC5054 (Galaxy) | 1.78838° | near-field match | 100 | approve |
| urgent | [SN2026aksh](https://www.wis-tns.org/object/2026aksh) | SN Ia | 6 | 17.98 | IC2104 (Galaxy) | 1.67711° | near-field match | 98 | approve |
| urgent | [SN2026aimo](https://www.wis-tns.org/object/2026aimo) | SN Ia-CSM | 26 | 16.71 | NGC4691 (Galaxy) | 0.52514° | near-field match | 97 | approve |
| urgent | [SN2026aknq](https://www.wis-tns.org/object/2026aknq) | SN II | 9 | 17.99 | NGC1367 (Galaxy) | 0.76736° | near-field match | 97 | approve |
| urgent | [AT2026akvi](https://www.wis-tns.org/object/2026akvi) | transient_candidate | 7 | 16.3 | IC4682 (Galaxy) | 1.39542° | near-field match | 93 | approve |
| urgent | [SN2026akoc](https://www.wis-tns.org/object/2026akoc) | SN Ia | 9 | 16.69 | NGC5377 (Galaxy) | 1.96450° | near-field match | 90 | approve |
| urgent | [SN2026alof](https://www.wis-tns.org/object/2026alof) | SN II | 0 | 18.08 | Spirograph Nebula (Planetary nebula) | 1.69369° | near-field match | 88 | approve |
| urgent | [SN2026ajjz](https://www.wis-tns.org/object/2026ajjz) | SN Ia | 24 | 18.38 | IC656 (Nebula) | 0.87219° | near-field match | 87 | approve |
| urgent | [AT2026alqw](https://www.wis-tns.org/object/2026alqw) | transient_candidate | 2 | 16.66 | SN 1994I (Galaxy) | 1.57846° | near-field match | 83 | approve |
| urgent | [AT2026ahzh](https://www.wis-tns.org/object/2026ahzh) | transient_candidate | 29 | 18.28 | NGC3665 (Galaxy) | 0.91144° | near-field match | 82 | approve |
| urgent | [AT2026aktv](https://www.wis-tns.org/object/2026aktv) | transient_candidate | 8 | 17.6 | IC4221 (Galaxy) | 0.97309° | near-field match | 82 | approve |
| urgent | [AT2026akhc](https://www.wis-tns.org/object/2026akhc) | transient_candidate | 13 | 18.43 | IC 4168 (Galaxy) | 1.48978° | near-field match | 75 | hold |
| urgent | [AT2026akhs](https://www.wis-tns.org/object/2026akhs) | transient_candidate | 14 | 18.03 | NGC6958 (Galaxy) | 1.67482° | near-field match | 75 | approve |
| urgent | [AT2026akqe](https://www.wis-tns.org/object/2026akqe) | transient_candidate | 8 | 17.34 | IC947 (Galaxy) | 1.43560° | near-field match | 75 | approve |
| urgent | [AT2026akqu](https://www.wis-tns.org/object/2026akqu) | transient_candidate | 8 | 15.4 | Caldwell 105 (C105) (Globular cluster) | 1.90154° | near-field match | 75 | approve |
| urgent | [AT2026akxe](https://www.wis-tns.org/object/2026akxe) | transient_candidate | 5 | 18.34 | NGC5665 (Nebula) | 1.85813° | near-field match | 73 | approve |
| urgent | [AT2026akzd](https://www.wis-tns.org/object/2026akzd) | transient_candidate | 6 | 18.49 | IC2069 (Nebula) | 1.32928° | near-field match | 73 | approve |
| urgent | [AT2026alae](https://www.wis-tns.org/object/2026alae) | transient_candidate | 3 | 17.5 | IC1988 (Nebula) | 1.22357° | near-field match | 73 | approve |
| urgent | [SN2026akbu](https://www.wis-tns.org/object/2026akbu) | SN Ib | 16 | 17.79 | Lynds Dark Nebula 1480 (LDN1480) (Dark nebula) | 1.00138° | near-field match | 72 | approve |
| urgent | [AT2026akof](https://www.wis-tns.org/object/2026akof) | transient_candidate | 10 | 17.9 | NGC1890 (Open cluster) | 0.42602° | near-field match | 72 | approve |
| urgent | [AT2026akxm](https://www.wis-tns.org/object/2026akxm) | transient_candidate | 5 | 18.05 | Lynds Bright Nebula 857 (LBN857) (HII) | 0.29121° | near-field match | 72 | approve |
| watch | [SN2026aiol](https://www.wis-tns.org/object/2026aiol) | SN IIb | 27 | 19.29 | IC1231 (Galaxy) | 0.00433° | near-field match | 100 | hold |
| watch | [AT2026akxn](https://www.wis-tns.org/object/2026akxn) | transient_candidate | 7 | 19.47 | IC 74 (Galaxy) | 0.20682° | near-field match | 93 | hold |
| watch | [AT2026alpy](https://www.wis-tns.org/object/2026alpy) | transient_candidate | 0 | 19.46 | Perseus A (Galaxy) | 0.20108° | near-field match | 93 | hold |
| watch | [SN2026albk](https://www.wis-tns.org/object/2026albk) | SN Ia | 3 | 18.83 | IC 1906 (Galaxy) | 1.43716° | near-field match | 88 | hold |
| watch | [SN2026aitl](https://www.wis-tns.org/object/2026aitl) | SN Ic | 28 | 19.38 | NGC3938 (Galaxy) | 0.67438° | near-field match | 87 | hold |
| watch | [SN2026akbo](https://www.wis-tns.org/object/2026akbo) | SN Ia | 15 | 18.76 | NGC3344 (Galaxy) | 0.96185° | near-field match | 87 | hold |
| watch | [SN2026aioe](https://www.wis-tns.org/object/2026aioe) | SN Ia | 25 | 18.57 | IC 1331 (Galaxy) | 1.19750° | near-field match | 80 | hold |
| watch | [SN2026ajdq](https://www.wis-tns.org/object/2026ajdq) | SN Ia | 22 | 19.19 | IC 1600 (Galaxy) | 1.96019° | near-field match | 80 | hold |
| watch | [SN2026akqi](https://www.wis-tns.org/object/2026akqi) | SN Ia | 10 | 19.49 | IC 1863 (Galaxy) | 1.79631° | near-field match | 80 | hold |
| watch | [AT2026akru](https://www.wis-tns.org/object/2026akru) | transient_candidate | 7 | 18.8 | NGC3953 (Galaxy) | 0.41812° | near-field match | 80 | hold |
| watch | [AT2026akux](https://www.wis-tns.org/object/2026akux) | transient_candidate | 7 | 19.34 | IC 56 (Galaxy) | 0.52896° | near-field match | 80 | hold |
| watch | [SN2026akwj](https://www.wis-tns.org/object/2026akwj) | SN Ia | 9 | 19.03 | IC209 (Galaxy) | 1.10033° | near-field match | 80 | hold |
| watch | [SN2026ahya](https://www.wis-tns.org/object/2026ahya) | SN Ia | 29 | 19.4 | NGC1655 (Nebula) | 0.84874° | near-field match | 77 | hold |
| watch | [SN2026akit](https://www.wis-tns.org/object/2026akit) | SN Ia | 14 | 19.03 | IC1560 (Nebula) | 0.48581° | near-field match | 77 | hold |
| watch | [SN2026akwl](https://www.wis-tns.org/object/2026akwl) | SN Ia | 7 | 19.43 | Lynds Bright Nebula 991 (LBN991) (HII) | 0.85244° | near-field match | 77 | hold |
| watch | [AT2026akbi](https://www.wis-tns.org/object/2026akbi) | transient_candidate | 16 | 18.86 | NGC5449 (Nebula) | 0.02018° | near-field match | 75 | hold |
| watch | [AT2026alde](https://www.wis-tns.org/object/2026alde) | transient_candidate | 3 | 18.62 | van den Bergh 40 (VDB40) (Nebula) | 0.16391° | near-field match | 75 | hold |
| watch | [AT2026akrw](https://www.wis-tns.org/object/2026akrw) | transient_candidate | 7 | 18.92 | NGC 1954 (Galaxy) | 1.30231° | near-field match | 73 | hold |
| watch | [AT2026akse](https://www.wis-tns.org/object/2026akse) | transient_candidate | 6 | 18.56 | IC5171 (Galaxy) | 1.90262° | near-field match | 73 | hold |
| watch | [AT2026akts](https://www.wis-tns.org/object/2026akts) | transient_candidate | 6 | 19.49 | NGC3344 (Galaxy) | 1.43147° | near-field match | 73 | hold |
| watch | [AT2026aktt](https://www.wis-tns.org/object/2026aktt) | transient_candidate | 6 | 18.86 | NGC2986 (Galaxy) | 1.04778° | near-field match | 73 | hold |
| watch | [AT2026aktw](https://www.wis-tns.org/object/2026aktw) | transient_candidate | 6 | 19.03 | IC 892 (Galaxy) | 1.25329° | near-field match | 73 | hold |
| watch | [AT2026akve](https://www.wis-tns.org/object/2026akve) | transient_candidate | 5 | 19.06 | IC5332 (Galaxy) | 1.64036° | near-field match | 73 | hold |
| watch | [AT2026akvs](https://www.wis-tns.org/object/2026akvs) | transient_candidate | 5 | 19.47 | IC2446 (Galaxy) | 1.63867° | near-field match | 73 | hold |
| watch | [AT2026alcu](https://www.wis-tns.org/object/2026alcu) | transient_candidate | 3 | 18.85 | IC 1938 (Galaxy) | 1.28812° | near-field match | 73 | hold |
| watch | [AT2026alfr](https://www.wis-tns.org/object/2026alfr) | transient_candidate | 3 | 19.09 | NGC1808 (Galaxy) | 1.70145° | near-field match | 73 | hold |
| watch | [AT2026alfu](https://www.wis-tns.org/object/2026alfu) | transient_candidate | 2 | 19.41 | UGC 477 (Galaxy) | 1.76959° | near-field match | 73 | hold |
| watch | [AT2026alfw](https://www.wis-tns.org/object/2026alfw) | transient_candidate | 3 | 19.48 | IC 21 (Galaxy) | 1.68619° | near-field match | 73 | hold |
| watch | [AT2026algb](https://www.wis-tns.org/object/2026algb) | transient_candidate | 2 | 18.84 | IC2160 (Galaxy) | 1.81244° | near-field match | 73 | hold |
| watch | [AT2026algc](https://www.wis-tns.org/object/2026algc) | transient_candidate | 2 | 18.93 | SN 1994I (Galaxy) | 1.58022° | near-field match | 73 | hold |
| watch | [AT2026algp](https://www.wis-tns.org/object/2026algp) | transient_candidate | 1 | 19.3 | NGC 2207 / IC 2163 (Galaxy) | 1.51649° | near-field match | 73 | hold |
| watch | [AT2026alhc](https://www.wis-tns.org/object/2026alhc) | transient_candidate | 1 | 19.12 | NGC 2880 (Galaxy) | 1.08717° | near-field match | 73 | hold |
| watch | [AT2026alid](https://www.wis-tns.org/object/2026alid) | transient_candidate | 1 | 19.41 | IC5201 (Galaxy) | 1.78949° | near-field match | 73 | hold |
| watch | [AT2026alis](https://www.wis-tns.org/object/2026alis) | transient_candidate | 3 | 18.82 | Atoms For Peace Galaxy (Galaxy) | 1.84458° | near-field match | 73 | hold |
| watch | [AT2026alit](https://www.wis-tns.org/object/2026alit) | transient_candidate | 1 | 19.81 | IC1919 (Galaxy) | 0.14509° | near-field match | 73 | hold |
| watch | [AT2026alkk](https://www.wis-tns.org/object/2026alkk) | transient_candidate | 1 | 18.7 | IC 3852 (Galaxy) | 1.21635° | near-field match | 73 | hold |
| watch | [AT2026alkx](https://www.wis-tns.org/object/2026alkx) | transient_candidate | 1 | 22.36 | NGC1533 (Galaxy) | 0.13269° | near-field match | 73 | hold |
| watch | [AT2026alky](https://www.wis-tns.org/object/2026alky) | transient_candidate | 1 | 22.82 | Centaurus A (Galaxy) | 0.22604° | near-field match | 73 | hold |
| watch | [AT2026alkz](https://www.wis-tns.org/object/2026alkz) | transient_candidate | 1 | 23.28 | NGC1574 (Galaxy) | 0.02819° | near-field match | 73 | hold |
| watch | [AT2026alog](https://www.wis-tns.org/object/2026alog) | transient_candidate | 0 | 21.9 | NGC1374 (Galaxy) | 0.23692° | near-field match | 73 | hold |
| watch | [AT2026akpx](https://www.wis-tns.org/object/2026akpx) | transient_candidate | 10 | 19.36 | NGC4208 (Galaxy) | 0.33686° | near-field match | 72 | hold |
| watch | [AT2026akzi](https://www.wis-tns.org/object/2026akzi) | transient_candidate | 9 | 19.27 | IC5285 (Galaxy) | 0.54187° | near-field match | 72 | hold |
| watch | [AT2026alby](https://www.wis-tns.org/object/2026alby) | transient_candidate | 14 | 18.88 | IC 804 (Galaxy) | 0.28993° | near-field match | 72 | hold |
| watch | [AT2026alme](https://www.wis-tns.org/object/2026alme) | transient_candidate | 12 | 19.22 | IC749 (Galaxy) | 0.40195° | near-field match | 72 | hold |
| watch | [SN2026akfr](https://www.wis-tns.org/object/2026akfr) | SN II | 20 | 19.2 | IC4093 (Nebula) | 1.35387° | near-field match | 70 | hold |
| watch | [SN2026akhl](https://www.wis-tns.org/object/2026akhl) | SN Ia | 13 | 18.85 | NGC2886 (Nebula) | 1.56600° | near-field match | 70 | hold |
| watch | [AT2026akxo](https://www.wis-tns.org/object/2026akxo) | transient_candidate | 6 | 19.12 | NGC3123 (Nebula) | 0.26523° | near-field match | 70 | hold |
| watch | [SN2026akvd](https://www.wis-tns.org/object/2026akvd) | SN Ia | 10 | 19.45 | Lynds Dark Nebula 1559 (LDN1559) (Dark nebula) | 0.88528° | near-field match | 69 | hold |
| watch | [SN2026ajbh](https://www.wis-tns.org/object/2026ajbh) | SN IIn | 23 | 19.94 | IC302 (Galaxy) | 0.86915° | near-field match | 67 | hold |
| watch | [SN2026ajfh](https://www.wis-tns.org/object/2026ajfh) | SN II | 22 | 19.55 | NGC1433 (Galaxy) | 0.67734° | near-field match | 67 | hold |
| watch | [SN2026akbp](https://www.wis-tns.org/object/2026akbp) | SN Ia | 17 | 19.83 | UFO Galaxy (Galaxy) | 0.59348° | near-field match | 67 | hold |
| watch | [AT2026ajjn](https://www.wis-tns.org/object/2026ajjn) | transient_candidate | 20 | 18.82 | NGC 3294 (Galaxy) | 1.51580° | near-field match | 65 | hold |
| watch | [AT2026ajxy](https://www.wis-tns.org/object/2026ajxy) | transient_candidate | 23 | 19.88 | IC 1894 (Galaxy) | 0.17663° | near-field match | 65 | hold |
| watch | [AT2026ajyd](https://www.wis-tns.org/object/2026ajyd) | transient_candidate | 16 | 19.16 | IC600 (Galaxy) | 1.36880° | near-field match | 65 | hold |
| watch | [AT2026akbm](https://www.wis-tns.org/object/2026akbm) | transient_candidate | 15 | 22.62 | NGC1566 (Galaxy) | 0.01490° | near-field match | 65 | hold |
| watch | [AT2026akbz](https://www.wis-tns.org/object/2026akbz) | transient_candidate | 17 | 19.2 | NGC1512 (Galaxy) | 1.53873° | near-field match | 65 | hold |
| watch | [AT2026akhf](https://www.wis-tns.org/object/2026akhf) | transient_candidate | 13 | 19.45 | NGC3726 (Galaxy) | 1.78485° | near-field match | 65 | hold |
| watch | [AT2026akjq](https://www.wis-tns.org/object/2026akjq) | transient_candidate | 30 | 19.97 | NGC3348 (Galaxy) | 0.04308° | near-field match | 65 | hold |
| watch | [AT2026akmz](https://www.wis-tns.org/object/2026akmz) | transient_candidate | 10 | 19.11 | NGC4546 (Galaxy) | 1.35021° | near-field match | 65 | hold |
| watch | [AT2026akna](https://www.wis-tns.org/object/2026akna) | transient_candidate | 10 | 18.85 | NGC3887 (Galaxy) | 1.45843° | near-field match | 65 | hold |
| watch | [AT2026akwr](https://www.wis-tns.org/object/2026akwr) | transient_candidate | 10 | 19.36 | NGC3962 (Galaxy) | 1.60116° | near-field match | 65 | hold |
| watch | [AT2026akws](https://www.wis-tns.org/object/2026akws) | transient_candidate | 26 | 18.45 | NGC4280 (Nebula) | 1.06058° | near-field match | 65 | hold |
| watch | [AT2026alli](https://www.wis-tns.org/object/2026alli) | transient_candidate | 10 | 19.28 | Local Group (Galaxy) | 1.53799° | near-field match | 65 | hold |
| watch | [AT2026akwx](https://www.wis-tns.org/object/2026akwx) | transient_candidate | 5 | 19.39 | NGC7502 (Nebula) | 1.66425° | near-field match | 63 | hold |
| watch | [AT2026aldf](https://www.wis-tns.org/object/2026aldf) | transient_candidate | 7 | 19.45 | IC157 (Nebula) | 1.95920° | near-field match | 63 | hold |
| watch | [AT2026alel](https://www.wis-tns.org/object/2026alel) | transient_candidate | 3 | 19.2 | NGC7826 (Nebula) | 1.02689° | near-field match | 63 | hold |
| watch | [AT2026alfi](https://www.wis-tns.org/object/2026alfi) | transient_candidate | 4 | 19.17 | IC110 (Nebula) | 1.06514° | near-field match | 63 | hold |
| watch | [AT2026alfx](https://www.wis-tns.org/object/2026alfx) | transient_candidate | 1 | 19.15 | IC333 (Nebula) | 1.01380° | near-field match | 63 | hold |
| watch | [AT2026algu](https://www.wis-tns.org/object/2026algu) | transient_candidate | 1 | 23.02 | NGC894 (Nebula) | 0.23700° | near-field match | 63 | hold |
| watch | [AT2026almw](https://www.wis-tns.org/object/2026almw) | transient_candidate | 5 | 22.53 | NGC7668 (Nebula) | 0.24641° | near-field match | 63 | hold |
| watch | [AT2026akll](https://www.wis-tns.org/object/2026akll) | transient_candidate | 14 | 19.48 | Skull Nebula (Planetary nebula) | 0.58796° | near-field match | 62 | hold |
| watch | [SN2026akmx](https://www.wis-tns.org/object/2026akmx) | SN Ia | 12 | 19.2 | Lynds Bright Nebula 563 (LBN563) (HII) | 1.15185° | near-field match | 62 | hold |
| watch | [AT2026akxb](https://www.wis-tns.org/object/2026akxb) | transient_candidate | 6 | 19.37 | Lynds Bright Nebula 1069 (LBN1069) (HII) | 0.88098° | near-field match | 62 | hold |
| watch | [SN2026aidv](https://www.wis-tns.org/object/2026aidv) | SN Ia | 27 | 19.73 | IC 5298 (Galaxy) | 1.04272° | near-field match | 60 | hold |
| watch | [SN2026aijo](https://www.wis-tns.org/object/2026aijo) | SN Ic | 27 | 20.25 | NGC1055 (Galaxy) | 1.04248° | near-field match | 60 | hold |
| watch | [SN2026aikv](https://www.wis-tns.org/object/2026aikv) | SN Ia | 29 | 20.5 | NGC628 (Galaxy) | 1.77256° | near-field match | 60 | hold |
| watch | [SN2026aikx](https://www.wis-tns.org/object/2026aikx) | SN Ia | 27 | 20.65 | IC 1730 (Galaxy) | 1.43755° | near-field match | 60 | hold |
| watch | [SN2026airi](https://www.wis-tns.org/object/2026airi) | SN Ia | 25 | 20.14 | NGC636 (Galaxy) | 1.79681° | near-field match | 60 | hold |
| watch | [SN2026aiwu](https://www.wis-tns.org/object/2026aiwu) | SN Ia | 26 | 20.14 | IC 1568 (Galaxy) | 1.34453° | near-field match | 60 | hold |
| watch | [SN2026ajby](https://www.wis-tns.org/object/2026ajby) | SN II | 23 | 20.2 | IC48 (Galaxy) | 1.83966° | near-field match | 60 | hold |
| watch | [SN2026ajsf](https://www.wis-tns.org/object/2026ajsf) | SN Ia | 19 | 19.68 | IC 17 (Galaxy) | 1.57719° | near-field match | 60 | hold |
| watch | [SN2026akcc](https://www.wis-tns.org/object/2026akcc) | SN II | 15 | 19.55 | IC2143 (Galaxy) | 1.17278° | near-field match | 60 | hold |
| watch | [SN2026akgw](https://www.wis-tns.org/object/2026akgw) | SN Ia | 17 | 19.98 | NGC7457 (Galaxy) | 1.57742° | near-field match | 60 | hold |
| watch | [SN2026akqn](https://www.wis-tns.org/object/2026akqn) | SN Ia | 14 | 20.15 | NGC 157 (Galaxy) | 1.29573° | near-field match | 60 | hold |
| watch | [AT2026aksi](https://www.wis-tns.org/object/2026aksi) | transient_candidate | 7 | 19.7 | IC396 (Galaxy) | 0.85301° | near-field match | 60 | hold |
| watch | [AT2026aktz](https://www.wis-tns.org/object/2026aktz) | transient_candidate | 6 | 21.48 | NGC1332 (Galaxy) | 0.54438° | near-field match | 60 | hold |
| watch | [AT2026akua](https://www.wis-tns.org/object/2026akua) | transient_candidate | 6 | 21.9 | NGC1400 (Galaxy) | 0.41728° | near-field match | 60 | hold |
| watch | [AT2026akvv](https://www.wis-tns.org/object/2026akvv) | transient_candidate | 5 | 22.23 | IC2000 (Galaxy) | 0.90648° | near-field match | 60 | hold |
| watch | [AT2026akvy](https://www.wis-tns.org/object/2026akvy) | transient_candidate | 5 | 22.67 | NGC1527 (Galaxy) | 0.87685° | near-field match | 60 | hold |
| watch | [AT2026akvz](https://www.wis-tns.org/object/2026akvz) | transient_candidate | 5 | 23.12 | NGC1527 (Galaxy) | 0.53860° | near-field match | 60 | hold |
| watch | [AT2026akwc](https://www.wis-tns.org/object/2026akwc) | transient_candidate | 5 | 22.49 | NGC1527 (Galaxy) | 0.31103° | near-field match | 60 | hold |
| watch | [AT2026akwf](https://www.wis-tns.org/object/2026akwf) | transient_candidate | 5 | 22.31 | IC2000 (Galaxy) | 0.64012° | near-field match | 60 | hold |
| watch | [AT2026akwp](https://www.wis-tns.org/object/2026akwp) | transient_candidate | 5 | 20.45 | NGC1672 (Galaxy) | 0.35956° | near-field match | 60 | hold |
| watch | [AT2026akwt](https://www.wis-tns.org/object/2026akwt) | transient_candidate | 5 | 21.96 | NGC1537 (Galaxy) | 0.56214° | near-field match | 60 | hold |
| watch | [AT2026akwy](https://www.wis-tns.org/object/2026akwy) | transient_candidate | 5 | 22.56 | NGC1672 (Galaxy) | 0.99405° | near-field match | 60 | hold |
| watch | [AT2026akzo](https://www.wis-tns.org/object/2026akzo) | transient_candidate | 5 | 19.86 | NGC4448 (Galaxy) | 0.62522° | near-field match | 60 | hold |
| watch | [AT2026alai](https://www.wis-tns.org/object/2026alai) | transient_candidate | 4 | 19.92 | IC 1749 (Galaxy) | 0.99434° | near-field match | 60 | hold |
| watch | [AT2026alaq](https://www.wis-tns.org/object/2026alaq) | transient_candidate | 5 | 22.37 | Caldwell 51 (C51) (Galaxy) | 0.92925° | near-field match | 60 | hold |
| watch | [AT2026albl](https://www.wis-tns.org/object/2026albl) | transient_candidate | 3 | 19.87 | NGC 157 (Galaxy) | 0.84120° | near-field match | 60 | hold |
| watch | [AT2026albp](https://www.wis-tns.org/object/2026albp) | transient_candidate | 3 | 20.21 | IC1914 (Galaxy) | 0.33713° | near-field match | 60 | hold |
| watch | [AT2026alce](https://www.wis-tns.org/object/2026alce) | transient_candidate | 6 | 19.6 | NGC3319 (Galaxy) | 0.88344° | near-field match | 60 | hold |
| watch | [AT2026aldd](https://www.wis-tns.org/object/2026aldd) | transient_candidate | 3 | 19.7 | NGC7741 (Galaxy) | 0.51697° | near-field match | 60 | hold |
| watch | [AT2026alei](https://www.wis-tns.org/object/2026alei) | transient_candidate | 6 | 21.05 | NGC2841 (Galaxy) | 0.93233° | near-field match | 60 | hold |
| watch | [AT2026aleq](https://www.wis-tns.org/object/2026aleq) | transient_candidate | 2 | 23.32 | IC2000 (Galaxy) | 0.65931° | near-field match | 60 | hold |
| watch | [AT2026aleu](https://www.wis-tns.org/object/2026aleu) | transient_candidate | 3 | 19.69 | NGC1255 (Galaxy) | 0.36878° | near-field match | 60 | hold |
| watch | [AT2026alez](https://www.wis-tns.org/object/2026alez) | transient_candidate | 3 | 19.92 | NGC1512 (Galaxy) | 0.57983° | near-field match | 60 | hold |
| watch | [AT2026alfd](https://www.wis-tns.org/object/2026alfd) | transient_candidate | 3 | 19.67 | IC 1897 (Galaxy) | 0.71578° | near-field match | 60 | hold |
| watch | [AT2026alfg](https://www.wis-tns.org/object/2026alfg) | transient_candidate | 3 | 19.78 | IC 186 A (Galaxy) | 0.86119° | near-field match | 60 | hold |
| watch | [AT2026alil](https://www.wis-tns.org/object/2026alil) | transient_candidate | 1 | 20.06 | IC5328 (Galaxy) | 0.65626° | near-field match | 60 | hold |
| watch | [AT2026aliq](https://www.wis-tns.org/object/2026aliq) | transient_candidate | 1 | 20.27 | NGC7689 (Galaxy) | 0.48826° | near-field match | 60 | hold |
| watch | [AT2026alix](https://www.wis-tns.org/object/2026alix) | transient_candidate | 1 | 22.31 | NGC1566 (Galaxy) | 0.42316° | near-field match | 60 | hold |
| watch | [AT2026aljb](https://www.wis-tns.org/object/2026aljb) | transient_candidate | 3 | 23.49 | IC2000 (Galaxy) | 0.61058° | near-field match | 60 | hold |
| watch | [AT2026aljf](https://www.wis-tns.org/object/2026aljf) | transient_candidate | 1 | 22.87 | IC2000 (Galaxy) | 0.40059° | near-field match | 60 | hold |
| watch | [AT2026alju](https://www.wis-tns.org/object/2026alju) | transient_candidate | 1 | 23.85 | NGC1527 (Galaxy) | 0.92417° | near-field match | 60 | hold |
| watch | [AT2026aljw](https://www.wis-tns.org/object/2026aljw) | transient_candidate | 1 | 23.81 | IC2000 (Galaxy) | 0.77091° | near-field match | 60 | hold |
| watch | [AT2026alkl](https://www.wis-tns.org/object/2026alkl) | transient_candidate | 1 | 22.76 | NGC1400 (Galaxy) | 0.34792° | near-field match | 60 | hold |
| watch | [AT2026alkq](https://www.wis-tns.org/object/2026alkq) | transient_candidate | 3 | 20.03 | NGC1187 (Galaxy) | 0.89453° | near-field match | 60 | hold |
| watch | [AT2026alkw](https://www.wis-tns.org/object/2026alkw) | transient_candidate | 4 | 20.28 | IC 1803 (Galaxy) | 0.69689° | near-field match | 60 | hold |
| watch | [AT2026alla](https://www.wis-tns.org/object/2026alla) | transient_candidate | 1 | 22.48 | NGC1596 (Galaxy) | 0.70391° | near-field match | 60 | hold |
| watch | [AT2026alln](https://www.wis-tns.org/object/2026alln) | transient_candidate | 1 | 22.93 | NGC1340 (Galaxy) | 0.34668° | near-field match | 60 | hold |
| watch | [AT2026almc](https://www.wis-tns.org/object/2026almc) | transient_candidate | 1 | 20.54 | IC 186 A (Galaxy) | 0.96786° | near-field match | 60 | hold |
| watch | [AT2026almo](https://www.wis-tns.org/object/2026almo) | transient_candidate | 2 | 21.24 | IC346 (Galaxy) | 0.75813° | near-field match | 60 | hold |
| watch | [AT2026alnb](https://www.wis-tns.org/object/2026alnb) | transient_candidate | 5 | 22.38 | IC 1507 (Galaxy) | 0.59259° | near-field match | 60 | hold |
| watch | [AT2026aloh](https://www.wis-tns.org/object/2026aloh) | transient_candidate | 0 | 22.5 | NGC1340 (Galaxy) | 0.78728° | near-field match | 60 | hold |
| watch | [AT2026aloj](https://www.wis-tns.org/object/2026aloj) | transient_candidate | 1 | 23.27 | IC2035 (Galaxy) | 0.95968° | near-field match | 60 | hold |
| watch | [AT2026alou](https://www.wis-tns.org/object/2026alou) | transient_candidate | 0 | 22.99 | NGC1574 (Galaxy) | 0.43807° | near-field match | 60 | hold |
| watch | [AT2026alov](https://www.wis-tns.org/object/2026alov) | transient_candidate | 0 | 21.14 | NGC1537 (Galaxy) | 0.75887° | near-field match | 60 | hold |
| watch | [AT2026alpa](https://www.wis-tns.org/object/2026alpa) | transient_candidate | 0 | 22.85 | NGC1532 (Galaxy) | 0.43584° | near-field match | 60 | hold |
| watch | [AT2026alpb](https://www.wis-tns.org/object/2026alpb) | transient_candidate | 0 | 23.68 | IC2040 (Galaxy) | 0.52099° | near-field match | 60 | hold |
| watch | [AT2026alpg](https://www.wis-tns.org/object/2026alpg) | transient_candidate | 0 | 23.23 | IC2006 (Galaxy) | 0.84353° | near-field match | 60 | hold |
| watch | [AT2026alpq](https://www.wis-tns.org/object/2026alpq) | transient_candidate | 0 | 22.77 | NGC1399 (Galaxy) | 0.26865° | near-field match | 60 | hold |
| watch | [AT2026alpr](https://www.wis-tns.org/object/2026alpr) | transient_candidate | 0 | 21.87 | NGC1427 (Galaxy) | 0.75411° | near-field match | 60 | hold |
| watch | [AT2026alpv](https://www.wis-tns.org/object/2026alpv) | transient_candidate | 0 | 22.39 | NGC1400 (Galaxy) | 0.50607° | near-field match | 60 | hold |
| watch | [AT2026alpw](https://www.wis-tns.org/object/2026alpw) | transient_candidate | 1 | 22.4 | NGC1527 (Galaxy) | 0.63011° | near-field match | 60 | hold |
| watch | [SN2026akmh](https://www.wis-tns.org/object/2026akmh) | SN Ia | 14 | 20.83 | IC 489 (Star) | 0.60193° | near-field match | 57 | hold |
| watch | [AT2026ahzj](https://www.wis-tns.org/object/2026ahzj) | transient_candidate | 29 | 18.72 | NGC2879 (Nebula) | 1.72733° | near-field match | 55 | hold |
| watch | [AT2026ajpu](https://www.wis-tns.org/object/2026ajpu) | transient_candidate | 20 | 19.22 | Blue Snowball (Planetary nebula) | 1.82976° | near-field match | 55 | hold |
| watch | [AT2026ajru](https://www.wis-tns.org/object/2026ajru) | transient_candidate | 18 | 18.7 | Collinder 176 (CR176) (Open cluster) | 1.06901° | near-field match | 55 | hold |
| watch | [AT2026akap](https://www.wis-tns.org/object/2026akap) | transient_candidate | 16 | 19.32 | Ghost of Jupiter (Planetary nebula) | 1.78150° | near-field match | 55 | hold |
| watch | [AT2026akiw](https://www.wis-tns.org/object/2026akiw) | transient_candidate | 12 | 19.34 | IC656 (Nebula) | 1.14129° | near-field match | 55 | hold |
| watch | [AT2026akwi](https://www.wis-tns.org/object/2026akwi) | transient_candidate | 14 | 19.02 | IC877 (Nebula) | 1.67487° | near-field match | 55 | hold |
| watch | [AT2026akzy](https://www.wis-tns.org/object/2026akzy) | transient_candidate | 3 | 19.04 | Lynds Bright Nebula 434 (LBN434) (HII) | 1.27924° | near-field match | 55 | hold |
| watch | [AT2026aldh](https://www.wis-tns.org/object/2026aldh) | transient_candidate | 2 | 19.5 | Lynds Bright Nebula 447 (LBN447) (HII) | 0.16745° | near-field match | 55 | hold |
| watch | [AT2026aldi](https://www.wis-tns.org/object/2026aldi) | transient_candidate | 9 | 19.73 | NGC7238 (Nebula) | 0.13048° | near-field match | 55 | hold |
| watch | [AT2026alii](https://www.wis-tns.org/object/2026alii) | transient_candidate | 5 | 19.91 | van den Bergh 129 (VDB129) (Nebula) | 0.24225° | near-field match | 55 | hold |
| watch | [AT2026alko](https://www.wis-tns.org/object/2026alko) | transient_candidate | 3 | 19.97 | Lynds Bright Nebula 957 (LBN957) (HII) | 0.20716° | near-field match | 55 | hold |
| watch | [AT2026alqh](https://www.wis-tns.org/object/2026alqh) | transient_candidate | 23 | 19.17 | IC2631 (Nebula) | 1.80368° | near-field match | 55 | hold |
| watch | [AT2026akto](https://www.wis-tns.org/object/2026akto) | transient_candidate | 6 | 19.61 | NGC3665 (Galaxy) | 1.92423° | near-field match | 53 | hold |
| watch | [AT2026akut](https://www.wis-tns.org/object/2026akut) | transient_candidate | 5 | 19.87 | IC162 (Galaxy) | 1.39321° | near-field match | 53 | hold |
| watch | [AT2026akuu](https://www.wis-tns.org/object/2026akuu) | transient_candidate | 5 | 19.6 | NGC864 (Galaxy) | 1.13488° | near-field match | 53 | hold |
| watch | [AT2026akuw](https://www.wis-tns.org/object/2026akuw) | transient_candidate | 5 | 19.8 | Darth Vader's Galaxy (Galaxy) | 1.91857° | near-field match | 53 | hold |
| watch | [AT2026akwa](https://www.wis-tns.org/object/2026akwa) | transient_candidate | 5 | 22.17 | NGC1527 (Galaxy) | 1.39602° | near-field match | 53 | hold |
| watch | [AT2026akwe](https://www.wis-tns.org/object/2026akwe) | transient_candidate | 5 | 21.48 | NGC1398 (Galaxy) | 1.14390° | near-field match | 53 | hold |
| watch | [AT2026akwq](https://www.wis-tns.org/object/2026akwq) | transient_candidate | 6 | 19.64 | IC 914 (Galaxy) | 1.77735° | near-field match | 53 | hold |
| watch | [AT2026akxz](https://www.wis-tns.org/object/2026akxz) | transient_candidate | 6 | 20.75 | NGC741 (Galaxy) | 1.03685° | near-field match | 53 | hold |
| watch | [AT2026akyg](https://www.wis-tns.org/object/2026akyg) | transient_candidate | 6 | 21.19 | IC 3 (Spiral galaxy) | 1.28593° | near-field match | 53 | hold |
| watch | [AT2026akyy](https://www.wis-tns.org/object/2026akyy) | transient_candidate | 4 | 22.54 | Fornax B (Galaxy) | 1.33349° | near-field match | 53 | hold |
| watch | [AT2026akyz](https://www.wis-tns.org/object/2026akyz) | transient_candidate | 4 | 20.96 | NGC1350 (Galaxy) | 1.31383° | near-field match | 53 | hold |
| watch | [AT2026akzq](https://www.wis-tns.org/object/2026akzq) | transient_candidate | 6 | 20.21 | NGC524 (Galaxy) | 1.87548° | near-field match | 53 | hold |
| watch | [AT2026akzs](https://www.wis-tns.org/object/2026akzs) | transient_candidate | 6 | 19.82 | NGC524 (Galaxy) | 1.74680° | near-field match | 53 | hold |
| watch | [AT2026alad](https://www.wis-tns.org/object/2026alad) | transient_candidate | 5 | 19.63 | NGC908 (Galaxy) | 1.09928° | near-field match | 53 | hold |
| watch | [AT2026alao](https://www.wis-tns.org/object/2026alao) | transient_candidate | 5 | 20.58 | IC 74 (Galaxy) | 1.58310° | near-field match | 53 | hold |
| watch | [AT2026alaw](https://www.wis-tns.org/object/2026alaw) | transient_candidate | 6 | 20 | IC 3 (Spiral galaxy) | 1.80275° | near-field match | 53 | hold |
| watch | [AT2026albc](https://www.wis-tns.org/object/2026albc) | transient_candidate | 3 | 19.56 | IC1728 (Galaxy) | 1.62825° | near-field match | 53 | hold |
| watch | [AT2026alcp](https://www.wis-tns.org/object/2026alcp) | transient_candidate | 6 | 19.93 | NGC3646 (Galaxy) | 1.81369° | near-field match | 53 | hold |
| watch | [AT2026alcq](https://www.wis-tns.org/object/2026alcq) | transient_candidate | 3 | 20.26 | NGC1269 (Galaxy) | 1.08489° | near-field match | 53 | hold |
| watch | [AT2026alcr](https://www.wis-tns.org/object/2026alcr) | transient_candidate | 3 | 20.07 | IC1720 (Galaxy) | 1.15537° | near-field match | 53 | hold |
| watch | [AT2026alcs](https://www.wis-tns.org/object/2026alcs) | transient_candidate | 3 | 19.77 | Darth Vader's Galaxy (Galaxy) | 1.72216° | near-field match | 53 | hold |
| watch | [AT2026alcy](https://www.wis-tns.org/object/2026alcy) | transient_candidate | 5 | 19.68 | IC 173 (Galaxy) | 1.66272° | near-field match | 53 | hold |
| watch | [AT2026aleg](https://www.wis-tns.org/object/2026aleg) | transient_candidate | 6 | 20.36 | IC522 (Galaxy) | 1.68473° | near-field match | 53 | hold |
| watch | [AT2026alen](https://www.wis-tns.org/object/2026alen) | transient_candidate | 3 | 23.36 | IC2000 (Galaxy) | 1.39845° | near-field match | 53 | hold |
| watch | [AT2026alfe](https://www.wis-tns.org/object/2026alfe) | transient_candidate | 3 | 19.92 | IC127 (Galaxy) | 1.54341° | near-field match | 53 | hold |
| watch | [AT2026alfh](https://www.wis-tns.org/object/2026alfh) | transient_candidate | 3 | 20.16 | NGC 2207 / IC 2163 (Galaxy) | 1.52985° | near-field match | 53 | hold |
| watch | [AT2026alfn](https://www.wis-tns.org/object/2026alfn) | transient_candidate | 5 | 19.94 | NGC772 (Galaxy) | 1.64136° | near-field match | 53 | hold |
| watch | [AT2026alhh](https://www.wis-tns.org/object/2026alhh) | transient_candidate | 1 | 23.16 | IC2000 (Galaxy) | 1.61013° | near-field match | 53 | hold |
| watch | [AT2026alhu](https://www.wis-tns.org/object/2026alhu) | transient_candidate | 1 | 19.72 | Caldwell 70 (C70) (Galaxy) | 1.18642° | near-field match | 53 | hold |
| watch | [AT2026alik](https://www.wis-tns.org/object/2026alik) | transient_candidate | 1 | 20.42 | IC5201 (Galaxy) | 1.03588° | near-field match | 53 | hold |
| watch | [AT2026alja](https://www.wis-tns.org/object/2026alja) | transient_candidate | 3 | 24.11 | NGC1527 (Galaxy) | 1.67363° | near-field match | 53 | hold |
| watch | [AT2026aljh](https://www.wis-tns.org/object/2026aljh) | transient_candidate | 1 | 23.29 | IC2000 (Galaxy) | 1.36202° | near-field match | 53 | hold |
| watch | [AT2026aljs](https://www.wis-tns.org/object/2026aljs) | transient_candidate | 1 | 23.25 | IC2000 (Galaxy) | 1.14153° | near-field match | 53 | hold |
| watch | [AT2026alkc](https://www.wis-tns.org/object/2026alkc) | transient_candidate | 1 | 22.5 | NGC1425 (Galaxy) | 1.61024° | near-field match | 53 | hold |
| watch | [AT2026alkd](https://www.wis-tns.org/object/2026alkd) | transient_candidate | 1 | 23.15 | NGC1340 (Galaxy) | 1.48415° | near-field match | 53 | hold |
| watch | [AT2026alke](https://www.wis-tns.org/object/2026alke) | transient_candidate | 1 | 22.48 | IC1993 (Galaxy) | 1.35086° | near-field match | 53 | hold |
| watch | [AT2026alkf](https://www.wis-tns.org/object/2026alkf) | transient_candidate | 1 | 22.85 | IC1993 (Galaxy) | 1.16794° | near-field match | 53 | hold |
| watch | [AT2026alki](https://www.wis-tns.org/object/2026alki) | transient_candidate | 3 | 20.87 | IC213 (Galaxy) | 1.63388° | near-field match | 53 | hold |
| watch | [AT2026alkt](https://www.wis-tns.org/object/2026alkt) | transient_candidate | 3 | 20.11 | IC346 (Galaxy) | 1.91051° | near-field match | 53 | hold |
| watch | [AT2026allr](https://www.wis-tns.org/object/2026allr) | transient_candidate | 3 | 19.69 | NGC772 (Galaxy) | 1.18474° | near-field match | 53 | hold |
| watch | [AT2026allz](https://www.wis-tns.org/object/2026allz) | transient_candidate | 1 | 21.66 | NGC7332 (Galaxy) | 1.92112° | near-field match | 53 | hold |
| watch | [AT2026almu](https://www.wis-tns.org/object/2026almu) | transient_candidate | 5 | 22.3 | IC 1481 (Galaxy) | 1.37638° | near-field match | 53 | hold |
| watch | [AT2026alnf](https://www.wis-tns.org/object/2026alnf) | transient_candidate | 5 | 21.74 | IC 3 (Spiral galaxy) | 1.42177° | near-field match | 53 | hold |
| watch | [AT2026alng](https://www.wis-tns.org/object/2026alng) | transient_candidate | 5 | 21.84 | IC 3 (Spiral galaxy) | 1.65745° | near-field match | 53 | hold |
| watch | [AT2026alnk](https://www.wis-tns.org/object/2026alnk) | transient_candidate | 5 | 21.76 | IC 3 (Spiral galaxy) | 1.23130° | near-field match | 53 | hold |
| watch | [AT2026alnl](https://www.wis-tns.org/object/2026alnl) | transient_candidate | 5 | 22.05 | IC 74 (Galaxy) | 1.45536° | near-field match | 53 | hold |
| watch | [AT2026alnp](https://www.wis-tns.org/object/2026alnp) | transient_candidate | 5 | 22.27 | IC 1776 (Galaxy) | 1.03244° | near-field match | 53 | hold |
| watch | [AT2026alnq](https://www.wis-tns.org/object/2026alnq) | transient_candidate | 5 | 21.94 | IC 197 (Galaxy) | 1.55761° | near-field match | 53 | hold |
| watch | [AT2026alom](https://www.wis-tns.org/object/2026alom) | transient_candidate | 0 | 22.08 | NGC1365 (Galaxy) | 1.11462° | near-field match | 53 | hold |
| watch | [AT2026alpd](https://www.wis-tns.org/object/2026alpd) | transient_candidate | 0 | 24 | NGC1340 (Galaxy) | 1.10699° | near-field match | 53 | hold |
| watch | [AT2026alph](https://www.wis-tns.org/object/2026alph) | transient_candidate | 0 | 23.33 | IC1993 (Galaxy) | 1.07151° | near-field match | 53 | hold |
| watch | [AT2026alpj](https://www.wis-tns.org/object/2026alpj) | transient_candidate | 0 | 23.43 | Fornax A (Galaxy) | 1.58411° | near-field match | 53 | hold |
| watch | [AT2026alpo](https://www.wis-tns.org/object/2026alpo) | transient_candidate | 0 | 22.6 | IC 1906 (Galaxy) | 1.65378° | near-field match | 53 | hold |
| watch | [AT2026alps](https://www.wis-tns.org/object/2026alps) | transient_candidate | 0 | 20.53 | NGC1427 (Galaxy) | 1.74327° | near-field match | 53 | hold |
| watch | [AT2026ajqx](https://www.wis-tns.org/object/2026ajqx) | transient_candidate | 18 | 22.19 | NGC1365 (Galaxy) | 0.95976° | near-field match | 52 | hold |
| watch | [AT2026akbv](https://www.wis-tns.org/object/2026akbv) | transient_candidate | 15 | 19.99 | NGC 3686 (Galaxy) | 0.69980° | near-field match | 52 | hold |
| watch | [AT2026akfq](https://www.wis-tns.org/object/2026akfq) | transient_candidate | 16 | 20.65 | NGC 2207 / IC 2163 (Galaxy) | 0.70604° | near-field match | 52 | hold |
| watch | [AT2026aksb](https://www.wis-tns.org/object/2026aksb) | transient_candidate | 14 | 19.75 | NGC 2207 / IC 2163 (Galaxy) | 0.44777° | near-field match | 52 | hold |
| watch | [AT2026aksr](https://www.wis-tns.org/object/2026aksr) | transient_candidate | 25 | 22.42 | IC 186 A (Galaxy) | 0.90589° | near-field match | 52 | hold |
| watch | [AT2026akxi](https://www.wis-tns.org/object/2026akxi) | transient_candidate | 27 | 24.05 | NGC1527 (Galaxy) | 0.78362° | near-field match | 52 | hold |
| watch | [AT2026akya](https://www.wis-tns.org/object/2026akya) | transient_candidate | 15 | 22.6 | IC 1746 (Galaxy) | 0.38452° | near-field match | 52 | hold |
| watch | [AT2026akyn](https://www.wis-tns.org/object/2026akyn) | transient_candidate | 18 | 21.2 | IC167 (Galaxy) | 0.99624° | near-field match | 52 | hold |
| watch | [AT2026akyq](https://www.wis-tns.org/object/2026akyq) | transient_candidate | 13 | 20.57 | Andromeda Galaxy (Galaxy) | 0.99530° | near-field match | 52 | hold |
| watch | [AT2026akzw](https://www.wis-tns.org/object/2026akzw) | transient_candidate | 26 | 21.28 | IC1447 (Galaxy) | 0.90840° | near-field match | 52 | hold |
| watch | [AT2026albb](https://www.wis-tns.org/object/2026albb) | transient_candidate | 15 | 19.73 | IC 1738 (Galaxy) | 0.29543° | near-field match | 52 | hold |
| watch | [AT2026albj](https://www.wis-tns.org/object/2026albj) | transient_candidate | 15 | 20.22 | NGC1187 (Galaxy) | 0.68647° | near-field match | 52 | hold |
| watch | [AT2026alcc](https://www.wis-tns.org/object/2026alcc) | transient_candidate | 22 | 20.71 | IC707 (Galaxy) | 0.39580° | near-field match | 52 | hold |
| watch | [AT2026aldt](https://www.wis-tns.org/object/2026aldt) | transient_candidate | 18 | 19.97 | Surfboard Galaxy (Galaxy) | 0.51248° | near-field match | 52 | hold |
| watch | [AT2026aldw](https://www.wis-tns.org/object/2026aldw) | transient_candidate | 16 | 20.83 | IC486 (Galaxy) | 0.37861° | near-field match | 52 | hold |
| watch | [AT2026algq](https://www.wis-tns.org/object/2026algq) | transient_candidate | 17 | 22.45 | IC1447 (Galaxy) | 0.74147° | near-field match | 52 | hold |
| watch | [AT2026alho](https://www.wis-tns.org/object/2026alho) | transient_candidate | 17 | 21.74 | NGC 3561 (Galaxy) | 0.65149° | near-field match | 52 | hold |
| watch | [AT2026alhv](https://www.wis-tns.org/object/2026alhv) | transient_candidate | 17 | 22.43 | IC1447 (Galaxy) | 0.46381° | near-field match | 52 | hold |
| watch | [AT2026alka](https://www.wis-tns.org/object/2026alka) | transient_candidate | 26 | 23.57 | IC2000 (Galaxy) | 0.98558° | near-field match | 52 | hold |
| watch | [AT2026alok](https://www.wis-tns.org/object/2026alok) | transient_candidate | 18 | 22.15 | IC2000 (Galaxy) | 0.82160° | near-field match | 52 | hold |
| watch | [SN2026agub](https://www.wis-tns.org/object/2026agub) | SN Ib | 38 | 19.46 | Andromeda Galaxy (Galaxy) | 0.34859° | near-field match | 50 | hold |
| watch | [SN2026aihw](https://www.wis-tns.org/object/2026aihw) | SN Ia-91T-like | 27 | 20.11 | NGC305 (Nebula) | 1.54852° | near-field match | 50 | hold |
| watch | [SN2026ailw](https://www.wis-tns.org/object/2026ailw) | SN Ia | 29 | 20.38 | IC286 (Nebula) | 1.73940° | near-field match | 50 | hold |
| watch | [SN2026akcq](https://www.wis-tns.org/object/2026akcq) | SN Ia | 17 | 19.76 | IC2189 (Nebula) | 1.26362° | near-field match | 50 | hold |
| watch | [SN2026akvc](https://www.wis-tns.org/object/2026akvc) | SN Ia | 14 | 20.17 | NGC1458 (Nebula) | 1.32302° | near-field match | 50 | hold |
| watch | [AT2026akvx](https://www.wis-tns.org/object/2026akvx) | transient_candidate | 5 | 21.18 | Robin's Egg Nebula (Planetary nebula) | 0.90997° | near-field match | 50 | hold |
| watch | [AT2026akxu](https://www.wis-tns.org/object/2026akxu) | transient_candidate | 6 | 19.55 | NGC2879 (Nebula) | 0.99250° | near-field match | 50 | hold |
| watch | [AT2026alcx](https://www.wis-tns.org/object/2026alcx) | transient_candidate | 5 | 19.66 | NGC607 (Nebula) | 0.91133° | near-field match | 50 | hold |
| watch | [AT2026alep](https://www.wis-tns.org/object/2026alep) | transient_candidate | 2 | 21.39 | NGC894 (Nebula) | 0.97786° | near-field match | 50 | hold |
| watch | [AT2026aljd](https://www.wis-tns.org/object/2026aljd) | transient_candidate | 3 | 22.94 | NGC894 (Nebula) | 0.96464° | near-field match | 50 | hold |
| watch | [AT2026alkj](https://www.wis-tns.org/object/2026alkj) | transient_candidate | 4 | 21.57 | IC1604 (Nebula) | 0.59068° | near-field match | 50 | hold |
| watch | [AT2026allx](https://www.wis-tns.org/object/2026allx) | transient_candidate | 4 | 22.15 | NGC894 (Nebula) | 0.39881° | near-field match | 50 | hold |
| watch | [AT2026almn](https://www.wis-tns.org/object/2026almn) | transient_candidate | 0 | 19.67 | IC518 (Nebula) | 0.97780° | near-field match | 50 | hold |
| watch | [AT2026alnd](https://www.wis-tns.org/object/2026alnd) | transient_candidate | 5 | 22.53 | IC 1623 (CiG) | 0.64437° | near-field match | 50 | hold |
| watch | [AT2026alnj](https://www.wis-tns.org/object/2026alnj) | transient_candidate | 5 | 22.79 | IC5248 (Nebula) | 0.50470° | near-field match | 50 | hold |
| watch | [AT2026alnm](https://www.wis-tns.org/object/2026alnm) | transient_candidate | 5 | 21.87 | IC1651 (Nebula) | 0.84007° | near-field match | 50 | hold |
| watch | [AT2026alql](https://www.wis-tns.org/object/2026alql) | transient_candidate | 7 | 21.46 | IC 1623 (CiG) | 0.74458° | near-field match | 50 | hold |
| watch | [AT2026alqm](https://www.wis-tns.org/object/2026alqm) | transient_candidate | 7 | 21.8 | IC 1623 (CiG) | 0.69076° | near-field match | 50 | hold |
| watch | [AT2026alqn](https://www.wis-tns.org/object/2026alqn) | transient_candidate | 7 | 21.96 | IC 1623 (CiG) | 0.53242° | near-field match | 50 | hold |
| watch | [AT2026aksj](https://www.wis-tns.org/object/2026aksj) | transient_candidate | 10 | 19.4 | Lynds Bright Nebula 702 (LBN702) (HII) | 1.88761° | near-field match | 47 | hold |
| watch | [AT2026akud](https://www.wis-tns.org/object/2026akud) | transient_candidate | 10 | 19.47 | Lynds Bright Nebula 853 (LBN853) (HII) | 1.82500° | near-field match | 47 | hold |
| watch | [AT2026akus](https://www.wis-tns.org/object/2026akus) | transient_candidate | 8 | 18.5 | Sharpless 52 (SH2-52) (HII) | 1.19095° | near-field match | 47 | hold |
| watch | [AT2026akwn](https://www.wis-tns.org/object/2026akwn) | transient_candidate | 10 | 19.19 | van den Bergh 129 (VDB129) (Nebula) | 1.09150° | near-field match | 47 | hold |
| watch | [AT2026akml](https://www.wis-tns.org/object/2026akml) | transient_candidate | 12 | 19.57 | IC600 (Galaxy) | 1.95169° | near-field match | 45 | hold |
| watch | [AT2026aksk](https://www.wis-tns.org/object/2026aksk) | transient_candidate | 14 | 20.2 | IC512 (Galaxy) | 1.08444° | near-field match | 45 | hold |
| watch | [AT2026aksz](https://www.wis-tns.org/object/2026aksz) | transient_candidate | 13 | 21.76 | Local Group (Galaxy) | 1.08218° | near-field match | 45 | hold |
| watch | [AT2026akvt](https://www.wis-tns.org/object/2026akvt) | transient_candidate | 10 | 20.17 | NGC 2207 / IC 2163 (Galaxy) | 1.96439° | near-field match | 45 | hold |
| watch | [AT2026akwh](https://www.wis-tns.org/object/2026akwh) | transient_candidate | 14 | 20.28 | NGC4036 (Galaxy) | 1.01654° | near-field match | 45 | hold |
| watch | [AT2026akxq](https://www.wis-tns.org/object/2026akxq) | transient_candidate | 10 | 20.07 | NGC1637 (Galaxy) | 1.18042° | near-field match | 45 | hold |
| watch | [AT2026akyc](https://www.wis-tns.org/object/2026akyc) | transient_candidate | 8 | 21.9 | IC 1481 (Galaxy) | 1.79863° | near-field match | 45 | hold |
| watch | [AT2026akyo](https://www.wis-tns.org/object/2026akyo) | transient_candidate | 18 | 21.25 | NGC 2903 (Galaxy) | 1.83575° | near-field match | 45 | hold |
| watch | [AT2026akyu](https://www.wis-tns.org/object/2026akyu) | transient_candidate | 12 | 21.63 | NGC2681 (Galaxy) | 1.93618° | near-field match | 45 | hold |
| watch | [AT2026akzc](https://www.wis-tns.org/object/2026akzc) | transient_candidate | 24 | 20.83 | IC 1873 (Galaxy) | 1.03460° | near-field match | 45 | hold |
| watch | [AT2026akzv](https://www.wis-tns.org/object/2026akzv) | transient_candidate | 26 | 20.86 | IC 38 (Galaxy) | 1.51053° | near-field match | 45 | hold |
| watch | [AT2026alch](https://www.wis-tns.org/object/2026alch) | transient_candidate | 15 | 20.09 | IC2106 (Galaxy) | 1.93512° | near-field match | 45 | hold |
| watch | [AT2026aldy](https://www.wis-tns.org/object/2026aldy) | transient_candidate | 16 | 21.46 | NGC3079 (Galaxy) | 1.45484° | near-field match | 45 | hold |
| watch | [AT2026algf](https://www.wis-tns.org/object/2026algf) | transient_candidate | 1 | 19.54 | Wolf-Lundmark-Melotte (Galaxy) | 1.87325° | near-field match | 45 | hold |
| watch | [AT2026algi](https://www.wis-tns.org/object/2026algi) | transient_candidate | 17 | 22.42 | IC1447 (Galaxy) | 1.42401° | near-field match | 45 | hold |
| watch | [AT2026algk](https://www.wis-tns.org/object/2026algk) | transient_candidate | 17 | 22.14 | IC 1403 (Galaxy) | 1.70522° | near-field match | 45 | hold |
| watch | [AT2026algv](https://www.wis-tns.org/object/2026algv) | transient_candidate | 12 | 19.66 | IC 2973 (Galaxy) | 1.41247° | near-field match | 45 | hold |
| watch | [AT2026algy](https://www.wis-tns.org/object/2026algy) | transient_candidate | 17 | 21.89 | IC1447 (Galaxy) | 1.22419° | near-field match | 45 | hold |
| watch | [AT2026algz](https://www.wis-tns.org/object/2026algz) | transient_candidate | 17 | 22.17 | IC1447 (Galaxy) | 1.43433° | near-field match | 45 | hold |
| watch | [AT2026alhf](https://www.wis-tns.org/object/2026alhf) | transient_candidate | 17 | 22.3 | NGC 3561 (Galaxy) | 1.03457° | near-field match | 45 | hold |
| watch | [AT2026alhi](https://www.wis-tns.org/object/2026alhi) | transient_candidate | 20 | 22.04 | IC1495 (Galaxy) | 1.79810° | near-field match | 45 | hold |
| watch | [AT2026alie](https://www.wis-tns.org/object/2026alie) | transient_candidate | 13 | 22.04 | IC600 (Galaxy) | 1.44997° | near-field match | 45 | hold |
| watch | [AT2026alig](https://www.wis-tns.org/object/2026alig) | transient_candidate | 20 | 19.69 | IC5325 (Galaxy) | 1.05917° | near-field match | 45 | hold |
| watch | [AT2026alkb](https://www.wis-tns.org/object/2026alkb) | transient_candidate | 27 | 23.27 | NGC1527 (Galaxy) | 1.24224° | near-field match | 45 | hold |
| watch | [AT2026alkv](https://www.wis-tns.org/object/2026alkv) | transient_candidate | 15 | 20.08 | NGC1398 (Galaxy) | 1.44727° | near-field match | 45 | hold |
| watch | [AT2026almp](https://www.wis-tns.org/object/2026almp) | transient_candidate | 18 | 22.67 | IC 1776 (Galaxy) | 1.60130° | near-field match | 45 | hold |
| watch | [AT2026alob](https://www.wis-tns.org/object/2026alob) | transient_candidate | 13 | 22.01 | NGC3631 (Galaxy) | 1.09258° | near-field match | 45 | hold |
| watch | [AT2026alpp](https://www.wis-tns.org/object/2026alpp) | transient_candidate | 20 | 22.34 | IC 1507 (Galaxy) | 1.85185° | near-field match | 45 | hold |
| watch | [SN2026aggp](https://www.wis-tns.org/object/2026aggp) | SN Ia | 42 | 17.63 | IC532 (Nebula) | 1.14385° | near-field match | 43 | hold |
| watch | [SN2026agwa](https://www.wis-tns.org/object/2026agwa) | SN Ia | 38 | 18.08 | IC2988 (Nebula) | 1.54834° | near-field match | 43 | hold |
| watch | [AT2026akwd](https://www.wis-tns.org/object/2026akwd) | transient_candidate | 5 | 21.9 | Robin's Egg Nebula (Planetary nebula) | 1.07088° | near-field match | 43 | hold |
| watch | [AT2026alar](https://www.wis-tns.org/object/2026alar) | transient_candidate | 5 | 22.49 | IC 1623 (CiG) | 1.64013° | near-field match | 43 | hold |
| watch | [AT2026aldc](https://www.wis-tns.org/object/2026aldc) | transient_candidate | 3 | 19.92 | NGC7238 (Nebula) | 1.47557° | near-field match | 43 | hold |
| watch | [AT2026alff](https://www.wis-tns.org/object/2026alff) | transient_candidate | 3 | 19.88 | NGC1480 (Nebula) | 1.00894° | near-field match | 43 | hold |
| watch | [AT2026aliy](https://www.wis-tns.org/object/2026aliy) | transient_candidate | 5 | 22.49 | IC1992 (Nebula) | 1.34522° | near-field match | 43 | hold |
| watch | [AT2026alji](https://www.wis-tns.org/object/2026alji) | transient_candidate | 1 | 22.65 | NGC894 (Nebula) | 1.12447° | near-field match | 43 | hold |
| watch | [AT2026aljj](https://www.wis-tns.org/object/2026aljj) | transient_candidate | 1 | 22.79 | NGC894 (Nebula) | 1.62824° | near-field match | 43 | hold |
| watch | [AT2026aljk](https://www.wis-tns.org/object/2026aljk) | transient_candidate | 1 | 22.21 | NGC894 (Nebula) | 1.15566° | near-field match | 43 | hold |
| watch | [AT2026aljo](https://www.wis-tns.org/object/2026aljo) | transient_candidate | 1 | 23.08 | NGC894 (Nebula) | 1.54848° | near-field match | 43 | hold |
| watch | [AT2026aljp](https://www.wis-tns.org/object/2026aljp) | transient_candidate | 1 | 22.81 | NGC894 (Nebula) | 1.49198° | near-field match | 43 | hold |
| watch | [AT2026aljr](https://www.wis-tns.org/object/2026aljr) | transient_candidate | 1 | 23.55 | IC2069 (Nebula) | 1.27833° | near-field match | 43 | hold |
| watch | [AT2026aljv](https://www.wis-tns.org/object/2026aljv) | transient_candidate | 1 | 23.6 | NGC894 (Nebula) | 1.24376° | near-field match | 43 | hold |
| watch | [AT2026aljx](https://www.wis-tns.org/object/2026aljx) | transient_candidate | 1 | 22.92 | NGC894 (Nebula) | 1.42854° | near-field match | 43 | hold |
| watch | [AT2026alku](https://www.wis-tns.org/object/2026alku) | transient_candidate | 3 | 19.98 | Caldwell 73 (C73) (Globular cluster) | 1.31038° | near-field match | 43 | hold |
| watch | [AT2026alle](https://www.wis-tns.org/object/2026alle) | transient_candidate | 1 | 19.53 | Gemini nebula (Planetary nebula) | 1.36830° | near-field match | 43 | hold |
| watch | [AT2026allk](https://www.wis-tns.org/object/2026allk) | transient_candidate | 4 | 22.48 | NGC894 (Nebula) | 1.11106° | near-field match | 43 | hold |
| watch | [AT2026almi](https://www.wis-tns.org/object/2026almi) | transient_candidate | 3 | 19.86 | NGC843 (Nebula) | 1.46541° | near-field match | 43 | hold |
| watch | [AT2026alne](https://www.wis-tns.org/object/2026alne) | transient_candidate | 5 | 22.76 | IC5385 (Nebula) | 1.03911° | near-field match | 43 | hold |
| watch | [AT2026alol](https://www.wis-tns.org/object/2026alol) | transient_candidate | 1 | 23.29 | NGC894 (Nebula) | 1.75644° | near-field match | 43 | hold |
| watch | [AT2026alpk](https://www.wis-tns.org/object/2026alpk) | transient_candidate | 1 | 22.3 | IC2069 (Nebula) | 1.40937° | near-field match | 43 | hold |
| watch | [SN2026aiey](https://www.wis-tns.org/object/2026aiey) | SN Ia | 29 | 20.13 | Lynds Bright Nebula 711 (LBN711) (HII) | 1.63960° | near-field match | 42 | hold |
| watch | [SN2026airg](https://www.wis-tns.org/object/2026airg) | SN IIn | 25 | 19.93 | Sharpless 260 (SH2-260) (HII) | 1.20103° | near-field match | 42 | hold |
| watch | [AT2026akss](https://www.wis-tns.org/object/2026akss) | transient_candidate | 20 | 22.26 | NGC3229 (Nebula) | 0.92286° | near-field match | 42 | hold |
| watch | [AT2026aktf](https://www.wis-tns.org/object/2026aktf) | transient_candidate | 27 | 21.36 | NGC737 (Nebula) | 0.32108° | near-field match | 42 | hold |
| watch | [AT2026akuv](https://www.wis-tns.org/object/2026akuv) | transient_candidate | 11 | 20.89 | NGC930 (Nebula) | 0.75994° | near-field match | 42 | hold |
| watch | [AT2026alab](https://www.wis-tns.org/object/2026alab) | transient_candidate | 17 | 20.39 | NGC7453 (Nebula) | 0.70246° | near-field match | 42 | hold |
| watch | [AT2026alam](https://www.wis-tns.org/object/2026alam) | transient_candidate | 5 | 20.23 | Alpha Persei Cluster (Open cluster) | 0.66923° | near-field match | 42 | hold |
| watch | [AT2026albm](https://www.wis-tns.org/object/2026albm) | transient_candidate | 15 | 19.89 | IC1988 (Nebula) | 0.54169° | near-field match | 42 | hold |
| watch | [AT2026albo](https://www.wis-tns.org/object/2026albo) | transient_candidate | 15 | 20.07 | IC1921 (Nebula) | 0.25907° | near-field match | 42 | hold |
| watch | [AT2026aldj](https://www.wis-tns.org/object/2026aldj) | transient_candidate | 5 | 20.16 | Lynds Bright Nebula 432 (LBN432) (HII) | 0.93107° | near-field match | 42 | hold |
| watch | [AT2026algm](https://www.wis-tns.org/object/2026algm) | transient_candidate | 17 | 22.47 | IC1457 (Nebula) | 0.78332° | near-field match | 42 | hold |
| watch | [AT2026alhg](https://www.wis-tns.org/object/2026alhg) | transient_candidate | 17 | 22.25 | NGC7158 (Nebula) | 0.63498° | near-field match | 42 | hold |
| watch | [AT2026alhl](https://www.wis-tns.org/object/2026alhl) | transient_candidate | 17 | 22.31 | NGC7453 (Nebula) | 0.69579° | near-field match | 42 | hold |
| watch | [AT2026aljy](https://www.wis-tns.org/object/2026aljy) | transient_candidate | 20 | 22.92 | NGC894 (Nebula) | 0.99242° | near-field match | 42 | hold |
| watch | [AT2026alkh](https://www.wis-tns.org/object/2026alkh) | transient_candidate | 2 | 20.41 | Lynds Bright Nebula 644 (LBN644) (HII) | 0.88114° | near-field match | 42 | hold |
| watch | [AT2026allw](https://www.wis-tns.org/object/2026allw) | transient_candidate | 23 | 22.72 | NGC894 (Nebula) | 0.99002° | near-field match | 42 | hold |
| watch | [AT2026almg](https://www.wis-tns.org/object/2026almg) | transient_candidate | 3 | 19.87 | Lynds Dark Nebula 1615 (LDN1615) (Dark nebula) | 0.57389° | near-field match | 42 | hold |
| watch | [AT2026almq](https://www.wis-tns.org/object/2026almq) | transient_candidate | 8 | 21.33 | NGC7613 (Nebula) | 0.72698° | near-field match | 42 | hold |
| watch | [AT2026aloa](https://www.wis-tns.org/object/2026aloa) | transient_candidate | 15 | 19.82 | IC2328 (Nebula) | 0.88024° | near-field match | 42 | hold |
| watch | [AT2026alpn](https://www.wis-tns.org/object/2026alpn) | transient_candidate | 25 | 22.23 | NGC7134 (Nebula) | 0.97054° | near-field match | 42 | hold |
| watch | [AT2026alqr](https://www.wis-tns.org/object/2026alqr) | transient_candidate | 23 | 19.94 | IC2631 (Nebula) | 0.80122° | near-field match | 42 | hold |
| watch | [AT2026alqs](https://www.wis-tns.org/object/2026alqs) | transient_candidate | 23 | 22.86 | IC2631 (Nebula) | 0.96469° | near-field match | 42 | hold |
| watch | [AT2026ajou](https://www.wis-tns.org/object/2026ajou) | transient_candidate | 20 | 19.83 | IC5251 (Nebula) | 1.43459° | near-field match | 35 | hold |
| watch | [AT2026akdn](https://www.wis-tns.org/object/2026akdn) | transient_candidate | 18 | 22.2 | IC5248 (Nebula) | 1.11150° | near-field match | 35 | hold |
| watch | [AT2026akrz](https://www.wis-tns.org/object/2026akrz) | transient_candidate | 10 | 19.65 | IC1547 (Nebula) | 1.08700° | near-field match | 35 | hold |
| watch | [AT2026aksv](https://www.wis-tns.org/object/2026aksv) | transient_candidate | 14 | 20.51 | NGC3708 (Nebula) | 1.64139° | near-field match | 35 | hold |
| watch | [AT2026aksx](https://www.wis-tns.org/object/2026aksx) | transient_candidate | 13 | 22.18 | NGC3387 (Nebula) | 1.06791° | near-field match | 35 | hold |
| watch | [AT2026aktm](https://www.wis-tns.org/object/2026aktm) | transient_candidate | 15 | 21.38 | Collinder 113 (CR113) (Open cluster) | 1.01419° | near-field match | 35 | hold |
| watch | [AT2026akty](https://www.wis-tns.org/object/2026akty) | transient_candidate | 14 | 19.79 | Collinder 144 (CR144) (Open cluster) | 1.33609° | near-field match | 35 | hold |
| watch | [AT2026akug](https://www.wis-tns.org/object/2026akug) | transient_candidate | 8 | 27.37 | Robin's Egg Nebula (Planetary nebula) | 1.90789° | near-field match | 35 | hold |
| watch | [AT2026akvb](https://www.wis-tns.org/object/2026akvb) | transient_candidate | 10 | 19.75 | Arp 147 (CiG) | 1.52711° | near-field match | 35 | hold |
| watch | [AT2026akvp](https://www.wis-tns.org/object/2026akvp) | transient_candidate | 18 | 20.46 | NGC2953 (Nebula) | 1.09202° | near-field match | 35 | hold |
| watch | [AT2026akyb](https://www.wis-tns.org/object/2026akyb) | transient_candidate | 9 | 21.29 | IC5385 (Nebula) | 1.19034° | near-field match | 35 | hold |
| watch | [AT2026akyl](https://www.wis-tns.org/object/2026akyl) | transient_candidate | 20 | 22.11 | Beehive cluster (Open cluster) | 1.61648° | near-field match | 35 | hold |
| watch | [AT2026alaf](https://www.wis-tns.org/object/2026alaf) | transient_candidate | 4 | 19.82 | Lynds Bright Nebula 718 (LBN718) (HII) | 1.48634° | near-field match | 35 | hold |
| watch | [AT2026alah](https://www.wis-tns.org/object/2026alah) | transient_candidate | 11 | 20.54 | IC5366 (Nebula) | 1.50111° | near-field match | 35 | hold |
| watch | [AT2026albf](https://www.wis-tns.org/object/2026albf) | transient_candidate | 15 | 20.18 | IC2013 (Nebula) | 1.26162° | near-field match | 35 | hold |
| watch | [AT2026albq](https://www.wis-tns.org/object/2026albq) | transient_candidate | 15 | 19.93 | IC 1987 (CiG) | 1.32073° | near-field match | 35 | hold |
| watch | [AT2026albt](https://www.wis-tns.org/object/2026albt) | transient_candidate | 23 | 20.14 | NGC1498 (Open cluster) | 1.67090° | near-field match | 35 | hold |
| watch | [AT2026alcj](https://www.wis-tns.org/object/2026alcj) | transient_candidate | 17 | 20.19 | Messier 79 (M79) (Globular cluster) | 1.99814° | near-field match | 35 | hold |
| watch | [AT2026aldu](https://www.wis-tns.org/object/2026aldu) | transient_candidate | 6 | 20.38 | Lynds Bright Nebula 639 (LBN639) (HII) | 1.59622° | near-field match | 35 | hold |
| watch | [AT2026algh](https://www.wis-tns.org/object/2026algh) | transient_candidate | 20 | 21.98 | NGC7453 (Nebula) | 1.69789° | near-field match | 35 | hold |
| watch | [AT2026algj](https://www.wis-tns.org/object/2026algj) | transient_candidate | 19 | 22.29 | NGC7526 (Nebula) | 1.13864° | near-field match | 35 | hold |
| watch | [AT2026algs](https://www.wis-tns.org/object/2026algs) | transient_candidate | 19 | 22.21 | NGC7526 (Nebula) | 1.39281° | near-field match | 35 | hold |
| watch | [AT2026algt](https://www.wis-tns.org/object/2026algt) | transient_candidate | 20 | 21.92 | IC5344 (Nebula) | 1.39601° | near-field match | 35 | hold |
| watch | [AT2026alhq](https://www.wis-tns.org/object/2026alhq) | transient_candidate | 18 | 22.12 | IC2055 (Nebula) | 1.56558° | near-field match | 35 | hold |
| watch | [AT2026alhw](https://www.wis-tns.org/object/2026alhw) | transient_candidate | 17 | 21.81 | IC1457 (Nebula) | 1.28179° | near-field match | 35 | hold |
| watch | [AT2026alks](https://www.wis-tns.org/object/2026alks) | transient_candidate | 2 | 20.21 | Lynds Bright Nebula 991 (LBN991) (HII) | 1.08428° | near-field match | 35 | hold |
| watch | [AT2026allh](https://www.wis-tns.org/object/2026allh) | transient_candidate | 19 | 23.24 | NGC894 (Nebula) | 1.69074° | near-field match | 35 | hold |
| watch | [AT2026allj](https://www.wis-tns.org/object/2026allj) | transient_candidate | 22 | 22.22 | NGC7526 (Nebula) | 1.45605° | near-field match | 35 | hold |
| watch | [AT2026almr](https://www.wis-tns.org/object/2026almr) | transient_candidate | 5 | 22.51 | Lynds Bright Nebula 188 (LBN188) (HII) | 1.03132° | near-field match | 35 | hold |
| watch | [AT2026almt](https://www.wis-tns.org/object/2026almt) | transient_candidate | 5 | 22.52 | Lynds Bright Nebula 188 (LBN188) (HII) | 1.22335° | near-field match | 35 | hold |
| watch | [AT2026alnx](https://www.wis-tns.org/object/2026alnx) | transient_candidate | 20 | 22.17 | NGC2531 (Nebula) | 1.97963° | near-field match | 35 | hold |
| watch | [AT2026alny](https://www.wis-tns.org/object/2026alny) | transient_candidate | 20 | 22.25 | IC2328 (Nebula) | 1.52806° | near-field match | 35 | hold |
| watch | [AT2026alop](https://www.wis-tns.org/object/2026alop) | transient_candidate | 17 | 21.74 | IC5194 (Nebula) | 1.66791° | near-field match | 35 | hold |
| watch | [AT2026alow](https://www.wis-tns.org/object/2026alow) | transient_candidate | 17 | 22.48 | IC1457 (Nebula) | 1.19579° | near-field match | 35 | hold |
| watch | [AT2026aloy](https://www.wis-tns.org/object/2026aloy) | transient_candidate | 19 | 21.85 | NGC7526 (Nebula) | 1.74853° | near-field match | 35 | hold |
| watch | [AT2026aloz](https://www.wis-tns.org/object/2026aloz) | transient_candidate | 19 | 21.83 | NGC7526 (Nebula) | 1.78489° | near-field match | 35 | hold |
| watch | [AT2026alpl](https://www.wis-tns.org/object/2026alpl) | transient_candidate | 20 | 21.17 | NGC894 (Nebula) | 1.52267° | near-field match | 35 | hold |
| watch | [AT2026alpz](https://www.wis-tns.org/object/2026alpz) | transient_candidate | 23 | 22.03 | IC2631 (Nebula) | 1.75552° | near-field match | 35 | hold |
| watch | [AT2026alqa](https://www.wis-tns.org/object/2026alqa) | transient_candidate | 23 | 21.76 | IC2631 (Nebula) | 1.28407° | near-field match | 35 | hold |
| watch | [AT2026alqb](https://www.wis-tns.org/object/2026alqb) | transient_candidate | 23 | 23.4 | IC2631 (Nebula) | 1.24338° | near-field match | 35 | hold |
| watch | [AT2026alqc](https://www.wis-tns.org/object/2026alqc) | transient_candidate | 20 | 23.51 | IC2631 (Nebula) | 1.37045° | near-field match | 35 | hold |
| watch | [AT2026alqd](https://www.wis-tns.org/object/2026alqd) | transient_candidate | 23 | 23.61 | IC2631 (Nebula) | 1.04607° | near-field match | 35 | hold |
| watch | [AT2026alqe](https://www.wis-tns.org/object/2026alqe) | transient_candidate | 23 | 20.58 | IC2631 (Nebula) | 1.72224° | near-field match | 35 | hold |
| watch | [AT2026alqf](https://www.wis-tns.org/object/2026alqf) | transient_candidate | 23 | 21.38 | IC2631 (Nebula) | 1.62578° | near-field match | 35 | hold |
| watch | [AT2026alqp](https://www.wis-tns.org/object/2026alqp) | transient_candidate | 20 | 22.63 | IC 1623 (CiG) | 1.24473° | near-field match | 35 | hold |
| watch | [AT2026alqq](https://www.wis-tns.org/object/2026alqq) | transient_candidate | 23 | 22.97 | IC2631 (Nebula) | 1.13167° | near-field match | 35 | hold |
| watch | [AT2026alqt](https://www.wis-tns.org/object/2026alqt) | transient_candidate | 20 | 23.09 | IC2631 (Nebula) | 1.49607° | near-field match | 35 | hold |
| watch | [AT2026alra](https://www.wis-tns.org/object/2026alra) | transient_candidate | 20 | 23.69 | IC2055 (Nebula) | 1.26883° | near-field match | 35 | hold |
| watch | [AT2026aksa](https://www.wis-tns.org/object/2026aksa) | transient_candidate | 10 | 19.75 | Alpha Persei Cluster (Open cluster) | 0.60304° | near-field match | 34 | hold |
| watch | [AT2026akxc](https://www.wis-tns.org/object/2026akxc) | transient_candidate | 21 | 19.99 | Lynds Bright Nebula 967 (LBN967) (HII) | 0.75607° | near-field match | 34 | hold |
| watch | [AT2026akzb](https://www.wis-tns.org/object/2026akzb) | transient_candidate | 23 | 21.07 | Lynds Bright Nebula 779 (LBN779) (HII) | 0.78792° | near-field match | 34 | hold |
| watch | [AT2026aldk](https://www.wis-tns.org/object/2026aldk) | transient_candidate | 20 | 19.8 | Lynds Dark Nebula 672 (LDN672) (Dark nebula) | 0.65900° | near-field match | 34 | hold |
| watch | [AT2026allt](https://www.wis-tns.org/object/2026allt) | transient_candidate | 27 | 20.1 | Lynds Dark Nebula 1615 (LDN1615) (Dark nebula) | 0.42777° | near-field match | 34 | hold |
| watch | [SN2026agyo](https://www.wis-tns.org/object/2026agyo) | SN Ia | 35 | 19.01 | NGC6666 (Nebula) | 1.88773° | near-field match | 33 | hold |
| watch | [SN2026acgi](https://www.wis-tns.org/object/2026acgi) | SN IIb | 77 | 20.58 | IC 1790 (Galaxy) | 0.73616° | near-field match | 30 | hold |
| watch | [AT2026ahtg](https://www.wis-tns.org/object/2026ahtg) | transient_candidate | 31 | 19.25 | IC1953 (Galaxy) | 1.01019° | near-field match | 28 | hold |
| watch | [AT2026allm](https://www.wis-tns.org/object/2026allm) | transient_candidate | 35 | 18.34 | IC2940 (Nebula) | 1.54472° | near-field match | 28 | hold |
| watch | [AT2026akda](https://www.wis-tns.org/object/2026akda) | transient_candidate | 29 | 20.18 | Collinder 285 (CR285) (Open cluster) | 1.13740° | near-field match | 27 | hold |
| watch | [AT2026akjb](https://www.wis-tns.org/object/2026akjb) | transient_candidate | 14 | 21.26 | Lynds Bright Nebula 896 (LBN896) (HII) | 1.22066° | near-field match | 27 | hold |
| watch | [AT2026akrp](https://www.wis-tns.org/object/2026akrp) | transient_candidate | 14 | 20.93 | Lynds Bright Nebula 418 (LBN418) (HII) | 1.28858° | near-field match | 27 | hold |
| watch | [AT2026aktb](https://www.wis-tns.org/object/2026aktb) | transient_candidate | 9 | 21.39 | Lynds Bright Nebula 188 (LBN188) (HII) | 1.25733° | near-field match | 27 | hold |
| watch | [AT2026akvn](https://www.wis-tns.org/object/2026akvn) | transient_candidate | 9 | 21.38 | Lynds Bright Nebula 188 (LBN188) (HII) | 1.52538° | near-field match | 27 | hold |
| watch | [AT2026akyk](https://www.wis-tns.org/object/2026akyk) | transient_candidate | 20 | 21.68 | Lynds Bright Nebula 480 (LBN480) (HII) | 1.58596° | near-field match | 27 | hold |
| watch | [AT2026alac](https://www.wis-tns.org/object/2026alac) | transient_candidate | 26 | 19.55 | Goblet of Fire nebula (Planetary nebula) | 1.98429° | near-field match | 27 | hold |
| watch | [AT2026alau](https://www.wis-tns.org/object/2026alau) | transient_candidate | 11 | 21.38 | Lynds Bright Nebula 188 (LBN188) (HII) | 1.97845° | near-field match | 27 | hold |
| watch | [AT2026alcd](https://www.wis-tns.org/object/2026alcd) | transient_candidate | 10 | 19.94 | Lynds Bright Nebula 834 (LBN834) (HII) | 1.71308° | near-field match | 27 | hold |
| watch | [SN2026ahfn](https://www.wis-tns.org/object/2026ahfn) | SN Ia | 33 | 19.21 | Lynds Bright Nebula 870 (LBN870) (HII) | 1.01310° | near-field match | 25 | hold |
| watch | [SN2026abgw](https://www.wis-tns.org/object/2026abgw) | SN Ia | 89 | 19.97 | IC1729 (Galaxy) | 1.18379° | near-field match | 23 | hold |
| watch | [SN2026adhg](https://www.wis-tns.org/object/2026adhg) | SN Ia | 63 | 19.65 | NGC6643 (Galaxy) | 1.63652° | near-field match | 23 | hold |
| watch | [SN2026afvu](https://www.wis-tns.org/object/2026afvu) | SN | 45 | 19.87 | IC382 (Galaxy) | 1.64171° | near-field match | 23 | hold |
| watch | [SN2026agvo](https://www.wis-tns.org/object/2026agvo) | SN Ia | 45 | 19.88 | IC 1419 (Galaxy) | 1.21719° | near-field match | 23 | hold |
| watch | [SN2026afxf](https://www.wis-tns.org/object/2026afxf) | SN Ia | 43 | 19.58 | IC5340 (Nebula) | 0.52787° | near-field match | 20 | hold |
| watch | [AT2026adld](https://www.wis-tns.org/object/2026adld) | transient_candidate | 84 | 21.41 | IC 1419 (Galaxy) | 0.52750° | near-field match | 15 | hold |
| watch | [AT2026akte](https://www.wis-tns.org/object/2026akte) | transient_candidate | 35 | 20.29 | Mirach's Ghost (Galaxy) | 0.94077° | near-field match | 15 | hold |
| watch | [AT2026akxg](https://www.wis-tns.org/object/2026akxg) | transient_candidate | 33 | 23.59 | NGC1527 (Galaxy) | 0.88834° | near-field match | 15 | hold |
| watch | [SN2026aeoz](https://www.wis-tns.org/object/2026aeoz) | SN Ia | 58 | 20.38 | NGC894 (Nebula) | 1.22157° | near-field match | 13 | hold |
| watch | [SN2026ahva](https://www.wis-tns.org/object/2026ahva) | SN Ia | 31 | 19.64 | Spirograph Nebula (Planetary nebula) | 1.39512° | near-field match | 13 | hold |
| watch | [AT2026akrx](https://www.wis-tns.org/object/2026akrx) | transient_candidate | 33 | 22.79 | IC2035 (Galaxy) | 1.42035° | near-field match | 8 | hold |
| watch | [AT2026almj](https://www.wis-tns.org/object/2026almj) | transient_candidate | 32 | 23.11 | NGC1527 (Galaxy) | 1.39897° | near-field match | 8 | hold |
| watch | [AT2026alns](https://www.wis-tns.org/object/2026alns) | transient_candidate | 31 | 21.06 | NGC3953 (Galaxy) | 1.03151° | near-field match | 8 | hold |
| watch | [AT2026alpu](https://www.wis-tns.org/object/2026alpu) | transient_candidate | 33 | 23.32 | IC 2021 (Galaxy) | 1.90792° | near-field match | 8 | hold |
| watch | [AT2026alpx](https://www.wis-tns.org/object/2026alpx) | transient_candidate | 33 | 21.89 | NGC1527 (Galaxy) | 1.89529° | near-field match | 8 | hold |
| watch | [AT2026alqx](https://www.wis-tns.org/object/2026alqx) | transient_candidate | 33 | 22.8 | NGC1527 (Galaxy) | 1.36069° | near-field match | 8 | hold |
| watch | [AT2026akun](https://www.wis-tns.org/object/2026akun) | transient_candidate | 33 | 23.06 | NGC894 (Nebula) | 0.64055° | near-field match | 5 | hold |
| watch | [AT2026alqk](https://www.wis-tns.org/object/2026alqk) | transient_candidate | 80 | 22.48 | IC 1623 (CiG) | 0.80694° | near-field match | 5 | hold |
| watch | [AT2026alqo](https://www.wis-tns.org/object/2026alqo) | transient_candidate | 80 | 22.04 | IC 1623 (CiG) | 0.91508° | near-field match | 5 | hold |
| watch | [AT2026ahdf](https://www.wis-tns.org/object/2026ahdf) | transient_candidate | 37 | 20.8 | IC5385 (Nebula) | 1.10350° | near-field match | 0 | hold |
| watch | [AT2026aktc](https://www.wis-tns.org/object/2026aktc) | transient_candidate | 51 | 21.16 | NGC2284 (Nebula) | 1.82461° | near-field match | 0 | hold |
| watch | [AT2026akyh](https://www.wis-tns.org/object/2026akyh) | transient_candidate | 41 | 20.88 | Gemini nebula (Planetary nebula) | 1.99518° | near-field match | 0 | hold |
| watch | [AT2026alas](https://www.wis-tns.org/object/2026alas) | transient_candidate | 85 | 20.12 | NGC7668 (Nebula) | 1.04961° | near-field match | 0 | hold |
| watch | [AT2026aldq](https://www.wis-tns.org/object/2026aldq) | transient_candidate | 80 | 22.33 | NGC7668 (Nebula) | 1.43514° | near-field match | 0 | hold |
| watch | [AT2026ally](https://www.wis-tns.org/object/2026ally) | transient_candidate | 33 | 21.96 | NGC894 (Nebula) | 1.04541° | near-field match | 0 | hold |
| watch | [AT2026alqj](https://www.wis-tns.org/object/2026alqj) | transient_candidate | 80 | 22.96 | IC 1623 (CiG) | 1.04133° | near-field match | 0 | hold |
| watch | [AT2026alqv](https://www.wis-tns.org/object/2026alqv) | transient_candidate | 80 | 21.01 | IC 1623 (CiG) | 1.39675° | near-field match | 0 | hold |

## Candidate dossiers

### 1. [SN2026ajxw](https://www.wis-tns.org/object/2026ajxw) near IC750

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 100/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC750 as this object's host. The 0.12312° (7.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.03 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T15:10:28Z · 17 days · 18.22 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4659....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4659....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC750** · `IC750` |
| Catalog display name | IC750 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 11.8 · 2.11′ × 1.02′ |
| Distance | 21,600 kpc |
| Separation | 0.12312° · 7.39′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) bright, large, little (adv.); long (adj.) extended 35deg , brighter middle, or in the middle |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude ≤18.5; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ajxw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=179.6954478%2042.6003439&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 2. [SN2026aktu](https://www.wis-tns.org/object/2026aktu) near NGC5054

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 100/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5054 as this object's host. The 1.78838° (107.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.017102 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-24T13:26:49Z · 8 days · 15.64 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4802....1W](https://ui.adsabs.harvard.edu/abs/2026TNSTR4802....1W/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC5054** · `NGC5054` |
| Catalog display name | NGC5054 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 10.8 · 5.04′ × 2.9′ |
| Distance | — |
| Separation | 1.78838° · 107.30′ |
| Catalog description | NGC 5054 is a spiral galaxy in the constellation Virgo. The galaxy lies about 55 million light years away from Earth based on redshift-independent methods, which means, given its apparent dimensions, that NGC 5054 is approximately 85,000 light years across. Based on redshift the galaxy lies about 80 million light years away. It was discovered by William Herschel on December 31, 1785. It is included in the Herschel 400 Catalogue. It lies about 6 degrees southwest of Spica and near the star 53 Virginis. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude ≤16.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aktu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=200.1661158%20-18.0330698&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 3. [SN2026aksh](https://www.wis-tns.org/object/2026aksh) near IC2104

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 98/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2104 as this object's host. The 1.67711° (100.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.047 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T00:27:49Z · 6 days · 17.98 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4788....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4788....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2104** · `IC2104` |
| Catalog display name | IC2104 |
| Type / constellation | Galaxy · Lepus |
| Catalog magnitude / angular size | 13.8 · 2.11′ × 1.14′ |
| Distance | 80,000 kpc |
| Separation | 1.67711° · 100.63′ |
| Catalog description | faint, extended, gradually brighter middle, or in the middle |

**Why it ranked:** confirmed high-interest transient class; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aksh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=75.7989611%20-16.0516867&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 4. [SN2026aimo](https://www.wis-tns.org/object/2026aimo) near NGC4691

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 97/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4691 as this object's host. The 0.52514° (31.51′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia-CSM |
| Redshift | 0.05632 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T13:17:44Z · 26 days · 16.71 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4499....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4499....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4691** · `NGC4691` |
| Catalog display name | NGC4691 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 11 · 3.03′ × 2.46′ |
| Distance | — |
| Separation | 0.52514° · 31.51′ |
| Catalog description | NGC 4691 is a barred spiral galaxy in the constellation Virgo. The galaxy lies about 70 million light years away from Earth, which means, given its apparent dimensions, that NGC 4691 is approximately 60,000 light years across. It was discovered by German-British astronomer William Herschel on 17 April 1784. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude ≤18.5; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aimo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=192.4356316%20-2.9712045&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 5. [SN2026aknq](https://www.wis-tns.org/object/2026aknq) near NGC1367

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 97/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1367 as this object's host. The 0.76736° (46.04′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.0216 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-23T09:24:52Z · 9 days · 17.99 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4754....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4754....1T/abstract) |
| Classification references | [2026TNSCR4784....1S](https://ui.adsabs.harvard.edu/abs/2026TNSCR4784....1S/abstract) |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1367** · `NGC1367` |
| Catalog display name | NGC1367 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 10.7 · 4.88′ × 3.26′ |
| Distance | 24,200 kpc |
| Separation | 0.76736° · 46.04′ |
| Catalog description | NGC 1367 or NGC 1371 is a spiral galaxy in the constellation Fornax. The galaxy lies about 75 million light years away from Earth, which means, given its apparent dimensions, that NGC 1367 is approximately 130,000 light years across. It was discovered by William Herschel on November 17, 1784, and independently by Ormond Stone in 1886. It is a member of the Eridanus Cluster. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude ≤18.5; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aknq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.911837%20-25.009219&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 6. [AT2026akvi](https://www.wis-tns.org/object/2026akvi) near IC4682

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 93/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4682 as this object's host. The 1.39542° (83.73′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-25T03:55:32Z · 7 days · 16.3 Other |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC4682** · `IC4682` |
| Catalog display name | IC4682 |
| Type / constellation | Galaxy · Pavo |
| Catalog magnitude / angular size | 13.2 · 2.21′ × 1.51′ |
| Distance | 45,700 kpc |
| Separation | 1.39542° · 83.73′ |
| Catalog description | very faint, considerably small in angular size, considerably extended 140deg , stellar, pointlike nucleus, or to a nucleus |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤16.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akvi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=271.706125%20-70.424389&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 7. [SN2026akoc](https://www.wis-tns.org/object/2026akoc) near NGC5377

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 90/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5377 as this object's host. The 1.96450° (117.87′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.03 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-23T15:09:57Z · 9 days · 16.69 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4754....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4754....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC5377** · `NGC5377` |
| Catalog display name | NGC5377 |
| Type / constellation | Galaxy · Canes Venatici |
| Catalog magnitude / angular size | 11.3 · 3.64′ × 1.42′ |
| Distance | 26,200 kpc |
| Separation | 1.96450° · 117.87′ |
| Catalog description | NGC 5377 is an intermediate barred spiral galaxy located in the constellation Canes Venatici. Its speed relative to the cosmic microwave background is 1,951 ± 11 km/s, which corresponds to a Hubble distance of 28.8 ± 2.0 Mpc. NGC 5377 was discovered by German-British astronomer William Herschel in 1787. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akoc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=206.308654%2047.863817&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 8. [SN2026alof](https://www.wis-tns.org/object/2026alof) near Spirograph Nebula

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 88/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Spirograph Nebula as this object's host. The 1.69369° (101.62′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.008 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T01:01:55Z · 0 days · 18.08 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Spirograph Nebula** · `IC 418` |
| Catalog display name | Spirograph Nebula |
| Type / constellation | Planetary nebula · Lep |
| Catalog magnitude / angular size | — · 0.23′ × 0.18′ |
| Distance | 3.6 ly |
| Separation | 1.69369° · 101.62′ |
| Catalog description | IC 418, also known as the Spirograph Nebula, is a bright planetary nebula located in the constellation of Lepus about 3,600 ly away from Earth. It spans 0.3 light-years across. The central star of the planetary nebula, HD 35914, is an O-type star with a spectral type of O7fp. The nebula formed a few thousand years ago during the star's last stages of its red giant phase. Material from the star's outer layers was ejected from the star into the surrounding space. The nebula's glow is caused by the central star's ultraviolet radiation interacting with the gas. |

**Why it ranked:** confirmed high-interest transient class; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alof) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=80.6459083%20-11.5016267&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 9. [SN2026ajjz](https://www.wis-tns.org/object/2026ajjz) near IC656

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 87/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC656 as this object's host. The 0.87219° (52.33′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.02925 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-08T15:02:11Z · 24 days · 18.38 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4613....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4613....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC656** · `IC656` |
| Catalog display name | IC656 |
| Type / constellation | Nebula · Leo |
| Catalog magnitude / angular size | — · 0.2′ × 0.2′ |
| Distance | — |
| Separation | 0.87219° · 52.33′ |
| Catalog description | very small in angular size, cluster, neb? |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude ≤18.5; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ajjz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=164.5998779%2017.2208246&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 10. [AT2026alqw](https://www.wis-tns.org/object/2026alqw) near SN 1994I

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify SN 1994I as this object's host. The 1.57846° (94.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T08:22:05Z · 2 days · 16.66 R |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **SN 1994I** · `IC 5371` |
| Catalog display name | SN 1994I |
| Type / constellation | Galaxy · And |
| Catalog magnitude / angular size | — · 0.52′ × 0.45′ |
| Distance | — |
| Separation | 1.57846° · 94.71′ |
| Catalog description | SN 1994I is a Type Ic supernova discovered on April 2, 1994 in the Whirlpool Galaxy by amateur astronomers Tim Puckett and Jerry Armstrong of the Atlanta Astronomy Club. Type Ic supernova are a rare type of supernova that result from the explosion of a very massive star that has shed its outer layers of hydrogen and helium. The explosion results in a highly luminous burst of radiation that then dims over the course of weeks or months. SN 1994I was a relatively nearby supernova, and provided an important addition to the then small collection of known Type Ic supernova. Very early images were captured of SN 1994I, as two high school students in Oil City, Pennsylvania serendipitously took images of the Whirlpool Galaxy using the 30-inch telescope at Leuschner Observatory on March 31, 1994, which included SN 1994I just after it began to brighten. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alqw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=1.858333%2032.383889&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 11. [AT2026ahzh](https://www.wis-tns.org/object/2026ahzh) near NGC3665

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 82/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3665 as this object's host. The 0.91144° (54.69′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-03T14:39:22Z · 29 days · 18.28 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4409....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4409....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3665** · `NGC3665` |
| Catalog display name | NGC3665 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 10.8 · 4.06′ × 3′ |
| Distance | — |
| Separation | 0.91144° · 54.69′ |
| Catalog description | NGC 3665 is a lenticular galaxy located in the constellation Ursa Major. It is located at a distance of circa 85 million light-years from Earth, which, given its apparent dimensions, means that NGC 3665 is about 85,000 light years across. It was discovered by William Herschel on March 23, 1789. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude ≤18.5; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ahzh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=171.4856415%2039.6428171&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 12. [AT2026aktv](https://www.wis-tns.org/object/2026aktv) near IC4221

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 82/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4221 as this object's host. The 0.97309° (58.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-24T13:26:49Z · 8 days · 17.6 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC4221** · `IC4221` |
| Catalog display name | IC4221 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 13.6 · 1.54′ × 0.71′ |
| Distance | — |
| Separation | 0.97309° · 58.39′ |
| Catalog description | considerably faint, small in angular size, much / magnitude extended 165deg , considerably brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude ≤18.5; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aktv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=198.6450546%20-14.8293743&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 13. [AT2026akhc](https://www.wis-tns.org/object/2026akhc) near IC 4168

**Recommendation:** `hold` · **Priority:** `urgent` · **Score:** 75/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 4168 as this object's host. The 1.48978° (89.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-19T15:05:42Z · 13 days · 18.43 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4716....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4716....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 4168** · `IC 4168` |
| Catalog display name | NGC 4930 |
| Type / constellation | Galaxy · CVn |
| Catalog magnitude / angular size | — · 0.65′ × 0.5′ |
| Distance | 78.4 ly |
| Separation | 1.48978° · 89.39′ |
| Catalog description | NGC 4930 is a barred spiral galaxy in the constellation Centaurus. The galaxy lies about 80 million light years away from Earth, which means, given its apparent dimensions, that NGC 4930 is approximately 80,000 light years across. It was discovered by John Herschel on June 8, 1834. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 4168 has the different designation NGC 4930 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akhc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=198.1837683%2040.4235769&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 14. [AT2026akhs](https://www.wis-tns.org/object/2026akhs) near NGC6958

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 75/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6958 as this object's host. The 1.67482° (100.49′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T18:21:53Z · 14 days · 18.03 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4716....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4716....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC6958** · `NGC6958` |
| Catalog display name | NGC6958 |
| Type / constellation | Galaxy · Microscopium |
| Catalog magnitude / angular size | 11.4 · 2.44′ × 1.88′ |
| Distance | 35,400 kpc |
| Separation | 1.67482° · 100.49′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akhs) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=314.2312711%20-38.4392844&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 15. [AT2026akqe](https://www.wis-tns.org/object/2026akqe) near IC947

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 75/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC947 as this object's host. The 1.43560° (86.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-24T13:26:09Z · 8 days · 17.34 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4765....1M](https://ui.adsabs.harvard.edu/abs/2026TNSTR4765....1M/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC947** · `IC947` |
| Catalog display name | IC947 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 13.8 · 1.67′ × 1.09′ |
| Distance | 39,350 kpc |
| Separation | 1.43560° · 86.14′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) bright, very small in angular size, round, suddenly (abruptly) / south brighter middle, or in the middle nucleus, or to a nucleus = 12m |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akqe) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=209.1055332%20-0.249334&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 16. [AT2026akqu](https://www.wis-tns.org/object/2026akqu) near Caldwell 105 (C105)

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 75/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Caldwell 105 (C105) as this object's host. The 1.90154° (114.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-24T23:58:20Z · 8 days · 15.4 Other |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4777....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4777....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Caldwell 105 (C105)** · `C105` |
| Catalog display name | Caldwell 105 (C105) |
| Type / constellation | Globular cluster · Musca |
| Catalog magnitude / angular size | 7.3 · 14′ × 14′ |
| Distance | 6.5 kpc |
| Separation | 1.90154° · 114.09′ |
| Catalog description | NGC 4833 is a globular cluster discovered by Abbe Lacaille during his 1751-1752 journey to South Africa, and catalogued in 1755. It was subsequently observed and catalogued by James Dunlop and Sir John Herschel whose instruments could resolve it into individual stars. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude ≤16.5; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akqu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=199.209875%20-72.196917&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 17. [AT2026akxe](https://www.wis-tns.org/object/2026akxe) near NGC5665

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5665 as this object's host. The 1.85813° (111.49′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T13:21:51Z · 5 days · 18.34 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC5665** · `NGC5665` |
| Catalog display name | NGC5665 |
| Type / constellation | Nebula · Bootes |
| Catalog magnitude / angular size | 12 · 1.88′ × 1.17′ |
| Distance | 19,500 kpc |
| Separation | 1.85813° · 111.49′ |
| Catalog description | NGC 5665 is a spiral galaxy in the northern constellation of Boötes. It was discovered on January 30, 1784 by German-British astronomer William Herschel. This galaxy is located at a distance of 53.6 ± 7.7 million light-years (16.44 ± 2.37 Mpc), and is receding with a heliocentric radial velocity of 2,237 km/s. It is cataloged in Halton Arp's Atlas of Peculiar Galaxies as object number 49. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akxe) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=219.9297031%207.6514539&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 18. [AT2026akzd](https://www.wis-tns.org/object/2026akzd) near IC2069

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2069 as this object's host. The 1.32928° (79.76′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T04:18:40Z · 6 days · 18.49 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2069** · `IC2069` |
| Catalog display name | IC2069 |
| Type / constellation | Nebula · Caelum |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.32928° · 79.76′ |
| Catalog description | most extremely faint, small in angular size, round, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akzd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=65.0775627%20-47.2735036&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 19. [AT2026alae](https://www.wis-tns.org/object/2026alae) near IC1988

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1988 as this object's host. The 1.22357° (73.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T06:49:12Z · 3 days · 17.5 Other |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1988** · `IC1988` |
| Catalog display name | IC1988 |
| Type / constellation | Nebula · Eridanus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.22357° · 73.41′ |
| Catalog description | extremely, excessively faint, preceding (westward) / pretty (adv., before F. B. L, S) large, round, 2 stars (pl.) near following (eastward), 2 stars (pl.) north preceding |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alae) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=55.931542%20-41.096528&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 20. [SN2026akbu](https://www.wis-tns.org/object/2026akbu) near Lynds Dark Nebula 1480 (LDN1480)

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Dark Nebula 1480 (LDN1480) as this object's host. The 1.00138° (60.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ib |
| Redshift | 0.010544 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-16T21:47:17Z · 16 days · 17.79 Clear |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4681....1M](https://ui.adsabs.harvard.edu/abs/2026TNSTR4681....1M/abstract) |
| Classification references | [2026TNSCR4846....1W](https://ui.adsabs.harvard.edu/abs/2026TNSCR4846....1W/abstract) |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Dark Nebula 1480 (LDN1480)** · `LDN1480` |
| Catalog display name | Lynds Dark Nebula 1480 (LDN1480) |
| Type / constellation | Dark nebula · Auriga |
| Catalog magnitude / angular size | — · 21.09′ × 21.09′ |
| Distance | — |
| Separation | 1.00138° · 60.08′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude ≤18.5; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026akbu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=77.1349076%2044.3392988&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 21. [AT2026akof](https://www.wis-tns.org/object/2026akof) near NGC1890

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1890 as this object's host. The 0.42602° (25.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T05:50:21Z · 10 days · 17.9 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4754....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4754....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1890** · `NGC1890` |
| Catalog display name | NGC1890 |
| Type / constellation | Open cluster · Mensa |
| Catalog magnitude / angular size | 12.8 · 1.1′ × 1′ |
| Distance | — |
| Separation | 0.42602° · 25.56′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude ≤18.5; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akof) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=78.1297482%20-72.49358&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 22. [AT2026akxm](https://www.wis-tns.org/object/2026akxm) near Lynds Bright Nebula 857 (LBN857)

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 857 (LBN857) as this object's host. The 0.29121° (17.47′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T02:46:33Z · 5 days · 18.05 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 857 (LBN857)** · `LBN857` |
| Catalog display name | Lynds Bright Nebula 857 (LBN857) |
| Type / constellation | HII · Orion |
| Catalog magnitude / angular size | — · 70′ × 10′ |
| Distance | — |
| Separation | 0.29121° · 17.47′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026akxm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=80.5291859%2011.4662155&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 23. [SN2026aiol](https://www.wis-tns.org/object/2026aiol) near IC1231

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 100/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1231 as this object's host. The 0.00433° (0.26′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN IIb |
| Redshift | 0.01752 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T02:23:06Z · 27 days · 19.29 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4513....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4513....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1231** · `IC1231` |
| Catalog display name | IC1231 |
| Type / constellation | Galaxy · Draco |
| Catalog magnitude / angular size | 13.2 · 1.88′ × 0.86′ |
| Distance | 71,400 kpc |
| Separation | 0.00433° · 0.26′ |
| Catalog description | most extremely faint, large, round, preceding (westward) / pretty (adv., before F. B. L, S) bright a single star south preceding |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aiol) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=251.7473241%2058.4274252&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 24. [AT2026akxn](https://www.wis-tns.org/object/2026akxn) near IC 74

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 93/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 74 as this object's host. The 0.20682° (12.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-25T06:03:48Z · 7 days · 19.47 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 74** · `IC 74` |
| Catalog display name | IC 10 |
| Type / constellation | Galaxy · Psc |
| Catalog magnitude / angular size | — · 0.57′ × 0.46′ |
| Distance | 2.5 ly |
| Separation | 0.20682° · 12.41′ |
| Catalog description | IC 10 is an irregular galaxy in the constellation Cassiopeia. It was discovered by American astronomer Lewis Swift on 8 October 1887. In 1935 Nicholas Mayall became the first to suggest that the object is extragalactic. Edwin Hubble suspected it might belong to the Local Group of galaxies, but its status remained uncertain for decades. The radial velocity of IC 10 was measured in 1962, and it was found to be approaching the Milky Way at approximately 350 km/s, strengthening the evidence for its membership in the Local Group. Its membership in the group was finally confirmed in 1996 by direct measurements of its distance based on observations of Cepheids; most estimates place the galaxy 2–3 million light years from Earth, with some estimates ranging from 1.5–4.5 million light years. Despite its closeness, the galaxy is rather difficult to study because it lies near the plane of the Milky Way and is therefore  heavily obscured by interstellar matter. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 74 has the different designation IC 10 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akxn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=16.3707045%204.2640448&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 25. [AT2026alpy](https://www.wis-tns.org/object/2026alpy) near Perseus A

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 93/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Perseus A as this object's host. The 0.20108° (12.06′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T09:05:55Z · 0 days · 19.46 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Perseus A** · `C24` |
| Catalog display name | Perseus A |
| Type / constellation | Galaxy · Perseus |
| Catalog magnitude / angular size | 11.6 · 2.6′ × 1′ |
| Distance | — |
| Separation | 0.20108° · 12.06′ |
| Catalog description | NGC 1275 is a type 1.5 Seyfert galaxy located around 225 million light-years away from Earth in the direction of the constellation of Perseus. NGC 1275 is a member of the large Perseus Cluster of galaxies. It was discovered by German-British astronomer William Herschel on 17 October 1786. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alpy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=50.1889225%2041.6037212&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 26. [SN2026albk](https://www.wis-tns.org/object/2026albk) near IC 1906

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 88/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1906 as this object's host. The 1.43716° (86.23′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.048416 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T11:22:26Z · 3 days · 18.83 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4838....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4838....1O/abstract) |
| Classification references | [2026TNSCR4869....1H](https://ui.adsabs.harvard.edu/abs/2026TNSCR4869....1H/abstract) |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1906** · `IC 1906` |
| Catalog display name | IC 1613 |
| Type / constellation | Galaxy · For |
| Catalog magnitude / angular size | — · 1.21′ × 0.51′ |
| Distance | — |
| Separation | 1.43716° · 86.23′ |
| Catalog description | IC 1613 is an irregular dwarf galaxy located on the outskirts of the Local group around 730 kiloparsecs from Earth in the constellation of Cetus near the star 26 Ceti. It has a low mass with its mass only being around 10^8 solar masses. It has played an important role in the calibration of the Cepheid variable period-luminosity relation for estimating distances. Other than the Magellanic Clouds, it is one of the few Local Group dwarf irregular galaxy where RR Lyrae-type variables have been observed; this factor, along with an unusually low abundance of interstellar dust both within IC 1613 and along the line of sight enable especially accurate distance estimates. IC 1613 was discovered in 1906 by Max Wolf, and is approaching Earth at 234 km/s. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1906 has the different designation IC 1613 as its display name.

**Why it ranked:** confirmed high-interest transient class; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026albk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=48.1161345%20-35.5905364&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 27. [SN2026aitl](https://www.wis-tns.org/object/2026aitl) near NGC3938

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 87/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3938 as this object's host. The 0.67438° (40.46′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ic |
| Redshift | 0.01969 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-04T11:18:04Z · 28 days · 19.38 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4513....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4513....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3938** · `NGC3938` |
| Catalog display name | NGC3938 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 10.4 · 3.55′ × 3.44′ |
| Distance | — |
| Separation | 0.67438° · 40.46′ |
| Catalog description | NGC 3938 is an unbarred spiral galaxy in the Ursa Major constellation. It was discovered by German-British astronomer William Herschel on 6 February 1788. It is one of the brightest spiral galaxies in the Ursa Major South galaxy group and is roughly 76,000 light years in diameter. It is approximately 41.4 million light years away from Earth. NGC 3938 is classified as type Sc under the Hubble sequence, a loosely wound spiral galaxy with a smaller and dimmer bulge. The spiral arms of the galaxy contain many areas of ionized atomic hydrogen gas, more so towards the center. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aitl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=178.41791%2043.464231&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 28. [SN2026akbo](https://www.wis-tns.org/object/2026akbo) near NGC3344

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 87/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3344 as this object's host. The 0.96185° (57.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.0173 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T06:06:39Z · 15 days · 18.76 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4673....1R](https://ui.adsabs.harvard.edu/abs/2026TNSTR4673....1R/abstract) |
| Classification references | [2026TNSCR4697....1P](https://ui.adsabs.harvard.edu/abs/2026TNSCR4697....1P/abstract) |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3344** · `NGC3344` |
| Catalog display name | NGC3344 |
| Type / constellation | Galaxy · Leo Minor |
| Catalog magnitude / angular size | 10 · 6.7′ × 6.37′ |
| Distance | — |
| Separation | 0.96185° · 57.71′ |
| Catalog description | NGC 3344 is a relatively isolated barred spiral galaxy around half the size of the Milky Way located 22.5 million light years away in the constellation Leo Minor. It was discovered by German-British astronomer William Herschel on 6 April 1785. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akbo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=159.9121587%2025.3204541&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 29. [SN2026aioe](https://www.wis-tns.org/object/2026aioe) near IC 1331

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1331 as this object's host. The 1.19750° (71.85′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.056562008094213 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-07T02:11:14Z · 25 days · 18.57 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4488....1F](https://ui.adsabs.harvard.edu/abs/2026TNSTR4488....1F/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1331** · `IC 1331` |
| Catalog display name | NGC 1415 |
| Type / constellation | Galaxy · Aqr |
| Catalog magnitude / angular size | — · 1.75′ × 0.49′ |
| Distance | — |
| Separation | 1.19750° · 71.85′ |
| Catalog description | NGC 1415 is a Lenticular Galaxy in the constellation Eridanus. it was Discovered on Dec 9, 1784 by William Herschel  also observed on a unknown date by John Herschel and Discovered on Oct 8, 1896 by Lewis Swift NGC 1415 (also known as IC 1983) is a Lenticular Galaxy in the constellation Eridanus. it was Discovered on Dec 9, 1784 by William Herschel (listed as NGC 1415) also observed on a unknown date by John Herschel and Discovered on Oct 8, 1896 by Lewis Swift (and listed as IC 1983) |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1331 has the different designation NGC 1415 as its display name.

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aioe) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=310.8738136%20-9.4462796&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 30. [SN2026ajdq](https://www.wis-tns.org/object/2026ajdq) near IC 1600

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1600 as this object's host. The 1.96019° (117.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.1 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-10T06:02:28Z · 22 days · 19.19 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4587....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4587....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1600** · `IC 1600` |
| Catalog display name | IC 1101 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 0.8′ × 0.47′ |
| Distance | — |
| Separation | 1.96019° · 117.61′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1600 has the different designation IC 1101 as its display name.

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ajdq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=14.7520682%20-21.7878802&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 31. [SN2026akqi](https://www.wis-tns.org/object/2026akqi) near IC 1863

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1863 as this object's host. The 1.79631° (107.78′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.049 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T06:24:04Z · 10 days · 19.49 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4781....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4781....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1863** · `IC 1863` |
| Catalog display name | NGC 1278 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 0.6′ × 0.6′ |
| Distance | — |
| Separation | 1.79631° · 107.78′ |
| Catalog description | NGC 1278 is an elliptical galaxy located about 230 million light-years away in the constellation Perseus. NGC 1278 was discovered by astronomer Heinrich d'Arrest on February 14, 1863. It was then rediscovered by astronomer Guillaume Bigourdan on October 22, 1884, and later listed as IC 1907. NGC 1278 is a member of the Perseus Cluster and is a low-luminosity AGN (LLAGN). |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1863 has the different designation NGC 1278 as its display name.

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akqi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=44.8240807%207.3655125&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 32. [AT2026akru](https://www.wis-tns.org/object/2026akru) near NGC3953

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3953 as this object's host. The 0.41812° (25.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-25T14:11:30Z · 7 days · 18.8 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4774....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4774....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3953** · `NGC3953` |
| Catalog display name | NGC3953 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 10.1 · 6.14′ × 3.13′ |
| Distance | — |
| Separation | 0.41812° · 25.09′ |
| Catalog description | NGC 3953 is a barred spiral galaxy located in the constellation Ursa Major. Its velocity with respect to the cosmic microwave background is 1,236±13 km/s, which corresponds to a Hubble distance of 59.4 ± 4.2 Mly (18.22 ± 1.29 Mpc). However, 33 non-redshift measurements give a closer mean distance of 54.10 ± 1.93 Mly (16.588 ± 0.592 Mpc). It was discovered by Pierre Méchain on 12 March 1781. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akru) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=178.0500584%2052.6666896&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 33. [AT2026akux](https://www.wis-tns.org/object/2026akux) near IC 56

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 56 as this object's host. The 0.52896° (31.74′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-25T04:09:32Z · 7 days · 19.34 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4817....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4817....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 56** · `IC 56` |
| Catalog display name | IC 1101 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 0.82′ × 0.74′ |
| Distance | — |
| Separation | 0.52896° · 31.74′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 56 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akux) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=13.3087475%20-13.162075&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 34. [SN2026akwj](https://www.wis-tns.org/object/2026akwj) near IC209

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC209 as this object's host. The 1.10033° (66.02′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.087879187769568 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-23T04:04:03Z · 9 days · 19.03 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4819....1W](https://ui.adsabs.harvard.edu/abs/2026TNSTR4819....1W/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC209** · `IC209` |
| Catalog display name | IC209 |
| Type / constellation | Galaxy · Cetus |
| Catalog magnitude / angular size | 13.8 · 1.51′ × 1.03′ |
| Distance | 62,700 kpc |
| Separation | 1.10033° · 66.02′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) bright, small in angular size, diffused |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akwj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=31.8090047%20-5.9661562&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 35. [SN2026ahya](https://www.wis-tns.org/object/2026ahya) near NGC1655

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 77/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1655 as this object's host. The 0.84874° (50.92′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.0612 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-03T08:10:08Z · 29 days · 19.4 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4416....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4416....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1655** · `NGC1655` |
| Catalog display name | NGC1655 |
| Type / constellation | Nebula · Taurus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.84874° · 50.92′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ahya) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=72.2051321%2020.1663915&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 36. [SN2026akit](https://www.wis-tns.org/object/2026akit) near IC1560

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 77/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1560 as this object's host. The 0.48581° (29.15′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.06 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T05:18:14Z · 14 days · 19.03 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4717....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4717....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1560** · `IC1560` |
| Catalog display name | IC1560 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.48581° · 29.15′ |
| Catalog description | extremely, excessively faint; = 164? |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akit) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=9.5744926%203.1296379&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 37. [SN2026akwl](https://www.wis-tns.org/object/2026akwl) near Lynds Bright Nebula 991 (LBN991)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 77/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 991 (LBN991) as this object's host. The 0.85244° (51.15′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.074 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-25T07:25:47Z · 7 days · 19.43 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4819....1W](https://ui.adsabs.harvard.edu/abs/2026TNSTR4819....1W/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 991 (LBN991)** · `LBN991` |
| Catalog display name | Lynds Bright Nebula 991 (LBN991) |
| Type / constellation | HII · Lepus |
| Catalog magnitude / angular size | — · 70′ × 5′ |
| Distance | — |
| Separation | 0.85244° · 51.15′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; discovered within 7 days; discovery magnitude in watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026akwl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=77.7365488%20-13.2856748&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 38. [AT2026akbi](https://www.wis-tns.org/object/2026akbi) near NGC5449

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 75/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5449 as this object's host. The 0.02018° (1.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-16T23:36:21Z · 16 days · 18.86 Clear |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4679....1X](https://ui.adsabs.harvard.edu/abs/2026TNSTR4679....1X/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC5449** · `NGC5449` |
| Catalog display name | NGC5449 |
| Type / constellation | Nebula · Ursa Major |
| Catalog magnitude / angular size | — · 1′ × 1′ |
| Distance | — |
| Separation | 0.02018° · 1.21′ |
| Catalog description | NGC 5455 is an emission nebula located in Messier 101 towards the constellation Ursa Major. Eight other regions of Messier 101 are listed in the New General Catalogue, namely NGC 5447, NGC 5449, NGC 5450, NGC 5451, NGC 5453, NGC 5458, NGC 5461 and NGC 5462. Three of these regions were discovered by William Herschel and the other six by Bindon Stoney. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤0.25°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akbi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=210.64525%2054.323694&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 39. [AT2026alde](https://www.wis-tns.org/object/2026alde) near van den Bergh 40 (VDB40)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 75/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify van den Bergh 40 (VDB40) as this object's host. The 0.16391° (9.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T15:57:59Z · 3 days · 18.62 Clear |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4862....1X](https://ui.adsabs.harvard.edu/abs/2026TNSTR4862....1X/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **van den Bergh 40 (VDB40)** · `VDB40` |
| Catalog display name | van den Bergh 40 (VDB40) |
| Type / constellation | Nebula · Orion |
| Catalog magnitude / angular size | 9 · — |
| Distance | — |
| Separation | 0.16391° · 9.83′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤0.25°.

[TNS object](https://www.wis-tns.org/object/2026alde) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=81.1033144%206.6583949&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 40. [AT2026akrw](https://www.wis-tns.org/object/2026akrw) near NGC 1954

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 1954 as this object's host. The 1.30231° (78.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-25T00:06:02Z · 7 days · 18.92 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4775....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4775....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 1954** · `IC 5378 NED02` |
| Catalog display name | NGC 1954 |
| Type / constellation | Galaxy · Peg |
| Catalog magnitude / angular size | — · 0.6′ × 0.53′ |
| Distance | — |
| Separation | 1.30231° · 78.14′ |
| Catalog description | NGC 1954 is a large spiral galaxy in the constellation of Lepus. Its velocity with respect to the cosmic microwave background is 3,172 ± 4 km/s, which corresponds to a Hubble distance of 46.8 ± 3.3 Mpc Mpc. It was discovered by German-British astronomer William Herschel on 14 December 1786. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akrw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=359.2998045%2016.585116&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 41. [AT2026akse](https://www.wis-tns.org/object/2026akse) near IC5171

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5171 as this object's host. The 1.90262° (114.16′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T00:34:56Z · 6 days · 18.56 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5171** · `IC5171` |
| Catalog display name | IC5171 |
| Type / constellation | Galaxy · Grus |
| Catalog magnitude / angular size | 13.5 · 0.74′ × 0.49′ |
| Distance | 32,500 kpc |
| Separation | 1.90262° · 114.16′ |
| Catalog description | The Telescopium−Grus Cloud is a galaxy filament in the constellations of Pavo, Indus, and Telescopium. It was first defined by astronomer Brent Tully in his book The Nearby Galaxies Atlas and its companion book The Nearby Galaxies Catalog. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akse) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=330.45811%20-45.0408917&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 42. [AT2026akts](https://www.wis-tns.org/object/2026akts) near NGC3344

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3344 as this object's host. The 1.43147° (85.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T11:09:34Z · 6 days · 19.49 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3344** · `NGC3344` |
| Catalog display name | NGC3344 |
| Type / constellation | Galaxy · Leo Minor |
| Catalog magnitude / angular size | 10 · 6.7′ × 6.37′ |
| Distance | — |
| Separation | 1.43147° · 85.89′ |
| Catalog description | NGC 3344 is a relatively isolated barred spiral galaxy around half the size of the Milky Way located 22.5 million light years away in the constellation Leo Minor. It was discovered by German-British astronomer William Herschel on 6 April 1785. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akts) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=162.4322787%2025.1859614&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 43. [AT2026aktt](https://www.wis-tns.org/object/2026aktt) near NGC2986

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2986 as this object's host. The 1.04778° (62.87′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T12:05:33Z · 6 days · 18.86 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2986** · `NGC2986` |
| Catalog display name | NGC2986 |
| Type / constellation | Galaxy · Hydra |
| Catalog magnitude / angular size | 10.6 · 4.81′ × 3.85′ |
| Distance | — |
| Separation | 1.04778° · 62.87′ |
| Catalog description | NGC 2986 is an elliptical galaxy in the constellation of Hydra. Its velocity with respect to the cosmic microwave background is 2,637±24 km/s, which corresponds to a Hubble distance of 126.8 ± 9.0 Mly (38.89 ± 2.75 Mpc). Additionally, 18 non-redshift measurements give a distance of 116.31 ± 8.30 Mly (35.661 ± 2.544 Mpc). It was discovered by German-British astronomer William Herschel on 10 March 1785. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aktt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=145.3248145%20-20.4922221&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 44. [AT2026aktw](https://www.wis-tns.org/object/2026aktw) near IC 892

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 892 as this object's host. The 1.25329° (75.20′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T13:21:56Z · 6 days · 19.03 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 892** · `IC 892` |
| Catalog display name | NGC 7300 |
| Type / constellation | Galaxy · Vir |
| Catalog magnitude / angular size | — · 1.6′ × 0.84′ |
| Distance | — |
| Separation | 1.25329° · 75.20′ |
| Catalog description | NGC 7300 is an intermediate spiral galaxy in the constellation of Aquarius. Its velocity with respect to the cosmic microwave background is 4,566±24 km/s, which corresponds to a Hubble distance of 219.7 ± 15.4 Mly (67.35 ± 4.73 Mpc). However, 15 non-redshift measurements give a closer mean distance of 181.89 ± 10.31 Mly (55.767 ± 3.162 Mpc). It was discovered by British astronomer John Herschel on 26 July 1830. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 892 has the different designation NGC 7300 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aktw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=204.1611303%20-3.0065495&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 45. [AT2026akve](https://www.wis-tns.org/object/2026akve) near IC5332

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5332 as this object's host. The 1.64036° (98.42′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T01:32:08Z · 5 days · 19.06 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5332** · `IC5332` |
| Catalog display name | IC5332 |
| Type / constellation | Galaxy · Sculptor |
| Catalog magnitude / angular size | 10 · 6.07′ × 5.77′ |
| Distance | — |
| Separation | 1.64036° · 98.42′ |
| Catalog description | IC 5332, also known as PGC 71775, is an intermediate spiral galaxy about 30 million light-years away in the constellation Sculptor. It was discovered by American astronomer Lewis Swift on 19 November 1897. IC 5332 is too faint to be visible to the naked eye, with an apparent magnitude of 10.72. Viewed from earth, it is nearly face on. It has a very small central bulge and open spiral arms accounting for its SABc classification. The galaxy lies in the direction of the galactic south pole. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akve) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=353.77215%20-34.4659117&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 46. [AT2026akvs](https://www.wis-tns.org/object/2026akvs) near IC2446

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2446 as this object's host. The 1.63867° (98.32′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T10:42:53Z · 5 days · 19.47 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2446** · `IC2446` |
| Catalog display name | IC2446 |
| Type / constellation | Galaxy · Cancer |
| Catalog magnitude / angular size | 13.6 · 1.49′ × 0.61′ |
| Distance | 119,500 kpc |
| Separation | 1.63867° · 98.32′ |
| Catalog description | faint, small in angular size, extended 130deg , brighter middle, or in the middle nucleus, or to a nucleus, resolvable (mottled, not resolved) |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akvs) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=139.9884296%2029.799551&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 47. [AT2026alcu](https://www.wis-tns.org/object/2026alcu) near IC 1938

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1938 as this object's host. The 1.28812° (77.29′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T12:38:26Z · 3 days · 18.85 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4838....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4838....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1938** · `IC 1938` |
| Catalog display name | IC 4182 |
| Type / constellation | Galaxy · Hor |
| Catalog magnitude / angular size | — · 0.82′ × 0.61′ |
| Distance | 13.7 ly |
| Separation | 1.28812° · 77.29′ |
| Catalog description | IC 4182 is a Magellanic spiral galaxy in the constellation Canes Venatici. The galaxy lies about 14 million light years away from Earth, which means, given its apparent dimensions, that IC 4182 is approximately 28,000 light years across. It was discovered by German astronomer Max Wolf on 21 March 1903. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1938 has the different designation IC 4182 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alcu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=51.6935056%20-54.2966433&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 48. [AT2026alfr](https://www.wis-tns.org/object/2026alfr) near NGC1808

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1808 as this object's host. The 1.70145° (102.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T12:54:25Z · 3 days · 19.09 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1808** · `NGC1808` |
| Catalog display name | NGC1808 |
| Type / constellation | Galaxy · Columba |
| Catalog magnitude / angular size | 10.2 · 5.42′ × 1.83′ |
| Distance | — |
| Separation | 1.70145° · 102.09′ |
| Catalog description | NGC 1808 is a barred spiral galaxy located in the southern constellation of Columba, about two degrees to the south and east of Gamma Caeli. It was discovered on 10 May 1826 by Scottish astronomer James Dunlop, who described it as a "faint nebula". The galaxy is a member of the NGC 1808 group, which is part of the larger Dorado Group. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alfr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=78.805636%20-38.346549&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 49. [AT2026alfu](https://www.wis-tns.org/object/2026alfu) near UGC 477

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify UGC 477 as this object's host. The 1.76959° (106.18′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T14:14:20Z · 2 days · 19.41 Clear |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **UGC 477** · `IC 1715` |
| Catalog display name | UGC 477 |
| Type / constellation | Galaxy · Psc |
| Catalog magnitude / angular size | — · 0.65′ × 0.5′ |
| Distance | — |
| Separation | 1.76959° · 106.18′ |
| Catalog description | UGC 477 is a low surface brightness (LSB) galaxy, located in the Pisces constellation. It is located over 110 million light years away. At around 100,000 light years across, it is similar in size to the Milky Way galaxy. The earliest known reference to this galaxy comes from part 2 of the Morphological Catalogue of Galaxies, published in 1964, where it is listed as MCG +03-03-002. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alfu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=21.579125%2012.604278&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 50. [AT2026alfw](https://www.wis-tns.org/object/2026alfw) near IC 21

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 21 as this object's host. The 1.68619° (101.17′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T02:07:01Z · 3 days · 19.48 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 21** · `IC 21` |
| Catalog display name | IC 1101 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 0.49′ × 0.45′ |
| Distance | — |
| Separation | 1.68619° · 101.17′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 21 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alfw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=5.6748067%200.30869&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 51. [AT2026algb](https://www.wis-tns.org/object/2026algb) near IC2160

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2160 as this object's host. The 1.81244° (108.75′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T05:32:28Z · 2 days · 18.84 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2160** · `IC2160` |
| Catalog display name | IC2160 |
| Type / constellation | Galaxy · Mensa |
| Catalog magnitude / angular size | 13.1 · 1.8′ × 0.89′ |
| Distance | — |
| Separation | 1.81244° · 108.75′ |
| Catalog description | very faint, very small in angular size, stellar, pointlike nucleus, or to a nucleus |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026algb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=95.4592571%20-78.0375071&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 52. [AT2026algc](https://www.wis-tns.org/object/2026algc) near SN 1994I

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify SN 1994I as this object's host. The 1.58022° (94.81′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T08:22:05Z · 2 days · 18.93 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **SN 1994I** · `IC 5371` |
| Catalog display name | SN 1994I |
| Type / constellation | Galaxy · And |
| Catalog magnitude / angular size | — · 0.52′ × 0.45′ |
| Distance | — |
| Separation | 1.58022° · 94.81′ |
| Catalog description | SN 1994I is a Type Ic supernova discovered on April 2, 1994 in the Whirlpool Galaxy by amateur astronomers Tim Puckett and Jerry Armstrong of the Atlanta Astronomy Club. Type Ic supernova are a rare type of supernova that result from the explosion of a very massive star that has shed its outer layers of hydrogen and helium. The explosion results in a highly luminous burst of radiation that then dims over the course of weeks or months. SN 1994I was a relatively nearby supernova, and provided an important addition to the then small collection of known Type Ic supernova. Very early images were captured of SN 1994I, as two high school students in Oil City, Pennsylvania serendipitously took images of the Whirlpool Galaxy using the 30-inch telescope at Leuschner Observatory on March 31, 1994, which included SN 1994I just after it began to brighten. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026algc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=1.8605686%2032.3840243&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 53. [AT2026algp](https://www.wis-tns.org/object/2026algp) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.51649° (90.99′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:56:48Z · 1 days · 19.3 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2207 / IC 2163** · `IC 2374` |
| Catalog display name | NGC 2207 / IC 2163 |
| Type / constellation | Galaxy · Cnc |
| Catalog magnitude / angular size | — · 0.53′ × 0.48′ |
| Distance | 81 ly |
| Separation | 1.51649° · 90.99′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026algp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=126.0397%2031.66251&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 54. [AT2026alhc](https://www.wis-tns.org/object/2026alhc) near NGC 2880

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2880 as this object's host. The 1.08717° (65.23′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T05:44:12Z · 1 days · 19.12 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2880** · `NGC 2880` |
| Catalog display name | NGC 2880 |
| Type / constellation | Galaxy · UMa |
| Catalog magnitude / angular size | 11.61 · 2.33′ × 1.4′ |
| Distance | — |
| Separation | 1.08717° · 65.23′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alhc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=143.818854%2063.363206&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 55. [AT2026alid](https://www.wis-tns.org/object/2026alid) near IC5201

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5201 as this object's host. The 1.78949° (107.37′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T10:35:39Z · 1 days · 19.41 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5201** · `IC5201` |
| Catalog display name | IC5201 |
| Type / constellation | Galaxy · Grus |
| Catalog magnitude / angular size | 11.4 · 6.7′ × 2.86′ |
| Distance | — |
| Separation | 1.78949° · 107.37′ |
| Catalog description | IC 5201 is a barred spiral galaxy located in the constellation Grus. It is located at a distance of about 35 million light years from Earth, which, given its apparent dimensions, means that IC 5201 is about 90,000 light years across. It was discovered by Joseph Lunt in 1900. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alid) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=337.549875%20-46.850547&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 56. [AT2026alis](https://www.wis-tns.org/object/2026alis) near Atoms For Peace Galaxy

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Atoms For Peace Galaxy as this object's host. The 1.84458° (110.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T05:36:10Z · 3 days · 18.82 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Atoms For Peace Galaxy** · `NGC7252` |
| Catalog display name | Atoms For Peace Galaxy |
| Type / constellation | Galaxy · Aquarius |
| Catalog magnitude / angular size | 11.4 · 1.85′ × 1.71′ |
| Distance | — |
| Separation | 1.84458° · 110.67′ |
| Catalog description | NGC 7252 is a peculiar galaxy resulting from an interaction between two galaxies that started a billion years ago. It is located 220 million light years away in the constellation Aquarius. It is also called Atoms for Peace Galaxy, a nickname which comes from its loop-like structure, made of stars, that resembles a classic diagram of an electron orbiting an atomic nucleus. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alis) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=333.1757164%20-24.9651664&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 57. [AT2026alit](https://www.wis-tns.org/object/2026alit) near IC1919

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1919 as this object's host. The 0.14509° (8.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T07:01:44Z · 1 days · 19.81 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1919** · `IC1919` |
| Catalog display name | IC1919 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 13.8 · 1.73′ × 1.08′ |
| Distance | 20,000 kpc |
| Separation | 0.14509° · 8.71′ |
| Catalog description | IC 1919 is an elliptical galaxy in the constellation of Fornax. It is 61 million light years distant from Earth and it is a member of Fornax Cluster, a cluster of approximately 200 galaxies. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alit) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=51.540416%20-33.037124&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 58. [AT2026alkk](https://www.wis-tns.org/object/2026alkk) near IC 3852

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 3852 as this object's host. The 1.21635° (72.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T05:06:00Z · 1 days · 18.7 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 3852** · `IC 3852` |
| Catalog display name | NGC 5555 |
| Type / constellation | Galaxy · CVn |
| Catalog magnitude / angular size | — · 1.1′ × 0.43′ |
| Distance | 538.83 ly |
| Separation | 1.21635° · 72.98′ |
| Catalog description | NGC 5555 is a spiral galaxy located in the constellation Virgo. Its velocity with respect to the cosmic microwave background is 11200 ± 20 km/s, which corresponds to a Hubble distance of 165.20 ± 11.57 Mpc. It was originally discovered in 1886 by the American astronomer, Ormond Stone. NGC 5555 is situated close to the celestial equator and given its visual magnitude of 15.53, NGC 5555 is visible only through long exposure photography. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 3852 has the different designation NGC 5555 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alkk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=191.90624%2035.2647882&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 59. [AT2026alkx](https://www.wis-tns.org/object/2026alkx) near NGC1533

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1533 as this object's host. The 0.13269° (7.96′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T07:01:44Z · 1 days · 22.36 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1533** · `NGC1533` |
| Catalog display name | NGC1533 |
| Type / constellation | Galaxy · Dorado |
| Catalog magnitude / angular size | 10.7 · 3.27′ × 2.04′ |
| Distance | — |
| Separation | 0.13269° · 7.96′ |
| Catalog description | NGC 1533 is a barred lenticular galaxy with faint spiral structure in the constellation Dorado. The seventh-brightest member of the Dorado Group and 1° off the group's center, it is surrounded by a vast arc or ring of H I which is connected to IC 2038 and IC 2039. The ring orbits around 32 kpc from the center.[b] As is typical of lenticular galaxies, star formation is weak in NGC 1533. Using both the surface brightness fluctuation (SBF) and globular cluster luminosity function (GCLF) methods, its distance was estimated in 2007 to be 19.4 ± 1.1 Mpc and 18.6 ± 2.0 Mpc respectively. Averaging these together gives a distance of around 19 million parsecs or 62 million light-years from earth.[a] In 1970, a supernova was detected in NGC 1533. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alkx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=62.700483%20-56.120953&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 60. [AT2026alky](https://www.wis-tns.org/object/2026alky) near Centaurus A

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Centaurus A as this object's host. The 0.22604° (13.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T07:01:44Z · 1 days · 22.82 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Centaurus A** · `IC 2049` |
| Catalog display name | Centaurus A |
| Type / constellation | Galaxy · Ret |
| Catalog magnitude / angular size | — · 1.06′ × 0.8′ |
| Distance | 11 ly |
| Separation | 0.22604° · 13.56′ |
| Catalog description | Centaurus A is a galaxy in the constellation of Centaurus. It was discovered in 1826 by Scottish astronomer James Dunlop from his home in Parramatta, in New South Wales, Australia. There is considerable debate in the literature regarding the galaxy's fundamental properties such as its Hubble type and distance. It is the closest radio galaxy to Earth, as well as the closest BL Lac object, so its active galactic nucleus has been extensively studied by professional astronomers. The galaxy is also the fifth-brightest in the sky, making it an ideal amateur astronomy target. It is only visible from the southern hemisphere and low northern latitudes. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alky) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=63.423538%20-58.637048&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 61. [AT2026alkz](https://www.wis-tns.org/object/2026alkz) near NGC1574

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1574 as this object's host. The 0.02819° (1.69′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T07:01:44Z · 1 days · 23.28 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1574** · `NGC1574` |
| Catalog display name | NGC1574 |
| Type / constellation | Galaxy · Reticulum |
| Catalog magnitude / angular size | 10.2 · 4.13′ × 2.32′ |
| Distance | 19,300 kpc |
| Separation | 0.02819° · 1.69′ |
| Catalog description | NGC 1574 is a lenticular galaxy in the constellation Reticulum. The galaxy lies about 55 million light years away from Earth, which means, given its apparent dimensions, that NGC 1574 is approximately 75,000 light years across. It was discovered by John Herschel on December 4, 1834. It is a member of the Dorado Group. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alkz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=65.479044%20-56.94741&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 62. [AT2026alog](https://www.wis-tns.org/object/2026alog) near NGC1374

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1374 as this object's host. The 0.23692° (14.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T07:02:14Z · 0 days · 21.9 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1374** · `NGC1374` |
| Catalog display name | NGC1374 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 11.1 · 2.86′ × 2.65′ |
| Distance | 19,200 kpc |
| Separation | 0.23692° · 14.22′ |
| Catalog description | NGC 1374 is a low-luminosity elliptical galaxy in the southern constellation Fornax. It was discovered by John Herschel on November 29, 1837. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alog) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.842734%20-34.990292&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 63. [AT2026akpx](https://www.wis-tns.org/object/2026akpx) near NGC4208

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4208 as this object's host. The 0.33686° (20.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T13:11:55Z · 10 days · 19.36 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4769....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4769....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4208** · `NGC4208` |
| Catalog display name | NGC4208 |
| Type / constellation | Galaxy · Coma Berenices |
| Catalog magnitude / angular size | 11.1 · 2.8′ × 1.69′ |
| Distance | 17,050 kpc |
| Separation | 0.33686° · 20.21′ |
| Catalog description | NGC 4212 is a flocculent spiral galaxy with LINER activity located about 53 million light-years away in the constellation Coma Berenices. The galaxy was discovered by astronomer William Herschel on April 8, 1784, and was listed in the NGC catalog as NGC 4208. He then observed the same galaxy and listed it as NGC 4212. Astronomer John Louis Emil Dreyer later concluded that NGC 4208 was identical to NGC 4212. NGC 4212 is a member of the Virgo Cluster. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akpx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=183.7681365%2013.5952094&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 64. [AT2026akzi](https://www.wis-tns.org/object/2026akzi) near IC5285

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5285 as this object's host. The 0.54187° (32.51′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-23T07:41:47Z · 9 days · 19.27 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5285** · `IC5285` |
| Catalog display name | IC5285 |
| Type / constellation | Galaxy · Pegasus |
| Catalog magnitude / angular size | 13 · 1.32′ × 0.74′ |
| Distance | — |
| Separation | 0.54187° · 32.51′ |
| Catalog description | faint, very small in angular size, round, a single star 9.4 suddenly (abruptly) / south 1'.5 |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akzi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=345.9533632%2022.7338084&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 65. [AT2026alby](https://www.wis-tns.org/object/2026alby) near IC 804

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 72/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 804 as this object's host. The 0.28993° (17.40′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T13:11:41Z · 14 days · 18.88 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 804** · `IC 804` |
| Catalog display name | NGC 4593 |
| Type / constellation | Galaxy · Vir |
| Catalog magnitude / angular size | — · 1.03′ × 0.49′ |
| Distance | 120 ly |
| Separation | 0.28993° · 17.40′ |
| Catalog description | NGC 4593 is a barred spiral galaxy located in the constellation Virgo. It is located at a distance of about 120 million light years from Earth, which, given its apparent dimensions, means that NGC 4593 is about 125,000 light years across. It was discovered by William Herschel on April 17, 1784. It is a Seyfert galaxy. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 804 has the different designation NGC 4593 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alby) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=190.2520931%20-4.7263797&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 66. [AT2026alme](https://www.wis-tns.org/object/2026alme) near IC749

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC749 as this object's host. The 0.40195° (24.12′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-20T06:29:57Z · 12 days · 19.22 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC749** · `IC749` |
| Catalog display name | IC749 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 12.3 · 2.13′ × 1.71′ |
| Distance | 17,300 kpc |
| Separation | 0.40195° · 24.12′ |
| Catalog description | IC 711 is an elliptical galaxy located in the constellation of Ursa Major. The redshift of the galaxy is (z) 0.031 and it was first discovered by an American astronomer named Lewis Swift on May 11, 1890, who described it as ordinary elliptical when viewed in visible light. It is also a member of the galaxy cluster, Abell 1314, which also includes the galaxies; IC 708, IC 709 and IC 712. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alme) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=179.504939%2042.344912&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 67. [SN2026akfr](https://www.wis-tns.org/object/2026akfr) near IC4093

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 70/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4093 as this object's host. The 1.35387° (81.23′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.025421 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T14:34:36Z · 20 days · 19.2 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4699....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4699....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC4093** · `IC4093` |
| Catalog display name | IC4093 |
| Type / constellation | Nebula · Coma Berenices |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.35387° · 81.23′ |
| Catalog description | suspected, close preceding (westward) / pretty (adv., before F. B. L, S) a star of 8th magnitude |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akfr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=194.9172613%2030.2458411&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 68. [SN2026akhl](https://www.wis-tns.org/object/2026akhl) near NGC2886

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 70/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2886 as this object's host. The 1.56600° (93.96′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.0403 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-19T14:05:33Z · 13 days · 18.85 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4716....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4716....1T/abstract) |
| Classification references | [2026TNSCR4750....1A](https://ui.adsabs.harvard.edu/abs/2026TNSCR4750....1A/abstract) |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2886** · `NGC2886` |
| Catalog display name | NGC2886 |
| Type / constellation | Nebula · Hydra |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.56600° · 93.96′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akhl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=141.2788036%20-20.2124258&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 69. [AT2026akxo](https://www.wis-tns.org/object/2026akxo) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 70/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 0.26523° (15.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T11:37:16Z · 6 days · 19.12 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3123** · `NGC3123` |
| Catalog display name | NGC3123 |
| Type / constellation | Nebula · Sextans |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.26523° · 15.91′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akxo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=151.7785087%200.3312472&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 70. [SN2026akvd](https://www.wis-tns.org/object/2026akvd) near Lynds Dark Nebula 1559 (LDN1559)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 69/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Dark Nebula 1559 (LDN1559) as this object's host. The 0.88528° (53.12′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.05 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T07:00:00Z · 10 days · 19.45 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4817....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4817....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Dark Nebula 1559 (LDN1559)** · `LDN1559` |
| Catalog display name | Lynds Dark Nebula 1559 (LDN1559) |
| Type / constellation | Dark nebula · Taurus |
| Catalog magnitude / angular size | — · 78.66′ × 78.66′ |
| Distance | — |
| Separation | 0.88528° · 53.12′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026akvd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=81.6377959%2022.1572395&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 71. [SN2026ajbh](https://www.wis-tns.org/object/2026ajbh) near IC302

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 67/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC302 as this object's host. The 0.86915° (52.15′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN IIn |
| Redshift | 0.025 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T14:39:14Z · 23 days · 19.94 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4554....1M](https://ui.adsabs.harvard.edu/abs/2026TNSTR4554....1M/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC302** · `IC302` |
| Catalog display name | IC302 |
| Type / constellation | Galaxy · Cetus |
| Catalog magnitude / angular size | 12.9 · 1.84′ × 1.2′ |
| Distance | 55,600 kpc |
| Separation | 0.86915° · 52.15′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, very small in angular size nucleus, or to a nucleus |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ajbh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=47.2437743%204.2675247&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 72. [SN2026ajfh](https://www.wis-tns.org/object/2026ajfh) near NGC1433

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 67/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1433 as this object's host. The 0.67734° (40.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.065 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-10T13:46:44Z · 22 days · 19.55 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4581....1R](https://ui.adsabs.harvard.edu/abs/2026TNSTR4581....1R/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1433** · `NGC1433` |
| Catalog display name | NGC1433 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 9.9 · 6.19′ × 2.96′ |
| Distance | — |
| Separation | 0.67734° · 40.64′ |
| Catalog description | NGC 1433 is a barred spiral galaxy with a double ring structure located in the constellation of Horologium. It was discovered by James Dunlop on 28 September 1826, and lies a distance of 46 million light-years from Earth. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ajfh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=56.0808614%20-46.6709071&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 73. [SN2026akbp](https://www.wis-tns.org/object/2026akbp) near UFO Galaxy

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 67/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify UFO Galaxy as this object's host. The 0.59348° (35.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.04 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T04:53:38Z · 17 days · 19.83 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4673....1R](https://ui.adsabs.harvard.edu/abs/2026TNSTR4673....1R/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **UFO Galaxy** · `NGC2683` |
| Catalog display name | UFO Galaxy |
| Type / constellation | Galaxy · Lynx |
| Catalog magnitude / angular size | 9.7 · 9.48′ × 2.7′ |
| Distance | — |
| Separation | 0.59348° · 35.61′ |
| Catalog description | NGC 2683 is a field spiral galaxy in the northern constellation of Lynx. It was nicknamed the "UFO Galaxy" by the Astronaut Memorial Planetarium and Observatory. It was discovered by the astronomer William Herschel on February 5, 1788. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akbp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=133.536487%2033.9312893&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 74. [AT2026ajjn](https://www.wis-tns.org/object/2026ajjn) near NGC 3294

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 3294 as this object's host. The 1.51580° (90.95′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T06:19:10Z · 20 days · 18.82 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4618....1M](https://ui.adsabs.harvard.edu/abs/2026TNSTR4618....1M/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 3294** · `NGC 3294` |
| Catalog display name | NGC 3294 |
| Type / constellation | Galaxy · LMi |
| Catalog magnitude / angular size | 11.68 · 3.08′ × 1.6′ |
| Distance | — |
| Separation | 1.51580° · 90.95′ |
| Catalog description | The position in 1987A&AS...70..191S is 13 arcsec southeast of the nucleus. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ajjn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=157.7863698%2036.2092805&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 75. [AT2026ajxy](https://www.wis-tns.org/object/2026ajxy) near IC 1894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1894 as this object's host. The 0.17663° (10.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T23:00:52Z · 23 days · 19.88 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4660....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4660....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1894** · `IC 1894` |
| Catalog display name | IC 1101 |
| Type / constellation | Galaxy · Ari |
| Catalog magnitude / angular size | — · 0.78′ × 0.52′ |
| Distance | — |
| Separation | 0.17663° · 10.60′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1894 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ajxy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=47.7936285%2019.6064257&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 76. [AT2026ajyd](https://www.wis-tns.org/object/2026ajyd) near IC600

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC600 as this object's host. The 1.36880° (82.13′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-16T06:07:10Z · 16 days · 19.16 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4661....1R](https://ui.adsabs.harvard.edu/abs/2026TNSTR4661....1R/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC600** · `IC600` |
| Catalog display name | IC600 |
| Type / constellation | Galaxy · Sextans |
| Catalog magnitude / angular size | 13.7 · 1.92′ × 1.03′ |
| Distance | 20,600 kpc |
| Separation | 1.36880° · 82.13′ |
| Catalog description | faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, gradually brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ajyd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=153.3198644%20-2.5324482&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 77. [AT2026akbm](https://www.wis-tns.org/object/2026akbm) near NGC1566

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1566 as this object's host. The 0.01490° (0.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T07:02:17Z · 15 days · 22.62 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4677....1R](https://ui.adsabs.harvard.edu/abs/2026TNSTR4677....1R/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1566** · `NGC1566` |
| Catalog display name | NGC1566 |
| Type / constellation | Galaxy · Dorado |
| Catalog magnitude / angular size | 9.7 · 7.23′ × 5′ |
| Distance | — |
| Separation | 0.01490° · 0.89′ |
| Catalog description | NGC 1566, sometimes known as the Spanish Dancer, is an intermediate spiral galaxy in the constellation Dorado, positioned about 3.5° to the south of the star Gamma Doradus. It was discovered on May 28, 1826 by Scottish astronomer James Dunlop. At 10th magnitude, it requires a telescope to view. The distance to this galaxy remains elusive, with measurements ranging from 6 Mpc up to 21 Mpc. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akbm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=64.984926%20-54.949934&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 78. [AT2026akbz](https://www.wis-tns.org/object/2026akbz) near NGC1512

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1512 as this object's host. The 1.53873° (92.32′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T15:19:07Z · 17 days · 19.2 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4672....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4672....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1512** · `NGC1512` |
| Catalog display name | NGC1512 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 10.4 · 8.43′ × 4.02′ |
| Distance | — |
| Separation | 1.53873° · 92.32′ |
| Catalog description | NGC 1512 is a barred spiral galaxy approximately 38 million light-years away from Earth in the constellation Horologium. It was discovered by Scottish astronomer James Dunlop on 29 October 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akbz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.8767629%20-43.1678114&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 79. [AT2026akhf](https://www.wis-tns.org/object/2026akhf) near NGC3726

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3726 as this object's host. The 1.78485° (107.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-19T14:18:10Z · 13 days · 19.45 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4716....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4716....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3726** · `NGC3726` |
| Catalog display name | NGC3726 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 10.5 · 5.27′ × 3.54′ |
| Distance | — |
| Separation | 1.78485° · 107.09′ |
| Catalog description | NGC 3726 is a barred spiral galaxy located in the constellation Ursa Major. It is located at a distance of circa 45 million light years from Earth, which, given its apparent dimensions, means that NGC 3726 is about 85,000 light years across. It was discovered by German-British astronomer William Herschel on February 5, 1788. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akhf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=170.7228244%2046.9562546&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 80. [AT2026akjq](https://www.wis-tns.org/object/2026akjq) near NGC3348

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3348 as this object's host. The 0.04308° (2.58′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-02T12:08:19Z · 30 days · 19.97 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4740....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4740....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3348** · `NGC3348` |
| Catalog display name | NGC3348 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 10.9 · 2.13′ × 2.13′ |
| Distance | 32,200 kpc |
| Separation | 0.04308° · 2.58′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akjq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=161.9242991%2072.8217011&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 81. [AT2026akmz](https://www.wis-tns.org/object/2026akmz) near NGC4546

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4546 as this object's host. The 1.35021° (81.01′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T06:11:30Z · 10 days · 19.11 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4741....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4741....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4546** · `NGC4546` |
| Catalog display name | NGC4546 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 10.6 · 3.16′ × 1.76′ |
| Distance | — |
| Separation | 1.35021° · 81.01′ |
| Catalog description | NGC 4546 is a lenticular field galaxy located in the direction of the constellation Virgo, with a total population of globular clusters estimated at 390. It is a member of the Virgo II Groups, a series of galaxies and galaxy clusters strung out from the southern edge of the Virgo Supercluster. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akmz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=187.6491296%20-3.2134673&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 82. [AT2026akna](https://www.wis-tns.org/object/2026akna) near NGC3887

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3887 as this object's host. The 1.45843° (87.51′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T06:16:36Z · 10 days · 18.85 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4741....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4741....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3887** · `NGC3887` |
| Catalog display name | NGC3887 |
| Type / constellation | Galaxy · Crater |
| Catalog magnitude / angular size | 10.9 · 3.27′ × 2.57′ |
| Distance | 18,200 kpc |
| Separation | 1.45843° · 87.51′ |
| Catalog description | NGC 3887 is a barred spiral galaxy in the constellation Crater. The galaxy lies about 55 million light years away from Earth, which means, given its apparent dimensions, that NGC 3887 is approximately 60,000 light years across. It was discovered by William Herschel on December 31, 1785. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akna) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=176.4385479%20-15.4306451&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 83. [AT2026akwr](https://www.wis-tns.org/object/2026akwr) near NGC3962

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3962 as this object's host. The 1.60116° (96.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T13:14:44Z · 10 days · 19.36 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3962** · `NGC3962` |
| Catalog display name | NGC3962 |
| Type / constellation | Galaxy · Crater |
| Catalog magnitude / angular size | 10.7 · 4.17′ × 3′ |
| Distance | — |
| Separation | 1.60116° · 96.07′ |
| Catalog description | IC 2628 is a type SBa barred spiral galaxy with a ring located in Leo constellation. It is located 600 million light-years from the Solar System and has an approximate diameter of 135,000 light-years. IC 2628 was discovered on March 27, 1906, by Max Wolf and is classified as a ring galaxy due to its peculiar appearance. The galaxy has a surface brightness of magnitude 23.8 and located at right ascension (11:11:37.8) and declination (+12:07:21) respectively. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akwr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=179.5953602%20-12.6532791&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 84. [AT2026akws](https://www.wis-tns.org/object/2026akws) near NGC4280

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4280 as this object's host. The 1.06058° (63.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T13:05:46Z · 26 days · 18.45 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4817....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4817....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4280** · `NGC4280` |
| Catalog display name | NGC4280 |
| Type / constellation | Nebula · Virgo |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.06058° · 63.63′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude ≤18.5; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akws) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=184.8399386%20-12.6746461&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 85. [AT2026alli](https://www.wis-tns.org/object/2026alli) near Local Group

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Local Group as this object's host. The 1.53799° (92.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T13:10:33Z · 10 days · 19.28 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Local Group** · `IC 733` |
| Catalog display name | Local Group |
| Type / constellation | Galaxy · Crt |
| Catalog magnitude / angular size | — · 0.72′ × 0.19′ |
| Distance | — |
| Separation | 1.53799° · 92.28′ |
| Catalog description | The Local Group is the galaxy group that includes the Milky Way, where Earth is located. It consists of two collections of galaxies in a "dumbbell" shape; the Milky Way and its satellites form one lobe, and the Andromeda Galaxy and its satellites constitute the other. The two collections are separated by about 800 kiloparsecs (3×10^6 ly; 2×1019 km) and are moving toward one another with a velocity of 123 km/s. The center of the group is located at about 450 kpc (1.5 million ly) away from the Milky Way, placing it slightly closer to the Andromeda Galaxy by roughly 300 kpc (1 million ly), in which the latter may be more massive than the former in terms of mass. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alli) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=175.268516%20-7.2121689&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 86. [AT2026akwx](https://www.wis-tns.org/object/2026akwx) near NGC7502

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7502 as this object's host. The 1.66425° (99.86′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T01:28:14Z · 5 days · 19.39 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7502** · `NGC7502` |
| Catalog display name | NGC7502 |
| Type / constellation | Nebula · Aquarius |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.66425° · 99.86′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akwx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=349.3242133%20-21.3694067&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 87. [AT2026aldf](https://www.wis-tns.org/object/2026aldf) near IC157

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC157 as this object's host. The 1.95920° (117.55′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-25T05:08:35Z · 7 days · 19.45 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC157** · `IC157` |
| Catalog display name | IC157 |
| Type / constellation | Nebula · Pisces |
| Catalog magnitude / angular size | — · 1.3′ × 1.3′ |
| Distance | — |
| Separation | 1.95920° · 117.55′ |
| Catalog description | most extremely faint, small in angular size, round, double a single star preceding (westward) / pretty (adv., before F. B. L, S), north following of 2 |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aldf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=28.1616572%2013.8652113&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 88. [AT2026alel](https://www.wis-tns.org/object/2026alel) near NGC7826

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7826 as this object's host. The 1.02689° (61.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T09:58:14Z · 3 days · 19.2 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7826** · `NGC7826` |
| Catalog display name | NGC7826 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · 12′ × 12′ |
| Distance | — |
| Separation | 1.02689° · 61.61′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alel) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=0.456479%20-20.067576&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 89. [AT2026alfi](https://www.wis-tns.org/object/2026alfi) near IC110

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC110 as this object's host. The 1.06514° (63.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T06:41:18Z · 4 days · 19.17 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC110** · `IC110` |
| Catalog display name | IC110 |
| Type / constellation | Nebula · Pisces |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.06514° · 63.91′ |
| Catalog description | very faint |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alfi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=20.18834%2033.7275275&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 90. [AT2026alfx](https://www.wis-tns.org/object/2026alfx) near IC333

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC333 as this object's host. The 1.01380° (60.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:28:26Z · 1 days · 19.15 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC333** · `IC333` |
| Catalog display name | IC333 |
| Type / constellation | Nebula · Eridanus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.01380° · 60.83′ |
| Catalog description | extremely, excessively faint, a single star 8.8 north following 4' |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alfx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.018675%20-5.46441&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 91. [AT2026algu](https://www.wis-tns.org/object/2026algu) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 0.23700° (14.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T02:40:00Z · 1 days · 23.02 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC894** · `NGC894` |
| Catalog display name | NGC894 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.23700° · 14.22′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤0.25°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026algu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.1688466%20-5.4267206&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 92. [AT2026almw](https://www.wis-tns.org/object/2026almw) near NGC7668

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7668 as this object's host. The 0.24641° (14.78′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T12:07:12Z · 5 days · 22.53 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7668** · `NGC7668` |
| Catalog display name | NGC7668 |
| Type / constellation | Nebula · Pisces |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.24641° · 14.78′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤0.25°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026almw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=351.861417%20-0.436553&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 93. [AT2026akll](https://www.wis-tns.org/object/2026akll) near Skull Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 62/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Skull Nebula as this object's host. The 0.58796° (35.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T05:02:52Z · 14 days · 19.48 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4747....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4747....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Skull Nebula** · `C56` |
| Catalog display name | Skull Nebula |
| Type / constellation | Planetary nebula · Cetus |
| Catalog magnitude / angular size | 8 · 3.8′ × 3.8′ |
| Distance | 0.57 kpc |
| Separation | 0.58796° · 35.28′ |
| Catalog description | NGC 246 is a planetary nebula in the constellation Cetus. It was discovered in 1785 by William Herschel. The nebula and the stars associated with it are listed in several catalogs, as summarized by the SIMBAD database. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akll) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=11.168959%20-11.9637328&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 94. [SN2026akmx](https://www.wis-tns.org/object/2026akmx) near Lynds Bright Nebula 563 (LBN563)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 62/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 563 (LBN563) as this object's host. The 1.15185° (69.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.051 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-20T21:08:15Z · 12 days · 19.2 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4742....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4742....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 563 (LBN563)** · `LBN563` |
| Catalog display name | Lynds Bright Nebula 563 (LBN563) |
| Type / constellation | HII · Cassiopeia |
| Catalog magnitude / angular size | — · 60′ × 10′ |
| Distance | — |
| Separation | 1.15185° · 69.11′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026akmx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=1.0677432%2050.7208371&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 95. [AT2026akxb](https://www.wis-tns.org/object/2026akxb) near Lynds Bright Nebula 1069 (LBN1069)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 62/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 1069 (LBN1069) as this object's host. The 0.88098° (52.86′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T11:36:34Z · 6 days · 19.37 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 1069 (LBN1069)** · `LBN1069` |
| Catalog display name | Lynds Bright Nebula 1069 (LBN1069) |
| Type / constellation | HII · Sextans |
| Catalog magnitude / angular size | — · 45′ × 20′ |
| Distance | — |
| Separation | 0.88098° · 52.86′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026akxb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=147.4352497%20-6.3717707&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 96. [SN2026aidv](https://www.wis-tns.org/object/2026aidv) near IC 5298

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 5298 as this object's host. The 1.04272° (62.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.056 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T04:07:55Z · 27 days · 19.73 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4457....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4457....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 5298** · `IC 5298` |
| Catalog display name | NGC4632 |
| Type / constellation | Galaxy · Peg |
| Catalog magnitude / angular size | — · 0.79′ × 0.7′ |
| Distance | — |
| Separation | 1.04272° · 62.56′ |
| Catalog description | NGC 4632 is a spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background for is 2,061±24 km/s, which corresponds to a Hubble distance of 99.2 ± 7.0 Mly (30.40 ± 2.16 Mpc). However, 15 non-redshift measurements give a much closer distance of 54.12 ± 3.04 Mly (16.593 ± 0.931 Mpc). It was discovered by German-British astronomer William Herschel on 22 February 1784. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 5298 has the different designation NGC4632 as its display name.

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aidv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=348.5201053%2024.6100872&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 97. [SN2026aijo](https://www.wis-tns.org/object/2026aijo) near NGC1055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1055 as this object's host. The 1.04248° (62.55′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ic |
| Redshift | 0.027 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T12:08:33Z · 27 days · 20.25 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4472....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4472....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1055** · `NGC1055` |
| Catalog display name | NGC1055 |
| Type / constellation | Galaxy · Cetus |
| Catalog magnitude / angular size | 10.6 · 6.92′ × 3.53′ |
| Distance | — |
| Separation | 1.04248° · 62.55′ |
| Catalog description | NGC 1055 is an edge-on spiral galaxy located in the constellation Cetus. The galaxy has a prominent nuclear bulge crossed by a wide, knotty, dark lane of dust and gas. The spiral arm structure appears to be elevated above the galaxy's plane and obscures the upper half of the bulge. It was discovered by German-British astronomer William Herschel on December 18, 1783, from his home in Slough, England. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aijo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=39.6064088%20-0.1861723&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 98. [SN2026aikv](https://www.wis-tns.org/object/2026aikv) near NGC628

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC628 as this object's host. The 1.77256° (106.35′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.104 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-03T05:08:13Z · 29 days · 20.5 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4481....1H](https://ui.adsabs.harvard.edu/abs/2026TNSTR4481....1H/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC628** · `NGC628` |
| Catalog display name | NGC628 |
| Type / constellation | Galaxy · Pisces |
| Catalog magnitude / angular size | 9.3 · 9.89′ × 9.33′ |
| Distance | 10.731 kpc |
| Separation | 1.77256° · 106.35′ |
| Catalog description | Messier 74 is a large spiral galaxy in the equatorial constellation Pisces. It is about 32 million light-years away from Earth. The galaxy contains two clearly defined spiral arms and is therefore used as an archetypal example of a grand design spiral galaxy. The galaxy's low surface brightness makes it the most difficult Messier object for amateur astronomers to observe. Its relatively large angular size and the galaxy's face-on orientation make it an ideal object for professional astronomers who want to study spiral arm structure and spiral density waves. It is estimated that M74 hosts about 100 billion stars. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aikv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=22.4484161%2016.4188686&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 99. [SN2026aikx](https://www.wis-tns.org/object/2026aikx) near IC 1730

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1730 as this object's host. The 1.43755° (86.25′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.073 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T08:41:41Z · 27 days · 20.65 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4481....1H](https://ui.adsabs.harvard.edu/abs/2026TNSTR4481....1H/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1730** · `IC 1730` |
| Catalog display name | NGC 680 |
| Type / constellation | Galaxy · Ari |
| Catalog magnitude / angular size | — · 0.75′ × 0.48′ |
| Distance | 123 ly |
| Separation | 1.43755° · 86.25′ |
| Catalog description | NGC 680 is an elliptical galaxy located in the constellation Aries. It is located at a distance of circa 120 million light years from Earth, which, given its apparent dimensions, means that NGC 680 is about 100,000 light years across. It was discovered by William Herschel on September 15, 1784. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1730 has the different designation NGC 680 as its display name.

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aikx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=27.7607552%2023.4280316&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 100. [SN2026airi](https://www.wis-tns.org/object/2026airi) near NGC636

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC636 as this object's host. The 1.79681° (107.81′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.099 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-07T11:07:26Z · 25 days · 20.14 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4507....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4507....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC636** · `NGC636` |
| Catalog display name | NGC636 |
| Type / constellation | Galaxy · Cetus |
| Catalog magnitude / angular size | 11.4 · 2.7′ × 2.3′ |
| Distance | 26,700 kpc |
| Separation | 1.79681° · 107.81′ |
| Catalog description | NGC 636 is an elliptical galaxy in the Cetus constellation. It is located about 96 million light-years from the Milky Way. It was discovered by the German–British astronomer William Herschel in 1785. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026airi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=24.8348191%20-5.7167882&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 101. [SN2026aiwu](https://www.wis-tns.org/object/2026aiwu) near IC 1568

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1568 as this object's host. The 1.34453° (80.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.106 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T04:22:30Z · 26 days · 20.14 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4541....1W](https://ui.adsabs.harvard.edu/abs/2026TNSTR4541....1W/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1568** · `IC 1568` |
| Catalog display name | NGC4378 |
| Type / constellation | Galaxy · Psc |
| Catalog magnitude / angular size | — · 1.15′ × 0.87′ |
| Distance | — |
| Separation | 1.34453° · 80.67′ |
| Catalog description | NGC 4378 is a spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 2,903±24 km/s, which corresponds to a Hubble distance of 139.7 ± 9.8 Mly (42.82 ± 3.02 Mpc). Also, six non-redshift measurements give a similar distance of 136.50 ± 16.23 Mly (41.850 ± 4.975 Mpc). It was discovered by German-British astronomer William Herschel on 2 February 1786. It is a member of the Virgo Cluster, listed as VCC 785. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1568 has the different designation NGC4378 as its display name.

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aiwu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=9.6938485%205.5351742&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 102. [SN2026ajby](https://www.wis-tns.org/object/2026ajby) near IC48

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC48 as this object's host. The 1.83966° (110.38′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.019295 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T03:31:31Z · 23 days · 20.2 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4564....1W](https://ui.adsabs.harvard.edu/abs/2026TNSTR4564....1W/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC48** · `IC48` |
| Catalog display name | IC48 |
| Type / constellation | Galaxy · Cetus |
| Catalog magnitude / angular size | 13.2 · 1.12′ × 0.92′ |
| Distance | 88,600 kpc |
| Separation | 1.83966° · 110.38′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) faint, small in angular size (var brightness?) |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ajby) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=10.8589676%20-6.3471302&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 103. [SN2026ajsf](https://www.wis-tns.org/object/2026ajsf) near IC 17

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 17 as this object's host. The 1.57719° (94.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.084 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-13T21:33:37Z · 19 days · 19.68 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4649....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4649....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 17** · `IC 17` |
| Catalog display name | IC 1101 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 0.67′ × 0.54′ |
| Distance | — |
| Separation | 1.57719° · 94.63′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 17 has the different designation IC 1101 as its display name.

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ajsf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=8.170458%203.830203&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 104. [SN2026akcc](https://www.wis-tns.org/object/2026akcc) near IC2143

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2143 as this object's host. The 1.17278° (70.37′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.0288 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T13:27:30Z · 15 days · 19.55 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4672....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4672....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2143** · `IC2143` |
| Catalog display name | IC2143 |
| Type / constellation | Galaxy · Lepus |
| Catalog magnitude / angular size | 13.4 · 1.9′ × 0.92′ |
| Distance | 39,300 kpc |
| Separation | 1.17278° · 70.37′ |
| Catalog description | extremely, excessively faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, very much / magnitude extended 45deg , 3 stars (pl.) south following |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akcc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=87.3781541%20-19.54558&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 105. [SN2026akgw](https://www.wis-tns.org/object/2026akgw) near NGC7457

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7457 as this object's host. The 1.57742° (94.65′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.073 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T19:41:38Z · 17 days · 19.98 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4700....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4700....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7457** · `NGC7457` |
| Catalog display name | NGC7457 |
| Type / constellation | Galaxy · Pegasus |
| Catalog magnitude / angular size | 11 · 3.95′ × 2.25′ |
| Distance | — |
| Separation | 1.57742° · 94.65′ |
| Catalog description | NGC 7457 is an unbarred lenticular galaxy in the constellation Pegasus. NGC 7457 is its New General Catalogue designation. It was discovered by the astronomer William Herschel on 12 September 1784. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akgw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=343.5460385%2029.5833122&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 106. [SN2026akqn](https://www.wis-tns.org/object/2026akqn) near NGC 157

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 157 as this object's host. The 1.29573° (77.74′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.1 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T04:57:49Z · 14 days · 20.15 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4782....1H](https://ui.adsabs.harvard.edu/abs/2026TNSTR4782....1H/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 157** · `NGC 157` |
| Catalog display name | NGC 157 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | 13.11 · 3.7′ × 1.9′ |
| Distance | — |
| Separation | 1.29573° · 77.74′ |
| Catalog description | Extended HIPASS source |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akqn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=7.5172312%20-8.9654456&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 107. [AT2026aksi](https://www.wis-tns.org/object/2026aksi) near IC396

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC396 as this object's host. The 0.85301° (51.18′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-25T07:18:27Z · 7 days · 19.7 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC396** · `IC396` |
| Catalog display name | IC396 |
| Type / constellation | Galaxy · Camelopardalis |
| Catalog magnitude / angular size | 13.1 · 2.38′ × 1.45′ |
| Distance | — |
| Separation | 0.85301° · 51.18′ |
| Catalog description | faint, small in angular size, round, brighter middle, or in the middle nucleus, or to a nucleus, faint double a single star south following |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aksi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=74.2534685%2069.1720188&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 108. [AT2026aktz](https://www.wis-tns.org/object/2026aktz) near NGC1332

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1332 as this object's host. The 0.54438° (32.66′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T07:13:07Z · 6 days · 21.48 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1332** · `NGC1332` |
| Catalog display name | NGC1332 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 10.4 · 5.31′ × 3.84′ |
| Distance | — |
| Separation | 0.54438° · 32.66′ |
| Catalog description | NGC 1332 is an almost edge-on elliptical galaxy located in constellation of Eridanus. Situated about 70 million light years away, it is a member of the Eridanus Cluster of galaxies, a cluster of about 200 galaxies. It is also the brightest member of the NGC 1332 Group. It was discovered by William Herschel on 9 December 1784. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aktz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=51.781139%20-21.843267&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 109. [AT2026akua](https://www.wis-tns.org/object/2026akua) near NGC1400

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1400 as this object's host. The 0.41728° (25.04′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T07:13:07Z · 6 days · 21.9 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4797....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4797....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1400** · `NGC1400` |
| Catalog display name | NGC1400 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 11.1 · 2.81′ × 2.52′ |
| Distance | — |
| Separation | 0.41728° · 25.04′ |
| Catalog description | NGC 1400 is an elliptical galaxy in the constellation Eridanus. At a distance of 65 million light-years from Earth, it was discovered by John Herschel in 1786. It is a member of the NGC 1407 group, whose brightest member is NGC 1407. The NGC 1407 group is part of the Eridanus Cluster, a cluster of 200 galaxies. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akua) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.4937862%20-18.8975685&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 110. [AT2026akvv](https://www.wis-tns.org/object/2026akvv) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.90648° (54.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:22:42Z · 5 days · 22.23 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2000** · `IC2000` |
| Catalog display name | IC2000 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 12.4 · 4.88′ × 0.85′ |
| Distance | 18,700 kpc |
| Separation | 0.90648° · 54.39′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akvv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.5935371%20-48.5936742&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 111. [AT2026akvy](https://www.wis-tns.org/object/2026akvy) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.87685° (52.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:22:42Z · 5 days · 22.67 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1527** · `NGC1527` |
| Catalog display name | NGC1527 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 10.8 · 4.58′ × 1.79′ |
| Distance | 17,500 kpc |
| Separation | 0.87685° · 52.61′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akvy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.6180358%20-48.7131735&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 112. [AT2026akvz](https://www.wis-tns.org/object/2026akvz) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.53860° (32.32′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:26:14Z · 5 days · 23.12 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1527** · `NGC1527` |
| Catalog display name | NGC1527 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 10.8 · 4.58′ × 1.79′ |
| Distance | 17,500 kpc |
| Separation | 0.53860° · 32.32′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akvz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.325793%20-48.0433464&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 113. [AT2026akwc](https://www.wis-tns.org/object/2026akwc) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.31103° (18.66′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:23:25Z · 5 days · 22.49 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1527** · `NGC1527` |
| Catalog display name | NGC1527 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 10.8 · 4.58′ × 1.79′ |
| Distance | 17,500 kpc |
| Separation | 0.31103° · 18.66′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akwc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.696245%20-47.744574&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 114. [AT2026akwf](https://www.wis-tns.org/object/2026akwf) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.64012° (38.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:22:42Z · 5 days · 22.31 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2000** · `IC2000` |
| Catalog display name | IC2000 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 12.4 · 4.88′ × 0.85′ |
| Distance | 18,700 kpc |
| Separation | 0.64012° · 38.41′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akwf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.1384512%20-49.1616568&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 115. [AT2026akwp](https://www.wis-tns.org/object/2026akwp) near NGC1672

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1672 as this object's host. The 0.35956° (21.57′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T07:06:37Z · 5 days · 20.45 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1672** · `NGC1672` |
| Catalog display name | NGC1672 |
| Type / constellation | Galaxy · Dorado |
| Catalog magnitude / angular size | 10.2 · 6.14′ × 5.46′ |
| Distance | — |
| Separation | 0.35956° · 21.57′ |
| Catalog description | NGC 1672 is a barred spiral galaxy located in the constellation Dorado. It was discovered by Scottish astronomer James Dunlop on 5 November 1826. It was originally unclear whether it was a member of the Dorado Group, with some sources finding it to be a member and other sources rejecting its membership. However, recent tip of the red-giant branch (TRGB) measurements indicate that NGC 1672 is located at the same distance as other members, suggesting it is indeed a member of the Dorado Group. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akwp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=70.740928%20-59.165709&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 116. [AT2026akwt](https://www.wis-tns.org/object/2026akwt) near NGC1537

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1537 as this object's host. The 0.56214° (33.73′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T07:06:37Z · 5 days · 21.96 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1537** · `NGC1537` |
| Catalog display name | NGC1537 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 10.7 · 4.35′ × 2.76′ |
| Distance | 18,500 kpc |
| Separation | 0.56214° · 33.73′ |
| Catalog description | NGC 1537 is an elliptical galaxy located around 64 million light-years away in the constellation Eridanus. NGC 1537 is south of the celestial equator and it was discovered by John Herschel in 1835. NGC 1537 is not known to have much star-formation, and it is not known to have an active galactic nucleus. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akwt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=63.590607%20-32.187819&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 117. [AT2026akwy](https://www.wis-tns.org/object/2026akwy) near NGC1672

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1672 as this object's host. The 0.99405° (59.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T13:50:49Z · 5 days · 22.56 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1672** · `NGC1672` |
| Catalog display name | NGC1672 |
| Type / constellation | Galaxy · Dorado |
| Catalog magnitude / angular size | 10.2 · 6.14′ × 5.46′ |
| Distance | — |
| Separation | 0.99405° · 59.64′ |
| Catalog description | NGC 1672 is a barred spiral galaxy located in the constellation Dorado. It was discovered by Scottish astronomer James Dunlop on 5 November 1826. It was originally unclear whether it was a member of the Dorado Group, with some sources finding it to be a member and other sources rejecting its membership. However, recent tip of the red-giant branch (TRGB) measurements indicate that NGC 1672 is located at the same distance as other members, suggesting it is indeed a member of the Dorado Group. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akwy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=69.496587%20-59.134624&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 118. [AT2026akzo](https://www.wis-tns.org/object/2026akzo) near NGC4448

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4448 as this object's host. The 0.62522° (37.51′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T14:57:04Z · 5 days · 19.86 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4448** · `NGC4448` |
| Catalog display name | NGC4448 |
| Type / constellation | Galaxy · Coma Berenices |
| Catalog magnitude / angular size | 11.1 · 1.58′ × 1.04′ |
| Distance | — |
| Separation | 0.62522° · 37.51′ |
| Catalog description | NGC 4448 is a barred spiral galaxy with a prominent inner ring structure in the constellation Coma Berenices. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akzo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=187.0799869%2027.9952778&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 119. [AT2026alai](https://www.wis-tns.org/object/2026alai) near IC 1749

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1749 as this object's host. The 0.99434° (59.66′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T05:47:36Z · 4 days · 19.92 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1749** · `IC 1749` |
| Catalog display name | NGC 1701 |
| Type / constellation | Galaxy · Psc |
| Catalog magnitude / angular size | — · 1.06′ × 0.69′ |
| Distance | 282 ly |
| Separation | 0.99434° · 59.66′ |
| Catalog description | NGC 1701, also known as the Trekkie Galaxy, is a large unbarred spiral galaxy located in the constellation Caelum. Its speed relative to the cosmic microwave background is 5,836 ± 24 km/s, which corresponds to a Hubble distance of 86.1 ± 6.0 Mpc. It was discovered by the British astronomer John Herschel in 1834. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1749 has the different designation NGC 1701 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alai) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=29.8939286%207.274908&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 120. [AT2026alaq](https://www.wis-tns.org/object/2026alaq) near Caldwell 51 (C51)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Caldwell 51 (C51) as this object's host. The 0.92925° (55.76′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T13:52:19Z · 5 days · 22.37 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Caldwell 51 (C51)** · `C51` |
| Catalog display name | Caldwell 51 (C51) |
| Type / constellation | Galaxy · Cetus |
| Catalog magnitude / angular size | 9 · 12′ × 11′ |
| Distance | — |
| Separation | 0.92925° · 55.76′ |
| Catalog description | IC 1613 is an irregular dwarf galaxy located on the outskirts of the Local group around 730 kiloparsecs from Earth in the constellation of Cetus near the star 26 Ceti. It has a low mass with its mass only being around 10^8 solar masses. It has played an important role in the calibration of the Cepheid variable period-luminosity relation for estimating distances. Other than the Magellanic Clouds, it is one of the few Local Group dwarf irregular galaxy where RR Lyrae-type variables have been observed; this factor, along with an unusually low abundance of interstellar dust both within IC 1613 and along the line of sight enable especially accurate distance estimates. IC 1613 was discovered in 1906 by Max Wolf, and is approaching Earth at 234 km/s. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alaq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=17.055833%202.471458&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 121. [AT2026albl](https://www.wis-tns.org/object/2026albl) near NGC 157

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 157 as this object's host. The 0.84120° (50.47′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T10:45:57Z · 3 days · 19.87 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4837....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4837....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 157** · `NGC 157` |
| Catalog display name | NGC 157 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | 13.11 · 3.7′ × 1.9′ |
| Distance | — |
| Separation | 0.84120° · 50.47′ |
| Catalog description | Extended HIPASS source |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026albl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=8.557826%20-7.566259&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 122. [AT2026albp](https://www.wis-tns.org/object/2026albp) near IC1914

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1914 as this object's host. The 0.33713° (20.23′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T11:58:29Z · 3 days · 20.21 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1914** · `IC1914` |
| Catalog display name | IC1914 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 13 · 1.95′ × 1.45′ |
| Distance | 20,800 kpc |
| Separation | 0.33713° · 20.23′ |
| Catalog description | spiral? |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026albp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=49.508867%20-49.3481&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 123. [AT2026alce](https://www.wis-tns.org/object/2026alce) near NGC3319

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3319 as this object's host. The 0.88344° (53.01′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T12:16:24Z · 6 days · 19.6 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3319** · `NGC3319` |
| Catalog display name | NGC3319 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 11.4 · 3.63′ × 1.77′ |
| Distance | — |
| Separation | 0.88344° · 53.01′ |
| Catalog description | NGC 3319 is a barred spiral galaxy in the constellation Ursa Major. It was discovered by William Herschel on Feb 3, 1788. It is rich in gas and lacks a galactic bulge. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alce) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=160.7376805%2042.2168693&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 124. [AT2026aldd](https://www.wis-tns.org/object/2026aldd) near NGC7741

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7741 as this object's host. The 0.51697° (31.02′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T19:38:49Z · 3 days · 19.7 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7741** · `NGC7741` |
| Catalog display name | NGC7741 |
| Type / constellation | Galaxy · Pegasus |
| Catalog magnitude / angular size | 11.3 · 3.63′ × 2.38′ |
| Distance | — |
| Separation | 0.51697° · 31.02′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aldd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=356.030948%2025.615749&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 125. [AT2026alei](https://www.wis-tns.org/object/2026alei) near NGC2841

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2841 as this object's host. The 0.93233° (55.94′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T20:29:45Z · 6 days · 21.05 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2841** · `NGC2841` |
| Catalog display name | NGC2841 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 10.2 · 6.9′ × 3.31′ |
| Distance | — |
| Separation | 0.93233° · 55.94′ |
| Catalog description | NGC 2841 is an unbarred spiral galaxy in the northern circumpolar constellation of Ursa Major. It was discovered on 9 March, 1788 by German-born astronomer William Herschel. J. L. E. Dreyer, the author of the New General Catalogue, described it as, "very bright, large, very much extended 151°, very suddenly much brighter middle equal to 10th magnitude star". Initially thought to be about 30 million light-years distant, a 2001 Hubble Space Telescope survey of the galaxy's Cepheid variables determined its distance to be approximately 14.1 megaparsecs, or 46 million light-years. The optical size of the galaxy is 8.1′ × 3.5′. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alei) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=139.115542%2050.668122&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 126. [AT2026aleq](https://www.wis-tns.org/object/2026aleq) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.65931° (39.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T03:50:00Z · 2 days · 23.32 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2000** · `IC2000` |
| Catalog display name | IC2000 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 12.4 · 4.88′ × 0.85′ |
| Distance | 18,700 kpc |
| Separation | 0.65931° · 39.56′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aleq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=57.8239963%20-49.4128331&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 127. [AT2026aleu](https://www.wis-tns.org/object/2026aleu) near NGC1255

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1255 as this object's host. The 0.36878° (22.13′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T11:34:28Z · 3 days · 19.69 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4857....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4857....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1255** · `NGC1255` |
| Catalog display name | NGC1255 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 11.2 · 4.05′ × 2.24′ |
| Distance | — |
| Separation | 0.36878° · 22.13′ |
| Catalog description | NGC 1255 is a barred spiral galaxy approximately 69 million light-years away from Earth in the constellation of Fornax. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aleu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=48.788667%20-25.777286&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 128. [AT2026alez](https://www.wis-tns.org/object/2026alez) near NGC1512

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1512 as this object's host. The 0.57983° (34.79′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T12:14:27Z · 3 days · 19.92 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1512** · `NGC1512` |
| Catalog display name | NGC1512 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 10.4 · 8.43′ × 4.02′ |
| Distance | — |
| Separation | 0.57983° · 34.79′ |
| Catalog description | NGC 1512 is a barred spiral galaxy approximately 38 million light-years away from Earth in the constellation Horologium. It was discovered by Scottish astronomer James Dunlop on 29 October 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alez) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.157799%20-42.78462&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 129. [AT2026alfd](https://www.wis-tns.org/object/2026alfd) near IC 1897

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1897 as this object's host. The 0.71578° (42.95′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T11:09:49Z · 3 days · 19.67 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1897** · `IC 1897` |
| Catalog display name | IC 5332 |
| Type / constellation | Galaxy · Eri |
| Catalog magnitude / angular size | — · 0.99′ × 0.57′ |
| Distance | — |
| Separation | 0.71578° · 42.95′ |
| Catalog description | IC 5332, also known as PGC 71775, is an intermediate spiral galaxy about 30 million light-years away in the constellation Sculptor. It was discovered by American astronomer Lewis Swift on 19 November 1897. IC 5332 is too faint to be visible to the naked eye, with an apparent magnitude of 10.72. Viewed from earth, it is nearly face on. It has a very small central bulge and open spiral arms accounting for its SABc classification. The galaxy lies in the direction of the galactic south pole. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1897 has the different designation IC 5332 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alfd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=48.407153%20-10.930984&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 130. [AT2026alfg](https://www.wis-tns.org/object/2026alfg) near IC 186 A

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 186 A as this object's host. The 0.86119° (51.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T11:13:44Z · 3 days · 19.78 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 186 A** · `IC 186 A` |
| Catalog display name | NGC 5746 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 1.21′ × 0.76′ |
| Distance | 99 ly |
| Separation | 0.86119° · 51.67′ |
| Catalog description | NGC 5746 is a barred spiral galaxy located in the eastern part of the constellation of Virgo. It was discovered on 24 February 1786 by German-British astronomer William Herschel. It is the lead member of the NGC 5746 Group of galaxies, itself one of the Virgo III Groups strung out to the east of the Virgo Supercluster of galaxies. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 186 A has the different designation NGC 5746 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alfg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=30.569505%20-0.830839&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 131. [AT2026alil](https://www.wis-tns.org/object/2026alil) near IC5328

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5328 as this object's host. The 0.65626° (39.38′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T10:14:30Z · 1 days · 20.06 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5328** · `IC5328` |
| Catalog display name | IC5328 |
| Type / constellation | Galaxy · Phoenix |
| Catalog magnitude / angular size | 11.4 · 2.99′ × 1.75′ |
| Distance | — |
| Separation | 0.65626° · 39.38′ |
| Catalog description | very faint, small in angular size, round, between 2 stars (pl.) |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alil) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=352.578269%20-44.620571&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 132. [AT2026aliq](https://www.wis-tns.org/object/2026aliq) near NGC7689

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7689 as this object's host. The 0.48826° (29.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T10:49:30Z · 1 days · 20.27 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7689** · `NGC7689` |
| Catalog display name | NGC7689 |
| Type / constellation | Galaxy · Phoenix |
| Catalog magnitude / angular size | 10.8 · 3.1′ × 1.97′ |
| Distance | — |
| Separation | 0.48826° · 29.30′ |
| Catalog description | NGC 7689 is a intermediate spiral galaxy in the constellation of Phoenix. Its velocity with respect to the cosmic microwave background is 1,791±13 km/s, which corresponds to a Hubble distance of 86.2 ± 6.1 Mly (26.42 ± 1.86 Mpc). Also, 13 non-redshift measurements give a closer mean distance of 79.30 ± 1.36 Mly (24.315 ± 0.417 Mpc). It was discovered by Scottish astronomer James Dunlop on 5 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aliq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=352.527095%20-54.251973&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 133. [AT2026alix](https://www.wis-tns.org/object/2026alix) near NGC1566

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1566 as this object's host. The 0.42316° (25.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T07:01:44Z · 1 days · 22.31 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1566** · `NGC1566` |
| Catalog display name | NGC1566 |
| Type / constellation | Galaxy · Dorado |
| Catalog magnitude / angular size | 9.7 · 7.23′ × 5′ |
| Distance | — |
| Separation | 0.42316° · 25.39′ |
| Catalog description | NGC 1566, sometimes known as the Spanish Dancer, is an intermediate spiral galaxy in the constellation Dorado, positioned about 3.5° to the south of the star Gamma Doradus. It was discovered on May 28, 1826 by Scottish astronomer James Dunlop. At 10th magnitude, it requires a telescope to view. The distance to this galaxy remains elusive, with measurements ranging from 6 Mpc up to 21 Mpc. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alix) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=64.737091%20-55.33338&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 134. [AT2026aljb](https://www.wis-tns.org/object/2026aljb) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.61058° (36.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T03:36:28Z · 3 days · 23.49 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2000** · `IC2000` |
| Catalog display name | IC2000 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 12.4 · 4.88′ × 0.85′ |
| Distance | 18,700 kpc |
| Separation | 0.61058° · 36.63′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aljb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.1133725%20-49.1287718&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 135. [AT2026aljf](https://www.wis-tns.org/object/2026aljf) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.40059° (24.04′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:54:43Z · 1 days · 22.87 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2000** · `IC2000` |
| Catalog display name | IC2000 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 12.4 · 4.88′ × 0.85′ |
| Distance | 18,700 kpc |
| Separation | 0.40059° · 24.04′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aljf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=57.0918803%20-48.4771791&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 136. [AT2026alju](https://www.wis-tns.org/object/2026alju) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.92417° (55.45′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:54:43Z · 1 days · 23.85 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1527** · `NGC1527` |
| Catalog display name | NGC1527 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 10.8 · 4.58′ × 1.79′ |
| Distance | 17,500 kpc |
| Separation | 0.92417° · 55.45′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alju) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.65601%20-48.7728011&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 137. [AT2026aljw](https://www.wis-tns.org/object/2026aljw) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.77091° (46.25′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:51:27Z · 1 days · 23.81 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2000** · `IC2000` |
| Catalog display name | IC2000 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 12.4 · 4.88′ × 0.85′ |
| Distance | 18,700 kpc |
| Separation | 0.77091° · 46.25′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aljw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.3690993%20-48.5802922&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 138. [AT2026alkl](https://www.wis-tns.org/object/2026alkl) near NGC1400

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1400 as this object's host. The 0.34792° (20.88′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T07:01:44Z · 1 days · 22.76 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1400** · `NGC1400` |
| Catalog display name | NGC1400 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 11.1 · 2.81′ × 2.52′ |
| Distance | — |
| Separation | 0.34792° · 20.88′ |
| Catalog description | NGC 1400 is an elliptical galaxy in the constellation Eridanus. At a distance of 65 million light-years from Earth, it was discovered by John Herschel in 1786. It is a member of the NGC 1407 group, whose brightest member is NGC 1407. The NGC 1407 group is part of the Eridanus Cluster, a cluster of 200 galaxies. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alkl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.524609%20-18.792715&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 139. [AT2026alkq](https://www.wis-tns.org/object/2026alkq) near NGC1187

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1187 as this object's host. The 0.89453° (53.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T11:18:29Z · 3 days · 20.03 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1187** · `NGC1187` |
| Catalog display name | NGC1187 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 10.9 · 4.14′ × 3.02′ |
| Distance | — |
| Separation | 0.89453° · 53.67′ |
| Catalog description | NGC 1187 is a barred spiral galaxy located about 60 million light-years away in the constellation of Eridanus. It was discovered on December 9, 1784 by the astronomer William Herschel. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alkq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=44.687309%20-22.789232&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 140. [AT2026alkw](https://www.wis-tns.org/object/2026alkw) near IC 1803

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1803 as this object's host. The 0.69689° (41.81′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T07:37:44Z · 4 days · 20.28 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1803** · `IC 1803` |
| Catalog display name | NGC 3910 |
| Type / constellation | Galaxy · Ari |
| Catalog magnitude / angular size | — · 0.46′ × 0.46′ |
| Distance | — |
| Separation | 0.69689° · 41.81′ |
| Catalog description | NGC 3910 is a lenticular galaxy located 370 million light-years away in the Leo constellation. It was discovered on December 27, 1786, by astronomer William Herschel. NGC 3910 is a member of the NGC 3937 Group. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1803 has the different designation NGC 3910 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alkw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=38.0252362%2023.571706&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 141. [AT2026alla](https://www.wis-tns.org/object/2026alla) near NGC1596

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1596 as this object's host. The 0.70391° (42.23′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T07:01:44Z · 1 days · 22.48 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1596** · `NGC1596` |
| Catalog display name | NGC1596 |
| Type / constellation | Galaxy · Dorado |
| Catalog magnitude / angular size | 11.1 · 3.87′ × 1.02′ |
| Distance | 15,950 kpc |
| Separation | 0.70391° · 42.23′ |
| Catalog description | NGC 1596 is a lenticular galaxy in the constellation Dorado. The galaxy lies about 55 million light years away from Earth, which means, given its apparent dimensions, that NGC 1596 is approximately 55,000 light years across. It was discovered by John Herschel on December 5, 1834. It is a member of the Dorado Group. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alla) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=66.393881%20-54.389721&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 142. [AT2026alln](https://www.wis-tns.org/object/2026alln) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 0.34668° (20.80′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T07:01:44Z · 1 days · 22.93 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1340** · `NGC1340` |
| Catalog display name | NGC1340 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 10.4 · 5.12′ × 3.12′ |
| Distance | 18,600 kpc |
| Separation | 0.34668° · 20.80′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alln) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.185982%20-31.402599&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 143. [AT2026almc](https://www.wis-tns.org/object/2026almc) near IC 186 A

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 186 A as this object's host. The 0.96786° (58.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T09:05:15Z · 1 days · 20.54 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 186 A** · `IC 186 A` |
| Catalog display name | NGC 5746 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 1.21′ × 0.76′ |
| Distance | 99 ly |
| Separation | 0.96786° · 58.07′ |
| Catalog description | NGC 5746 is a barred spiral galaxy located in the eastern part of the constellation of Virgo. It was discovered on 24 February 1786 by German-British astronomer William Herschel. It is the lead member of the NGC 5746 Group of galaxies, itself one of the Virgo III Groups strung out to the east of the Virgo Supercluster of galaxies. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 186 A has the different designation NGC 5746 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026almc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=31.0099933%20-1.8836452&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 144. [AT2026almo](https://www.wis-tns.org/object/2026almo) near IC346

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC346 as this object's host. The 0.75813° (45.49′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T08:45:49Z · 2 days · 21.24 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC346** · `IC346` |
| Catalog display name | IC346 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 12.6 · 1.95′ × 1.47′ |
| Distance | — |
| Separation | 0.75813° · 45.49′ |
| Catalog description | extremely, excessively faint, preceding (westward) / pretty (adv., before F. B. L, S) large, extended 80deg , diffused |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026almo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=55.5120508%20-17.5125556&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 145. [AT2026alnb](https://www.wis-tns.org/object/2026alnb) near IC 1507

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1507 as this object's host. The 0.59259° (35.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T12:15:50Z · 5 days · 22.38 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1507** · `IC 1507` |
| Catalog display name | IC 1613 |
| Type / constellation | Galaxy · Psc |
| Catalog magnitude / angular size | — · 1.29′ × 0.47′ |
| Distance | — |
| Separation | 0.59259° · 35.56′ |
| Catalog description | IC 1613 is an irregular dwarf galaxy located on the outskirts of the Local group around 730 kiloparsecs from Earth in the constellation of Cetus near the star 26 Ceti. It has a low mass with its mass only being around 10^8 solar masses. It has played an important role in the calibration of the Cepheid variable period-luminosity relation for estimating distances. Other than the Magellanic Clouds, it is one of the few Local Group dwarf irregular galaxy where RR Lyrae-type variables have been observed; this factor, along with an unusually low abundance of interstellar dust both within IC 1613 and along the line of sight enable especially accurate distance estimates. IC 1613 was discovered in 1906 by Max Wolf, and is approaching Earth at 234 km/s. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1507 has the different designation IC 1613 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alnb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=355.795708%201.709081&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 146. [AT2026aloh](https://www.wis-tns.org/object/2026aloh) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 0.78728° (47.24′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T07:02:14Z · 0 days · 22.5 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1340** · `NGC1340` |
| Catalog display name | NGC1340 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 10.4 · 5.12′ × 3.12′ |
| Distance | 18,600 kpc |
| Separation | 0.78728° · 47.24′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aloh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.998302%20-31.069709&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 147. [AT2026aloj](https://www.wis-tns.org/object/2026aloj) near IC2035

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2035 as this object's host. The 0.95968° (57.58′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:55:23Z · 1 days · 23.27 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2035** · `IC2035` |
| Catalog display name | IC2035 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 11.8 · 1.41′ × 1.17′ |
| Distance | 9,590 kpc |
| Separation | 0.95968° · 57.58′ |
| Catalog description | faint, very small in angular size, round |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aloj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=62.8090139%20-46.3962856&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 148. [AT2026alou](https://www.wis-tns.org/object/2026alou) near NGC1574

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1574 as this object's host. The 0.43807° (26.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T07:02:14Z · 0 days · 22.99 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1574** · `NGC1574` |
| Catalog display name | NGC1574 |
| Type / constellation | Galaxy · Reticulum |
| Catalog magnitude / angular size | 10.2 · 4.13′ × 2.32′ |
| Distance | 19,300 kpc |
| Separation | 0.43807° · 26.28′ |
| Catalog description | NGC 1574 is a lenticular galaxy in the constellation Reticulum. The galaxy lies about 55 million light years away from Earth, which means, given its apparent dimensions, that NGC 1574 is approximately 75,000 light years across. It was discovered by John Herschel on December 4, 1834. It is a member of the Dorado Group. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alou) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=66.120691%20-56.703605&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 149. [AT2026alov](https://www.wis-tns.org/object/2026alov) near NGC1537

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1537 as this object's host. The 0.75887° (45.53′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T07:02:14Z · 0 days · 21.14 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1537** · `NGC1537` |
| Catalog display name | NGC1537 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 10.7 · 4.35′ × 2.76′ |
| Distance | 18,500 kpc |
| Separation | 0.75887° · 45.53′ |
| Catalog description | NGC 1537 is an elliptical galaxy located around 64 million light-years away in the constellation Eridanus. NGC 1537 is south of the celestial equator and it was discovered by John Herschel in 1835. NGC 1537 is not known to have much star-formation, and it is not known to have an active galactic nucleus. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alov) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=62.526628%20-31.690751&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 150. [AT2026alpa](https://www.wis-tns.org/object/2026alpa) near NGC1532

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1532 as this object's host. The 0.43584° (26.15′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T07:02:14Z · 0 days · 22.85 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1532** · `NGC1532` |
| Catalog display name | NGC1532 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 10.1 · 11.27′ × 3.09′ |
| Distance | 17,800 kpc |
| Separation | 0.43584° · 26.15′ |
| Catalog description | NGC 1532, also known as Haley's Coronet, is an edge-on barred spiral galaxy located approximately 58 million light-years from the Solar System in the constellation Eridanus. The galaxy was discovered by James Dunlop on 29 October 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alpa) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=63.494599%20-32.705321&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 151. [AT2026alpb](https://www.wis-tns.org/object/2026alpb) near IC2040

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2040 as this object's host. The 0.52099° (31.26′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T07:02:14Z · 0 days · 23.68 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2040** · `IC2040` |
| Catalog display name | IC2040 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 13.7 · 1.35′ × 0.66′ |
| Distance | 10,300 kpc |
| Separation | 0.52099° · 31.26′ |
| Catalog description | very faint, very small in angular size, round, rr?, 1531-32 suddenly (abruptly) / south |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alpb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=62.67678%20-32.106343&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 152. [AT2026alpg](https://www.wis-tns.org/object/2026alpg) near IC2006

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2006 as this object's host. The 0.84353° (50.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T07:02:14Z · 0 days · 23.23 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2006** · `IC2006` |
| Catalog display name | IC2006 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 11.3 · 2.36′ × 1.98′ |
| Distance | 19,900 kpc |
| Separation | 0.84353° · 50.61′ |
| Catalog description | IC 2006 is an elliptical galaxy in the constellation Eridanus. The galaxy was discovered on 3 October 1897 by the American astronomer Lewis A. Swift. It is estimated to be around 60 to 70 million light years away, in the Fornax Cluster. The galaxy is one of the smaller in the Fornax cluster, with a diameter of only 35 000 light-years. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alpg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.192956%20-35.197201&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 153. [AT2026alpq](https://www.wis-tns.org/object/2026alpq) near NGC1399

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1399 as this object's host. The 0.26865° (16.12′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T07:02:14Z · 0 days · 22.77 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1399** · `NGC1399` |
| Catalog display name | NGC1399 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 9.4 · 8.51′ × 7.69′ |
| Distance | — |
| Separation | 0.26865° · 16.12′ |
| Catalog description | NGC 1399 is a large elliptical galaxy in the Southern constellation Fornax, the central galaxy in the Fornax Cluster.   The galaxy is 66 million light-years away from Earth. With a diameter of approximately 365,000 light-years, it is one of the largest galaxies in the Fornax Cluster and considerably larger than the Milky Way. William Herschel discovered this galaxy on October 22, 1835. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alpq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.703187%20-35.190557&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 154. [AT2026alpr](https://www.wis-tns.org/object/2026alpr) near NGC1427

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1427 as this object's host. The 0.75411° (45.25′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T07:02:14Z · 0 days · 21.87 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1427** · `NGC1427` |
| Catalog display name | NGC1427 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 10.9 · 4.33′ × 2.87′ |
| Distance | — |
| Separation | 0.75411° · 45.25′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alpr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=55.471113%20-34.967954&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 155. [AT2026alpv](https://www.wis-tns.org/object/2026alpv) near NGC1400

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1400 as this object's host. The 0.50607° (30.36′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T07:02:14Z · 0 days · 22.39 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1400** · `NGC1400` |
| Catalog display name | NGC1400 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 11.1 · 2.81′ × 2.52′ |
| Distance | — |
| Separation | 0.50607° · 30.36′ |
| Catalog description | NGC 1400 is an elliptical galaxy in the constellation Eridanus. At a distance of 65 million light-years from Earth, it was discovered by John Herschel in 1786. It is a member of the NGC 1407 group, whose brightest member is NGC 1407. The NGC 1407 group is part of the Eridanus Cluster, a cluster of 200 galaxies. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alpv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.48477%20-18.342846&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 156. [AT2026alpw](https://www.wis-tns.org/object/2026alpw) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.63011° (37.81′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:55:23Z · 1 days · 22.4 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1527** · `NGC1527` |
| Catalog display name | NGC1527 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 10.8 · 4.58′ × 1.79′ |
| Distance | 17,500 kpc |
| Separation | 0.63011° · 37.81′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alpw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.521081%20-48.394856&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 157. [SN2026akmh](https://www.wis-tns.org/object/2026akmh) near IC 489

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 57/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 489 as this object's host. The 0.60193° (36.12′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.07353 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T12:06:01Z · 14 days · 20.83 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4747....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4747....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 489** · `IC 489` |
| Catalog display name | IC 348 |
| Type / constellation | Star · Cnc |
| Catalog magnitude / angular size | — · 20′ × 20′ |
| Distance | — |
| Separation | 0.60193° · 36.12′ |
| Catalog description | IC 348 is a star-forming region in the constellation Perseus located about 1,000 light years from the Sun. Together with NGC 1333 it is part of the Perseus molecular cloud. It consists of nebulosity and an associated 2-million-year-old cluster of roughly 400 stars within an angular diameter of 20″. A later work found an older age of about 5 Million years. The most massive stars in the cluster are the binary star system HD 281159 (BD+31°643), which has a combined spectral class of B5, and is surrounded by an accretion disk. This binary is surrounded by an incomplete spherical shell open to the northwest, 50,000 AU in diameter, seen in infrared images of Spitzer and JWST. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 489 has the different designation IC 348 as its display name.

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akmh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=120.751728%2025.4806027&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 158. [AT2026ahzj](https://www.wis-tns.org/object/2026ahzj) near NGC2879

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2879 as this object's host. The 1.72733° (103.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-03T14:05:41Z · 29 days · 18.72 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4409....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4409....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2879** · `NGC2879` |
| Catalog display name | NGC2879 |
| Type / constellation | Nebula · Hydra |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.72733° · 103.64′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ahzj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=142.9335073%20-12.3996714&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 159. [AT2026ajpu](https://www.wis-tns.org/object/2026ajpu) near Blue Snowball

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Blue Snowball as this object's host. The 1.82976° (109.79′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T08:10:22Z · 20 days · 19.22 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4631....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4631....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Blue Snowball** · `NGC 7662` |
| Catalog display name | Blue Snowball |
| Type / constellation | Planetary nebula · And |
| Catalog magnitude / angular size | — · 0.28′ × 0.23′ |
| Distance | 5,600 ly |
| Separation | 1.82976° · 109.79′ |
| Catalog description | NGC 7662 is a planetary nebula located in the northern constellation Andromeda. It is known as the Blue Snowball Nebula, Snowball Nebula, and Caldwell 22. This nebula was discovered October 6, 1784 by the German-born English astronomer William Herschel. In the New General Catalogue it is described as a "magnificent planetary or annular nebula, very bright, pretty small in angular size, round, blue, variable nucleus". The object has an apparent visual magnitude of 8.3 and spans an angular size of 32″ × 28″. Parallax measurements give a distance estimate of 5,730 ± 340 ly (1,757 ± 103 pc). |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ajpu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=353.9555865%2042.414162&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 160. [AT2026ajru](https://www.wis-tns.org/object/2026ajru) near Collinder 176 (CR176)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 176 (CR176) as this object's host. The 1.06901° (64.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-14T02:16:35Z · 18 days · 18.7 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4645....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4645....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Collinder 176 (CR176)** · `CR176` |
| Catalog display name | Collinder 176 (CR176) |
| Type / constellation | Open cluster · Puppis |
| Catalog magnitude / angular size | 6.5 · 12.3′ × 12.3′ |
| Distance | 1.363 kpc |
| Separation | 1.06901° · 64.14′ |
| Catalog description | NGC 2539 is an open cluster in the constellation Puppis, located at the north edge of the constellation. It was discovered by William Herschel on January 31, 1785. It is a moderately rich cluster and with little central concentration, with Trumpler class II1m. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ajru) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=122.2152071%20-13.8023808&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 161. [AT2026akap](https://www.wis-tns.org/object/2026akap) near Ghost of Jupiter

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Ghost of Jupiter as this object's host. The 1.78150° (106.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-16T05:23:23Z · 16 days · 19.32 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4659....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4659....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Ghost of Jupiter** · `NGC 3242` |
| Catalog display name | Ghost of Jupiter |
| Type / constellation | Planetary nebula · Hya |
| Catalog magnitude / angular size | — · 0.67′ × 0.58′ |
| Distance | 2,000 ly |
| Separation | 1.78150° · 106.89′ |
| Catalog description | NGC 3242 is a planetary nebula located in the constellation Hydra. NGC 3242 (also known as the Ghost of Jupiter, Eye Nebula or Caldwell 59) is a planetary nebula located  in the constellation Hydra. William Herschel discovered the nebula on February 7, 1785, and catalogued it as H IV.27. John Herschel observed it from the Cape of Good Hope, South Africa, in the 1830s, and numbered it as h 3248, and included it in the 1864 General Catalogue as GC 2102; this became NGC 3242 in J. L. E. Dreyer's New General Catalogue of 1888. This planetary nebula is most frequently called the Ghost of Jupiter, or Jupiter's Ghost due to its similar shape to the planet, but it is also sometimes referred to as the Eye Nebula. The nebula measures around two light years long from end to end, and contains a central white dwarf with an apparent magnitude of 11. The inner layers of the nebula were formed some 1,500 years ago. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akap) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=155.3589736%20-20.2476058&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 162. [AT2026akiw](https://www.wis-tns.org/object/2026akiw) near IC656

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC656 as this object's host. The 1.14129° (68.48′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-20T05:22:04Z · 12 days · 19.34 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4718....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4718....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC656** · `IC656` |
| Catalog display name | IC656 |
| Type / constellation | Nebula · Leo |
| Catalog magnitude / angular size | — · 0.2′ × 0.2′ |
| Distance | — |
| Separation | 1.14129° · 68.48′ |
| Catalog description | very small in angular size, cluster, neb? |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akiw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=164.8864309%2018.0599893&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 163. [AT2026akwi](https://www.wis-tns.org/object/2026akwi) near IC877

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC877 as this object's host. The 1.67487° (100.49′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T13:13:12Z · 14 days · 19.02 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC877** · `IC877` |
| Catalog display name | IC877 |
| Type / constellation | Nebula · Virgo |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.67487° · 100.49′ |
| Catalog description | most extremely faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, preceding (westward) / pretty (adv., before F. B. L, S) bright a single star following (eastward) 13s |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akwi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=198.4221236%207.5259345&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 164. [AT2026akzy](https://www.wis-tns.org/object/2026akzy) near Lynds Bright Nebula 434 (LBN434)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 434 (LBN434) as this object's host. The 1.27924° (76.75′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T01:42:44Z · 3 days · 19.04 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4836....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4836....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 434 (LBN434)** · `LBN434` |
| Catalog display name | Lynds Bright Nebula 434 (LBN434) |
| Type / constellation | HII · Pegasus |
| Catalog magnitude / angular size | — · 80′ × 30′ |
| Distance | — |
| Separation | 1.27924° · 76.75′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026akzy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=355.5632945%207.9889548&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 165. [AT2026aldh](https://www.wis-tns.org/object/2026aldh) near Lynds Bright Nebula 447 (LBN447)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 447 (LBN447) as this object's host. The 0.16745° (10.05′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T02:00:36Z · 2 days · 19.5 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 447 (LBN447)** · `LBN447` |
| Catalog display name | Lynds Bright Nebula 447 (LBN447) |
| Type / constellation | HII · Draco |
| Catalog magnitude / angular size | — · 10′ × 3′ |
| Distance | — |
| Separation | 0.16745° · 10.05′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤0.25°.

[TNS object](https://www.wis-tns.org/object/2026aldh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=303.7598065%2064.192961&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 166. [AT2026aldi](https://www.wis-tns.org/object/2026aldi) near NGC7238

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7238 as this object's host. The 0.13048° (7.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-23T02:58:52Z · 9 days · 19.73 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7238** · `NGC7238` |
| Catalog display name | NGC7238 |
| Type / constellation | Nebula · Pegasus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.13048° · 7.83′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤0.25°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aldi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=333.8301215%2022.388775&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 167. [AT2026alii](https://www.wis-tns.org/object/2026alii) near van den Bergh 129 (VDB129)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify van den Bergh 129 (VDB129) as this object's host. The 0.24225° (14.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T01:54:19Z · 5 days · 19.91 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **van den Bergh 129 (VDB129)** · `VDB129` |
| Catalog display name | van den Bergh 129 (VDB129) |
| Type / constellation | Nebula · Aquila |
| Catalog magnitude / angular size | 3.2 · — |
| Distance | — |
| Separation | 0.24225° · 14.54′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤0.25°.

[TNS object](https://www.wis-tns.org/object/2026alii) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=302.9432377%20-0.6705437&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 168. [AT2026alko](https://www.wis-tns.org/object/2026alko) near Lynds Bright Nebula 957 (LBN957)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 957 (LBN957) as this object's host. The 0.20716° (12.43′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T12:55:07Z · 3 days · 19.97 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 957 (LBN957)** · `LBN957` |
| Catalog display name | Lynds Bright Nebula 957 (LBN957) |
| Type / constellation | HII · Orion |
| Catalog magnitude / angular size | — · 8′ × 8′ |
| Distance | — |
| Separation | 0.20716° · 12.43′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤0.25°.

[TNS object](https://www.wis-tns.org/object/2026alko) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=80.45804%20-5.445085&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 169. [AT2026alqh](https://www.wis-tns.org/object/2026alqh) near IC2631

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2631 as this object's host. The 1.80368° (108.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T07:52:29Z · 23 days · 19.17 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2631** · `IC2631` |
| Catalog display name | IC2631 |
| Type / constellation | Nebula · Chamaeleon |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.80368° · 108.22′ |
| Catalog description | IC 2631 or Chamaeleon Cloud is a bright reflection nebula in the southern constellation of Chamaeleon. The nebula is lit up by a massive pre-main sequence star called HD 97300 at a distance of ~630 light years. It can be found 14.9° above the galactic plane of the Milky Way. IC 2631 can be easily seen in the southern hemisphere for the most part of the year. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alqh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=172.6333123%20-78.0182308&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 170. [AT2026akto](https://www.wis-tns.org/object/2026akto) near NGC3665

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3665 as this object's host. The 1.92423° (115.45′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T11:30:04Z · 6 days · 19.61 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3665** · `NGC3665` |
| Catalog display name | NGC3665 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 10.8 · 4.06′ × 3′ |
| Distance | — |
| Separation | 1.92423° · 115.45′ |
| Catalog description | NGC 3665 is a lenticular galaxy located in the constellation Ursa Major. It is located at a distance of circa 85 million light-years from Earth, which, given its apparent dimensions, means that NGC 3665 is about 85,000 light years across. It was discovered by William Herschel on March 23, 1789. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akto) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=172.065916%2036.9704576&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 171. [AT2026akut](https://www.wis-tns.org/object/2026akut) near IC162

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC162 as this object's host. The 1.39321° (83.59′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T05:37:51Z · 5 days · 19.87 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4817....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4817....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC162** · `IC162` |
| Catalog display name | IC162 |
| Type / constellation | Galaxy · Pisces |
| Catalog magnitude / angular size | 13.7 · 1.32′ × 1.28′ |
| Distance | 75,650 kpc |
| Separation | 1.39321° · 83.59′ |
| Catalog description | most extremely faint, small in angular size, little (adv.); long (adj.) extended |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akut) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=28.2446221%2011.1851449&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 172. [AT2026akuu](https://www.wis-tns.org/object/2026akuu) near NGC864

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC864 as this object's host. The 1.13488° (68.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T05:36:30Z · 5 days · 19.6 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC864** · `NGC864` |
| Catalog display name | NGC864 |
| Type / constellation | Galaxy · Cetus |
| Catalog magnitude / angular size | 11.1 · 3.72′ × 2.57′ |
| Distance | — |
| Separation | 1.13488° · 68.09′ |
| Catalog description | NGC 864 is a star-forming intermediate spiral galaxy located in the Cetus constellation. It's also classified as an isolated galaxy on the AMIGA catalogue as CIG 96. Its discovery and first description was realized by William Herschel in October 25th, 1785 and the findings made public through his Catalogue of Nebulae and Clusters of Stars, published in 1786. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akuu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.8779076%205.4856654&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 173. [AT2026akuw](https://www.wis-tns.org/object/2026akuw) near Darth Vader's Galaxy

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Darth Vader's Galaxy as this object's host. The 1.91857° (115.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T07:07:28Z · 5 days · 19.8 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Darth Vader's Galaxy** · `NGC936` |
| Catalog display name | Darth Vader's Galaxy |
| Type / constellation | Galaxy · Cetus |
| Catalog magnitude / angular size | 10.2 · 4.44′ × 3.18′ |
| Distance | 18,650 kpc |
| Separation | 1.91857° · 115.11′ |
| Catalog description | NGC 936 is a barred lenticular galaxy in the constellation Cetus. It is at a distance of about 60 million light-years away from Earth. Its nucleus and prominent bar have high surface brightness. Because of the shape of the prominent bar, the nucleus and the ring of stars at the end of the barrel, the galaxy has been compared with the shape of a TIE fighter, from the Star Wars universe, and thus NGC 936 has been named Darth Vader's Galaxy or Darth Vader's Starfighter. By measuring the radial velocity of the disc, Kormendy found in 1986 that the disc is stable, which is the reason why it is so smooth. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akuw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.3718273%20-2.311733&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 174. [AT2026akwa](https://www.wis-tns.org/object/2026akwa) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.39602° (83.76′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:23:02Z · 5 days · 22.17 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1527** · `NGC1527` |
| Catalog display name | NGC1527 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 10.8 · 4.58′ × 1.79′ |
| Distance | 17,500 kpc |
| Separation | 1.39602° · 83.76′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akwa) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=60.2551147%20-47.2643333&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 175. [AT2026akwe](https://www.wis-tns.org/object/2026akwe) near NGC1398

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1398 as this object's host. The 1.14390° (68.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:20:56Z · 5 days · 21.48 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1398** · `NGC1398` |
| Catalog display name | NGC1398 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 9.6 · 6.95′ × 4.91′ |
| Distance | — |
| Separation | 1.14390° · 68.63′ |
| Catalog description | NGC 1398 is an isolated barred spiral galaxy exhibiting a double ring structure. It is located 65 million light years from the Earth, in the constellation of Fornax. The galaxy, with a diameter of approximately 292,000 light years, is bigger than the Milky Way. Over 100 billion stars are in the galaxy. The discovery credit for NGC 1398 is often given to Friedrich Winnecke of Karlsruhe, Germany, who observed it on 17 December 1868, while he was searching for comets. German astronomer Wilhelm Tempel had first observed it on 9 October 1861, but he did not publish his observation until 1882. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akwe) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.2107561%20-27.3889434&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 176. [AT2026akwq](https://www.wis-tns.org/object/2026akwq) near IC 914

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 914 as this object's host. The 1.77735° (106.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T13:16:15Z · 6 days · 19.64 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 914** · `IC 914` |
| Catalog display name | NGC 4213 |
| Type / constellation | Galaxy · Boo |
| Catalog magnitude / angular size | — · 0.79′ × 0.65′ |
| Distance | — |
| Separation | 1.77735° · 106.64′ |
| Catalog description | NGC 4213 is a elliptical galaxy located 344 million light-years away in the constellation Coma Berenices. It was discovered on April 10, 1785, by astronomer William Herschel. NGC 4213 is a member of the NGC 4213 Group, which is part of the Coma Supercluster. Other members of the group are IC 772, IC 3075, IC 3089, 2MASX J12140497+2404021, and 2MFGC 9641. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 914 has the different designation NGC 4213 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akwq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=204.6798844%2021.5484249&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 177. [AT2026akxz](https://www.wis-tns.org/object/2026akxz) near NGC741

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC741 as this object's host. The 1.03685° (62.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T15:30:14Z · 6 days · 20.75 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC741** · `NGC741` |
| Catalog display name | NGC741 |
| Type / constellation | Galaxy · Pisces |
| Catalog magnitude / angular size | 11.3 · 2.83′ × 2.33′ |
| Distance | — |
| Separation | 1.03685° · 62.21′ |
| Catalog description | NGC 741, also known as PGC 7252, is a formerly active radio galaxy in the constellation of Pisces. Located 74.13 Mpc away, NGC 741 is part of a group of galaxies including NGC 742 and PGC 7250. NGC 741 and NGC 742 recently collided, although the disruption was minor. Radio filaments have been found connecting NGC 741 to NGC 742, and due to the bent structure of the radio filaments, NGC 741 is estimated to be moving at 1400 km/s with respect to its local group, suggesting that ram-pressure stripping was created as a product of the former merger. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akxz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=28.125083%206.026892&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 178. [AT2026akyg](https://www.wis-tns.org/object/2026akyg) near IC 3

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 3 as this object's host. The 1.28593° (77.16′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T12:18:43Z · 6 days · 21.19 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4830....1X](https://ui.adsabs.harvard.edu/abs/2026TNSTR4830....1X/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 3** · `IC 3` |
| Catalog display name | IC 342 |
| Type / constellation | Spiral galaxy · Psc |
| Catalog magnitude / angular size | — · 0.93′ × 0.67′ |
| Distance | 10.7 ly |
| Separation | 1.28593° · 77.16′ |
| Catalog description | IC 342 is an intermediate spiral galaxy in the constellation Camelopardalis, located relatively close to the Milky Way. Despite its size and actual brightness, its location behind dusty areas near the galactic equator makes it difficult to observe, leading to the nickname "The Hidden Galaxy", though it can readily be detected even with binoculars. If the galaxy were not obscured, it would be visible by naked eye. The dust makes it difficult to determine its precise distance; modern estimates range from about 7 million light-years (Mly) to about 11 Mly. The galaxy was discovered by William Frederick Denning in 1892. It is one of the brightest in the IC 342/Maffei Group, one of the closest galaxy groups to the Local Group. Edwin Hubble first thought it to be in the Local Group, but it was later determined not to be a member. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 3 has the different designation IC 342 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akyg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=2.373521%201.5237218&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 179. [AT2026akyy](https://www.wis-tns.org/object/2026akyy) near Fornax B

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Fornax B as this object's host. The 1.33349° (80.01′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T07:05:16Z · 4 days · 22.54 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Fornax B** · `NGC1317` |
| Catalog display name | Fornax B |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 10.9 · 3.1′ × 2.58′ |
| Distance | — |
| Separation | 1.33349° · 80.01′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akyy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=50.118755%20-35.849851&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 180. [AT2026akyz](https://www.wis-tns.org/object/2026akyz) near NGC1350

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1350 as this object's host. The 1.31383° (78.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T07:05:16Z · 4 days · 20.96 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1350** · `NGC1350` |
| Catalog display name | NGC1350 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 10.3 · 5.18′ × 2.6′ |
| Distance | 18,500 kpc |
| Separation | 1.31383° · 78.83′ |
| Catalog description | NGC 1350 is a spiral galaxy located 87 million light years away in the southern constellation Fornax. It was discovered by Scottish astronomer James Dunlop on 24 November 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akyz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.237073%20-33.126169&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 181. [AT2026akzq](https://www.wis-tns.org/object/2026akzq) near NGC524

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC524 as this object's host. The 1.87548° (112.53′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T05:18:59Z · 6 days · 20.21 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC524** · `NGC524` |
| Catalog display name | NGC524 |
| Type / constellation | Galaxy · Pisces |
| Catalog magnitude / angular size | 10.3 · 3.37′ × 3.35′ |
| Distance | — |
| Separation | 1.87548° · 112.53′ |
| Catalog description | NGC 524 is a lenticular galaxy in the constellation Pisces. It is at a distance of about 90 million light-years away from Earth. In the central bulge of the galaxy is visible gas forming a spiral structure. It is the largest galaxy in the small NGC 524 group of galaxies, which is associated with NGC 488 and its group. It was discovered by William Herschel on 4 September 1786. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akzq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=19.46255%208.7712131&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 182. [AT2026akzs](https://www.wis-tns.org/object/2026akzs) near NGC524

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC524 as this object's host. The 1.74680° (104.81′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T05:18:59Z · 6 days · 19.82 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC524** · `NGC524` |
| Catalog display name | NGC524 |
| Type / constellation | Galaxy · Pisces |
| Catalog magnitude / angular size | 10.3 · 3.37′ × 3.35′ |
| Distance | — |
| Separation | 1.74680° · 104.81′ |
| Catalog description | NGC 524 is a lenticular galaxy in the constellation Pisces. It is at a distance of about 90 million light-years away from Earth. In the central bulge of the galaxy is visible gas forming a spiral structure. It is the largest galaxy in the small NGC 524 group of galaxies, which is associated with NGC 488 and its group. It was discovered by William Herschel on 4 September 1786. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akzs) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=19.4503739%209.8404711&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 183. [AT2026alad](https://www.wis-tns.org/object/2026alad) near NGC908

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC908 as this object's host. The 1.09928° (65.96′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T05:33:05Z · 5 days · 19.63 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC908** · `NGC908` |
| Catalog display name | NGC908 |
| Type / constellation | Galaxy · Cetus |
| Catalog magnitude / angular size | 10.3 · 6.14′ × 2.82′ |
| Distance | — |
| Separation | 1.09928° · 65.96′ |
| Catalog description | NGC 908 is an unbarred spiral galaxy in the constellation Cetus. It was discovered on 20 September 1786 by William Herschel. This galaxy is 56 million light years away from Earth. It is the main galaxy in the NGC 908 group, which also includes NGC 899, NGC 907, and IC 223. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alad) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.8388912%20-20.1366623&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 184. [AT2026alao](https://www.wis-tns.org/object/2026alao) near IC 74

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 74 as this object's host. The 1.58310° (94.99′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T13:50:52Z · 5 days · 20.58 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 74** · `IC 74` |
| Catalog display name | IC 10 |
| Type / constellation | Galaxy · Psc |
| Catalog magnitude / angular size | — · 0.57′ × 0.46′ |
| Distance | 2.5 ly |
| Separation | 1.58310° · 94.99′ |
| Catalog description | IC 10 is an irregular galaxy in the constellation Cassiopeia. It was discovered by American astronomer Lewis Swift on 8 October 1887. In 1935 Nicholas Mayall became the first to suggest that the object is extragalactic. Edwin Hubble suspected it might belong to the Local Group of galaxies, but its status remained uncertain for decades. The radial velocity of IC 10 was measured in 1962, and it was found to be approaching the Milky Way at approximately 350 km/s, strengthening the evidence for its membership in the Local Group. Its membership in the group was finally confirmed in 1996 by direct measurements of its distance based on observations of Cepheids; most estimates place the galaxy 2–3 million light years from Earth, with some estimates ranging from 1.5–4.5 million light years. Despite its closeness, the galaxy is rather difficult to study because it lies near the plane of the Milky Way and is therefore  heavily obscured by interstellar matter. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 74 has the different designation IC 10 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alao) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=17.020625%205.580008&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 185. [AT2026alaw](https://www.wis-tns.org/object/2026alaw) near IC 3

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 3 as this object's host. The 1.80275° (108.17′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T15:08:38Z · 6 days · 20 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 3** · `IC 3` |
| Catalog display name | IC 342 |
| Type / constellation | Spiral galaxy · Psc |
| Catalog magnitude / angular size | — · 0.93′ × 0.67′ |
| Distance | 10.7 ly |
| Separation | 1.80275° · 108.17′ |
| Catalog description | IC 342 is an intermediate spiral galaxy in the constellation Camelopardalis, located relatively close to the Milky Way. Despite its size and actual brightness, its location behind dusty areas near the galactic equator makes it difficult to observe, leading to the nickname "The Hidden Galaxy", though it can readily be detected even with binoculars. If the galaxy were not obscured, it would be visible by naked eye. The dust makes it difficult to determine its precise distance; modern estimates range from about 7 million light-years (Mly) to about 11 Mly. The galaxy was discovered by William Frederick Denning in 1892. It is one of the brightest in the IC 342/Maffei Group, one of the closest galaxy groups to the Local Group. Edwin Hubble first thought it to be in the Local Group, but it was later determined not to be a member. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 3 has the different designation IC 342 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alaw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=4.215917%201.767939&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 186. [AT2026albc](https://www.wis-tns.org/object/2026albc) near IC1728

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1728 as this object's host. The 1.62825° (97.69′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T10:34:09Z · 3 days · 19.56 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1728** · `IC1728` |
| Catalog display name | IC1728 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 13.3 · 1.29′ × 0.8′ |
| Distance | 102,000 kpc |
| Separation | 1.62825° · 97.69′ |
| Catalog description | faint, small in angular size, extended 160deg , much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026albc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=25.304173%20-34.512309&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 187. [AT2026alcp](https://www.wis-tns.org/object/2026alcp) near NGC3646

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3646 as this object's host. The 1.81369° (108.82′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T12:29:28Z · 6 days · 19.93 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3646** · `NGC3646` |
| Catalog display name | NGC3646 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | 11.2 · 3.09′ × 1.48′ |
| Distance | — |
| Separation | 1.81369° · 108.82′ |
| Catalog description | NGC 3646 is a galaxy in the Leo constellation that has variously been described as "a strange spiral galaxy" of morphological classification Sc or SAa, or as "a ring-shaped galaxy". It was discovered by German-British astronomer William Herschel on 15 February 1784. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alcp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=168.582991%2020.714468&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 188. [AT2026alcq](https://www.wis-tns.org/object/2026alcq) near NGC1269

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1269 as this object's host. The 1.08489° (65.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T11:30:27Z · 3 days · 20.26 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1269** · `NGC1269` |
| Catalog display name | NGC1269 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 8.7 · 11.17′ × 9.93′ |
| Distance | 832 kpc |
| Separation | 1.08489° · 65.09′ |
| Catalog description | NGC 1291, also known as NGC 1269, is a ring galaxy with an unusual inner bar and outer ring structure located about 33 million light-years away in the constellation Eridanus. It was discovered by James Dunlop in 1826 and subsequently entered into the New General Catalogue as NGC 1291 by Johan Ludvig Emil Dreyer. John Herschel then observed the same object in 1836 and entered it into the catalog as NGC 1269 without realizing that it was a duplicate. This galaxy was cited as an example of a "transitional galaxy" by NASA's Galaxy Evolution Explorer team in 2007. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alcq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=50.682755%20-41.477276&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 189. [AT2026alcr](https://www.wis-tns.org/object/2026alcr) near IC1720

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1720 as this object's host. The 1.15537° (69.32′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T10:30:14Z · 3 days · 20.07 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1720** · `IC1720` |
| Catalog display name | IC1720 |
| Type / constellation | Galaxy · Sculptor |
| Catalog magnitude / angular size | 13.8 · 1.21′ × 0.91′ |
| Distance | 80,850 kpc |
| Separation | 1.15537° · 69.32′ |
| Catalog description | extremely, excessively faint, extremely, excessively small in angular size, round, bright, a single star preceding (westward) / pretty (adv., before F. B. L, S) |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alcr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=25.786211%20-29.894774&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 190. [AT2026alcs](https://www.wis-tns.org/object/2026alcs) near Darth Vader's Galaxy

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Darth Vader's Galaxy as this object's host. The 1.72216° (103.33′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T11:25:34Z · 3 days · 19.77 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4838....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4838....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Darth Vader's Galaxy** · `NGC936` |
| Catalog display name | Darth Vader's Galaxy |
| Type / constellation | Galaxy · Cetus |
| Catalog magnitude / angular size | 10.2 · 4.44′ × 3.18′ |
| Distance | 18,650 kpc |
| Separation | 1.72216° · 103.33′ |
| Catalog description | NGC 936 is a barred lenticular galaxy in the constellation Cetus. It is at a distance of about 60 million light-years away from Earth. Its nucleus and prominent bar have high surface brightness. Because of the shape of the prominent bar, the nucleus and the ring of stars at the end of the barrel, the galaxy has been compared with the shape of a TIE fighter, from the Star Wars universe, and thus NGC 936 has been named Darth Vader's Galaxy or Darth Vader's Starfighter. By measuring the radial velocity of the disc, Kormendy found in 1986 that the disc is stable, which is the reason why it is so smooth. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alcs) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=36.7872688%20-2.874467&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 191. [AT2026alcy](https://www.wis-tns.org/object/2026alcy) near IC 173

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 173 as this object's host. The 1.66272° (99.76′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T05:35:48Z · 5 days · 19.68 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 173** · `IC 173` |
| Catalog display name | IC 3418 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 0.92′ × 0.72′ |
| Distance | — |
| Separation | 1.66272° · 99.76′ |
| Catalog description | IC 3418 is a galaxy in the constellation Virgo. It is most well noted for its tidal tail, which formed after the galaxy collided with the Virgo Cluster some 54 million light years from Earth. The galaxy is home to many starburst regions. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 173 has the different designation IC 3418 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alcy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=30.52719%200.6553869&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 192. [AT2026aleg](https://www.wis-tns.org/object/2026aleg) near IC522

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC522 as this object's host. The 1.68473° (101.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T19:19:12Z · 6 days · 20.36 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC522** · `IC522` |
| Catalog display name | IC522 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 13.9 · 1.24′ × 1.02′ |
| Distance | — |
| Separation | 1.68473° · 101.08′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, brighter middle, or in the middle (2 extremely, excessively faint stars (pl.) inv?) |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aleg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=134.810417%2055.611103&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 193. [AT2026alen](https://www.wis-tns.org/object/2026alen) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.39845° (83.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T03:36:28Z · 3 days · 23.36 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2000** · `IC2000` |
| Catalog display name | IC2000 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 12.4 · 4.88′ × 0.85′ |
| Distance | 18,700 kpc |
| Separation | 1.39845° · 83.91′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alen) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.3679428%20-48.6171397&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 194. [AT2026alfe](https://www.wis-tns.org/object/2026alfe) near IC127

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC127 as this object's host. The 1.54341° (92.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T10:37:55Z · 3 days · 19.92 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4857....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4857....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC127** · `IC127` |
| Catalog display name | IC127 |
| Type / constellation | Galaxy · Cetus |
| Catalog magnitude / angular size | 9.2 · 1.69′ × 0.45′ |
| Distance | 39,100 kpc |
| Separation | 1.54341° · 92.60′ |
| Catalog description | faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, diffused, a single star 11.5 close |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alfe) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=21.39143%20-8.1156533&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 195. [AT2026alfh](https://www.wis-tns.org/object/2026alfh) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.52985° (91.79′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T11:13:09Z · 3 days · 20.16 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2207 / IC 2163** · `IC 2992` |
| Catalog display name | NGC 2207 / IC 2163 |
| Type / constellation | Galaxy · UMa |
| Catalog magnitude / angular size | — · 0.63′ × 0.52′ |
| Distance | 81 ly |
| Separation | 1.52985° · 91.79′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alfh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=180.0745616%2029.7638657&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 196. [AT2026alfn](https://www.wis-tns.org/object/2026alfn) near NGC772

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC772 as this object's host. The 1.64136° (98.48′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T07:40:46Z · 5 days · 19.94 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC772** · `NGC772` |
| Catalog display name | NGC772 |
| Type / constellation | Galaxy · Aries |
| Catalog magnitude / angular size | 10.3 · 4.57′ × 2.52′ |
| Distance | — |
| Separation | 1.64136° · 98.48′ |
| Catalog description | NGC 772 is a large unbarred spiral galaxy approximately 106 million light-years away in the constellation Aries. It was discovered by German-British astronomer William Herschel on 29 November 1785. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alfn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=28.2789393%2018.2751032&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 197. [AT2026alhh](https://www.wis-tns.org/object/2026alhh) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.61013° (96.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:51:27Z · 1 days · 23.16 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2000** · `IC2000` |
| Catalog display name | IC2000 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 12.4 · 4.88′ × 0.85′ |
| Distance | 18,700 kpc |
| Separation | 1.61013° · 96.61′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alhh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.7181163%20-49.0200403&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 198. [AT2026alhu](https://www.wis-tns.org/object/2026alhu) near Caldwell 70 (C70)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Caldwell 70 (C70) as this object's host. The 1.18642° (71.19′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T10:08:48Z · 1 days · 19.72 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Caldwell 70 (C70)** · `C70` |
| Catalog display name | Caldwell 70 (C70) |
| Type / constellation | Galaxy · Sculptor |
| Catalog magnitude / angular size | 8.1 · 20′ × 13′ |
| Distance | 4,080 kpc |
| Separation | 1.18642° · 71.19′ |
| Catalog description | NGC 300 (also known as Caldwell 70 or the Sculptor Pinwheel Galaxy) is a spiral galaxy in the constellation Sculptor. It was discovered on 5 August 1826 by Scottish astronomer James Dunlop. It is one of the closest galaxies to the Local Group, and it most likely lies between the latter and the Sculptor Group. It is the brightest of the five main spirals in the direction of the Sculptor Group. It is inclined at an angle of 42° when viewed from Earth and shares many characteristics of the Triangulum Galaxy. It is about 94,000 light-years in diameter, somewhat smaller than the Milky Way, and has an estimated mass of (2.9 ± 0.2) × 1010 M☉. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alhu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=14.297061%20-36.590503&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 199. [AT2026alik](https://www.wis-tns.org/object/2026alik) near IC5201

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5201 as this object's host. The 1.03588° (62.15′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T10:35:39Z · 1 days · 20.42 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5201** · `IC5201` |
| Catalog display name | IC5201 |
| Type / constellation | Galaxy · Grus |
| Catalog magnitude / angular size | 11.4 · 6.7′ × 2.86′ |
| Distance | — |
| Separation | 1.03588° · 62.15′ |
| Catalog description | IC 5201 is a barred spiral galaxy located in the constellation Grus. It is located at a distance of about 35 million light years from Earth, which, given its apparent dimensions, means that IC 5201 is about 90,000 light years across. It was discovered by Joseph Lunt in 1900. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alik) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=335.220837%20-45.000046&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 200. [AT2026alja](https://www.wis-tns.org/object/2026alja) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.67363° (100.42′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T03:36:28Z · 3 days · 24.11 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1527** · `NGC1527` |
| Catalog display name | NGC1527 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 10.8 · 4.58′ × 1.79′ |
| Distance | 17,500 kpc |
| Separation | 1.67363° · 100.42′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alja) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.7740967%20-48.5288069&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 201. [AT2026aljh](https://www.wis-tns.org/object/2026aljh) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.36202° (81.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:54:43Z · 1 days · 23.29 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2000** · `IC2000` |
| Catalog display name | IC2000 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 12.4 · 4.88′ × 0.85′ |
| Distance | 18,700 kpc |
| Separation | 1.36202° · 81.72′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aljh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.3389099%20-49.0147673&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 202. [AT2026aljs](https://www.wis-tns.org/object/2026aljs) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.14153° (68.49′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:54:43Z · 1 days · 23.25 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2000** · `IC2000` |
| Catalog display name | IC2000 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 12.4 · 4.88′ × 0.85′ |
| Distance | 18,700 kpc |
| Separation | 1.14153° · 68.49′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aljs) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.7944656%20-48.3119364&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 203. [AT2026alkc](https://www.wis-tns.org/object/2026alkc) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.61024° (96.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T07:01:44Z · 1 days · 22.5 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1425** · `NGC1425` |
| Catalog display name | NGC1425 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 10.7 · 4.91′ × 2.15′ |
| Distance | — |
| Separation | 1.61024° · 96.61′ |
| Catalog description | NGC 1425, also known as IC 1988, is a spiral galaxy around 71 million light-years away in the constellation Fornax. It was discovered by William Herschel on Oct 9, 1790, and it belongs to the Fornax cluster. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alkc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.099058%20-30.911121&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 204. [AT2026alkd](https://www.wis-tns.org/object/2026alkd) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 1.48415° (89.05′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T07:01:44Z · 1 days · 23.15 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1340** · `NGC1340` |
| Catalog display name | NGC1340 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 10.4 · 5.12′ × 3.12′ |
| Distance | 18,600 kpc |
| Separation | 1.48415° · 89.05′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alkd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.798776%20-30.896982&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 205. [AT2026alke](https://www.wis-tns.org/object/2026alke) near IC1993

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1993 as this object's host. The 1.35086° (81.05′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T07:01:44Z · 1 days · 22.48 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1993** · `IC1993` |
| Catalog display name | IC1993 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 11.9 · 2.81′ × 2.48′ |
| Distance | — |
| Separation | 1.35086° · 81.05′ |
| Catalog description | IC 1993 is an unbarred spiral galaxy in the constellation Fornax. It was discovered by Lewis Swift on November 19, 1897. At a distance of about 50 million light-years, and redshift of 1057 km/s, it is one of the closest to us of the 200 galaxies in the Fornax Cluster. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alke) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=57.818144%20-34.743807&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 206. [AT2026alkf](https://www.wis-tns.org/object/2026alkf) near IC1993

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1993 as this object's host. The 1.16794° (70.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T07:01:44Z · 1 days · 22.85 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1993** · `IC1993` |
| Catalog display name | IC1993 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 11.9 · 2.81′ × 2.48′ |
| Distance | — |
| Separation | 1.16794° · 70.08′ |
| Catalog description | IC 1993 is an unbarred spiral galaxy in the constellation Fornax. It was discovered by Lewis Swift on November 19, 1897. At a distance of about 50 million light-years, and redshift of 1057 km/s, it is one of the closest to us of the 200 galaxies in the Fornax Cluster. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alkf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=57.861799%20-34.445618&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 207. [AT2026alki](https://www.wis-tns.org/object/2026alki) near IC213

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC213 as this object's host. The 1.63388° (98.03′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T06:37:36Z · 3 days · 20.87 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC213** · `IC213` |
| Catalog display name | IC213 |
| Type / constellation | Galaxy · Aries |
| Catalog magnitude / angular size | 13.2 · 1.43′ × 1.01′ |
| Distance | 134,000 kpc |
| Separation | 1.63388° · 98.03′ |
| Catalog description | faint, small in angular size, gradually brighter middle, or in the middle, a single star 13.5 close |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alki) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.216459%2016.3523329&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 208. [AT2026alkt](https://www.wis-tns.org/object/2026alkt) near IC346

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC346 as this object's host. The 1.91051° (114.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T11:21:40Z · 3 days · 20.11 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC346** · `IC346` |
| Catalog display name | IC346 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 12.6 · 1.95′ × 1.47′ |
| Distance | — |
| Separation | 1.91051° · 114.63′ |
| Catalog description | extremely, excessively faint, preceding (westward) / pretty (adv., before F. B. L, S) large, extended 80deg , diffused |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alkt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=55.893903%20-16.407733&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 209. [AT2026allr](https://www.wis-tns.org/object/2026allr) near NGC772

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC772 as this object's host. The 1.18474° (71.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T21:30:36Z · 3 days · 19.69 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC772** · `NGC772` |
| Catalog display name | NGC772 |
| Type / constellation | Galaxy · Aries |
| Catalog magnitude / angular size | 10.3 · 4.57′ × 2.52′ |
| Distance | — |
| Separation | 1.18474° · 71.08′ |
| Catalog description | NGC 772 is a large unbarred spiral galaxy approximately 106 million light-years away in the constellation Aries. It was discovered by German-British astronomer William Herschel on 29 November 1785. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026allr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=30.6934%2018.151641&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 210. [AT2026allz](https://www.wis-tns.org/object/2026allz) near NGC7332

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7332 as this object's host. The 1.92112° (115.27′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T06:16:41Z · 1 days · 21.66 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7332** · `NGC7332` |
| Catalog display name | NGC7332 |
| Type / constellation | Galaxy · Pegasus |
| Catalog magnitude / angular size | 11.1 · 2.95′ × 0.71′ |
| Distance | 11,150 kpc |
| Separation | 1.92112° · 115.27′ |
| Catalog description | NGC 7332 is an edge-on peculiar lenticular galaxy located about 67 million light-years away in the constellation Pegasus. It possesses a -shaped bulge, associated with stellar bar. It was discovered on September 19, 1784 by the astronomer William Herschel. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026allz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=340.6334299%2025.3241916&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 211. [AT2026almu](https://www.wis-tns.org/object/2026almu) near IC 1481

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1481 as this object's host. The 1.37638° (82.58′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T12:02:52Z · 5 days · 22.3 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1481** · `IC 1481` |
| Catalog display name | IC 1481 |
| Type / constellation | Galaxy · Psc |
| Catalog magnitude / angular size | — · 0.73′ × 0.65′ |
| Distance | 289 ly |
| Separation | 1.37638° · 82.58′ |
| Catalog description | IC 1481 is a spiral galaxy located in the Pisces constellation. It is located 289 million light years from Earth and was discovered by Austrian astronomer, Rudolf Spitaler on October 6, 1891. The galaxy has an approximate diameter of 65,000 light years with a surface brightness of 12.8 square arcmin. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026almu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=351.238292%205.891336&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 212. [AT2026alnf](https://www.wis-tns.org/object/2026alnf) near IC 3

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 3 as this object's host. The 1.42177° (85.31′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T12:30:14Z · 5 days · 21.74 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 3** · `IC 3` |
| Catalog display name | IC 342 |
| Type / constellation | Spiral galaxy · Psc |
| Catalog magnitude / angular size | — · 0.93′ × 0.67′ |
| Distance | 10.7 ly |
| Separation | 1.42177° · 85.31′ |
| Catalog description | IC 342 is an intermediate spiral galaxy in the constellation Camelopardalis, located relatively close to the Milky Way. Despite its size and actual brightness, its location behind dusty areas near the galactic equator makes it difficult to observe, leading to the nickname "The Hidden Galaxy", though it can readily be detected even with binoculars. If the galaxy were not obscured, it would be visible by naked eye. The dust makes it difficult to determine its precise distance; modern estimates range from about 7 million light-years (Mly) to about 11 Mly. The galaxy was discovered by William Frederick Denning in 1892. It is one of the brightest in the IC 342/Maffei Group, one of the closest galaxy groups to the Local Group. Edwin Hubble first thought it to be in the Local Group, but it was later determined not to be a member. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 3 has the different designation IC 342 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alnf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=4.306458%20-0.200306&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 213. [AT2026alng](https://www.wis-tns.org/object/2026alng) near IC 3

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 3 as this object's host. The 1.65745° (99.45′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T12:31:40Z · 5 days · 21.84 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 3** · `IC 3` |
| Catalog display name | IC 342 |
| Type / constellation | Spiral galaxy · Psc |
| Catalog magnitude / angular size | — · 0.93′ × 0.67′ |
| Distance | 10.7 ly |
| Separation | 1.65745° · 99.45′ |
| Catalog description | IC 342 is an intermediate spiral galaxy in the constellation Camelopardalis, located relatively close to the Milky Way. Despite its size and actual brightness, its location behind dusty areas near the galactic equator makes it difficult to observe, leading to the nickname "The Hidden Galaxy", though it can readily be detected even with binoculars. If the galaxy were not obscured, it would be visible by naked eye. The dust makes it difficult to determine its precise distance; modern estimates range from about 7 million light-years (Mly) to about 11 Mly. The galaxy was discovered by William Frederick Denning in 1892. It is one of the brightest in the IC 342/Maffei Group, one of the closest galaxy groups to the Local Group. Edwin Hubble first thought it to be in the Local Group, but it was later determined not to be a member. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 3 has the different designation IC 342 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alng) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=4.149%201.632622&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 214. [AT2026alnk](https://www.wis-tns.org/object/2026alnk) near IC 3

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 3 as this object's host. The 1.23130° (73.88′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T13:40:48Z · 5 days · 21.76 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 3** · `IC 3` |
| Catalog display name | IC 342 |
| Type / constellation | Spiral galaxy · Psc |
| Catalog magnitude / angular size | — · 0.93′ × 0.67′ |
| Distance | 10.7 ly |
| Separation | 1.23130° · 73.88′ |
| Catalog description | IC 342 is an intermediate spiral galaxy in the constellation Camelopardalis, located relatively close to the Milky Way. Despite its size and actual brightness, its location behind dusty areas near the galactic equator makes it difficult to observe, leading to the nickname "The Hidden Galaxy", though it can readily be detected even with binoculars. If the galaxy were not obscured, it would be visible by naked eye. The dust makes it difficult to determine its precise distance; modern estimates range from about 7 million light-years (Mly) to about 11 Mly. The galaxy was discovered by William Frederick Denning in 1892. It is one of the brightest in the IC 342/Maffei Group, one of the closest galaxy groups to the Local Group. Edwin Hubble first thought it to be in the Local Group, but it was later determined not to be a member. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 3 has the different designation IC 342 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alnk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=4.037375%201.115119&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 215. [AT2026alnl](https://www.wis-tns.org/object/2026alnl) near IC 74

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 74 as this object's host. The 1.45536° (87.32′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T13:49:26Z · 5 days · 22.05 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 74** · `IC 74` |
| Catalog display name | IC 10 |
| Type / constellation | Galaxy · Psc |
| Catalog magnitude / angular size | — · 0.57′ × 0.46′ |
| Distance | 2.5 ly |
| Separation | 1.45536° · 87.32′ |
| Catalog description | IC 10 is an irregular galaxy in the constellation Cassiopeia. It was discovered by American astronomer Lewis Swift on 8 October 1887. In 1935 Nicholas Mayall became the first to suggest that the object is extragalactic. Edwin Hubble suspected it might belong to the Local Group of galaxies, but its status remained uncertain for decades. The radial velocity of IC 10 was measured in 1962, and it was found to be approaching the Milky Way at approximately 350 km/s, strengthening the evidence for its membership in the Local Group. Its membership in the group was finally confirmed in 1996 by direct measurements of its distance based on observations of Cepheids; most estimates place the galaxy 2–3 million light years from Earth, with some estimates ranging from 1.5–4.5 million light years. Despite its closeness, the galaxy is rather difficult to study because it lies near the plane of the Milky Way and is therefore  heavily obscured by interstellar matter. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 74 has the different designation IC 10 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alnl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=15.4345%205.10295&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 216. [AT2026alnp](https://www.wis-tns.org/object/2026alnp) near IC 1776

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1776 as this object's host. The 1.03244° (61.95′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T14:21:07Z · 5 days · 22.27 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1776** · `IC 1776` |
| Catalog display name | IC 2574 |
| Type / constellation | Galaxy · Psc |
| Catalog magnitude / angular size | — · 1.26′ × 1′ |
| Distance | — |
| Separation | 1.03244° · 61.95′ |
| Catalog description | IC 2574, also known as Coddington's Nebula, is a dwarf spiral galaxy discovered by American astronomer Edwin Foster Coddington in 1898. Located in Ursa Major, a constellation in the northern sky, it is an outlying member of the M81 Group. It is believed that 90% of its mass is in the form of dark matter. IC 2574 does not show evidence of interaction with other galaxies. It is currently forming stars; a UV analysis showed clumps of star formation 85 to 500 light-years in size. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1776 has the different designation IC 2574 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alnp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=30.665958%205.300064&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 217. [AT2026alnq](https://www.wis-tns.org/object/2026alnq) near IC 197

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 197 as this object's host. The 1.55761° (93.46′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T17:25:26Z · 5 days · 21.94 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 197** · `IC 197` |
| Catalog display name | IC 1101 |
| Type / constellation | Galaxy · Psc |
| Catalog magnitude / angular size | — · 1.01′ × 0.53′ |
| Distance | — |
| Separation | 1.55761° · 93.46′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 197 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alnq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=30.811667%204.330431&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 218. [AT2026alom](https://www.wis-tns.org/object/2026alom) near NGC1365

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1365 as this object's host. The 1.11462° (66.88′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T07:02:14Z · 0 days · 22.08 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1365** · `NGC1365` |
| Catalog display name | NGC1365 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 10.1 · 12.02′ × 6.14′ |
| Distance | — |
| Separation | 1.11462° · 66.88′ |
| Catalog description | NGC 1365, also known as the Fornax Propeller Galaxy or the Great Barred Spiral Galaxy, is a double-barred spiral galaxy about 56 million light-years away in the constellation Fornax. It was discovered by Scottish astronomer James Dunlop on 2 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alom) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.023762%20-36.063282&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 219. [AT2026alpd](https://www.wis-tns.org/object/2026alpd) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 1.10699° (66.42′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T07:02:14Z · 0 days · 24 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1340** · `NGC1340` |
| Catalog display name | NGC1340 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 10.4 · 5.12′ × 3.12′ |
| Distance | 18,600 kpc |
| Separation | 1.10699° · 66.42′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alpd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=51.137204%20-31.829533&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 220. [AT2026alph](https://www.wis-tns.org/object/2026alph) near IC1993

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1993 as this object's host. The 1.07151° (64.29′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T07:02:14Z · 0 days · 23.33 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1993** · `IC1993` |
| Catalog display name | IC1993 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 11.9 · 2.81′ × 2.48′ |
| Distance | — |
| Separation | 1.07151° · 64.29′ |
| Catalog description | IC 1993 is an unbarred spiral galaxy in the constellation Fornax. It was discovered by Lewis Swift on November 19, 1897. At a distance of about 50 million light-years, and redshift of 1057 km/s, it is one of the closest to us of the 200 galaxies in the Fornax Cluster. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alph) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=55.580888%20-33.296945&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 221. [AT2026alpj](https://www.wis-tns.org/object/2026alpj) near Fornax A

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Fornax A as this object's host. The 1.58411° (95.05′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T07:02:14Z · 0 days · 23.43 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Fornax A** · `NGC1316` |
| Catalog display name | Fornax A |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 8.2 · 13.46′ × 7.71′ |
| Distance | — |
| Separation | 1.58411° · 95.05′ |
| Catalog description | NGC 1316 is a lenticular galaxy about 60 million light-years away in the constellation Fornax. It is a radio galaxy and at 1400 MHz the fourth-brightest radio source in the sky. It was discovered by Scottish astronomer James Dunlop on 2 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alpj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=50.458071%20-35.477378&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 222. [AT2026alpo](https://www.wis-tns.org/object/2026alpo) near IC 1906

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1906 as this object's host. The 1.65378° (99.23′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T07:02:14Z · 0 days · 22.6 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1906** · `IC 1906` |
| Catalog display name | IC 1613 |
| Type / constellation | Galaxy · For |
| Catalog magnitude / angular size | — · 1.21′ × 0.51′ |
| Distance | — |
| Separation | 1.65378° · 99.23′ |
| Catalog description | IC 1613 is an irregular dwarf galaxy located on the outskirts of the Local group around 730 kiloparsecs from Earth in the constellation of Cetus near the star 26 Ceti. It has a low mass with its mass only being around 10^8 solar masses. It has played an important role in the calibration of the Cepheid variable period-luminosity relation for estimating distances. Other than the Magellanic Clouds, it is one of the few Local Group dwarf irregular galaxy where RR Lyrae-type variables have been observed; this factor, along with an unusually low abundance of interstellar dust both within IC 1613 and along the line of sight enable especially accurate distance estimates. IC 1613 was discovered in 1906 by Max Wolf, and is approaching Earth at 234 km/s. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1906 has the different designation IC 1613 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alpo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=50.831034%20-35.087366&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 223. [AT2026alps](https://www.wis-tns.org/object/2026alps) near NGC1427

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1427 as this object's host. The 1.74327° (104.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T07:02:14Z · 0 days · 20.53 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1427** · `NGC1427` |
| Catalog display name | NGC1427 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 10.9 · 4.33′ × 2.87′ |
| Distance | — |
| Separation | 1.74327° · 104.60′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alps) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=55.730174%20-37.258001&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 224. [AT2026ajqx](https://www.wis-tns.org/object/2026ajqx) near NGC1365

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1365 as this object's host. The 0.95976° (57.59′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-14T13:22:42Z · 18 days · 22.19 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4640....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4640....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1365** · `NGC1365` |
| Catalog display name | NGC1365 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 10.1 · 12.02′ × 6.14′ |
| Distance | — |
| Separation | 0.95976° · 57.59′ |
| Catalog description | NGC 1365, also known as the Fornax Propeller Galaxy or the Great Barred Spiral Galaxy, is a double-barred spiral galaxy about 56 million light-years away in the constellation Fornax. It was discovered by Scottish astronomer James Dunlop on 2 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ajqx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.112256%20-36.910813&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 225. [AT2026akbv](https://www.wis-tns.org/object/2026akbv) near NGC 3686

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 3686 as this object's host. The 0.69980° (41.99′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T05:07:48Z · 15 days · 19.99 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4670....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4670....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 3686** · `NGC 3686` |
| Catalog display name | NGC 3686 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | 11.43 · 2.88′ × 2.18′ |
| Distance | — |
| Separation | 0.69980° · 41.99′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akbv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=172.3580875%2016.6545296&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 226. [AT2026akfq](https://www.wis-tns.org/object/2026akfq) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 0.70604° (42.36′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-16T09:02:43Z · 16 days · 20.65 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4706....1C](https://ui.adsabs.harvard.edu/abs/2026TNSTR4706....1C/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2207 / IC 2163** · `IC 207` |
| Catalog display name | NGC 2207 / IC 2163 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 1.81′ × 0.45′ |
| Distance | 81 ly |
| Separation | 0.70604° · 42.36′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akfq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=32.5081558%20-7.6220205&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 227. [AT2026aksb](https://www.wis-tns.org/object/2026aksb) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 0.44777° (26.87′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T05:32:00Z · 14 days · 19.75 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2207 / IC 2163** · `IC 207` |
| Catalog display name | NGC 2207 / IC 2163 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 1.81′ × 0.45′ |
| Distance | 81 ly |
| Separation | 0.44777° · 26.87′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aksb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=32.1141094%20-6.5877796&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 228. [AT2026aksr](https://www.wis-tns.org/object/2026aksr) near IC 186 A

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 186 A as this object's host. The 0.90589° (54.35′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-07T16:35:02Z · 25 days · 22.42 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 186 A** · `IC 186 A` |
| Catalog display name | NGC 5746 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 1.21′ × 0.76′ |
| Distance | 99 ly |
| Separation | 0.90589° · 54.35′ |
| Catalog description | NGC 5746 is a barred spiral galaxy located in the eastern part of the constellation of Virgo. It was discovered on 24 February 1786 by German-British astronomer William Herschel. It is the lead member of the NGC 5746 Group of galaxies, itself one of the Virgo III Groups strung out to the east of the Virgo Supercluster of galaxies. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 186 A has the different designation NGC 5746 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aksr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=30.329208%20-0.676433&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 229. [AT2026akxi](https://www.wis-tns.org/object/2026akxi) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.78362° (47.02′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T05:26:14Z · 27 days · 24.05 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1527** · `NGC1527` |
| Catalog display name | NGC1527 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 10.8 · 4.58′ × 1.79′ |
| Distance | 17,500 kpc |
| Separation | 0.78362° · 47.02′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akxi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.700238%20-48.634078&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 230. [AT2026akya](https://www.wis-tns.org/object/2026akya) near IC 1746

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1746 as this object's host. The 0.38452° (23.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T17:02:24Z · 15 days · 22.6 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1746** · `IC 1746` |
| Catalog display name | NGC 502 |
| Type / constellation | Galaxy · Psc |
| Catalog magnitude / angular size | — · 1.58′ × 0.47′ |
| Distance | 113 ly |
| Separation | 0.38452° · 23.07′ |
| Catalog description | NGC 502, also occasionally referred to as PGC 5034 or UGC 922, is a lenticular galaxy in the constellation Pisces. It is located approximately 113 million light-years from the Solar System and was discovered on 25 September 1862 by German astronomer Heinrich Louis d'Arrest. When the Morphological Catalogue of Galaxies was published between 1962 and 1974, the identifications of NGC 502 and NGC 505 were reversed. In reality, NGC 502 is equal to MGC +01-04-041 and not MCG +01-04-043 as noted in the catalogue. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1746 has the different designation NGC 502 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akya) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=28.967583%204.683039&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 231. [AT2026akyn](https://www.wis-tns.org/object/2026akyn) near IC167

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC167 as this object's host. The 0.99624° (59.77′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-14T19:09:07Z · 18 days · 21.2 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC167** · `IC167` |
| Catalog display name | IC167 |
| Type / constellation | Galaxy · Aries |
| Catalog magnitude / angular size | 13.6 · 1.6′ × 0.94′ |
| Distance | 20,500 kpc |
| Separation | 0.99624° · 59.77′ |
| Catalog description | IC 167 is a barred spiral galaxy in the constellation of Aries. It was first reported by Bigourdan in 1891 and included in Dreyer's first Index Catalogue. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akyn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=28.094167%2022.866694&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 232. [AT2026akyq](https://www.wis-tns.org/object/2026akyq) near Andromeda Galaxy

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Andromeda Galaxy as this object's host. The 0.99530° (59.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-19T12:23:02Z · 13 days · 20.57 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Andromeda Galaxy** · `IC 5355` |
| Catalog display name | Andromeda Galaxy |
| Type / constellation | Galaxy · And |
| Catalog magnitude / angular size | — · 1.01′ × 0.76′ |
| Distance | — |
| Separation | 0.99530° · 59.72′ |
| Catalog description | The Andromeda Galaxy is a barred spiral galaxy and is the nearest major galaxy to the Milky Way. It was originally named the Andromeda Nebula and is cataloged as Messier 31, M31, and NGC 224. Andromeda has a D25 isophotal diameter of about 46.56 kiloparsecs (152,000 light-years) and is approximately 765 kpc (2.5 million light-years) from Earth. The galaxy's name stems from the area of Earth's sky in which it appears, the constellation of Andromeda, which itself is named after the princess who was the wife of Perseus in Greek mythology. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akyq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=357.952417%2033.060214&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 233. [AT2026akzw](https://www.wis-tns.org/object/2026akzw) near IC1447

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1447 as this object's host. The 0.90840° (54.50′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T05:08:33Z · 26 days · 21.28 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1447** · `IC1447` |
| Catalog display name | IC1447 |
| Type / constellation | Galaxy · Aquarius |
| Catalog magnitude / angular size | 13.7 · 1.48′ × 0.77′ |
| Distance | 50,300 kpc |
| Separation | 0.90840° · 54.50′ |
| Catalog description | most extremely faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, a single star 9.0 north 3' |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akzw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=337.1792464%20-4.2110124&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 234. [AT2026albb](https://www.wis-tns.org/object/2026albb) near IC 1738

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1738 as this object's host. The 0.29543° (17.73′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T10:53:06Z · 15 days · 19.73 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1738** · `IC 1738` |
| Catalog display name | NGC 681 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 0.93′ × 0.69′ |
| Distance | 66,500,000 ly |
| Separation | 0.29543° · 17.73′ |
| Catalog description | NGC 681 is an intermediate spiral galaxy in the constellation of Cetus, located approximately 66.5 million light-years from Earth. NGC 681 is an intermediate spiral galaxy in the constellation of Cetus, located approximately 66.5 million light-years from Earth. NGC 681 is a member of the MCG -02-05-053 group (also known as LGG 33), which contains four galaxies, including NGC 701 and IC 1738. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1738 has the different designation NGC 681 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026albb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=28.052107%20-9.922171&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 235. [AT2026albj](https://www.wis-tns.org/object/2026albj) near NGC1187

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1187 as this object's host. The 0.68647° (41.19′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T12:03:18Z · 15 days · 20.22 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1187** · `NGC1187` |
| Catalog display name | NGC1187 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 10.9 · 4.14′ × 3.02′ |
| Distance | — |
| Separation | 0.68647° · 41.19′ |
| Catalog description | NGC 1187 is a barred spiral galaxy located about 60 million light-years away in the constellation of Eridanus. It was discovered on December 9, 1784 by the astronomer William Herschel. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026albj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=46.397791%20-22.826877&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 236. [AT2026alcc](https://www.wis-tns.org/object/2026alcc) near IC707

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC707 as this object's host. The 0.39580° (23.75′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-10T12:26:15Z · 22 days · 20.71 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC707** · `IC707` |
| Catalog display name | IC707 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | 13.8 · 0.65′ × 0.52′ |
| Distance | — |
| Separation | 0.39580° · 23.75′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alcc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=173.1069434%2021.6339113&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 237. [AT2026aldt](https://www.wis-tns.org/object/2026aldt) near Surfboard Galaxy

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Surfboard Galaxy as this object's host. The 0.51248° (30.75′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-14T21:44:38Z · 18 days · 19.97 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Surfboard Galaxy** · `M108` |
| Catalog display name | Surfboard Galaxy |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 10 · 8′ × 1′ |
| Distance | 13,797.063 kpc |
| Separation | 0.51248° · 30.75′ |
| Catalog description | Messier 108 is a barred spiral galaxy about 46 million light-years away from Earth in the northern constellation Ursa Major. It was discovered by Pierre Méchain in 1781 or 1782. From the Earth, this galaxy is seen almost edge-on. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aldt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=167.472208%2055.208008&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 238. [AT2026aldw](https://www.wis-tns.org/object/2026aldw) near IC486

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC486 as this object's host. The 0.37861° (22.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-16T20:38:24Z · 16 days · 20.83 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC486** · `IC486` |
| Catalog display name | IC486 |
| Type / constellation | Galaxy · Gemini |
| Catalog magnitude / angular size | 13.2 · 0.87′ × 0.66′ |
| Distance | 119,000 kpc |
| Separation | 0.37861° · 22.72′ |
| Catalog description | faint, small in angular size, diffused, gradually brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aldw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=119.907167%2026.957933&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 239. [AT2026algq](https://www.wis-tns.org/object/2026algq) near IC1447

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1447 as this object's host. The 0.74147° (44.49′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T00:23:18Z · 17 days · 22.45 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1447** · `IC1447` |
| Catalog display name | IC1447 |
| Type / constellation | Galaxy · Aquarius |
| Catalog magnitude / angular size | 13.7 · 1.48′ × 0.77′ |
| Distance | 50,300 kpc |
| Separation | 0.74147° · 44.49′ |
| Catalog description | most extremely faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, a single star 9.0 north 3' |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026algq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=336.5070382%20-5.1637912&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 240. [AT2026alho](https://www.wis-tns.org/object/2026alho) near NGC 3561

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 3561 as this object's host. The 0.65149° (39.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T00:46:41Z · 17 days · 21.74 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 3561** · `IC 1433 NED02` |
| Catalog display name | NGC 3561 |
| Type / constellation | Galaxy · Aqr |
| Catalog magnitude / angular size | — · 0.18′ × 0.15′ |
| Distance | — |
| Separation | 0.65149° · 39.09′ |
| Catalog description | NGC 3561, also known as Arp 105, is a pair of interacting galaxies NGC 3561A and NGC 3561B within the galaxy cluster Abell 1185 in Ursa Major. It was discovered by British astronomer John Herschel on 30 March 1827. Its common name is "the Guitar" and contains a small tidal dwarf galaxy known as Ambartsumian's Knot that is believed to be the remnant of the extensive tidal tail pulled out of one of the galaxies. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alho) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=333.3109507%20-13.3616945&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 241. [AT2026alhv](https://www.wis-tns.org/object/2026alhv) near IC1447

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1447 as this object's host. The 0.46381° (27.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T00:23:18Z · 17 days · 22.43 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1447** · `IC1447` |
| Catalog display name | IC1447 |
| Type / constellation | Galaxy · Aquarius |
| Catalog magnitude / angular size | 13.7 · 1.48′ × 0.77′ |
| Distance | 50,300 kpc |
| Separation | 0.46381° · 27.83′ |
| Catalog description | most extremely faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, a single star 9.0 north 3' |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alhv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=337.1367771%20-5.5665655&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 242. [AT2026alka](https://www.wis-tns.org/object/2026alka) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.98558° (59.13′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T05:22:32Z · 26 days · 23.57 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2000** · `IC2000` |
| Catalog display name | IC2000 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 12.4 · 4.88′ × 0.85′ |
| Distance | 18,700 kpc |
| Separation | 0.98558° · 59.13′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alka) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.765108%20-48.742356&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 243. [AT2026alok](https://www.wis-tns.org/object/2026alok) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.82160° (49.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-14T05:04:03Z · 18 days · 22.15 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2000** · `IC2000` |
| Catalog display name | IC2000 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 12.4 · 4.88′ × 0.85′ |
| Distance | 18,700 kpc |
| Separation | 0.82160° · 49.30′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alok) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=56.5962372%20-49.5480753&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 244. [SN2026agub](https://www.wis-tns.org/object/2026agub) near Andromeda Galaxy

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Andromeda Galaxy as this object's host. The 0.34859° (20.92′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ib |
| Redshift | 0.042 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-25T09:54:09Z · 38 days · 19.46 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4280....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4280....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Andromeda Galaxy** · `IC 1732` |
| Catalog display name | Andromeda Galaxy |
| Type / constellation | Galaxy · And |
| Catalog magnitude / angular size | — · 1.32′ × 0.38′ |
| Distance | — |
| Separation | 0.34859° · 20.92′ |
| Catalog description | The Andromeda Galaxy is a barred spiral galaxy and is the nearest major galaxy to the Milky Way. It was originally named the Andromeda Nebula and is cataloged as Messier 31, M31, and NGC 224. Andromeda has a D25 isophotal diameter of about 46.56 kiloparsecs (152,000 light-years) and is approximately 765 kpc (2.5 million light-years) from Earth. The galaxy's name stems from the area of Earth's sky in which it appears, the constellation of Andromeda, which itself is named after the princess who was the wife of Perseus in Greek mythology. |

**Why it ranked:** confirmed high-interest transient class; older than 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026agub) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=28.0919572%2035.7899313&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 245. [SN2026aihw](https://www.wis-tns.org/object/2026aihw) near NGC305

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC305 as this object's host. The 1.54852° (92.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia-91T-like |
| Redshift | 0.0919 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T04:35:02Z · 27 days · 20.11 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4458....1H](https://ui.adsabs.harvard.edu/abs/2026TNSTR4458....1H/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC305** · `NGC305` |
| Catalog display name | NGC305 |
| Type / constellation | Nebula · Pisces |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.54852° · 92.91′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aihw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=13.9753571%2010.5202166&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 246. [SN2026ailw](https://www.wis-tns.org/object/2026ailw) near IC286

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC286 as this object's host. The 1.73940° (104.36′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.11 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-03T07:04:11Z · 29 days · 20.38 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4499....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4499....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC286** · `IC286` |
| Catalog display name | IC286 |
| Type / constellation | Nebula · Eridanus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.73940° · 104.36′ |
| Catalog description | very faint |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ailw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=44.4839222%20-6.8511357&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 247. [SN2026akcq](https://www.wis-tns.org/object/2026akcq) near IC2189

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2189 as this object's host. The 1.26362° (75.82′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.06 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T02:35:57Z · 17 days · 19.76 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4687....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4687....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2189** · `IC2189` |
| Catalog display name | IC2189 |
| Type / constellation | Nebula · Canis Minor |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.26362° · 75.82′ |
| Catalog description | planetary nebula stellar, pointlike |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akcq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=111.6370499%2010.0129703&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 248. [SN2026akvc](https://www.wis-tns.org/object/2026akvc) near NGC1458

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1458 as this object's host. The 1.32302° (79.38′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.1388 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T09:04:24Z · 14 days · 20.17 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4817....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4817....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1458** · `NGC1458` |
| Catalog display name | NGC1458 |
| Type / constellation | Nebula · Eridanus |
| Catalog magnitude / angular size | — · 2.2′ × 2.2′ |
| Distance | — |
| Separation | 1.32302° · 79.38′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akvc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=57.885614%20-18.1024527&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 249. [AT2026akvx](https://www.wis-tns.org/object/2026akvx) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 0.90997° (54.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:20:56Z · 5 days · 21.18 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Robin's Egg Nebula** · `NGC 1360` |
| Catalog display name | Robin's Egg Nebula |
| Type / constellation | Planetary nebula · For |
| Catalog magnitude / angular size | — · 6′ × 4.5′ |
| Distance | — |
| Separation | 0.90997° · 54.60′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akvx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.5558483%20-26.7464172&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 250. [AT2026akxu](https://www.wis-tns.org/object/2026akxu) near NGC2879

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2879 as this object's host. The 0.99250° (59.55′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T12:04:51Z · 6 days · 19.55 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2879** · `NGC2879` |
| Catalog display name | NGC2879 |
| Type / constellation | Nebula · Hydra |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.99250° · 59.55′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akxu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=142.3384911%20-11.4745455&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 251. [AT2026alcx](https://www.wis-tns.org/object/2026alcx) near NGC607

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC607 as this object's host. The 0.91133° (54.68′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T07:09:31Z · 5 days · 19.66 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC607** · `NGC607` |
| Catalog display name | NGC607 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.91133° · 54.68′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alcx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=23.1197709%20-8.2093651&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 252. [AT2026alep](https://www.wis-tns.org/object/2026alep) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 0.97786° (58.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T02:34:33Z · 2 days · 21.39 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC894** · `NGC894` |
| Catalog display name | NGC894 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.97786° · 58.67′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alep) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.9867986%20-4.7324956&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 253. [AT2026aljd](https://www.wis-tns.org/object/2026aljd) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 0.96464° (57.88′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T02:22:17Z · 3 days · 22.94 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4885....1F](https://ui.adsabs.harvard.edu/abs/2026TNSTR4885....1F/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC894** · `NGC894` |
| Catalog display name | NGC894 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.96464° · 57.88′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aljd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=36.0387272%20-6.2287074&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 254. [AT2026alkj](https://www.wis-tns.org/object/2026alkj) near IC1604

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1604 as this object's host. The 0.59068° (35.44′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T06:54:29Z · 4 days · 21.57 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1604** · `IC1604` |
| Catalog display name | IC1604 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.59068° · 35.44′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) faint, very small in angular size, a single star 7.5 north preceding, faint a single star near south preceding (= 333?) |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alkj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=13.7114906%20-16.5028726&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 255. [AT2026allx](https://www.wis-tns.org/object/2026allx) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 0.39881° (23.93′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T02:42:58Z · 4 days · 22.15 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC894** · `NGC894` |
| Catalog display name | NGC894 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.39881° · 23.93′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026allx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.2911556%20-5.1241719&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 256. [AT2026almn](https://www.wis-tns.org/object/2026almn) near IC518

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC518 as this object's host. The 0.97780° (58.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T03:01:44Z · 0 days · 19.67 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC518** · `IC518` |
| Catalog display name | IC518 |
| Type / constellation | Nebula · Hydra |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.97780° · 58.67′ |
| Catalog description | very faint (vS Cl?) |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026almn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=128.331981%201.382491&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 257. [AT2026alnd](https://www.wis-tns.org/object/2026alnd) near IC 1623

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1623 as this object's host. The 0.64437° (38.66′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T12:27:21Z · 5 days · 22.53 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1623** · `IC 1623` |
| Catalog display name | IC 1623 |
| Type / constellation | CiG · Cet |
| Catalog magnitude / angular size | — · 1.2′ × 1.2′ |
| Distance | 269,000,000 ly |
| Separation | 0.64437° · 38.66′ |
| Catalog description | IC 1623 is a galaxy merger in the constellation Cetus. The galaxy lies about 250 million light years away from Earth, which means, given its apparent dimensions, that IC 1623 is approximately 115,000 light years across. It was discovered by Lewis Swift on November 19, 1897. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alnd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=0.637042%20-0.096922&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 258. [AT2026alnj](https://www.wis-tns.org/object/2026alnj) near IC5248

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5248 as this object's host. The 0.50470° (30.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T12:57:36Z · 5 days · 22.79 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5248** · `IC5248` |
| Catalog display name | IC5248 |
| Type / constellation | Nebula · Aquarius |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.50470° · 30.28′ |
| Catalog description | suspected (13.5 mag) |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alnj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=341.576625%20-0.645164&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 259. [AT2026alnm](https://www.wis-tns.org/object/2026alnm) near IC1651

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1651 as this object's host. The 0.84007° (50.40′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T13:52:19Z · 5 days · 21.87 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1651** · `IC1651` |
| Catalog display name | IC1651 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.84007° · 50.40′ |
| Catalog description | a star of 13th magnitude with nebula, chiefly north north following |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alnm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=17.565042%201.803636&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 260. [AT2026alql](https://www.wis-tns.org/object/2026alql) near IC 1623

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1623 as this object's host. The 0.74458° (44.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-25T02:16:05Z · 7 days · 21.46 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1623** · `IC 1623` |
| Catalog display name | IC 1623 |
| Type / constellation | CiG · Cet |
| Catalog magnitude / angular size | — · 1.2′ × 1.2′ |
| Distance | 269,000,000 ly |
| Separation | 0.74458° · 44.67′ |
| Catalog description | IC 1623 is a galaxy merger in the constellation Cetus. The galaxy lies about 250 million light years away from Earth, which means, given its apparent dimensions, that IC 1623 is approximately 115,000 light years across. It was discovered by Lewis Swift on November 19, 1897. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alql) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=0.0517034%200.7427851&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 261. [AT2026alqm](https://www.wis-tns.org/object/2026alqm) near IC 1623

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1623 as this object's host. The 0.69076° (41.45′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-25T02:16:05Z · 7 days · 21.8 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1623** · `IC 1623` |
| Catalog display name | IC 1623 |
| Type / constellation | CiG · Cet |
| Catalog magnitude / angular size | — · 1.2′ × 1.2′ |
| Distance | 269,000,000 ly |
| Separation | 0.69076° · 41.45′ |
| Catalog description | IC 1623 is a galaxy merger in the constellation Cetus. The galaxy lies about 250 million light years away from Earth, which means, given its apparent dimensions, that IC 1623 is approximately 115,000 light years across. It was discovered by Lewis Swift on November 19, 1897. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alqm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=0.5795624%200.3758513&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 262. [AT2026alqn](https://www.wis-tns.org/object/2026alqn) near IC 1623

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1623 as this object's host. The 0.53242° (31.95′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-25T02:16:05Z · 7 days · 21.96 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1623** · `IC 1623` |
| Catalog display name | IC 1623 |
| Type / constellation | CiG · Cet |
| Catalog magnitude / angular size | — · 1.2′ × 1.2′ |
| Distance | 269,000,000 ly |
| Separation | 0.53242° · 31.95′ |
| Catalog description | IC 1623 is a galaxy merger in the constellation Cetus. The galaxy lies about 250 million light years away from Earth, which means, given its apparent dimensions, that IC 1623 is approximately 115,000 light years across. It was discovered by Lewis Swift on November 19, 1897. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alqn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=0.4066809%200.3436268&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 263. [AT2026aksj](https://www.wis-tns.org/object/2026aksj) near Lynds Bright Nebula 702 (LBN702)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 47/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 702 (LBN702) as this object's host. The 1.88761° (113.26′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T05:26:43Z · 10 days · 19.4 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 702 (LBN702)** · `LBN702` |
| Catalog display name | Lynds Bright Nebula 702 (LBN702) |
| Type / constellation | HII · Camelopardalis |
| Catalog magnitude / angular size | — · 70′ × 50′ |
| Distance | — |
| Separation | 1.88761° · 113.26′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026aksj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=103.1052576%2064.5439958&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 264. [AT2026akud](https://www.wis-tns.org/object/2026akud) near Lynds Bright Nebula 853 (LBN853)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 47/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 853 (LBN853) as this object's host. The 1.82500° (109.50′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T06:22:43Z · 10 days · 19.47 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 853 (LBN853)** · `LBN853` |
| Catalog display name | Lynds Bright Nebula 853 (LBN853) |
| Type / constellation | HII · Eridanus |
| Catalog magnitude / angular size | — · 930′ × 120′ |
| Distance | — |
| Separation | 1.82500° · 109.50′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026akud) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.3428695%20-1.1025962&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 265. [AT2026akus](https://www.wis-tns.org/object/2026akus) near Sharpless 52 (SH2-52)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 47/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Sharpless 52 (SH2-52) as this object's host. The 1.19095° (71.46′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-24T02:01:27Z · 8 days · 18.5 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Sharpless 52 (SH2-52)** · `SH2-52` |
| Catalog display name | Sharpless 52 (SH2-52) |
| Type / constellation | HII · Sagittarius |
| Catalog magnitude / angular size | — · 2′ × 2′ |
| Distance | — |
| Separation | 1.19095° · 71.46′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026akus) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=297.9737321%20-23.4767615&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 266. [AT2026akwn](https://www.wis-tns.org/object/2026akwn) near van den Bergh 129 (VDB129)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 47/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify van den Bergh 129 (VDB129) as this object's host. The 1.09150° (65.49′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T03:08:27Z · 10 days · 19.19 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **van den Bergh 129 (VDB129)** · `VDB129` |
| Catalog display name | van den Bergh 129 (VDB129) |
| Type / constellation | Nebula · Aquila |
| Catalog magnitude / angular size | 3.2 · — |
| Distance | — |
| Separation | 1.09150° · 65.49′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026akwn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=301.9787942%20-1.5892508&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 267. [AT2026akml](https://www.wis-tns.org/object/2026akml) near IC600

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC600 as this object's host. The 1.95169° (117.10′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-20T05:36:33Z · 12 days · 19.57 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4743....1R](https://ui.adsabs.harvard.edu/abs/2026TNSTR4743....1R/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC600** · `IC600` |
| Catalog display name | IC600 |
| Type / constellation | Galaxy · Sextans |
| Catalog magnitude / angular size | 13.7 · 1.92′ × 1.03′ |
| Distance | 20,600 kpc |
| Separation | 1.95169° · 117.10′ |
| Catalog description | faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, gradually brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akml) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=156.2116685%20-3.1303167&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 268. [AT2026aksk](https://www.wis-tns.org/object/2026aksk) near IC512

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC512 as this object's host. The 1.08444° (65.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T09:22:01Z · 14 days · 20.2 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC512** · `IC512` |
| Catalog display name | IC512 |
| Type / constellation | Galaxy · Camelopardalis |
| Catalog magnitude / angular size | 13.1 · 1.72′ × 1.34′ |
| Distance | 22,100 kpc |
| Separation | 1.08444° · 65.07′ |
| Catalog description | faint, small in angular size, round, gradually brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aksk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=135.9685198%2084.417257&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 269. [AT2026aksz](https://www.wis-tns.org/object/2026aksz) near Local Group

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Local Group as this object's host. The 1.08218° (64.93′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-19T22:55:12Z · 13 days · 21.76 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Local Group** · `IC 686` |
| Catalog display name | Local Group |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | — · 0.51′ × 0.26′ |
| Distance | — |
| Separation | 1.08218° · 64.93′ |
| Catalog description | The Local Group is the galaxy group that includes the Milky Way, where Earth is located. It consists of two collections of galaxies in a "dumbbell" shape; the Milky Way and its satellites form one lobe, and the Andromeda Galaxy and its satellites constitute the other. The two collections are separated by about 800 kiloparsecs (3×10^6 ly; 2×1019 km) and are moving toward one another with a velocity of 123 km/s. The center of the group is located at about 450 kpc (1.5 million ly) away from the Milky Way, placing it slightly closer to the Andromeda Galaxy by roughly 300 kpc (1 million ly), in which the latter may be more massive than the former in terms of mass. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aksz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=170.45%204.611083&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 270. [AT2026akvt](https://www.wis-tns.org/object/2026akvt) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.96439° (117.86′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T09:24:50Z · 10 days · 20.17 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2207 / IC 2163** · `IC 2520` |
| Catalog display name | NGC 2207 / IC 2163 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | — · 0.88′ × 0.74′ |
| Distance | 81 ly |
| Separation | 1.96439° · 117.86′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akvt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=146.9473928%2026.7434492&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 271. [AT2026akwh](https://www.wis-tns.org/object/2026akwh) near NGC4036

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4036 as this object's host. The 1.01654° (60.99′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T11:45:45Z · 14 days · 20.28 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4036** · `NGC4036` |
| Catalog display name | NGC4036 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 10.8 · 4.85′ × 2.08′ |
| Distance | — |
| Separation | 1.01654° · 60.99′ |
| Catalog description | NGC 4036 is the New General Catalogue identifier for a lenticular galaxy in the northern circumpolar constellation of Ursa Major. It was discovered by German-British astronomer William Herschel on 19 March 1790. In the Carnegie Atlas of Galaxies, it is described as being "characterized by an irregular pattern of dust lanes threaded through the disc in an'embryonic'spiral pattern indicating a mixed S0/Sa form." It is located near the Big Dipper, a little to the north of the mid-way point between the stars Alpha Ursae Majoris and Delta Ursae Majoris. With a visual magnitude of 10.7, it can be dimly viewed using a 4 in (10 cm) aperture telescope. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akwh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=178.2388697%2061.7201223&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 272. [AT2026akxq](https://www.wis-tns.org/object/2026akxq) near NGC1637

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1637 as this object's host. The 1.18042° (70.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T06:32:25Z · 10 days · 20.07 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1637** · `NGC1637` |
| Catalog display name | NGC1637 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 10.8 · 3.18′ × 2.74′ |
| Distance | — |
| Separation | 1.18042° · 70.83′ |
| Catalog description | NGC 1637 is an isolated, non-interacting intermediate spiral galaxy in the constellation Eridanus, about a degree to the WNW of the star Mu Eridani. It was discovered by German-British astronomer William Herschel on 1 February 1786. It is located at a distance of about 9.77 ± 1.82 Mpc (31.9 ± 5.9 Mly) from the Milky Way. The galaxy is inclined at an angle of 31.1° to the line of sight from the Earth and the long axis is oriented along a position angle of 16.3°. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akxq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=71.1691841%20-1.9916521&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 273. [AT2026akyc](https://www.wis-tns.org/object/2026akyc) near IC 1481

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1481 as this object's host. The 1.79863° (107.92′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-24T14:09:36Z · 8 days · 21.9 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1481** · `IC 1481` |
| Catalog display name | IC 1481 |
| Type / constellation | Galaxy · Psc |
| Catalog magnitude / angular size | — · 0.73′ × 0.65′ |
| Distance | 289 ly |
| Separation | 1.79863° · 107.92′ |
| Catalog description | IC 1481 is a spiral galaxy located in the Pisces constellation. It is located 289 million light years from Earth and was discovered by Austrian astronomer, Rudolf Spitaler on October 6, 1891. The galaxy has an approximate diameter of 65,000 light years with a surface brightness of 12.8 square arcmin. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akyc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=350.628917%204.281244&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 274. [AT2026akyo](https://www.wis-tns.org/object/2026akyo) near NGC 2903

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2903 as this object's host. The 1.83575° (110.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-14T22:14:52Z · 18 days · 21.25 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2903** · `NGC2903` |
| Catalog display name | NGC 2903 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | 8.9 · 11.94′ × 5.28′ |
| Distance | — |
| Separation | 1.83575° · 110.14′ |
| Catalog description | NGC 2903 is an isolated barred spiral galaxy in the equatorial constellation of Leo, positioned about 1.5° due south of Lambda Leonis. It was discovered by German-born astronomer William Herschel, who cataloged it on November 16, 1784. He mistook it as a double nebula, as did subsequent observers, and it wasn't until the nineteenth century that the Third Earl of Rosse resolved into a spiral form. J. L. E. Dreyer assigned it the identifiers 2903 and 2905 in his New General Catalogue; NGC 2905 now designates a luminous knot in the northeastern spiral arm. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akyo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=145.000375%2021.290897&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 275. [AT2026akyu](https://www.wis-tns.org/object/2026akyu) near NGC2681

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2681 as this object's host. The 1.93618° (116.17′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-20T19:50:52Z · 12 days · 21.63 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2681** · `NGC2681` |
| Catalog display name | NGC2681 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 10.9 · 3.97′ × 3.97′ |
| Distance | — |
| Separation | 1.93618° · 116.17′ |
| Catalog description | NGC 2681 is a lenticular galaxy in the constellation Ursa Major. The galaxy lies 50 million light years away from Earth, which means, given its apparent dimensions, that NGC 2681 is approximately 55,000 light years across. NGC 2681 has an active galactic nucleus and it is a type 3 Seyfert galaxy. Its nucleus is also a low-ionization nuclear emission-line region. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akyu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=135.328417%2052.836878&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 276. [AT2026akzc](https://www.wis-tns.org/object/2026akzc) near IC 1873

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1873 as this object's host. The 1.03460° (62.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-08T07:19:43Z · 24 days · 20.83 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1873** · `IC 1873` |
| Catalog display name | NGC 7466 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 1.17′ × 0.46′ |
| Distance | — |
| Separation | 1.03460° · 62.08′ |
| Catalog description | NGC 7466 is a spiral galaxy in the constellation of Pegasus. Its velocity with respect to the cosmic microwave background is 7160 ± 25 km/s, which corresponds to a Hubble distance of 105.60 ± 7.40 Mpc. It was discovered by French astronomer Édouard Stephan on 20 September 1873. It was independently rediscovered by the French astronomer Guillaume Bigourdan on 19 November 1895 and listed as IC 5281 in the Index Catalogue. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1873 has the different designation NGC 7466 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akzc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=45.8926685%2010.6450187&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 277. [AT2026akzv](https://www.wis-tns.org/object/2026akzv) near IC 38

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 38 as this object's host. The 1.51053° (90.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T07:58:09Z · 26 days · 20.86 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 38** · `IC 38` |
| Catalog display name | IC 10 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 0.77′ × 0.57′ |
| Distance | 2.5 ly |
| Separation | 1.51053° · 90.63′ |
| Catalog description | IC 10 is an irregular galaxy in the constellation Cassiopeia. It was discovered by American astronomer Lewis Swift on 8 October 1887. In 1935 Nicholas Mayall became the first to suggest that the object is extragalactic. Edwin Hubble suspected it might belong to the Local Group of galaxies, but its status remained uncertain for decades. The radial velocity of IC 10 was measured in 1962, and it was found to be approaching the Milky Way at approximately 350 km/s, strengthening the evidence for its membership in the Local Group. Its membership in the group was finally confirmed in 1996 by direct measurements of its distance based on observations of Cepheids; most estimates place the galaxy 2–3 million light years from Earth, with some estimates ranging from 1.5–4.5 million light years. Despite its closeness, the galaxy is rather difficult to study because it lies near the plane of the Milky Way and is therefore  heavily obscured by interstellar matter. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 38 has the different designation IC 10 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akzv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=10.9180091%20-16.3259478&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 278. [AT2026alch](https://www.wis-tns.org/object/2026alch) near IC2106

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2106 as this object's host. The 1.93512° (116.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T13:36:58Z · 15 days · 20.09 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2106** · `IC2106` |
| Catalog display name | IC2106 |
| Type / constellation | Galaxy · Caelum |
| Catalog magnitude / angular size | 13.8 · 1.79′ × 1.04′ |
| Distance | 69,600 kpc |
| Separation | 1.93512° · 116.11′ |
| Catalog description | most extremely faint, preceding (westward) / pretty (adv., before F. B. L, S) large, double a single star 24s following (eastward) |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alch) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=75.683323%20-29.890989&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 279. [AT2026aldy](https://www.wis-tns.org/object/2026aldy) near NGC3079

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3079 as this object's host. The 1.45484° (87.29′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-16T21:37:26Z · 16 days · 21.46 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3079** · `NGC3079` |
| Catalog display name | NGC3079 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 10.7 · 8.18′ × 1.29′ |
| Distance | — |
| Separation | 1.45484° · 87.29′ |
| Catalog description | NGC 3079 is a barred spiral galaxy about 50 million light-years away, and located in the constellation Ursa Major. The galaxy was discovered by German-British astronomer William Herschel on 1 April 1790. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aldy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=147.9265%2055.525975&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 280. [AT2026algf](https://www.wis-tns.org/object/2026algf) near Wolf-Lundmark-Melotte

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Wolf-Lundmark-Melotte as this object's host. The 1.87325° (112.40′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T01:58:21Z · 1 days · 19.54 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Wolf-Lundmark-Melotte** · `WLM` |
| Catalog display name | Wolf-Lundmark-Melotte |
| Type / constellation | Galaxy · Cetus |
| Catalog magnitude / angular size | 11 · 11.5′ × 4.2′ |
| Distance | 989 kpc |
| Separation | 1.87325° · 112.40′ |
| Catalog description | The Wolf–Lundmark–Melotte Galaxy (WLM) is a barred irregular galaxy discovered in 1909 by Max Wolf, located on the outer edges of the Local Group. The discovery of the nature of the galaxy was accredited to Knut Lundmark and Philibert Jacques Melotte in 1926. It is located in the constellation of Cetus. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy.

[TNS object](https://www.wis-tns.org/object/2026algf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=2.3721775%20-15.943815&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 281. [AT2026algi](https://www.wis-tns.org/object/2026algi) near IC1447

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1447 as this object's host. The 1.42401° (85.44′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T00:23:18Z · 17 days · 22.42 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1447** · `IC1447` |
| Catalog display name | IC1447 |
| Type / constellation | Galaxy · Aquarius |
| Catalog magnitude / angular size | 13.7 · 1.48′ × 0.77′ |
| Distance | 50,300 kpc |
| Separation | 1.42401° · 85.44′ |
| Catalog description | most extremely faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, a single star 9.0 north 3' |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026algi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=338.4376163%20-4.3248679&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 282. [AT2026algk](https://www.wis-tns.org/object/2026algk) near IC 1403

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1403 as this object's host. The 1.70522° (102.31′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T00:43:22Z · 17 days · 22.14 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1403** · `IC 1403` |
| Catalog display name | IC 1613 |
| Type / constellation | Galaxy · Aqr |
| Catalog magnitude / angular size | — · 0.49′ × 0.35′ |
| Distance | — |
| Separation | 1.70522° · 102.31′ |
| Catalog description | IC 1613 is an irregular dwarf galaxy located on the outskirts of the Local group around 730 kiloparsecs from Earth in the constellation of Cetus near the star 26 Ceti. It has a low mass with its mass only being around 10^8 solar masses. It has played an important role in the calibration of the Cepheid variable period-luminosity relation for estimating distances. Other than the Magellanic Clouds, it is one of the few Local Group dwarf irregular galaxy where RR Lyrae-type variables have been observed; this factor, along with an unusually low abundance of interstellar dust both within IC 1613 and along the line of sight enable especially accurate distance estimates. IC 1613 was discovered in 1906 by Max Wolf, and is approaching Earth at 234 km/s. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1403 has the different designation IC 1613 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026algk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=329.1583383%20-3.4589827&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 283. [AT2026algv](https://www.wis-tns.org/object/2026algv) near IC 2973

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 2973 as this object's host. The 1.41247° (84.75′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-20T06:26:04Z · 12 days · 19.66 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 2973** · `IC 2973` |
| Catalog display name | NGC 623 |
| Type / constellation | Galaxy · UMa |
| Catalog magnitude / angular size | — · 1.42′ × 0.82′ |
| Distance | — |
| Separation | 1.41247° · 84.75′ |
| Catalog description | NGC 623 is a large elliptical galaxy located in the Sculptor constellation at a distance of about 400 million light-years away from the Milky Way. It was discovered by British astronomer John Herschel on 30 November 1837. NGC 623 is a large elliptical galaxy located in the Sculptor constellation at a distance of about 400 million light-years away from the Milky Way. It was discovered by British astronomer John Herschel on 30 November 1837. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 2973 has the different designation NGC 623 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026algv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=179.808952%2034.226479&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 284. [AT2026algy](https://www.wis-tns.org/object/2026algy) near IC1447

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1447 as this object's host. The 1.22419° (73.45′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T00:18:52Z · 17 days · 21.89 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1447** · `IC1447` |
| Catalog display name | IC1447 |
| Type / constellation | Galaxy · Aquarius |
| Catalog magnitude / angular size | 13.7 · 1.48′ × 0.77′ |
| Distance | 50,300 kpc |
| Separation | 1.22419° · 73.45′ |
| Catalog description | most extremely faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, a single star 9.0 north 3' |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026algy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=337.0712031%20-6.32786&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 285. [AT2026algz](https://www.wis-tns.org/object/2026algz) near IC1447

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1447 as this object's host. The 1.43433° (86.06′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T00:19:34Z · 17 days · 22.17 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1447** · `IC1447` |
| Catalog display name | IC1447 |
| Type / constellation | Galaxy · Aquarius |
| Catalog magnitude / angular size | 13.7 · 1.48′ × 0.77′ |
| Distance | 50,300 kpc |
| Separation | 1.43433° · 86.06′ |
| Catalog description | most extremely faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, a single star 9.0 north 3' |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026algz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=338.3877737%20-5.9969745&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 286. [AT2026alhf](https://www.wis-tns.org/object/2026alhf) near NGC 3561

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 3561 as this object's host. The 1.03457° (62.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T00:46:41Z · 17 days · 22.3 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 3561** · `IC 1433 NED02` |
| Catalog display name | NGC 3561 |
| Type / constellation | Galaxy · Aqr |
| Catalog magnitude / angular size | — · 0.18′ × 0.15′ |
| Distance | — |
| Separation | 1.03457° · 62.07′ |
| Catalog description | NGC 3561, also known as Arp 105, is a pair of interacting galaxies NGC 3561A and NGC 3561B within the galaxy cluster Abell 1185 in Ursa Major. It was discovered by British astronomer John Herschel on 30 March 1827. Its common name is "the Guitar" and contains a small tidal dwarf galaxy known as Ambartsumian's Knot that is believed to be the remnant of the extensive tidal tail pulled out of one of the galaxies. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alhf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=333.4665147%20-13.7136663&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 287. [AT2026alhi](https://www.wis-tns.org/object/2026alhi) near IC1495

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1495 as this object's host. The 1.79810° (107.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T01:25:07Z · 20 days · 22.04 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1495** · `IC1495` |
| Catalog display name | IC1495 |
| Type / constellation | Galaxy · Aquarius |
| Catalog magnitude / angular size | 13 · 1.33′ × 0.83′ |
| Distance | 80,650 kpc |
| Separation | 1.79810° · 107.89′ |
| Catalog description | faint, small in angular size, little (adv.); long (adj.) brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alhi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=351.4688499%20-12.1431298&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 288. [AT2026alie](https://www.wis-tns.org/object/2026alie) near IC600

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC600 as this object's host. The 1.44997° (87.00′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-19T22:16:19Z · 13 days · 22.04 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC600** · `IC600` |
| Catalog display name | IC600 |
| Type / constellation | Galaxy · Sextans |
| Catalog magnitude / angular size | 13.7 · 1.92′ × 1.03′ |
| Distance | 20,600 kpc |
| Separation | 1.44997° · 87.00′ |
| Catalog description | faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, gradually brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alie) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=153.862417%20-2.112642&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 289. [AT2026alig](https://www.wis-tns.org/object/2026alig) near IC5325

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5325 as this object's host. The 1.05917° (63.55′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T09:56:38Z · 20 days · 19.69 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5325** · `IC5325` |
| Catalog display name | IC5325 |
| Type / constellation | Galaxy · Phoenix |
| Catalog magnitude / angular size | 11.3 · 2.88′ × 2.62′ |
| Distance | — |
| Separation | 1.05917° · 63.55′ |
| Catalog description | IC 5325 is a spiral galaxy in the constellation Phoenix. The galaxy lies about 70 million light years away from Earth, which means, given its apparent dimensions, that IC 5325 is approximately 75,000 light years across. It was discovered by Lewis Swift in 1897. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alig) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=350.974148%20-40.789109&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 290. [AT2026alkb](https://www.wis-tns.org/object/2026alkb) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.24224° (74.53′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T04:38:32Z · 27 days · 23.27 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1527** · `NGC1527` |
| Catalog display name | NGC1527 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 10.8 · 4.58′ × 1.79′ |
| Distance | 17,500 kpc |
| Separation | 1.24224° · 74.53′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alkb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=60.310088%20-47.589583&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 291. [AT2026alkv](https://www.wis-tns.org/object/2026alkv) near NGC1398

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1398 as this object's host. The 1.44727° (86.84′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T12:07:17Z · 15 days · 20.08 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1398** · `NGC1398` |
| Catalog display name | NGC1398 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 9.6 · 6.95′ × 4.91′ |
| Distance | — |
| Separation | 1.44727° · 86.84′ |
| Catalog description | NGC 1398 is an isolated barred spiral galaxy exhibiting a double ring structure. It is located 65 million light years from the Earth, in the constellation of Fornax. The galaxy, with a diameter of approximately 292,000 light years, is bigger than the Milky Way. Over 100 billion stars are in the galaxy. The discovery credit for NGC 1398 is often given to Friedrich Winnecke of Karlsruhe, Germany, who observed it on 17 December 1868, while he was searching for comets. German astronomer Wilhelm Tempel had first observed it on 9 October 1861, but he did not publish his observation until 1882. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alkv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=55.556289%20-27.576602&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 292. [AT2026almp](https://www.wis-tns.org/object/2026almp) near IC 1776

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1776 as this object's host. The 1.60130° (96.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-14T16:35:02Z · 18 days · 22.67 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1776** · `IC 1776` |
| Catalog display name | IC 2574 |
| Type / constellation | Galaxy · Psc |
| Catalog magnitude / angular size | — · 1.26′ × 1′ |
| Distance | — |
| Separation | 1.60130° · 96.08′ |
| Catalog description | IC 2574, also known as Coddington's Nebula, is a dwarf spiral galaxy discovered by American astronomer Edwin Foster Coddington in 1898. Located in Ursa Major, a constellation in the northern sky, it is an outlying member of the M81 Group. It is believed that 90% of its mass is in the form of dark matter. IC 2574 does not show evidence of interaction with other galaxies. It is currently forming stars; a UV analysis showed clumps of star formation 85 to 500 light-years in size. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1776 has the different designation IC 2574 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026almp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=30.794958%204.591011&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 293. [AT2026alob](https://www.wis-tns.org/object/2026alob) near NGC3631

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3631 as this object's host. The 1.09258° (65.55′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-19T20:05:16Z · 13 days · 22.01 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3631** · `NGC3631` |
| Catalog display name | NGC3631 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 10.4 · 3.72′ × 3.08′ |
| Distance | — |
| Separation | 1.09258° · 65.55′ |
| Catalog description | NGC 3631 is a spiral galaxy located in the constellation Ursa Major. It is located at a distance of about 35 million light years from Earth, which, given its apparent dimensions, means that NGC 3631 is about 60,000 light years across. It was discovered by William Herschel on April 14, 1789. It is a grand design spiral galaxy seen face on. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alob) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=169.637333%2052.14395&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 294. [AT2026alpp](https://www.wis-tns.org/object/2026alpp) near IC 1507

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1507 as this object's host. The 1.85185° (111.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T01:42:14Z · 20 days · 22.34 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1507** · `IC 1507` |
| Catalog display name | IC 1613 |
| Type / constellation | Galaxy · Psc |
| Catalog magnitude / angular size | — · 1.29′ × 0.47′ |
| Distance | — |
| Separation | 1.85185° · 111.11′ |
| Catalog description | IC 1613 is an irregular dwarf galaxy located on the outskirts of the Local group around 730 kiloparsecs from Earth in the constellation of Cetus near the star 26 Ceti. It has a low mass with its mass only being around 10^8 solar masses. It has played an important role in the calibration of the Cepheid variable period-luminosity relation for estimating distances. Other than the Magellanic Clouds, it is one of the few Local Group dwarf irregular galaxy where RR Lyrae-type variables have been observed; this factor, along with an unusually low abundance of interstellar dust both within IC 1613 and along the line of sight enable especially accurate distance estimates. IC 1613 was discovered in 1906 by Max Wolf, and is approaching Earth at 234 km/s. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1507 has the different designation IC 1613 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alpp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=356.9515073%20-0.0753715&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 295. [SN2026aggp](https://www.wis-tns.org/object/2026aggp) near IC532

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC532 as this object's host. The 1.14385° (68.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.055 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-21T14:26:49Z · 42 days · 17.63 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4242....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4242....1T/abstract) |
| Classification references | [2026TNSCR4294....1W](https://ui.adsabs.harvard.edu/abs/2026TNSCR4294....1W/abstract) |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC532** · `IC532` |
| Catalog display name | IC532 |
| Type / constellation | Nebula · Hydra |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.14385° · 68.63′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) bright, preceding (westward) / pretty (adv., before F. B. L, S) large, extended preceding-following, brighter middle, or in the middle |

**Why it ranked:** confirmed high-interest transient class; older than 30 days; discovery magnitude ≤18.5; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aggp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=139.0558536%20-17.6784167&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 296. [SN2026agwa](https://www.wis-tns.org/object/2026agwa) near IC2988

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2988 as this object's host. The 1.54834° (92.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.01971865 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-25T12:58:52Z · 38 days · 18.08 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4287....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4287....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2988** · `IC2988` |
| Catalog display name | IC2988 |
| Type / constellation | Nebula · Virgo |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.54834° · 92.90′ |
| Catalog description | extremely, excessively faint, resolvable (mottled, not resolved), a single star 11.5 south following 2'.7 |

**Why it ranked:** confirmed high-interest transient class; older than 30 days; discovery magnitude ≤18.5; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026agwa) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=181.0985899%201.8906472&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 297. [AT2026akwd](https://www.wis-tns.org/object/2026akwd) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.07088° (64.25′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:20:56Z · 5 days · 21.9 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Robin's Egg Nebula** · `NGC 1360` |
| Catalog display name | Robin's Egg Nebula |
| Type / constellation | Planetary nebula · For |
| Catalog magnitude / angular size | — · 6′ × 4.5′ |
| Distance | — |
| Separation | 1.07088° · 64.25′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akwd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.4304744%20-26.9309813&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 298. [AT2026alar](https://www.wis-tns.org/object/2026alar) near IC 1623

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1623 as this object's host. The 1.64013° (98.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T12:20:09Z · 5 days · 22.49 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1623** · `IC 1623` |
| Catalog display name | IC 1623 |
| Type / constellation | CiG · Cet |
| Catalog magnitude / angular size | — · 1.2′ × 1.2′ |
| Distance | 269,000,000 ly |
| Separation | 1.64013° · 98.41′ |
| Catalog description | IC 1623 is a galaxy merger in the constellation Cetus. The galaxy lies about 250 million light years away from Earth, which means, given its apparent dimensions, that IC 1623 is approximately 115,000 light years across. It was discovered by Lewis Swift on November 19, 1897. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alar) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=359.348292%201.505125&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 299. [AT2026aldc](https://www.wis-tns.org/object/2026aldc) near NGC7238

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7238 as this object's host. The 1.47557° (88.53′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T19:23:00Z · 3 days · 19.92 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7238** · `NGC7238` |
| Catalog display name | NGC7238 |
| Type / constellation | Nebula · Pegasus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.47557° · 88.53′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aldc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=333.839822%2021.043669&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 300. [AT2026alff](https://www.wis-tns.org/object/2026alff) near NGC1480

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1480 as this object's host. The 1.00894° (60.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T11:57:07Z · 3 days · 19.88 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1480** · `NGC1480` |
| Catalog display name | NGC1480 |
| Type / constellation | Nebula · Eridanus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.00894° · 60.54′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alff) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.656703%20-10.3228028&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 301. [AT2026aliy](https://www.wis-tns.org/object/2026aliy) near IC1992

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1992 as this object's host. The 1.34522° (80.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:26:14Z · 5 days · 22.49 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1992** · `IC1992` |
| Catalog display name | IC1992 |
| Type / constellation | Nebula · Horologium |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.34522° · 80.71′ |
| Catalog description | stellar, pointlike |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aliy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.3154006%20-50.6039709&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 302. [AT2026alji](https://www.wis-tns.org/object/2026alji) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.12447° (67.47′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T02:40:01Z · 1 days · 22.65 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC894** · `NGC894` |
| Catalog display name | NGC894 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.12447° · 67.47′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alji) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.4252112%20-4.3862499&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 303. [AT2026aljj](https://www.wis-tns.org/object/2026aljj) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.62824° (97.69′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T02:40:01Z · 1 days · 22.79 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC894** · `NGC894` |
| Catalog display name | NGC894 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.62824° · 97.69′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aljj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.755458%20-4.0104869&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 304. [AT2026aljk](https://www.wis-tns.org/object/2026aljk) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.15566° (69.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T02:40:01Z · 1 days · 22.21 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC894** · `NGC894` |
| Catalog display name | NGC894 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.15566° · 69.34′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aljk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.6199888%20-4.3771663&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 305. [AT2026aljo](https://www.wis-tns.org/object/2026aljo) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.54848° (92.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T02:40:01Z · 1 days · 23.08 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC894** · `NGC894` |
| Catalog display name | NGC894 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.54848° · 92.91′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aljo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.8848302%20-4.0464232&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 306. [AT2026aljp](https://www.wis-tns.org/object/2026aljp) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.49198° (89.52′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T02:40:01Z · 1 days · 22.81 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC894** · `NGC894` |
| Catalog display name | NGC894 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.49198° · 89.52′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aljp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.5135385%20-4.3016888&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 307. [AT2026aljr](https://www.wis-tns.org/object/2026aljr) near IC2069

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2069 as this object's host. The 1.27833° (76.70′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:55:24Z · 1 days · 23.55 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2069** · `IC2069` |
| Catalog display name | IC2069 |
| Type / constellation | Nebula · Caelum |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.27833° · 76.70′ |
| Catalog description | most extremely faint, small in angular size, round, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aljr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=65.2421574%20-47.2400226&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 308. [AT2026aljv](https://www.wis-tns.org/object/2026aljv) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.24376° (74.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T02:40:01Z · 1 days · 23.6 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC894** · `NGC894` |
| Catalog display name | NGC894 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.24376° · 74.63′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aljv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.1869431%20-5.8415474&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 309. [AT2026aljx](https://www.wis-tns.org/object/2026aljx) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.42854° (85.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T02:40:01Z · 1 days · 22.92 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC894** · `NGC894` |
| Catalog display name | NGC894 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.42854° · 85.71′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aljx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.8390393%20-4.1920642&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 310. [AT2026alku](https://www.wis-tns.org/object/2026alku) near Caldwell 73 (C73)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Caldwell 73 (C73) as this object's host. The 1.31038° (78.62′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T12:54:25Z · 3 days · 19.98 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Caldwell 73 (C73)** · `C73` |
| Catalog display name | Caldwell 73 (C73) |
| Type / constellation | Globular cluster · Columba |
| Catalog magnitude / angular size | 7.3 · 11′ × 11′ |
| Distance | 12.1 kpc |
| Separation | 1.31038° · 78.62′ |
| Catalog description | NGC 1851 is a relatively massive globular cluster located in the southern constellation of Columba. Astronomer John Dreyer described it as not very bright but very large, round, well resolved, and clearly consisting of stars. It is located 39.5 kilolight-years from the Sun, and 54.1 kilolight-years from the Galactic Center. The cluster is following a highly eccentric orbit through the galaxy, with an eccentricity of about 0.7. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alku) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=79.925957%20-40.808104&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 311. [AT2026alle](https://www.wis-tns.org/object/2026alle) near Gemini nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Gemini nebula as this object's host. The 1.36830° (82.10′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:40:51Z · 1 days · 19.53 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Gemini nebula** · `NGC 2371` |
| Catalog display name | Gemini nebula |
| Type / constellation | Planetary nebula · Gem |
| Catalog magnitude / angular size | — · 1.23′ × 0.9′ |
| Distance | — |
| Separation | 1.36830° · 82.10′ |
| Catalog description | NGC 2371-2 is a dual lobed planetary nebula located in the constellation Gemini. Visually, it appears like it could be two separate objects; therefore, two entries were given to the planetary nebula by John Louis Emil Dreyer in the New General Catalogue, so it may be referred to as NGC 2371, NGC 2372, or variations on this name. It has also been called the double bubble nebula. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alle) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=112.574915%2028.574226&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 312. [AT2026allk](https://www.wis-tns.org/object/2026allk) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.11106° (66.66′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T02:42:58Z · 4 days · 22.48 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC894** · `NGC894` |
| Catalog display name | NGC894 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.11106° · 66.66′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026allk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.890433%20-6.504419&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 313. [AT2026almi](https://www.wis-tns.org/object/2026almi) near NGC843

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC843 as this object's host. The 1.46541° (87.92′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T21:57:48Z · 3 days · 19.86 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC843** · `NGC843` |
| Catalog display name | NGC843 |
| Type / constellation | Nebula · Triangulum |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.46541° · 87.92′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026almi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=33.859071%2030.95432&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 314. [AT2026alne](https://www.wis-tns.org/object/2026alne) near IC5385

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5385 as this object's host. The 1.03911° (62.35′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T12:27:21Z · 5 days · 22.76 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5385** · `IC5385` |
| Catalog display name | IC5385 |
| Type / constellation | Nebula · Pisces |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.03911° · 62.35′ |
| Catalog description | extremely, excessively faint (not verified) |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alne) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=0.938042%20-0.881092&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 315. [AT2026alol](https://www.wis-tns.org/object/2026alol) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.75644° (105.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T02:40:00Z · 1 days · 23.29 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC894** · `NGC894` |
| Catalog display name | NGC894 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.75644° · 105.39′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alol) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=36.0414684%20-3.8775272&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 316. [AT2026alpk](https://www.wis-tns.org/object/2026alpk) near IC2069

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2069 as this object's host. The 1.40937° (84.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:55:23Z · 1 days · 22.3 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2069** · `IC2069` |
| Catalog display name | IC2069 |
| Type / constellation | Nebula · Caelum |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.40937° · 84.56′ |
| Catalog description | most extremely faint, small in angular size, round, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alpk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=64.7922099%20-47.3740139&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 317. [SN2026aiey](https://www.wis-tns.org/object/2026aiey) near Lynds Bright Nebula 711 (LBN711)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 711 (LBN711) as this object's host. The 1.63960° (98.38′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.0773 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-03T05:53:01Z · 29 days · 20.13 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4457....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4457....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 711 (LBN711)** · `LBN711` |
| Catalog display name | Lynds Bright Nebula 711 (LBN711) |
| Type / constellation | HII · Aries |
| Catalog magnitude / angular size | — · 30′ × 10′ |
| Distance | — |
| Separation | 1.63960° · 98.38′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026aiey) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=37.2827734%2017.9324115&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 318. [SN2026airg](https://www.wis-tns.org/object/2026airg) near Sharpless 260 (SH2-260)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Sharpless 260 (SH2-260) as this object's host. The 1.20103° (72.06′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN IIn |
| Redshift | 0.0308 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-07T09:34:22Z · 25 days · 19.93 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4513....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4513....1S/abstract) |
| Classification references | [2026TNSCR4590....1S](https://ui.adsabs.harvard.edu/abs/2026TNSCR4590....1S/abstract) |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Sharpless 260 (SH2-260)** · `SH2-260` |
| Catalog display name | Sharpless 260 (SH2-260) |
| Type / constellation | HII · Orion |
| Catalog magnitude / angular size | — · 22′ × 22′ |
| Distance | — |
| Separation | 1.20103° · 72.06′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026airg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=72.9951006%206.5875963&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 319. [AT2026akss](https://www.wis-tns.org/object/2026akss) near NGC3229

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3229 as this object's host. The 0.92286° (55.37′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T22:40:48Z · 20 days · 22.26 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3229** · `NGC3229` |
| Catalog display name | NGC3229 |
| Type / constellation | Nebula · Sextans |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.92286° · 55.37′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akss) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=155.681542%200.972158&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 320. [AT2026aktf](https://www.wis-tns.org/object/2026aktf) near NGC737

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC737 as this object's host. The 0.32108° (19.26′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T20:45:36Z · 27 days · 21.36 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC737** · `NGC737` |
| Catalog display name | NGC737 |
| Type / constellation | Nebula · Triangulum |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.32108° · 19.26′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aktf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=28.902667%2032.816542&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 321. [AT2026akuv](https://www.wis-tns.org/object/2026akuv) near NGC930

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC930 as this object's host. The 0.75994° (45.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-21T02:42:40Z · 11 days · 20.89 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC930** · `NGC930` |
| Catalog display name | NGC930 |
| Type / constellation | Nebula · Aries |
| Catalog magnitude / angular size | — · 0.1′ × 0.1′ |
| Distance | — |
| Separation | 0.75994° · 45.60′ |
| Catalog description | NGC 932 is a spiral galaxy in the constellation of Aries. Its velocity with respect to the cosmic microwave background is 3,837±17 km/s, which corresponds to a Hubble distance of 184.6 ± 12.9 Mly (56.59 ± 3.97 Mpc). It was discovered by German-British astronomer William Herschel on 29 November 1785. There has been a longstanding confusion between this galaxy and NGC 930, which is a nonexistent object. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akuv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=36.8269236%2021.0910625&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 322. [AT2026alab](https://www.wis-tns.org/object/2026alab) near NGC7453

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7453 as this object's host. The 0.70246° (42.15′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T20:22:12Z · 17 days · 20.39 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7453** · `NGC7453` |
| Catalog display name | NGC7453 |
| Type / constellation | Nebula · Aquarius |
| Catalog magnitude / angular size | — · 0.3′ × 0.3′ |
| Distance | — |
| Separation | 0.70246° · 42.15′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alab) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=345.1584675%20-5.6815375&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 323. [AT2026alam](https://www.wis-tns.org/object/2026alam) near Alpha Persei Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Alpha Persei Cluster as this object's host. The 0.66923° (40.15′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T07:45:03Z · 5 days · 20.23 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Alpha Persei Cluster** · `MEL20` |
| Catalog display name | Alpha Persei Cluster |
| Type / constellation | Open cluster · Perseus |
| Catalog magnitude / angular size | 1.2 · — |
| Distance | — |
| Separation | 0.66923° · 40.15′ |
| Catalog description | The Alpha Persei Cluster, also known as Melotte 20 or Collinder 39, is an open cluster of stars in the northern constellation of Perseus. To the naked eye, the cluster consists of several blue-hued spectral type B stars. The most luminous member is the ~2nd magnitude yellow supergiant Mirfak, also known as Alpha Persei. Bright members also include Delta, Sigma, Psi, 29, 30, 34, and 48 Persei. The Hipparcos satellite and infrared color-magnitude diagram fitting have been used to establish a distance to the cluster of ~560 light-years (172 pc). The distance established via the independent analyses agree, thereby making the cluster an important rung on the cosmic distance ladder. As seen from the Earth, the extinction of the cluster due to interstellar dust is around 0.30. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026alam) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=49.0220489%2048.0209876&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 324. [AT2026albm](https://www.wis-tns.org/object/2026albm) near IC1988

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1988 as this object's host. The 0.54169° (32.50′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T12:23:08Z · 15 days · 19.89 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1988** · `IC1988` |
| Catalog display name | IC1988 |
| Type / constellation | Nebula · Eridanus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.54169° · 32.50′ |
| Catalog description | extremely, excessively faint, preceding (westward) / pretty (adv., before F. B. L, S) large, round, 2 stars (pl.) near following (eastward), 2 stars (pl.) north preceding |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026albm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=56.151427%20-40.296342&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 325. [AT2026albo](https://www.wis-tns.org/object/2026albo) near IC1921

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1921 as this object's host. The 0.25907° (15.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T12:15:14Z · 15 days · 20.07 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1921** · `IC1921` |
| Catalog display name | IC1921 |
| Type / constellation | Nebula · Horologium |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.25907° · 15.54′ |
| Catalog description | stellar |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026albo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=50.882093%20-50.879189&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 326. [AT2026aldj](https://www.wis-tns.org/object/2026aldj) near Lynds Bright Nebula 432 (LBN432)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 432 (LBN432) as this object's host. The 0.93107° (55.86′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T02:09:04Z · 5 days · 20.16 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 432 (LBN432)** · `LBN432` |
| Catalog display name | Lynds Bright Nebula 432 (LBN432) |
| Type / constellation | HII · Lacerta |
| Catalog magnitude / angular size | — · 270′ × 30′ |
| Distance | — |
| Separation | 0.93107° · 55.86′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026aldj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=336.0139275%2043.1009662&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 327. [AT2026algm](https://www.wis-tns.org/object/2026algm) near IC1457

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1457 as this object's host. The 0.78332° (47.00′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T00:21:00Z · 17 days · 22.47 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1457** · `IC1457` |
| Catalog display name | IC1457 |
| Type / constellation | Nebula · Aquarius |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.78332° · 47.00′ |
| Catalog description | extremely, excessively faint, a star of 10th magnitude south following 1' |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026algm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=344.4106053%20-5.0174592&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 328. [AT2026alhg](https://www.wis-tns.org/object/2026alhg) near NGC7158

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7158 as this object's host. The 0.63498° (38.10′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T00:46:03Z · 17 days · 22.25 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7158** · `NGC7158` |
| Catalog display name | NGC7158 |
| Type / constellation | Nebula · Capricornus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.63498° · 38.10′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alhg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=328.7691902%20-11.3468983&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 329. [AT2026alhl](https://www.wis-tns.org/object/2026alhl) near NGC7453

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7453 as this object's host. The 0.69579° (41.75′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T00:21:00Z · 17 days · 22.31 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7453** · `NGC7453` |
| Catalog display name | NGC7453 |
| Type / constellation | Nebula · Aquarius |
| Catalog magnitude / angular size | — · 0.3′ × 0.3′ |
| Distance | — |
| Separation | 0.69579° · 41.75′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alhl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=344.8676187%20-5.8564211&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 330. [AT2026aljy](https://www.wis-tns.org/object/2026aljy) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 0.99242° (59.55′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T03:29:37Z · 20 days · 22.92 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC894** · `NGC894` |
| Catalog display name | NGC894 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.99242° · 59.55′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aljy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.7101%20-6.234958&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 331. [AT2026alkh](https://www.wis-tns.org/object/2026alkh) near Lynds Bright Nebula 644 (LBN644)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 644 (LBN644) as this object's host. The 0.88114° (52.87′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T05:12:02Z · 2 days · 20.41 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 644 (LBN644)** · `LBN644` |
| Catalog display name | Lynds Bright Nebula 644 (LBN644) |
| Type / constellation | HII · Pisces |
| Catalog magnitude / angular size | — · 270′ × 20′ |
| Distance | — |
| Separation | 0.88114° · 52.87′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026alkh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=19.9707906%2016.5289013&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 332. [AT2026allw](https://www.wis-tns.org/object/2026allw) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 0.99002° (59.40′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T04:07:47Z · 23 days · 22.72 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC894** · `NGC894` |
| Catalog display name | NGC894 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.99002° · 59.40′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026allw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.398071%20-5.555881&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 333. [AT2026almg](https://www.wis-tns.org/object/2026almg) near Lynds Dark Nebula 1615 (LDN1615)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Dark Nebula 1615 (LDN1615) as this object's host. The 0.57389° (34.43′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T13:07:08Z · 3 days · 19.87 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Dark Nebula 1615 (LDN1615)** · `LDN1615` |
| Catalog display name | Lynds Dark Nebula 1615 (LDN1615) |
| Type / constellation | Dark nebula · Orion |
| Catalog magnitude / angular size | — · 19.62′ × 19.62′ |
| Distance | — |
| Separation | 0.57389° · 34.43′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026almg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=75.890464%20-2.968915&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 334. [AT2026almq](https://www.wis-tns.org/object/2026almq) near NGC7613

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7613 as this object's host. The 0.72698° (43.62′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-24T12:17:16Z · 8 days · 21.33 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7613** · `NGC7613` |
| Catalog display name | NGC7613 |
| Type / constellation | Nebula · Pisces |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.72698° · 43.62′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026almq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=350.440625%200.410372&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 335. [AT2026aloa](https://www.wis-tns.org/object/2026aloa) near IC2328

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2328 as this object's host. The 0.88024° (52.81′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T20:41:16Z · 15 days · 19.82 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2328** · `IC2328` |
| Catalog display name | IC2328 |
| Type / constellation | Nebula · Cancer |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.88024° · 52.81′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) bright, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, much / magnitude extended 65deg |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aloa) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=124.800833%2020.116842&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 336. [AT2026alpn](https://www.wis-tns.org/object/2026alpn) near NGC7134

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7134 as this object's host. The 0.97054° (58.23′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-07T00:28:22Z · 25 days · 22.23 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7134** · `NGC7134` |
| Catalog display name | NGC7134 |
| Type / constellation | Nebula · Capricornus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.97054° · 58.23′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alpn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=327.1963158%20-12.0152363&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 337. [AT2026alqr](https://www.wis-tns.org/object/2026alqr) near IC2631

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2631 as this object's host. The 0.80122° (48.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T07:52:29Z · 23 days · 19.94 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2631** · `IC2631` |
| Catalog display name | IC2631 |
| Type / constellation | Nebula · Chamaeleon |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.80122° · 48.07′ |
| Catalog description | IC 2631 or Chamaeleon Cloud is a bright reflection nebula in the southern constellation of Chamaeleon. The nebula is lit up by a massive pre-main sequence star called HD 97300 at a distance of ~630 light years. It can be found 14.9° above the galactic plane of the Milky Way. IC 2631 can be easily seen in the southern hemisphere for the most part of the year. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alqr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=170.6376735%20-76.9558983&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 338. [AT2026alqs](https://www.wis-tns.org/object/2026alqs) near IC2631

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2631 as this object's host. The 0.96469° (57.88′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T07:52:29Z · 23 days · 22.86 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2631** · `IC2631` |
| Catalog display name | IC2631 |
| Type / constellation | Nebula · Chamaeleon |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.96469° · 57.88′ |
| Catalog description | IC 2631 or Chamaeleon Cloud is a bright reflection nebula in the southern constellation of Chamaeleon. The nebula is lit up by a massive pre-main sequence star called HD 97300 at a distance of ~630 light years. It can be found 14.9° above the galactic plane of the Milky Way. IC 2631 can be easily seen in the southern hemisphere for the most part of the year. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alqs) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=166.5145552%20-77.555267&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 339. [AT2026ajou](https://www.wis-tns.org/object/2026ajou) near IC5251

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5251 as this object's host. The 1.43459° (86.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T20:16:00Z · 20 days · 19.83 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4619....1M](https://ui.adsabs.harvard.edu/abs/2026TNSTR4619....1M/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5251** · `IC5251` |
| Catalog display name | IC5251 |
| Type / constellation | Nebula · Pegasus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.43459° · 86.08′ |
| Catalog description | extremely, excessively faint |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ajou) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=341.166225%209.729192&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 340. [AT2026akdn](https://www.wis-tns.org/object/2026akdn) near IC5248

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5248 as this object's host. The 1.11150° (66.69′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-14T14:54:14Z · 18 days · 22.2 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4693....1X](https://ui.adsabs.harvard.edu/abs/2026TNSTR4693....1X/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5248** · `IC5248` |
| Catalog display name | IC5248 |
| Type / constellation | Nebula · Aquarius |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.11150° · 66.69′ |
| Catalog description | suspected (13.5 mag) |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akdn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=342.2395361%20-0.0197937&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 341. [AT2026akrz](https://www.wis-tns.org/object/2026akrz) near IC1547

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1547 as this object's host. The 1.08700° (65.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T02:38:17Z · 10 days · 19.65 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1547** · `IC1547` |
| Catalog display name | IC1547 |
| Type / constellation | Nebula · Andromeda |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.08700° · 65.22′ |
| Catalog description | eF.pS, suddenly (abruptly) / south brighter middle, or in the middle a single star |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akrz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=4.2405526%2022.3044186&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 342. [AT2026aksv](https://www.wis-tns.org/object/2026aksv) near NGC3708

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3708 as this object's host. The 1.64139° (98.48′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T22:55:12Z · 14 days · 20.51 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3708** · `NGC3708` |
| Catalog display name | NGC3708 |
| Type / constellation | Nebula · Leo |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.64139° · 98.48′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aksv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=172.765583%20-1.584425&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 343. [AT2026aksx](https://www.wis-tns.org/object/2026aksx) near NGC3387

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3387 as this object's host. The 1.06791° (64.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-19T22:33:36Z · 13 days · 22.18 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3387** · `NGC3387` |
| Catalog display name | NGC3387 |
| Type / constellation | Nebula · Sextans |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.06791° · 64.07′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aksx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=161.516125%204.050519&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 344. [AT2026aktm](https://www.wis-tns.org/object/2026aktm) near Collinder 113 (CR113)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 113 (CR113) as this object's host. The 1.01419° (60.85′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T19:39:21Z · 15 days · 21.38 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Collinder 113 (CR113)** · `CR113` |
| Catalog display name | Collinder 113 (CR113) |
| Type / constellation | Open cluster · Gemini |
| Catalog magnitude / angular size | 9.5 · 4.2′ × 4.2′ |
| Distance | 3.4 kpc |
| Separation | 1.01419° · 60.85′ |
| Catalog description | NGC 2266 is an open cluster of stars in the constellation of Gemini. It was discovered by German-British astronomer William Herschel on 7 December 1785. This is a relatively dim cluster with an integrated visual magnitude of 9.5 and an angular size of 5.0′. The stellar members can be readily resolved with an amateur telescope. NGC 2266 is located at a distance of 10,603 ly (3,251.0 pc) from the Sun. It is located close to the opposite part of the sky from the Galactic Center, or the anti-center. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aktm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=99.790208%2026.559603&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 345. [AT2026akty](https://www.wis-tns.org/object/2026akty) near Collinder 144 (CR144)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 144 (CR144) as this object's host. The 1.33609° (80.17′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T10:19:40Z · 14 days · 19.79 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Collinder 144 (CR144)** · `CR144` |
| Catalog display name | Collinder 144 (CR144) |
| Type / constellation | Open cluster · Gemini |
| Catalog magnitude / angular size | 8 · 4.62′ × 4.62′ |
| Distance | 0.512 kpc |
| Separation | 1.33609° · 80.17′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akty) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=111.9316171%2014.93818&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 346. [AT2026akug](https://www.wis-tns.org/object/2026akug) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.90789° (114.47′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-24T15:38:22Z · 8 days · 27.37 F200W |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Robin's Egg Nebula** · `NGC 1360` |
| Catalog display name | Robin's Egg Nebula |
| Type / constellation | Planetary nebula · For |
| Catalog magnitude / angular size | — · 6′ × 4.5′ |
| Distance | — |
| Separation | 1.90789° · 114.47′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akug) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.213333%20-27.773494&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 347. [AT2026akvb](https://www.wis-tns.org/object/2026akvb) near Arp 147

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Arp 147 as this object's host. The 1.52711° (91.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T06:23:22Z · 10 days · 19.75 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Arp 147** · `IC 298` |
| Catalog display name | Arp 147 |
| Type / constellation | CiG · Cet |
| Catalog magnitude / angular size | — · 0.8′ × 0.8′ |
| Distance | 430 ly |
| Separation | 1.52711° · 91.63′ |
| Catalog description | Arp 147 is an interacting pair of ring galaxies. It lies 430 million to 440 million light years away in the constellation Cetus and does not appear to be part of any significant galaxy group. The system was originally discovered in 1893 by Stephane Javelle and is listed in the Atlas of Peculiar Galaxies. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akvb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=48.5399064%20-0.0367249&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 348. [AT2026akvp](https://www.wis-tns.org/object/2026akvp) near NGC2953

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2953 as this object's host. The 1.09202° (65.52′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-14T22:17:45Z · 18 days · 20.46 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2953** · `NGC2953` |
| Catalog display name | NGC2953 |
| Type / constellation | Nebula · Leo |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.09202° · 65.52′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akvp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=145.404375%2015.878717&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 349. [AT2026akyb](https://www.wis-tns.org/object/2026akyb) near IC5385

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5385 as this object's host. The 1.19034° (71.42′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-23T13:46:33Z · 9 days · 21.29 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5385** · `IC5385` |
| Catalog display name | IC5385 |
| Type / constellation | Nebula · Pisces |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.19034° · 71.42′ |
| Catalog description | extremely, excessively faint (not verified) |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akyb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=2.595875%20-0.722333&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 350. [AT2026akyl](https://www.wis-tns.org/object/2026akyl) near Beehive cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Beehive cluster as this object's host. The 1.61648° (96.99′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T21:40:19Z · 20 days · 22.11 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Beehive cluster** · `NGC2632` |
| Catalog display name | Beehive cluster |
| Type / constellation | Open cluster · Cancer |
| Catalog magnitude / angular size | 3.1 · 108.6′ × 108.6′ |
| Distance | 0.187 kpc |
| Separation | 1.61648° · 96.99′ |
| Catalog description | (See Praesepe) |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akyl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=130.216292%2021.284317&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 351. [AT2026alaf](https://www.wis-tns.org/object/2026alaf) near Lynds Bright Nebula 718 (LBN718)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 718 (LBN718) as this object's host. The 1.48634° (89.18′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T08:10:19Z · 4 days · 19.82 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 718 (LBN718)** · `LBN718` |
| Catalog display name | Lynds Bright Nebula 718 (LBN718) |
| Type / constellation | HII · Perseus |
| Catalog magnitude / angular size | — · 210′ × 30′ |
| Distance | — |
| Separation | 1.48634° · 89.18′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026alaf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=51.5437648%2038.8119628&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 352. [AT2026alah](https://www.wis-tns.org/object/2026alah) near IC5366

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5366 as this object's host. The 1.50111° (90.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-21T05:10:52Z · 11 days · 20.54 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5366** · `IC5366` |
| Catalog display name | IC5366 |
| Type / constellation | Nebula · Cassiopeia |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.50111° · 90.07′ |
| Catalog description | extremely, excessively large, much / magnitude extended (30'by 10') |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alah) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=1.3445477%2053.7531265&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 353. [AT2026albf](https://www.wis-tns.org/object/2026albf) near IC2013

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2013 as this object's host. The 1.26162° (75.70′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T15:46:33Z · 15 days · 20.18 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2013** · `IC2013` |
| Catalog display name | IC2013 |
| Type / constellation | Nebula · Eridanus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.26162° · 75.70′ |
| Catalog description | considerably bright, considerably large, much / magnitude extended 170deg , considerably brighter middle, or in the middle, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026albf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.245474%20-17.999518&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 354. [AT2026albq](https://www.wis-tns.org/object/2026albq) near IC 1987

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1987 as this object's host. The 1.32073° (79.24′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T12:55:06Z · 15 days · 19.93 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4838....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4838....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1987** · `IC 1987` |
| Catalog display name | IC 1101 |
| Type / constellation | CiG · Ret |
| Catalog magnitude / angular size | — · 1.4′ × 1.5′ |
| Distance | — |
| Separation | 1.32073° · 79.24′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1987 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026albq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.838215%20-54.694951&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 355. [AT2026albt](https://www.wis-tns.org/object/2026albt) near NGC1498

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1498 as this object's host. The 1.67090° (100.25′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T17:38:39Z · 23 days · 20.14 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1498** · `NGC1498` |
| Catalog display name | NGC1498 |
| Type / constellation | Open cluster · Eridanus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.67090° · 100.25′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026albt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.587376%20-12.808625&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 356. [AT2026alcj](https://www.wis-tns.org/object/2026alcj) near Messier 79 (M79)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Messier 79 (M79) as this object's host. The 1.99814° (119.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T15:07:06Z · 17 days · 20.19 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Messier 79 (M79)** · `M79` |
| Catalog display name | Messier 79 (M79) |
| Type / constellation | Globular cluster · Lepus |
| Catalog magnitude / angular size | 7.7 · 8.7′ × 8.7′ |
| Distance | 12.908 kpc |
| Separation | 1.99814° · 119.89′ |
| Catalog description | Messier 79 is a globular cluster in the southern constellation Lepus. It was discovered by Pierre Méchain in 1780 and is about 42,000 light-years away from Earth and 60,000 light years from the Galactic Center. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alcj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=82.842333%20-25.805907&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 357. [AT2026aldu](https://www.wis-tns.org/object/2026aldu) near Lynds Bright Nebula 639 (LBN639)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 639 (LBN639) as this object's host. The 1.59622° (95.77′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T17:41:16Z · 6 days · 20.38 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 639 (LBN639)** · `LBN639` |
| Catalog display name | Lynds Bright Nebula 639 (LBN639) |
| Type / constellation | HII · Pisces |
| Catalog magnitude / angular size | — · 25′ × 8′ |
| Distance | — |
| Separation | 1.59622° · 95.77′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026aldu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=18.932417%2018.170031&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 358. [AT2026algh](https://www.wis-tns.org/object/2026algh) near NGC7453

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7453 as this object's host. The 1.69789° (101.87′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T01:11:11Z · 20 days · 21.98 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7453** · `NGC7453` |
| Catalog display name | NGC7453 |
| Type / constellation | Nebula · Aquarius |
| Catalog magnitude / angular size | — · 0.3′ × 0.3′ |
| Distance | — |
| Separation | 1.69789° · 101.87′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026algh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=347.0462807%20-6.1253326&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 359. [AT2026algj](https://www.wis-tns.org/object/2026algj) near NGC7526

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7526 as this object's host. The 1.13864° (68.32′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-13T00:30:33Z · 19 days · 22.29 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7526** · `NGC7526` |
| Catalog display name | NGC7526 |
| Type / constellation | Nebula · Aquarius |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.13864° · 68.32′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026algj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=348.6682945%20-10.3493185&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 360. [AT2026algs](https://www.wis-tns.org/object/2026algs) near NGC7526

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7526 as this object's host. The 1.39281° (83.57′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-13T00:24:46Z · 19 days · 22.21 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7526** · `NGC7526` |
| Catalog display name | NGC7526 |
| Type / constellation | Nebula · Aquarius |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.39281° · 83.57′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026algs) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=347.2751823%20-8.5466976&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 361. [AT2026algt](https://www.wis-tns.org/object/2026algt) near IC5344

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5344 as this object's host. The 1.39601° (83.76′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T01:34:34Z · 20 days · 21.92 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5344** · `IC5344` |
| Catalog display name | IC5344 |
| Type / constellation | Nebula · Aquarius |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.39601° · 83.76′ |
| Catalog description | very faint, large, others near |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026algt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=354.1913789%20-6.2184364&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 362. [AT2026alhq](https://www.wis-tns.org/object/2026alhq) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 1.56558° (93.93′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-14T05:04:43Z · 18 days · 22.12 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2055** · `IC2055` |
| Catalog display name | IC2055 |
| Type / constellation | Nebula · Dorado |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.56558° · 93.93′ |
| Catalog description | faint, small in angular size, considerably extended north-south, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alhq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=64.3771355%20-47.3592817&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 363. [AT2026alhw](https://www.wis-tns.org/object/2026alhw) near IC1457

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1457 as this object's host. The 1.28179° (76.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T00:20:20Z · 17 days · 21.81 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1457** · `IC1457` |
| Catalog display name | IC1457 |
| Type / constellation | Nebula · Aquarius |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.28179° · 76.91′ |
| Catalog description | extremely, excessively faint, a star of 10th magnitude south following 1' |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alhw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=343.0384012%20-4.5646863&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 364. [AT2026alks](https://www.wis-tns.org/object/2026alks) near Lynds Bright Nebula 991 (LBN991)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 991 (LBN991) as this object's host. The 1.08428° (65.06′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T12:39:51Z · 2 days · 20.21 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 991 (LBN991)** · `LBN991` |
| Catalog display name | Lynds Bright Nebula 991 (LBN991) |
| Type / constellation | HII · Lepus |
| Catalog magnitude / angular size | — · 70′ × 5′ |
| Distance | — |
| Separation | 1.08428° · 65.06′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026alks) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=78.219876%20-11.451323&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 365. [AT2026allh](https://www.wis-tns.org/object/2026allh) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.69074° (101.44′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-13T03:55:16Z · 19 days · 23.24 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC894** · `NGC894` |
| Catalog display name | NGC894 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.69074° · 101.44′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026allh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.737133%20-3.950369&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 366. [AT2026allj](https://www.wis-tns.org/object/2026allj) near NGC7526

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7526 as this object's host. The 1.45605° (87.36′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-10T00:48:58Z · 22 days · 22.22 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4891....1P](https://ui.adsabs.harvard.edu/abs/2026TNSTR4891....1P/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7526** · `NGC7526` |
| Catalog display name | NGC7526 |
| Type / constellation | Nebula · Aquarius |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.45605° · 87.36′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026allj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=347.2328541%20-8.4923736&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 367. [AT2026almr](https://www.wis-tns.org/object/2026almr) near Lynds Bright Nebula 188 (LBN188)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 188 (LBN188) as this object's host. The 1.03132° (61.88′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T11:47:02Z · 5 days · 22.51 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 188 (LBN188)** · `LBN188` |
| Catalog display name | Lynds Bright Nebula 188 (LBN188) |
| Type / constellation | HII · Pisces |
| Catalog magnitude / angular size | — · 22′ × 12′ |
| Distance | — |
| Separation | 1.03132° · 61.88′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026almr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=343.509%200.385589&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 368. [AT2026almt](https://www.wis-tns.org/object/2026almt) near Lynds Bright Nebula 188 (LBN188)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 188 (LBN188) as this object's host. The 1.22335° (73.40′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T11:55:40Z · 5 days · 22.52 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 188 (LBN188)** · `LBN188` |
| Catalog display name | Lynds Bright Nebula 188 (LBN188) |
| Type / constellation | HII · Pisces |
| Catalog magnitude / angular size | — · 22′ × 12′ |
| Distance | — |
| Separation | 1.22335° · 73.40′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026almt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=344.743917%20-1.098792&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 369. [AT2026alnx](https://www.wis-tns.org/object/2026alnx) near NGC2531

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2531 as this object's host. The 1.97963° (118.78′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T21:43:12Z · 20 days · 22.17 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2531** · `NGC2531` |
| Catalog display name | NGC2531 |
| Type / constellation | Nebula · Cancer |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.97963° · 118.78′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alnx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=122.46975%2019.750547&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 370. [AT2026alny](https://www.wis-tns.org/object/2026alny) near IC2328

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2328 as this object's host. The 1.52806° (91.68′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T21:44:38Z · 20 days · 22.25 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2328** · `IC2328` |
| Catalog display name | IC2328 |
| Type / constellation | Nebula · Cancer |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.52806° · 91.68′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) bright, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, much / magnitude extended 65deg |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alny) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=124.729875%2020.925136&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 371. [AT2026alop](https://www.wis-tns.org/object/2026alop) near IC5194

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5194 as this object's host. The 1.66791° (100.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T00:35:32Z · 17 days · 21.74 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5194** · `IC5194` |
| Catalog display name | IC5194 |
| Type / constellation | Nebula · Aquarius |
| Catalog magnitude / angular size | — · 0.2′ × 0.2′ |
| Distance | — |
| Separation | 1.66791° · 100.07′ |
| Catalog description | extremely, excessively faint (not found again) |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alop) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=335.0458087%20-14.4488503&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 372. [AT2026alow](https://www.wis-tns.org/object/2026alow) near IC1457

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1457 as this object's host. The 1.19579° (71.75′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T00:21:00Z · 17 days · 22.48 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1457** · `IC1457` |
| Catalog display name | IC1457 |
| Type / constellation | Nebula · Aquarius |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.19579° · 71.75′ |
| Catalog description | extremely, excessively faint, a star of 10th magnitude south following 1' |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alow) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=344.5756793%20-4.6133091&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 373. [AT2026aloy](https://www.wis-tns.org/object/2026aloy) near NGC7526

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7526 as this object's host. The 1.74853° (104.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-13T00:24:08Z · 19 days · 21.85 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7526** · `NGC7526` |
| Catalog display name | NGC7526 |
| Type / constellation | Nebula · Aquarius |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.74853° · 104.91′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aloy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=346.8472972%20-8.6177474&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 374. [AT2026aloz](https://www.wis-tns.org/object/2026aloz) near NGC7526

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7526 as this object's host. The 1.78489° (107.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-13T00:24:08Z · 19 days · 21.83 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7526** · `NGC7526` |
| Catalog display name | NGC7526 |
| Type / constellation | Nebula · Aquarius |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.78489° · 107.09′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aloz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=346.7222565%20-9.5048437&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 375. [AT2026alpl](https://www.wis-tns.org/object/2026alpl) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.52267° (91.36′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T03:29:37Z · 20 days · 21.17 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC894** · `NGC894` |
| Catalog display name | NGC894 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.52267° · 91.36′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alpl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=33.8834797%20-5.7668318&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 376. [AT2026alpz](https://www.wis-tns.org/object/2026alpz) near IC2631

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2631 as this object's host. The 1.75552° (105.33′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T07:52:29Z · 23 days · 22.03 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2631** · `IC2631` |
| Catalog display name | IC2631 |
| Type / constellation | Nebula · Chamaeleon |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.75552° · 105.33′ |
| Catalog description | IC 2631 or Chamaeleon Cloud is a bright reflection nebula in the southern constellation of Chamaeleon. The nebula is lit up by a massive pre-main sequence star called HD 97300 at a distance of ~630 light years. It can be found 14.9° above the galactic plane of the Milky Way. IC 2631 can be easily seen in the southern hemisphere for the most part of the year. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alpz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=173.9945798%20-77.596622&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 377. [AT2026alqa](https://www.wis-tns.org/object/2026alqa) near IC2631

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2631 as this object's host. The 1.28407° (77.04′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T07:52:29Z · 23 days · 21.76 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2631** · `IC2631` |
| Catalog display name | IC2631 |
| Type / constellation | Nebula · Chamaeleon |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.28407° · 77.04′ |
| Catalog description | IC 2631 or Chamaeleon Cloud is a bright reflection nebula in the southern constellation of Chamaeleon. The nebula is lit up by a massive pre-main sequence star called HD 97300 at a distance of ~630 light years. It can be found 14.9° above the galactic plane of the Milky Way. IC 2631 can be easily seen in the southern hemisphere for the most part of the year. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alqa) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=170.7899723%20-77.6644119&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 378. [AT2026alqb](https://www.wis-tns.org/object/2026alqb) near IC2631

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2631 as this object's host. The 1.24338° (74.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T07:52:29Z · 23 days · 23.4 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2631** · `IC2631` |
| Catalog display name | IC2631 |
| Type / constellation | Nebula · Chamaeleon |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.24338° · 74.60′ |
| Catalog description | IC 2631 or Chamaeleon Cloud is a bright reflection nebula in the southern constellation of Chamaeleon. The nebula is lit up by a massive pre-main sequence star called HD 97300 at a distance of ~630 light years. It can be found 14.9° above the galactic plane of the Milky Way. IC 2631 can be easily seen in the southern hemisphere for the most part of the year. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alqb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=172.0920087%20-77.2902175&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 379. [AT2026alqc](https://www.wis-tns.org/object/2026alqc) near IC2631

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2631 as this object's host. The 1.37045° (82.23′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T07:35:20Z · 20 days · 23.51 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2631** · `IC2631` |
| Catalog display name | IC2631 |
| Type / constellation | Nebula · Chamaeleon |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.37045° · 82.23′ |
| Catalog description | IC 2631 or Chamaeleon Cloud is a bright reflection nebula in the southern constellation of Chamaeleon. The nebula is lit up by a massive pre-main sequence star called HD 97300 at a distance of ~630 light years. It can be found 14.9° above the galactic plane of the Milky Way. IC 2631 can be easily seen in the southern hemisphere for the most part of the year. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alqc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=168.8582068%20-77.9501695&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 380. [AT2026alqd](https://www.wis-tns.org/object/2026alqd) near IC2631

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2631 as this object's host. The 1.04607° (62.76′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T07:52:29Z · 23 days · 23.61 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2631** · `IC2631` |
| Catalog display name | IC2631 |
| Type / constellation | Nebula · Chamaeleon |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.04607° · 62.76′ |
| Catalog description | IC 2631 or Chamaeleon Cloud is a bright reflection nebula in the southern constellation of Chamaeleon. The nebula is lit up by a massive pre-main sequence star called HD 97300 at a distance of ~630 light years. It can be found 14.9° above the galactic plane of the Milky Way. IC 2631 can be easily seen in the southern hemisphere for the most part of the year. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alqd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=168.2514074%20-77.6456888&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 381. [AT2026alqe](https://www.wis-tns.org/object/2026alqe) near IC2631

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2631 as this object's host. The 1.72224° (103.33′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T07:52:29Z · 23 days · 20.58 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2631** · `IC2631` |
| Catalog display name | IC2631 |
| Type / constellation | Nebula · Chamaeleon |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.72224° · 103.33′ |
| Catalog description | IC 2631 or Chamaeleon Cloud is a bright reflection nebula in the southern constellation of Chamaeleon. The nebula is lit up by a massive pre-main sequence star called HD 97300 at a distance of ~630 light years. It can be found 14.9° above the galactic plane of the Milky Way. IC 2631 can be easily seen in the southern hemisphere for the most part of the year. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alqe) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=171.4631091%20-78.0988236&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 382. [AT2026alqf](https://www.wis-tns.org/object/2026alqf) near IC2631

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2631 as this object's host. The 1.62578° (97.55′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T07:52:29Z · 23 days · 21.38 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2631** · `IC2631` |
| Catalog display name | IC2631 |
| Type / constellation | Nebula · Chamaeleon |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.62578° · 97.55′ |
| Catalog description | IC 2631 or Chamaeleon Cloud is a bright reflection nebula in the southern constellation of Chamaeleon. The nebula is lit up by a massive pre-main sequence star called HD 97300 at a distance of ~630 light years. It can be found 14.9° above the galactic plane of the Milky Way. IC 2631 can be easily seen in the southern hemisphere for the most part of the year. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alqf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=169.6380879%20-78.1697442&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 383. [AT2026alqp](https://www.wis-tns.org/object/2026alqp) near IC 1623

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1623 as this object's host. The 1.24473° (74.68′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T02:03:57Z · 20 days · 22.63 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1623** · `IC 1623` |
| Catalog display name | IC 1623 |
| Type / constellation | CiG · Cet |
| Catalog magnitude / angular size | — · 1.2′ × 1.2′ |
| Distance | 269,000,000 ly |
| Separation | 1.24473° · 74.68′ |
| Catalog description | IC 1623 is a galaxy merger in the constellation Cetus. The galaxy lies about 250 million light years away from Earth, which means, given its apparent dimensions, that IC 1623 is approximately 115,000 light years across. It was discovered by Lewis Swift on November 19, 1897. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alqp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=358.9837265%200.7187462&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 384. [AT2026alqq](https://www.wis-tns.org/object/2026alqq) near IC2631

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2631 as this object's host. The 1.13167° (67.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T07:52:29Z · 23 days · 22.97 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2631** · `IC2631` |
| Catalog display name | IC2631 |
| Type / constellation | Nebula · Chamaeleon |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.13167° · 67.90′ |
| Catalog description | IC 2631 or Chamaeleon Cloud is a bright reflection nebula in the southern constellation of Chamaeleon. The nebula is lit up by a massive pre-main sequence star called HD 97300 at a distance of ~630 light years. It can be found 14.9° above the galactic plane of the Milky Way. IC 2631 can be easily seen in the southern hemisphere for the most part of the year. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alqq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=172.3215161%20-76.8032398&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 385. [AT2026alqt](https://www.wis-tns.org/object/2026alqt) near IC2631

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2631 as this object's host. The 1.49607° (89.76′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T07:35:20Z · 20 days · 23.09 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2631** · `IC2631` |
| Catalog display name | IC2631 |
| Type / constellation | Nebula · Chamaeleon |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.49607° · 89.76′ |
| Catalog description | IC 2631 or Chamaeleon Cloud is a bright reflection nebula in the southern constellation of Chamaeleon. The nebula is lit up by a massive pre-main sequence star called HD 97300 at a distance of ~630 light years. It can be found 14.9° above the galactic plane of the Milky Way. IC 2631 can be easily seen in the southern hemisphere for the most part of the year. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alqt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=171.9239709%20-77.7375905&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 386. [AT2026alra](https://www.wis-tns.org/object/2026alra) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 1.26883° (76.13′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T05:22:30Z · 20 days · 23.69 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2055** · `IC2055` |
| Catalog display name | IC2055 |
| Type / constellation | Nebula · Dorado |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.26883° · 76.13′ |
| Catalog description | faint, small in angular size, considerably extended north-south, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alra) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=64.666617%20-47.663486&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 387. [AT2026aksa](https://www.wis-tns.org/object/2026aksa) near Alpha Persei Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 34/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Alpha Persei Cluster as this object's host. The 0.60304° (36.18′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T07:07:24Z · 10 days · 19.75 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4800....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4800....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Alpha Persei Cluster** · `MEL20` |
| Catalog display name | Alpha Persei Cluster |
| Type / constellation | Open cluster · Perseus |
| Catalog magnitude / angular size | 1.2 · — |
| Distance | — |
| Separation | 0.60304° · 36.18′ |
| Catalog description | The Alpha Persei Cluster, also known as Melotte 20 or Collinder 39, is an open cluster of stars in the northern constellation of Perseus. To the naked eye, the cluster consists of several blue-hued spectral type B stars. The most luminous member is the ~2nd magnitude yellow supergiant Mirfak, also known as Alpha Persei. Bright members also include Delta, Sigma, Psi, 29, 30, 34, and 48 Persei. The Hipparcos satellite and infrared color-magnitude diagram fitting have been used to establish a distance to the cluster of ~560 light-years (172 pc). The distance established via the independent analyses agree, thereby making the cluster an important rung on the cosmic distance ladder. As seen from the Earth, the extinction of the cluster due to interstellar dust is around 0.30. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026aksa) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=49.186185%2047.9067542&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 388. [AT2026akxc](https://www.wis-tns.org/object/2026akxc) near Lynds Bright Nebula 967 (LBN967)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 34/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 967 (LBN967) as this object's host. The 0.75607° (45.36′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-11T11:28:24Z · 21 days · 19.99 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 967 (LBN967)** · `LBN967` |
| Catalog display name | Lynds Bright Nebula 967 (LBN967) |
| Type / constellation | HII · Orion |
| Catalog magnitude / angular size | — · 15′ × 10′ |
| Distance | — |
| Separation | 0.75607° · 45.36′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026akxc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=85.5078695%20-3.9618554&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 389. [AT2026akzb](https://www.wis-tns.org/object/2026akzb) near Lynds Bright Nebula 779 (LBN779)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 34/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 779 (LBN779) as this object's host. The 0.78792° (47.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T09:07:25Z · 23 days · 21.07 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 779 (LBN779)** · `LBN779` |
| Catalog display name | Lynds Bright Nebula 779 (LBN779) |
| Type / constellation | HII · Taurus |
| Catalog magnitude / angular size | — · 150′ × 60′ |
| Distance | — |
| Separation | 0.78792° · 47.28′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026akzb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.5689361%2024.6443212&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 390. [AT2026aldk](https://www.wis-tns.org/object/2026aldk) near Lynds Dark Nebula 672 (LDN672)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 34/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Dark Nebula 672 (LDN672) as this object's host. The 0.65900° (39.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T02:03:58Z · 20 days · 19.8 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Dark Nebula 672 (LDN672)** · `LDN672` |
| Catalog display name | Lynds Dark Nebula 672 (LDN672) |
| Type / constellation | Dark nebula · Aquila |
| Catalog magnitude / angular size | — · 56.12′ × 56.12′ |
| Distance | — |
| Separation | 0.65900° · 39.54′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026aldk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=297.2764717%206.7152607&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 391. [AT2026allt](https://www.wis-tns.org/object/2026allt) near Lynds Dark Nebula 1615 (LDN1615)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 34/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Dark Nebula 1615 (LDN1615) as this object's host. The 0.42777° (25.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T14:03:20Z · 27 days · 20.1 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Dark Nebula 1615 (LDN1615)** · `LDN1615` |
| Catalog display name | Lynds Dark Nebula 1615 (LDN1615) |
| Type / constellation | Dark nebula · Orion |
| Catalog magnitude / angular size | — · 19.62′ × 19.62′ |
| Distance | — |
| Separation | 0.42777° · 25.67′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026allt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=75.953162%20-3.108187&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 392. [SN2026agyo](https://www.wis-tns.org/object/2026agyo) near NGC6666

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 33/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6666 as this object's host. The 1.88773° (113.26′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.1 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-28T02:46:16Z · 35 days · 19.01 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4321....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4321....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC6666** · `NGC6666` |
| Catalog display name | NGC6666 |
| Type / constellation | Nebula · Lyra |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.88773° · 113.26′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; older than 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026agyo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=277.3706724%2035.133444&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 393. [SN2026acgi](https://www.wis-tns.org/object/2026acgi) near IC 1790

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 30/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1790 as this object's host. The 0.73616° (44.17′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN IIb |
| Redshift | 0.0445 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-16T11:09:53Z · 77 days · 20.58 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR3776....1C](https://ui.adsabs.harvard.edu/abs/2026TNSTR3776....1C/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1790** · `IC 1790` |
| Catalog display name | NGC 5221 |
| Type / constellation | Galaxy · Ari |
| Catalog magnitude / angular size | — · 0.82′ × 0.28′ |
| Distance | — |
| Separation | 0.73616° · 44.17′ |
| Catalog description | NGC 5221 is a spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 7,258±21 km/s, which corresponds to a Hubble distance of 349.2 ± 24.5 Mly (107.06 ± 7.50 Mpc). However, eight non-redshift measurements give a closer mean distance of 317.31 ± 5.34 Mly (97.288 ± 1.638 Mpc). It was discovered by German-British astronomer William Herschel on 12 April 1784. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1790 has the different designation NGC 5221 as its display name.

**Why it ranked:** confirmed high-interest transient class; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026acgi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.2192967%2011.7961668&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 394. [AT2026ahtg](https://www.wis-tns.org/object/2026ahtg) near IC1953

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 28/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1953 as this object's host. The 1.01019° (60.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T12:49:51Z · 31 days · 19.25 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4390....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4390....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1953** · `IC1953` |
| Catalog display name | IC1953 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 12 · 2.26′ × 1.19′ |
| Distance | 22,900 kpc |
| Separation | 1.01019° · 60.61′ |
| Catalog description | IC 1953 is a barred spiral galaxy situated in the constellation of Eridanus. Located about 83.4 million light years away, it is a member of the Eridanus Cluster of galaxies, a cluster of about 200 galaxies. It was discovered by DeLisle Stewart in 1899. |

**Why it ranked:** unclassified transient candidate; older than 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ahtg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.2387294%20-22.4746172&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 395. [AT2026allm](https://www.wis-tns.org/object/2026allm) near IC2940

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 28/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2940 as this object's host. The 1.54472° (92.68′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-28T12:52:33Z · 35 days · 18.34 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2940** · `IC2940` |
| Catalog display name | IC2940 |
| Type / constellation | Nebula · Leo |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.54472° · 92.68′ |
| Catalog description | extremely, excessively faint, suspected (not suddenly (abruptly) / south most extremely north at Birr) |

**Why it ranked:** unclassified transient candidate; older than 30 days; discovery magnitude ≤18.5; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026allm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=173.2636481%2023.3451033&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 396. [AT2026akda](https://www.wis-tns.org/object/2026akda) near Collinder 285 (CR285)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 285 (CR285) as this object's host. The 1.13740° (68.24′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-03T11:46:48Z · 29 days · 20.18 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4695....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4695....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Collinder 285 (CR285)** · `CR285` |
| Catalog display name | Collinder 285 (CR285) |
| Type / constellation | Open cluster · Ursa Major |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.13740° · 68.24′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026akda) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=179.0756697%2057.2991977&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 397. [AT2026akjb](https://www.wis-tns.org/object/2026akjb) near Lynds Bright Nebula 896 (LBN896)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 896 (LBN896) as this object's host. The 1.22066° (73.24′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T10:13:26Z · 14 days · 21.26 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4725....1C](https://ui.adsabs.harvard.edu/abs/2026TNSTR4725....1C/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 896 (LBN896)** · `LBN896` |
| Catalog display name | Lynds Bright Nebula 896 (LBN896) |
| Type / constellation | HII · Eridanus |
| Catalog magnitude / angular size | — · 40′ × 10′ |
| Distance | — |
| Separation | 1.22066° · 73.24′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026akjb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=66.3034134%20-7.3539285&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 398. [AT2026akrp](https://www.wis-tns.org/object/2026akrp) near Lynds Bright Nebula 418 (LBN418)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 418 (LBN418) as this object's host. The 1.28858° (77.31′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T13:06:14Z · 14 days · 20.93 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4780....1X](https://ui.adsabs.harvard.edu/abs/2026TNSTR4780....1X/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 418 (LBN418)** · `LBN418` |
| Catalog display name | Lynds Bright Nebula 418 (LBN418) |
| Type / constellation | HII · Pegasus |
| Catalog magnitude / angular size | — · 200′ × 120′ |
| Distance | — |
| Separation | 1.28858° · 77.31′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026akrp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=342.9094993%2023.8637689&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 399. [AT2026aktb](https://www.wis-tns.org/object/2026aktb) near Lynds Bright Nebula 188 (LBN188)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 188 (LBN188) as this object's host. The 1.25733° (75.44′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-23T14:51:21Z · 9 days · 21.39 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 188 (LBN188)** · `LBN188` |
| Catalog display name | Lynds Bright Nebula 188 (LBN188) |
| Type / constellation | HII · Pisces |
| Catalog magnitude / angular size | — · 22′ × 12′ |
| Distance | — |
| Separation | 1.25733° · 75.44′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026aktb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=343.297333%20-0.266722&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 400. [AT2026akvn](https://www.wis-tns.org/object/2026akvn) near Lynds Bright Nebula 188 (LBN188)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 188 (LBN188) as this object's host. The 1.52538° (91.52′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-23T13:12:00Z · 9 days · 21.38 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 188 (LBN188)** · `LBN188` |
| Catalog display name | Lynds Bright Nebula 188 (LBN188) |
| Type / constellation | HII · Pisces |
| Catalog magnitude / angular size | — · 22′ × 12′ |
| Distance | — |
| Separation | 1.52538° · 91.52′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026akvn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=344.2705%201.608019&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 401. [AT2026akyk](https://www.wis-tns.org/object/2026akyk) near Lynds Bright Nebula 480 (LBN480)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 480 (LBN480) as this object's host. The 1.58596° (95.16′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T18:27:21Z · 20 days · 21.68 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 480 (LBN480)** · `LBN480` |
| Catalog display name | Lynds Bright Nebula 480 (LBN480) |
| Type / constellation | HII · Andromeda |
| Catalog magnitude / angular size | — · 90′ × 20′ |
| Distance | — |
| Separation | 1.58596° · 95.16′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026akyk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=351.62225%2036.566406&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 402. [AT2026alac](https://www.wis-tns.org/object/2026alac) near Goblet of Fire nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Goblet of Fire nebula as this object's host. The 1.98429° (119.06′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T05:08:55Z · 26 days · 19.55 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Goblet of Fire nebula** · `StDr56` |
| Catalog display name | Goblet of Fire nebula |
| Type / constellation | Planetary nebula · Tri |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.98429° · 119.06′ |
| Catalog description | Constance Elaine Trimmer "Connie" Willis is an American science fiction and fantasy writer. She has won more major genre awards than any other writer, including eleven Hugo Awards and seven Nebula Awards. Most recently, she won the "Best Novel" Hugo and Nebula Awards for Blackout/All Clear (2010). She was inducted by the Science Fiction Hall of Fame in 2009 and the Science Fiction Writers of America named her its 28th SFWA Grand Master in 2011. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026alac) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=33.3800704%2028.6494563&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 403. [AT2026alau](https://www.wis-tns.org/object/2026alau) near Lynds Bright Nebula 188 (LBN188)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 188 (LBN188) as this object's host. The 1.97845° (118.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-21T14:08:09Z · 11 days · 21.38 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 188 (LBN188)** · `LBN188` |
| Catalog display name | Lynds Bright Nebula 188 (LBN188) |
| Type / constellation | HII · Pisces |
| Catalog magnitude / angular size | — · 22′ × 12′ |
| Distance | — |
| Separation | 1.97845° · 118.71′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026alau) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=343.398167%201.743356&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 404. [AT2026alcd](https://www.wis-tns.org/object/2026alcd) near Lynds Bright Nebula 834 (LBN834)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 834 (LBN834) as this object's host. The 1.71308° (102.78′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T06:19:18Z · 10 days · 19.94 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 834 (LBN834)** · `LBN834` |
| Catalog display name | Lynds Bright Nebula 834 (LBN834) |
| Type / constellation | HII · Taurus |
| Catalog magnitude / angular size | — · 140′ × 25′ |
| Distance | — |
| Separation | 1.71308° · 102.78′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026alcd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=64.5322119%206.589306&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 405. [SN2026ahfn](https://www.wis-tns.org/object/2026ahfn) near Lynds Bright Nebula 870 (LBN870)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 25/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 870 (LBN870) as this object's host. The 1.01310° (60.79′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.096 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T01:42:00Z · 33 days · 19.21 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4362....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4362....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 870 (LBN870)** · `LBN870` |
| Catalog display name | Lynds Bright Nebula 870 (LBN870) |
| Type / constellation | HII · Eridanus |
| Catalog magnitude / angular size | — · 65′ × 2′ |
| Distance | — |
| Separation | 1.01310° · 60.79′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; older than 30 days; discovery magnitude in watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026ahfn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=51.3395103%20-10.0928893&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 406. [SN2026abgw](https://www.wis-tns.org/object/2026abgw) near IC1729

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 23/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1729 as this object's host. The 1.18379° (71.03′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.136045 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-04T11:04:06Z · 89 days · 19.97 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR3673....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR3673....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1729** · `IC1729` |
| Catalog display name | IC1729 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 12.5 · 2.22′ × 1.25′ |
| Distance | — |
| Separation | 1.18379° · 71.03′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) bright, extremely, excessively small in angular size, almost stellar, pointlike, rr? |

**Why it ranked:** confirmed high-interest transient class; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026abgw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=27.951361%20-27.3916448&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 407. [SN2026adhg](https://www.wis-tns.org/object/2026adhg) near NGC6643

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 23/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6643 as this object's host. The 1.63652° (98.19′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.065 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-30T03:12:29Z · 63 days · 19.65 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR3930....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR3930....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC6643** · `NGC6643` |
| Catalog display name | NGC6643 |
| Type / constellation | Galaxy · Draco |
| Catalog magnitude / angular size | 11.1 · 3.32′ × 1.63′ |
| Distance | 19,500 kpc |
| Separation | 1.63652° · 98.19′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026adhg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=272.077786%2073.1382515&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 408. [SN2026afvu](https://www.wis-tns.org/object/2026afvu) near IC382

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 23/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC382 as this object's host. The 1.64171° (98.50′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN |
| Redshift | 0.18 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-18T09:50:22Z · 45 days · 19.87 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4204....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4204....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC382** · `IC382` |
| Catalog display name | IC382 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 13.5 · 1.99′ × 1.18′ |
| Distance | 52,700 kpc |
| Separation | 1.64171° · 98.50′ |
| Catalog description | Messier 25, also known as IC 4725, is an open cluster of stars in the southern constellation of Sagittarius. The first recorded observation of this cluster was made by Philippe Loys de Chéseaux in 1745 and it was included in Charles Messier's list of nebulous objects in 1764. The cluster is located near some obscuring features, with a dark lane passing near the center. |

**Why it ranked:** confirmed high-interest transient class; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026afvu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=67.7666351%20-8.7747286&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 409. [SN2026agvo](https://www.wis-tns.org/object/2026agvo) near IC 1419

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 23/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1419 as this object's host. The 1.21719° (73.03′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.07853 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-18T02:56:09Z · 45 days · 19.88 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4288....1H](https://ui.adsabs.harvard.edu/abs/2026TNSTR4288....1H/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1419** · `IC 1419` |
| Catalog display name | NGC 1198 |
| Type / constellation | Galaxy · Aqr |
| Catalog magnitude / angular size | — · 0.54′ × 0.3′ |
| Distance | — |
| Separation | 1.21719° · 73.03′ |
| Catalog description | NGC 1198 is an elliptical galaxy in the constellation of Perseus. Its velocity with respect to the cosmic microwave background is 1419 ± 14 km/s, which corresponds to a Hubble distance of 20.92 ± 1.48 Mpc. It was discovered by French astronomer Édouard Stephan on 6 December 1880. This galaxy was also observed by the American astronomer Lewis Swift on 27 October 1888, and was later added to the Index Catalogue as IC 282. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1419 has the different designation NGC 1198 as its display name.

**Why it ranked:** confirmed high-interest transient class; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026agvo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=331.7350592%20-10.6509942&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 410. [SN2026afxf](https://www.wis-tns.org/object/2026afxf) near IC5340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 20/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5340 as this object's host. The 0.52787° (31.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.1 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-20T03:58:07Z · 43 days · 19.58 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4227....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4227....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5340** · `IC5340` |
| Catalog display name | IC5340 |
| Type / constellation | Nebula · Aquarius |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.52787° · 31.67′ |
| Catalog description | extremely, excessively faint, a star of 13th magnitude north 1'.5 |

**Why it ranked:** confirmed high-interest transient class; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026afxf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=354.1060958%20-4.9064084&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 411. [AT2026adld](https://www.wis-tns.org/object/2026adld) near IC 1419

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1419 as this object's host. The 0.52750° (31.65′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-09T08:28:25Z · 84 days · 21.41 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR3929....1C](https://ui.adsabs.harvard.edu/abs/2026TNSTR3929....1C/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1419** · `IC 1419` |
| Catalog display name | NGC 1198 |
| Type / constellation | Galaxy · Aqr |
| Catalog magnitude / angular size | — · 0.54′ × 0.3′ |
| Distance | — |
| Separation | 0.52750° · 31.65′ |
| Catalog description | NGC 1198 is an elliptical galaxy in the constellation of Perseus. Its velocity with respect to the cosmic microwave background is 1419 ± 14 km/s, which corresponds to a Hubble distance of 20.92 ± 1.48 Mpc. It was discovered by French astronomer Édouard Stephan on 6 December 1880. This galaxy was also observed by the American astronomer Lewis Swift on 27 October 1888, and was later added to the Index Catalogue as IC 282. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1419 has the different designation NGC 1198 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026adld) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=330.4469605%20-10.3592498&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 412. [AT2026akte](https://www.wis-tns.org/object/2026akte) near Mirach's Ghost

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Mirach's Ghost as this object's host. The 0.94077° (56.45′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-28T19:06:14Z · 35 days · 20.29 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Mirach's Ghost** · `NGC404` |
| Catalog display name | Mirach's Ghost |
| Type / constellation | Galaxy · Andromeda |
| Catalog magnitude / angular size | 10.6 · 3.4′ × 3.37′ |
| Distance | — |
| Separation | 0.94077° · 56.45′ |
| Catalog description | NGC 404 is a field galaxy located about 10 million light years away in the constellation Andromeda. It was discovered by William Herschel in 1784, and is visible through small telescopes. NGC 404 lies just beyond the Local Group and does not appear gravitationally bound to it. It is located within 7 arc-minutes of second magnitude star Mirach, making it a difficult target to observe or photograph and granting it the nickname "Mirach's Ghost". |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akte) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=16.501542%2035.091558&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 413. [AT2026akxg](https://www.wis-tns.org/object/2026akxg) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.88834° (53.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:23:51Z · 33 days · 23.59 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1527** · `NGC1527` |
| Catalog display name | NGC1527 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 10.8 · 4.58′ × 1.79′ |
| Distance | 17,500 kpc |
| Separation | 0.88834° · 53.30′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akxg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=62.849013%20-48.632253&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 414. [SN2026aeoz](https://www.wis-tns.org/object/2026aeoz) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 13/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.22157° (73.29′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.2 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-05T11:51:13Z · 58 days · 20.38 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4024....1J](https://ui.adsabs.harvard.edu/abs/2026TNSTR4024....1J/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC894** · `NGC894` |
| Catalog display name | NGC894 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.22157° · 73.29′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aeoz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.4699723%20-4.2911422&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 415. [SN2026ahva](https://www.wis-tns.org/object/2026ahva) near Spirograph Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 13/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Spirograph Nebula as this object's host. The 1.39512° (83.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.091 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T14:01:55Z · 31 days · 19.64 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4399....1L](https://ui.adsabs.harvard.edu/abs/2026TNSTR4399....1L/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Spirograph Nebula** · `IC 418` |
| Catalog display name | Spirograph Nebula |
| Type / constellation | Planetary nebula · Lep |
| Catalog magnitude / angular size | — · 0.23′ × 0.18′ |
| Distance | 3.6 ly |
| Separation | 1.39512° · 83.71′ |
| Catalog description | IC 418, also known as the Spirograph Nebula, is a bright planetary nebula located in the constellation of Lepus about 3,600 ly away from Earth. It spans 0.3 light-years across. The central star of the planetary nebula, HD 35914, is an O-type star with a spectral type of O7fp. The nebula formed a few thousand years ago during the star's last stages of its red giant phase. Material from the star's outer layers was ejected from the star into the surrounding space. The nebula's glow is caused by the central star's ultraviolet radiation interacting with the gas. |

**Why it ranked:** confirmed high-interest transient class; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ahva) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=81.3013116%20-13.9806938&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 416. [AT2026akrx](https://www.wis-tns.org/object/2026akrx) near IC2035

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2035 as this object's host. The 1.42035° (85.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:26:49Z · 33 days · 22.79 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2035** · `IC2035` |
| Catalog display name | IC2035 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 11.8 · 1.41′ × 1.17′ |
| Distance | 9,590 kpc |
| Separation | 1.42035° · 85.22′ |
| Catalog description | faint, very small in angular size, round |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akrx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=63.412208%20-46.689194&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 417. [AT2026almj](https://www.wis-tns.org/object/2026almj) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.39897° (83.94′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-31T04:25:58Z · 32 days · 23.11 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1527** · `NGC1527` |
| Catalog display name | NGC1527 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 10.8 · 4.58′ × 1.79′ |
| Distance | 17,500 kpc |
| Separation | 1.39897° · 83.94′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026almj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.3080168%20-49.1940475&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 418. [AT2026alns](https://www.wis-tns.org/object/2026alns) near NGC3953

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3953 as this object's host. The 1.03151° (61.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T22:20:38Z · 31 days · 21.06 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3953** · `NGC3953` |
| Catalog display name | NGC3953 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 10.1 · 6.14′ × 3.13′ |
| Distance | — |
| Separation | 1.03151° · 61.89′ |
| Catalog description | NGC 3953 is a barred spiral galaxy located in the constellation Ursa Major. Its velocity with respect to the cosmic microwave background is 1,236±13 km/s, which corresponds to a Hubble distance of 59.4 ± 4.2 Mly (18.22 ± 1.29 Mpc). However, 33 non-redshift measurements give a closer mean distance of 54.10 ± 1.93 Mly (16.588 ± 0.592 Mpc). It was discovered by Pierre Méchain on 12 March 1781. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alns) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=177.567%2051.450967&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 419. [AT2026alpu](https://www.wis-tns.org/object/2026alpu) near IC 2021

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 2021 as this object's host. The 1.90792° (114.48′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:22:31Z · 33 days · 23.32 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 2021** · `IC 2021` |
| Catalog display name | IC 10 |
| Type / constellation | Galaxy · Dor |
| Catalog magnitude / angular size | — · 0.65′ × 0.49′ |
| Distance | 2.5 ly |
| Separation | 1.90792° · 114.48′ |
| Catalog description | IC 10 is an irregular galaxy in the constellation Cassiopeia. It was discovered by American astronomer Lewis Swift on 8 October 1887. In 1935 Nicholas Mayall became the first to suggest that the object is extragalactic. Edwin Hubble suspected it might belong to the Local Group of galaxies, but its status remained uncertain for decades. The radial velocity of IC 10 was measured in 1962, and it was found to be approaching the Milky Way at approximately 350 km/s, strengthening the evidence for its membership in the Local Group. Its membership in the group was finally confirmed in 1996 by direct measurements of its distance based on observations of Cepheids; most estimates place the galaxy 2–3 million light years from Earth, with some estimates ranging from 1.5–4.5 million light years. Despite its closeness, the galaxy is rather difficult to study because it lies near the plane of the Milky Way and is therefore  heavily obscured by interstellar matter. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 2021 has the different designation IC 10 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alpu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.5078163%20-50.7605965&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 420. [AT2026alpx](https://www.wis-tns.org/object/2026alpx) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.89529° (113.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:22:31Z · 33 days · 21.89 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1527** · `NGC1527` |
| Catalog display name | NGC1527 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 10.8 · 4.58′ × 1.79′ |
| Distance | 17,500 kpc |
| Separation | 1.89529° · 113.72′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alpx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.212008%20-49.699839&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 421. [AT2026alqx](https://www.wis-tns.org/object/2026alqx) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.36069° (81.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T07:08:58Z · 33 days · 22.8 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1527** · `NGC1527` |
| Catalog display name | NGC1527 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 10.8 · 4.58′ × 1.79′ |
| Distance | 17,500 kpc |
| Separation | 1.36069° · 81.64′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alqx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=60.161125%20-47.510856&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 422. [AT2026akun](https://www.wis-tns.org/object/2026akun) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 0.64055° (38.43′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:13:22Z · 33 days · 23.06 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC894** · `NGC894` |
| Catalog display name | NGC894 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.64055° · 38.43′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akun) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.464125%20-4.87375&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 423. [AT2026alqk](https://www.wis-tns.org/object/2026alqk) near IC 1623

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1623 as this object's host. The 0.80694° (48.42′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-13T02:47:46Z · 80 days · 22.48 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1623** · `IC 1623` |
| Catalog display name | IC 1623 |
| Type / constellation | CiG · Cet |
| Catalog magnitude / angular size | — · 1.2′ × 1.2′ |
| Distance | 269,000,000 ly |
| Separation | 0.80694° · 48.42′ |
| Catalog description | IC 1623 is a galaxy merger in the constellation Cetus. The galaxy lies about 250 million light years away from Earth, which means, given its apparent dimensions, that IC 1623 is approximately 115,000 light years across. It was discovered by Lewis Swift on November 19, 1897. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alqk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=359.2055763%200.1415865&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 424. [AT2026alqo](https://www.wis-tns.org/object/2026alqo) near IC 1623

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1623 as this object's host. The 0.91508° (54.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-13T02:47:46Z · 80 days · 22.04 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1623** · `IC 1623` |
| Catalog display name | IC 1623 |
| Type / constellation | CiG · Cet |
| Catalog magnitude / angular size | — · 1.2′ × 1.2′ |
| Distance | 269,000,000 ly |
| Separation | 0.91508° · 54.90′ |
| Catalog description | IC 1623 is a galaxy merger in the constellation Cetus. The galaxy lies about 250 million light years away from Earth, which means, given its apparent dimensions, that IC 1623 is approximately 115,000 light years across. It was discovered by Lewis Swift on November 19, 1897. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alqo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=359.0993678%200.1619941&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 425. [AT2026ahdf](https://www.wis-tns.org/object/2026ahdf) near IC5385

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5385 as this object's host. The 1.10350° (66.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-26T16:00:28Z · 37 days · 20.8 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4371....1X](https://ui.adsabs.harvard.edu/abs/2026TNSTR4371....1X/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5385** · `IC5385` |
| Catalog display name | IC5385 |
| Type / constellation | Nebula · Pisces |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.10350° · 66.21′ |
| Catalog description | extremely, excessively faint (not verified) |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ahdf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=1.8184859%201.0041411&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 426. [AT2026aktc](https://www.wis-tns.org/object/2026aktc) near NGC2284

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2284 as this object's host. The 1.82461° (109.48′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-12T21:37:26Z · 51 days · 21.16 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2284** · `NGC2284` |
| Catalog display name | NGC2284 |
| Type / constellation | Nebula · Gemini |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.82461° · 109.48′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aktc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=104.432292%2033.541364&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 427. [AT2026akyh](https://www.wis-tns.org/object/2026akyh) near Gemini nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Gemini nebula as this object's host. The 1.99518° (119.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-22T20:58:33Z · 41 days · 20.88 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Gemini nebula** · `NGC 2371` |
| Catalog display name | Gemini nebula |
| Type / constellation | Planetary nebula · Gem |
| Catalog magnitude / angular size | — · 1.23′ × 0.9′ |
| Distance | — |
| Separation | 1.99518° · 119.71′ |
| Catalog description | NGC 2371-2 is a dual lobed planetary nebula located in the constellation Gemini. Visually, it appears like it could be two separate objects; therefore, two entries were given to the planetary nebula by John Louis Emil Dreyer in the New General Catalogue, so it may be referred to as NGC 2371, NGC 2372, or variations on this name. It has also been called the double bubble nebula. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akyh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=111.671083%2027.501567&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 428. [AT2026alas](https://www.wis-tns.org/object/2026alas) near NGC7668

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7668 as this object's host. The 1.04961° (62.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-08T18:36:00Z · 85 days · 20.12 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7668** · `NGC7668` |
| Catalog display name | NGC7668 |
| Type / constellation | Nebula · Pisces |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.04961° · 62.98′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alas) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=351.653333%200.842025&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 429. [AT2026aldq](https://www.wis-tns.org/object/2026aldq) near NGC7668

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7668 as this object's host. The 1.43514° (86.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-13T19:12:00Z · 80 days · 22.33 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7668** · `NGC7668` |
| Catalog display name | NGC7668 |
| Type / constellation | Nebula · Pisces |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.43514° · 86.11′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aldq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=351.0825%201.029203&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 430. [AT2026ally](https://www.wis-tns.org/object/2026ally) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.04541° (62.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:13:39Z · 33 days · 21.96 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC894** · `NGC894` |
| Catalog display name | NGC894 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.04541° · 62.72′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ally) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=36.366825%20-5.899261&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 431. [AT2026alqj](https://www.wis-tns.org/object/2026alqj) near IC 1623

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1623 as this object's host. The 1.04133° (62.48′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-13T02:58:45Z · 80 days · 22.96 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1623** · `IC 1623` |
| Catalog display name | IC 1623 |
| Type / constellation | CiG · Cet |
| Catalog magnitude / angular size | — · 1.2′ × 1.2′ |
| Distance | 269,000,000 ly |
| Separation | 1.04133° · 62.48′ |
| Catalog description | IC 1623 is a galaxy merger in the constellation Cetus. The galaxy lies about 250 million light years away from Earth, which means, given its apparent dimensions, that IC 1623 is approximately 115,000 light years across. It was discovered by Lewis Swift on November 19, 1897. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alqj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=359.1455299%200.5952129&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 432. [AT2026alqv](https://www.wis-tns.org/object/2026alqv) near IC 1623

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1623 as this object's host. The 1.39675° (83.80′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-13T02:51:23Z · 80 days · 21.01 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1623** · `IC 1623` |
| Catalog display name | IC 1623 |
| Type / constellation | CiG · Cet |
| Catalog magnitude / angular size | — · 1.2′ × 1.2′ |
| Distance | 269,000,000 ly |
| Separation | 1.39675° · 83.80′ |
| Catalog description | IC 1623 is a galaxy merger in the constellation Cetus. The galaxy lies about 250 million light years away from Earth, which means, given its apparent dimensions, that IC 1623 is approximately 115,000 light years across. It was discovered by Lewis Swift on November 19, 1897. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alqv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=358.6916804%20-0.4891325&fov=0.5&survey=P%2FDSS2%2Fcolor)

## Policy notes

- Discovery magnitude is not a current magnitude; candidates may have faded.
- Confirmed high-interest classifications, age ≤30 days, discovery magnitude ≤18.5, separation ≤0.25°, nearby galaxies, and recognizable catalog subjects raise the score.
- The 18.5–19.5 magnitude band remains lower-priority watch material.
- Known CVs, variable stars, AGN/QSOs, asteroids/minor planets, and artifacts are rejected.
- Candidates outside AstroGuide's catalog fields are not necessarily uninteresting; they are outside this deliberately scoped queue.
