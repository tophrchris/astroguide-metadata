# TNS transient opportunity review — 2026-12-15

> Review queue only. Nothing in this report is published as app-facing metadata or a notification.

AstroGuide catalog proximity is a smart-scope relevance filter. A **near-field match** is angular proximity only; it is not a host or physical association unless TNS explicitly supplies matching host evidence.

**Review evidence hash:** `30278ba93c07ddf5`. This dated queue remains immutable evidence and keeps `reviewDecision` pending. Curated status lives in `transient-review-decisions-v1.json`; changed evidence resets an existing decision to pending. The generated runtime package includes only still-active approved decisions, so merging a synchronized review PR publishes that approved set through dynamic metadata.

## Summary

- 202 review opportunities: 13 urgent, 189 watch, 0 expired
- Recommendations: 10 approve, 192 hold, 0 reject
- 202 eligible opportunities retained; requested summary limit: all (no candidate truncation)
- 503 staged rows collapsed to 461 unique TNS objects (42 duplicate/change rows)
- 0 known contaminants rejected before cross-match

## Review queue

| Priority | Candidate | Type | Age | Disc. mag | AstroGuide subject | Separation | Relationship | Score | Action |
|---|---|---|---:|---:|---|---:|---|---:|---|
| urgent | [SN2026alzj](https://www.wis-tns.org/object/2026alzj) | SN Ia | 10 | 14.7 | IC3253 (Galaxy) | 1.95025° | near-field match | 100 | approve |
| urgent | [AT2026anfz](https://www.wis-tns.org/object/2026anfz) | transient_candidate | 2 | 18.27 | Great Nebula in Andromeda (Galaxy) | 0.01389° | near-field match | 100 | approve |
| urgent | [AT2026amvi](https://www.wis-tns.org/object/2026amvi) | transient_candidate | 7 | 14.7 | IC 1857 (Galaxy) | 1.23464° | near-field match | 93 | hold |
| urgent | [SN2026akod](https://www.wis-tns.org/object/2026akod) | SN IIn | 23 | 18.26 | Collinder 166 (CR166) (Open cluster) | 0.68541° | near-field match | 87 | approve |
| urgent | [AT2026amru](https://www.wis-tns.org/object/2026amru) | transient_candidate | 7 | 17.4 | NGC4709 (Galaxy) | 1.53872° | near-field match | 83 | approve |
| urgent | [AT2026amzo](https://www.wis-tns.org/object/2026amzo) | transient_candidate | 4 | 17.41 | IC4280 (Galaxy) | 1.38479° | near-field match | 83 | approve |
| urgent | [AT2026amzp](https://www.wis-tns.org/object/2026amzp) | transient_candidate | 4 | 18.05 | IC 4248 (Galaxy) | 1.10623° | near-field match | 83 | hold |
| urgent | [AT2026amzs](https://www.wis-tns.org/object/2026amzs) | transient_candidate | 4 | 18.45 | NGC5068 (Galaxy) | 1.18983° | near-field match | 83 | approve |
| urgent | [AT2026anfu](https://www.wis-tns.org/object/2026anfu) | transient_candidate | 2 | 18.01 | IC1864 (Galaxy) | 1.47874° | near-field match | 83 | approve |
| urgent | [AT2026anlr](https://www.wis-tns.org/object/2026anlr) | transient_candidate | 5 | 18.25 | IC 855 (Galaxy) | 1.29807° | near-field match | 83 | hold |
| urgent | [AT2026amiz](https://www.wis-tns.org/object/2026amiz) | transient_candidate | 11 | 18.47 | IC5332 (Galaxy) | 1.66321° | near-field match | 75 | approve |
| urgent | [AT2026amtd](https://www.wis-tns.org/object/2026amtd) | transient_candidate | 7 | 16.62 | Collinder 113 (CR113) (Open cluster) | 1.88849° | near-field match | 73 | approve |
| urgent | [AT2026amjc](https://www.wis-tns.org/object/2026amjc) | transient_candidate | 9 | 18.27 | NGC6892 (Nebula) | 0.72659° | near-field match | 72 | approve |
| watch | [SN2026amtm](https://www.wis-tns.org/object/2026amtm) | SN Ia | 6 | 19.26 | IC240 (Nebula) | 0.24612° | near-field match | 98 | hold |
| watch | [SN2026akru](https://www.wis-tns.org/object/2026akru) | SN IIn | 20 | 18.8 | NGC3953 (Galaxy) | 0.41812° | near-field match | 87 | hold |
| watch | [SN2026alxc](https://www.wis-tns.org/object/2026alxc) | SN Ia-91bg-like | 11 | 19.44 | NGC3898 (Galaxy) | 0.84646° | near-field match | 87 | hold |
| watch | [AT2026amhs](https://www.wis-tns.org/object/2026amhs) | transient_candidate | 9 | 18.98 | IC2627 (Galaxy) | 0.02358° | near-field match | 85 | hold |
| watch | [SN2026alri](https://www.wis-tns.org/object/2026alri) | SN Ia | 13 | 19.48 | Lynds Bright Nebula 964 (LBN964) (HII) | 0.13890° | near-field match | 82 | hold |
| watch | [SN2026algc](https://www.wis-tns.org/object/2026algc) | SN Ia | 15 | 18.93 | SN 1994I (Galaxy) | 1.58027° | near-field match | 80 | hold |
| watch | [SN2026amwc](https://www.wis-tns.org/object/2026amwc) | SN II | 5 | 19.05 | NGC4982 (Nebula) | 1.47431° | near-field match | 78 | hold |
| watch | [AT2026alvd](https://www.wis-tns.org/object/2026alvd) | transient_candidate | 13 | 18.66 | NGC737 (Nebula) | 0.21281° | near-field match | 75 | hold |
| watch | [AT2026amtj](https://www.wis-tns.org/object/2026amtj) | transient_candidate | 6 | 23.81 | NGC 2207 / IC 2163 (Galaxy) | 0.10256° | near-field match | 73 | hold |
| watch | [AT2026amwa](https://www.wis-tns.org/object/2026amwa) | transient_candidate | 6 | 18.83 | IC5362 (Galaxy) | 1.03656° | near-field match | 73 | hold |
| watch | [AT2026amwr](https://www.wis-tns.org/object/2026amwr) | transient_candidate | 5 | 19.49 | IC 659 (Galaxy) | 1.77992° | near-field match | 73 | hold |
| watch | [AT2026amxx](https://www.wis-tns.org/object/2026amxx) | transient_candidate | 5 | 19.43 | NGC3621 (Galaxy) | 1.04984° | near-field match | 73 | hold |
| watch | [AT2026amzq](https://www.wis-tns.org/object/2026amzq) | transient_candidate | 6 | 19.08 | NGC1537 (Galaxy) | 1.37993° | near-field match | 73 | hold |
| watch | [AT2026amzr](https://www.wis-tns.org/object/2026amzr) | transient_candidate | 6 | 19.26 | NGC1400 (Galaxy) | 1.45336° | near-field match | 73 | hold |
| watch | [AT2026aneq](https://www.wis-tns.org/object/2026aneq) | transient_candidate | 3 | 19.46 | NGC 2207 / IC 2163 (Galaxy) | 1.83520° | near-field match | 73 | hold |
| watch | [AT2026anfv](https://www.wis-tns.org/object/2026anfv) | transient_candidate | 2 | 19.45 | Caldwell 17 (C17) (Galaxy) | 1.41876° | near-field match | 73 | hold |
| watch | [AT2026angb](https://www.wis-tns.org/object/2026angb) | transient_candidate | 2 | 19.47 | Perseus Lenticular Galaxy (Galaxy) | 1.70327° | near-field match | 73 | hold |
| watch | [AT2026anie](https://www.wis-tns.org/object/2026anie) | transient_candidate | 1 | 19.05 | NGC1350 (Galaxy) | 1.77201° | near-field match | 73 | hold |
| watch | [AT2026anmd](https://www.wis-tns.org/object/2026anmd) | transient_candidate | 0 | 18.73 | IC4296 (Galaxy) | 1.57354° | near-field match | 73 | hold |
| watch | [AT2026alzc](https://www.wis-tns.org/object/2026alzc) | transient_candidate | 10 | 19.22 | IC2507 (Galaxy) | 0.71997° | near-field match | 72 | hold |
| watch | [AT2026amgv](https://www.wis-tns.org/object/2026amgv) | transient_candidate | 9 | 18.72 | NGC5746 (Galaxy) | 0.75150° | near-field match | 72 | hold |
| watch | [AT2026amlf](https://www.wis-tns.org/object/2026amlf) | transient_candidate | 18 | 18.8 | IC 943 (Galaxy) | 0.89027° | near-field match | 72 | hold |
| watch | [AT2026anfp](https://www.wis-tns.org/object/2026anfp) | transient_candidate | 10 | 19.37 | NGC2640 (Galaxy) | 0.58706° | near-field match | 72 | hold |
| watch | [SN2026alsr](https://www.wis-tns.org/object/2026alsr) | SN Ia | 12 | 19.38 | NGC1146 (Nebula) | 1.00479° | near-field match | 70 | hold |
| watch | [SN2026alst](https://www.wis-tns.org/object/2026alst) | SN Ia | 11 | 19.01 | Collinder 113 (CR113) (Open cluster) | 1.44635° | near-field match | 70 | hold |
| watch | [SN2026amkr](https://www.wis-tns.org/object/2026amkr) | SN Ic | 10 | 19.09 | Eskimo or Clown Nebula (Planetary nebula) | 1.95356° | near-field match | 70 | hold |
| watch | [SN2026ampd](https://www.wis-tns.org/object/2026ampd) | SN Ia-91T-like | 10 | 18.65 | IC2013 (Nebula) | 1.67137° | near-field match | 70 | hold |
| watch | [SN2026amom](https://www.wis-tns.org/object/2026amom) | SN Ia-91T-like | 14 | 21.61 | NGC1527 (Galaxy) | 0.72662° | near-field match | 67 | hold |
| watch | [AT2026amhu](https://www.wis-tns.org/object/2026amhu) | transient_candidate | 8 | 22.25 | NGC1399 (Galaxy) | 0.07355° | near-field match | 65 | hold |
| watch | [AT2026amok](https://www.wis-tns.org/object/2026amok) | transient_candidate | 8 | 19.04 | NGC3556 (Galaxy) | 1.43901° | near-field match | 65 | hold |
| watch | [AT2026amvm](https://www.wis-tns.org/object/2026amvm) | transient_candidate | 9 | 19.42 | NGC3705 (Galaxy) | 1.97370° | near-field match | 65 | hold |
| watch | [AT2026amxh](https://www.wis-tns.org/object/2026amxh) | transient_candidate | 8 | 19.05 | NGC5363 (Galaxy) | 1.02084° | near-field match | 65 | hold |
| watch | [AT2026amsy](https://www.wis-tns.org/object/2026amsy) | transient_candidate | 7 | 19.32 | IC2195 (Nebula) | 1.68077° | near-field match | 63 | hold |
| watch | [AT2026ange](https://www.wis-tns.org/object/2026ange) | transient_candidate | 3 | 18.62 | IC5366 (Nebula) | 1.06009° | near-field match | 63 | hold |
| watch | [AT2026ankb](https://www.wis-tns.org/object/2026ankb) | transient_candidate | 3 | 19.33 | NGC1927 (Nebula) | 1.36868° | near-field match | 63 | hold |
| watch | [AT2026alyo](https://www.wis-tns.org/object/2026alyo) | transient_candidate | 16 | 18.94 | NGC3317 (Nebula) | 0.68837° | near-field match | 62 | hold |
| watch | [AT2026amvh](https://www.wis-tns.org/object/2026amvh) | transient_candidate | 6 | 19.25 | Barnard 2 (B2) (Dark nebula) | 0.28023° | near-field match | 62 | hold |
| watch | [AT2026amwn](https://www.wis-tns.org/object/2026amwn) | transient_candidate | 8 | 19 | NGC5242 (Nebula) | 0.28812° | near-field match | 62 | hold |
| watch | [AT2026angc](https://www.wis-tns.org/object/2026angc) | transient_candidate | 2 | 19.29 | Lynds Dark Nebula 1274 (LDN1274) (Dark nebula) | 0.80514° | near-field match | 62 | hold |
| watch | [SN2026allr](https://www.wis-tns.org/object/2026allr) | SN Ia | 16 | 19.69 | NGC772 (Galaxy) | 1.18481° | near-field match | 60 | hold |
| watch | [SN2026alxp](https://www.wis-tns.org/object/2026alxp) | SN Ia | 23 | 20.75 | NGC3193 (Galaxy) | 1.67103° | near-field match | 60 | hold |
| watch | [AT2026amry](https://www.wis-tns.org/object/2026amry) | transient_candidate | 6 | 22.55 | IC2000 (Galaxy) | 0.82619° | near-field match | 60 | hold |
| watch | [AT2026amsb](https://www.wis-tns.org/object/2026amsb) | transient_candidate | 6 | 22.22 | IC2000 (Galaxy) | 0.32513° | near-field match | 60 | hold |
| watch | [AT2026amsr](https://www.wis-tns.org/object/2026amsr) | transient_candidate | 6 | 19.52 | IC 2445 (Galaxy) | 0.31543° | near-field match | 60 | hold |
| watch | [AT2026amtk](https://www.wis-tns.org/object/2026amtk) | transient_candidate | 6 | 22.17 | NGC1532 (Galaxy) | 0.53941° | near-field match | 60 | hold |
| watch | [AT2026amwk](https://www.wis-tns.org/object/2026amwk) | transient_candidate | 6 | 19.73 | IC148 (Galaxy) | 0.63292° | near-field match | 60 | hold |
| watch | [AT2026amyj](https://www.wis-tns.org/object/2026amyj) | transient_candidate | 6 | 20.3 | IC438 (Galaxy) | 0.54926° | near-field match | 60 | hold |
| watch | [AT2026amyr](https://www.wis-tns.org/object/2026amyr) | transient_candidate | 4 | 19.9 | NGC7213 (Galaxy) | 0.63690° | near-field match | 60 | hold |
| watch | [AT2026anit](https://www.wis-tns.org/object/2026anit) | transient_candidate | 1 | 19.64 | IC 3994 (Galaxy) | 0.66875° | near-field match | 60 | hold |
| watch | [AT2026anjm](https://www.wis-tns.org/object/2026anjm) | transient_candidate | 3 | 20.96 | NGC2549 (Galaxy) | 0.93344° | near-field match | 60 | hold |
| watch | [AT2026anlb](https://www.wis-tns.org/object/2026anlb) | transient_candidate | 0 | 22.31 | IC2000 (Galaxy) | 0.59375° | near-field match | 60 | hold |
| watch | [AT2026anli](https://www.wis-tns.org/object/2026anli) | transient_candidate | 7 | 24.09 | NGC1527 (Galaxy) | 0.77654° | near-field match | 60 | hold |
| watch | [AT2026anlq](https://www.wis-tns.org/object/2026anlq) | transient_candidate | 3 | 20 | IC 659 (Galaxy) | 0.49285° | near-field match | 60 | hold |
| watch | [AT2026anlu](https://www.wis-tns.org/object/2026anlu) | transient_candidate | 5 | 20.05 | NGC5363 (Galaxy) | 0.71113° | near-field match | 60 | hold |
| watch | [AT2026anly](https://www.wis-tns.org/object/2026anly) | transient_candidate | 0 | 20.18 | IC343 (Galaxy) | 0.53025° | near-field match | 60 | hold |
| watch | [AT2026anmq](https://www.wis-tns.org/object/2026anmq) | transient_candidate | 0 | 22.03 | NGC1374 (Galaxy) | 0.76393° | near-field match | 60 | hold |
| watch | [AT2026amsp](https://www.wis-tns.org/object/2026amsp) | transient_candidate | 9 | 18.4 | Lynds Bright Nebula 908 (LBN908) (HII) | 1.92926° | near-field match | 57 | hold |
| watch | [AT2026amks](https://www.wis-tns.org/object/2026amks) | transient_candidate | 18 | 19.28 | IC765 (Nebula) | 1.72648° | near-field match | 55 | hold |
| watch | [AT2026amsw](https://www.wis-tns.org/object/2026amsw) | transient_candidate | 7 | 18.73 | Lynds Bright Nebula 254 (LBN254) (HII) | 1.04216° | near-field match | 55 | hold |
| watch | [AT2026amty](https://www.wis-tns.org/object/2026amty) | transient_candidate | 8 | 19.02 | IC2988 (Nebula) | 1.88516° | near-field match | 55 | hold |
| watch | [AT2026amft](https://www.wis-tns.org/object/2026amft) | transient_candidate | 9 | 19.02 | Sharpless 130 (SH2-130) (HII) | 0.30871° | near-field match | 54 | hold |
| watch | [AT2026amrz](https://www.wis-tns.org/object/2026amrz) | transient_candidate | 6 | 22.5 | NGC1425 (Galaxy) | 1.33753° | near-field match | 53 | hold |
| watch | [AT2026amsa](https://www.wis-tns.org/object/2026amsa) | transient_candidate | 6 | 22.73 | IC2000 (Galaxy) | 1.13980° | near-field match | 53 | hold |
| watch | [AT2026amsd](https://www.wis-tns.org/object/2026amsd) | transient_candidate | 6 | 22.92 | NGC3166 (Galaxy) | 1.86335° | near-field match | 53 | hold |
| watch | [AT2026amse](https://www.wis-tns.org/object/2026amse) | transient_candidate | 6 | 21.32 | NGC1527 (Galaxy) | 1.15285° | near-field match | 53 | hold |
| watch | [AT2026amsg](https://www.wis-tns.org/object/2026amsg) | transient_candidate | 6 | 23.19 | Fornax A (Galaxy) | 1.84500° | near-field match | 53 | hold |
| watch | [AT2026amst](https://www.wis-tns.org/object/2026amst) | transient_candidate | 6 | 19.89 | NGC3189 (Galaxy) | 1.17869° | near-field match | 53 | hold |
| watch | [AT2026amtt](https://www.wis-tns.org/object/2026amtt) | transient_candidate | 6 | 19.97 | NGC 2207 / IC 2163 (Galaxy) | 1.23742° | near-field match | 53 | hold |
| watch | [AT2026amtx](https://www.wis-tns.org/object/2026amtx) | transient_candidate | 6 | 20.21 | IC1875 (Galaxy) | 1.03841° | near-field match | 53 | hold |
| watch | [AT2026amwh](https://www.wis-tns.org/object/2026amwh) | transient_candidate | 5 | 22.42 | NGC1427 (Galaxy) | 1.16110° | near-field match | 53 | hold |
| watch | [AT2026amxt](https://www.wis-tns.org/object/2026amxt) | transient_candidate | 6 | 20.31 | NGC1269 (Galaxy) | 1.79523° | near-field match | 53 | hold |
| watch | [AT2026amyt](https://www.wis-tns.org/object/2026amyt) | transient_candidate | 6 | 19.99 | NGC1964 (Galaxy) | 1.64716° | near-field match | 53 | hold |
| watch | [AT2026amzc](https://www.wis-tns.org/object/2026amzc) | transient_candidate | 4 | 19.86 | IC 523 (Galaxy) | 1.23802° | near-field match | 53 | hold |
| watch | [AT2026anfi](https://www.wis-tns.org/object/2026anfi) | transient_candidate | 4 | 20.59 | IC 1880 (Galaxy) | 1.05828° | near-field match | 53 | hold |
| watch | [AT2026angf](https://www.wis-tns.org/object/2026angf) | transient_candidate | 4 | 20.06 | IC5152 (Galaxy) | 1.63195° | near-field match | 53 | hold |
| watch | [AT2026anjw](https://www.wis-tns.org/object/2026anjw) | transient_candidate | 1 | 19.71 | IC 1639 (Galaxy) | 1.11905° | near-field match | 53 | hold |
| watch | [AT2026anjy](https://www.wis-tns.org/object/2026anjy) | transient_candidate | 1 | 19.59 | IC48 (Galaxy) | 1.48525° | near-field match | 53 | hold |
| watch | [AT2026ankh](https://www.wis-tns.org/object/2026ankh) | transient_candidate | 0 | 23.1 | NGC1302 (Galaxy) | 1.67808° | near-field match | 53 | hold |
| watch | [AT2026ankz](https://www.wis-tns.org/object/2026ankz) | transient_candidate | 0 | 21.74 | NGC1527 (Galaxy) | 1.07241° | near-field match | 53 | hold |
| watch | [AT2026anll](https://www.wis-tns.org/object/2026anll) | transient_candidate | 5 | 20.55 | IC598 (Galaxy) | 1.02821° | near-field match | 53 | hold |
| watch | [AT2026anlm](https://www.wis-tns.org/object/2026anlm) | transient_candidate | 3 | 19.88 | NGC3198 (Galaxy) | 1.56181° | near-field match | 53 | hold |
| watch | [AT2026anlw](https://www.wis-tns.org/object/2026anlw) | transient_candidate | 0 | 19.9 | NGC4030 (Galaxy) | 1.69835° | near-field match | 53 | hold |
| watch | [AT2026anma](https://www.wis-tns.org/object/2026anma) | transient_candidate | 0 | 20.08 | SN 1994I (Galaxy) | 1.91785° | near-field match | 53 | hold |
| watch | [AT2026anmh](https://www.wis-tns.org/object/2026anmh) | transient_candidate | 6 | 24.08 | NGC1527 (Galaxy) | 1.49964° | near-field match | 53 | hold |
| watch | [AT2026alkq](https://www.wis-tns.org/object/2026alkq) | transient_candidate | 16 | 20.03 | NGC1187 (Galaxy) | 0.89452° | near-field match | 52 | hold |
| watch | [AT2026alvn](https://www.wis-tns.org/object/2026alvn) | transient_candidate | 28 | 19.87 | NGC797 (Galaxy) | 0.82636° | near-field match | 52 | hold |
| watch | [AT2026amrn](https://www.wis-tns.org/object/2026amrn) | transient_candidate | 10 | 19.92 | NGC2859 (Galaxy) | 0.79073° | near-field match | 52 | hold |
| watch | [AT2026amrt](https://www.wis-tns.org/object/2026amrt) | transient_candidate | 10 | 20.29 | IC 1749 (Galaxy) | 0.84007° | near-field match | 52 | hold |
| watch | [AT2026amwm](https://www.wis-tns.org/object/2026amwm) | transient_candidate | 9 | 20.14 | IC 3021 (Galaxy) | 0.45821° | near-field match | 52 | hold |
| watch | [AT2026amwu](https://www.wis-tns.org/object/2026amwu) | transient_candidate | 16 | 20.16 | IC 1894 (Galaxy) | 0.79812° | near-field match | 52 | hold |
| watch | [AT2026amxb](https://www.wis-tns.org/object/2026amxb) | transient_candidate | 18 | 19.51 | NGC5204 (Galaxy) | 0.68838° | near-field match | 52 | hold |
| watch | [AT2026amxi](https://www.wis-tns.org/object/2026amxi) | transient_candidate | 9 | 19.97 | NGC797 (Galaxy) | 0.89725° | near-field match | 52 | hold |
| watch | [AT2026amxq](https://www.wis-tns.org/object/2026amxq) | transient_candidate | 10 | 20.52 | NGC1433 (Galaxy) | 0.98013° | near-field match | 52 | hold |
| watch | [AT2026amxw](https://www.wis-tns.org/object/2026amxw) | transient_candidate | 10 | 20.44 | IC1898 (Galaxy) | 0.87604° | near-field match | 52 | hold |
| watch | [AT2026amzi](https://www.wis-tns.org/object/2026amzi) | transient_candidate | 8 | 20.22 | IC 197 (Galaxy) | 0.52583° | near-field match | 52 | hold |
| watch | [AT2026amzm](https://www.wis-tns.org/object/2026amzm) | transient_candidate | 9 | 20.32 | NGC 2207 / IC 2163 (Galaxy) | 0.45391° | near-field match | 52 | hold |
| watch | [AT2026anlt](https://www.wis-tns.org/object/2026anlt) | transient_candidate | 9 | 20.13 | IC277 (Galaxy) | 0.75315° | near-field match | 52 | hold |
| watch | [AT2026anmg](https://www.wis-tns.org/object/2026anmg) | transient_candidate | 13 | 19.71 | NGC4414 (Galaxy) | 0.93338° | near-field match | 52 | hold |
| watch | [SN2026aijt](https://www.wis-tns.org/object/2026aijt) | SN Ia | 42 | 19.16 | IC 673 (Galaxy) | 0.58117° | near-field match | 50 | hold |
| watch | [SN2026akhj](https://www.wis-tns.org/object/2026akhj) | SN Ia | 28 | 19.63 | IC2328 (Nebula) | 1.00650° | near-field match | 50 | hold |
| watch | [SN2026alyg](https://www.wis-tns.org/object/2026alyg) | SN Ia | 10 | 19.54 | NGC3229 (Nebula) | 1.83185° | near-field match | 50 | hold |
| watch | [AT2026amsu](https://www.wis-tns.org/object/2026amsu) | transient_candidate | 6 | 19.6 | Intergalactic Wanderer (Globular cluster) | 0.92040° | near-field match | 50 | hold |
| watch | [AT2026anlk](https://www.wis-tns.org/object/2026anlk) | transient_candidate | 0 | 20.32 | IC656 (Nebula) | 0.83512° | near-field match | 50 | hold |
| watch | [AT2026alsl](https://www.wis-tns.org/object/2026alsl) | transient_candidate | 16 | 20.22 | NGC7741 (Galaxy) | 1.10874° | near-field match | 45 | hold |
| watch | [AT2026alvt](https://www.wis-tns.org/object/2026alvt) | transient_candidate | 14 | 20.12 | NGC2090 (Galaxy) | 1.30955° | near-field match | 45 | hold |
| watch | [AT2026alwu](https://www.wis-tns.org/object/2026alwu) | transient_candidate | 11 | 19.53 | IC676 (Galaxy) | 1.86236° | near-field match | 45 | hold |
| watch | [AT2026alyu](https://www.wis-tns.org/object/2026alyu) | transient_candidate | 10 | 19.81 | NGC 2207 / IC 2163 (Galaxy) | 1.44369° | near-field match | 45 | hold |
| watch | [AT2026alza](https://www.wis-tns.org/object/2026alza) | transient_candidate | 10 | 19.62 | IC625 (Galaxy) | 1.41563° | near-field match | 45 | hold |
| watch | [AT2026amfv](https://www.wis-tns.org/object/2026amfv) | transient_candidate | 9 | 19.73 | IC983 (Galaxy) | 1.62227° | near-field match | 45 | hold |
| watch | [AT2026amtb](https://www.wis-tns.org/object/2026amtb) | transient_candidate | 10 | 20.3 | NGC908 (Galaxy) | 1.33743° | near-field match | 45 | hold |
| watch | [AT2026amtr](https://www.wis-tns.org/object/2026amtr) | transient_candidate | 9 | 20.31 | IC2163 (Galaxy) | 1.20842° | near-field match | 45 | hold |
| watch | [AT2026amvp](https://www.wis-tns.org/object/2026amvp) | transient_candidate | 14 | 23.98 | NGC6340 (Galaxy) | 1.78429° | near-field match | 45 | hold |
| watch | [AT2026amwf](https://www.wis-tns.org/object/2026amwf) | transient_candidate | 18 | 23.31 | NGC1425 (Galaxy) | 1.71043° | near-field match | 45 | hold |
| watch | [AT2026amwg](https://www.wis-tns.org/object/2026amwg) | transient_candidate | 16 | 23.61 | NGC1340 (Galaxy) | 1.87372° | near-field match | 45 | hold |
| watch | [AT2026amwx](https://www.wis-tns.org/object/2026amwx) | transient_candidate | 8 | 19.88 | NGC 7448 (Galaxy) | 1.68454° | near-field match | 45 | hold |
| watch | [AT2026amxf](https://www.wis-tns.org/object/2026amxf) | transient_candidate | 10 | 20.09 | NGC3079 (Galaxy) | 1.81489° | near-field match | 45 | hold |
| watch | [AT2026amxz](https://www.wis-tns.org/object/2026amxz) | transient_candidate | 10 | 20.26 | NGC2986 (Galaxy) | 1.64335° | near-field match | 45 | hold |
| watch | [AT2026amyb](https://www.wis-tns.org/object/2026amyb) | transient_candidate | 14 | 23.78 | IC2000 (Galaxy) | 1.80828° | near-field match | 45 | hold |
| watch | [AT2026amza](https://www.wis-tns.org/object/2026amza) | transient_candidate | 16 | 20.25 | NGC 2207 / IC 2163 (Galaxy) | 1.11642° | near-field match | 45 | hold |
| watch | [AT2026amzk](https://www.wis-tns.org/object/2026amzk) | transient_candidate | 9 | 20.51 | NGC4293 (Galaxy) | 1.24182° | near-field match | 45 | hold |
| watch | [AT2026anfr](https://www.wis-tns.org/object/2026anfr) | transient_candidate | 18 | 22.8 | NGC1527 (Galaxy) | 1.26250° | near-field match | 45 | hold |
| watch | [AT2026amts](https://www.wis-tns.org/object/2026amts) | transient_candidate | 7 | 20.21 | IC2084 (Nebula) | 1.61819° | near-field match | 43 | hold |
| watch | [AT2026amvs](https://www.wis-tns.org/object/2026amvs) | transient_candidate | 6 | 20.26 | NGC1498 (Open cluster) | 1.11651° | near-field match | 43 | hold |
| watch | [AT2026anjo](https://www.wis-tns.org/object/2026anjo) | transient_candidate | 1 | 23.01 | NGC3123 (Nebula) | 1.82280° | near-field match | 43 | hold |
| watch | [AT2026anjx](https://www.wis-tns.org/object/2026anjx) | transient_candidate | 4 | 19.65 | Melotte 3 (MEL3) (Globular cluster) | 1.45445° | near-field match | 43 | hold |
| watch | [AT2026ankf](https://www.wis-tns.org/object/2026ankf) | transient_candidate | 0 | 22.49 | NGC894 (Nebula) | 1.08411° | near-field match | 43 | hold |
| watch | [AT2026ankj](https://www.wis-tns.org/object/2026ankj) | transient_candidate | 0 | 22.83 | NGC894 (Nebula) | 1.24292° | near-field match | 43 | hold |
| watch | [AT2026ankk](https://www.wis-tns.org/object/2026ankk) | transient_candidate | 0 | 22.52 | IC2069 (Nebula) | 1.88045° | near-field match | 43 | hold |
| watch | [AT2026anla](https://www.wis-tns.org/object/2026anla) | transient_candidate | 0 | 22.61 | NGC3123 (Nebula) | 1.07672° | near-field match | 43 | hold |
| watch | [AT2026anmb](https://www.wis-tns.org/object/2026anmb) | transient_candidate | 0 | 19.81 | IC1538 (Nebula) | 1.61908° | near-field match | 43 | hold |
| watch | [AT2026anmc](https://www.wis-tns.org/object/2026anmc) | transient_candidate | 4 | 20.43 | NGC7526 (Nebula) | 1.56065° | near-field match | 43 | hold |
| watch | [AT2026anmi](https://www.wis-tns.org/object/2026anmi) | transient_candidate | 0 | 22.77 | NGC3123 (Nebula) | 1.43547° | near-field match | 43 | hold |
| watch | [AT2026anmj](https://www.wis-tns.org/object/2026anmj) | transient_candidate | 0 | 23.8 | NGC3123 (Nebula) | 1.36506° | near-field match | 43 | hold |
| watch | [AT2026alsf](https://www.wis-tns.org/object/2026alsf) | transient_candidate | 16 | 20.33 | IC1606 (Nebula) | 0.86860° | near-field match | 42 | hold |
| watch | [AT2026amfz](https://www.wis-tns.org/object/2026amfz) | transient_candidate | 9 | 20.13 | NGC2973 (Nebula) | 0.65712° | near-field match | 42 | hold |
| watch | [AT2026amga](https://www.wis-tns.org/object/2026amga) | transient_candidate | 10 | 20.02 | Ghost of Jupiter (Planetary nebula) | 0.72961° | near-field match | 42 | hold |
| watch | [AT2026amia](https://www.wis-tns.org/object/2026amia) | transient_candidate | 18 | 20.67 | IC5275 (Nebula) | 0.96100° | near-field match | 42 | hold |
| watch | [AT2026amua](https://www.wis-tns.org/object/2026amua) | transient_candidate | 16 | 24.08 | IC2055 (Nebula) | 0.86808° | near-field match | 42 | hold |
| watch | [AT2026anil](https://www.wis-tns.org/object/2026anil) | transient_candidate | 10 | 20.02 | IC2997 (Nebula) | 0.90889° | near-field match | 42 | hold |
| watch | [AT2026ankp](https://www.wis-tns.org/object/2026ankp) | transient_candidate | 18 | 22.18 | IC2055 (Nebula) | 0.96498° | near-field match | 42 | hold |
| watch | [AT2026anls](https://www.wis-tns.org/object/2026anls) | transient_candidate | 6 | 20.26 | Goblet of Fire nebula (Planetary nebula) | 0.86668° | near-field match | 42 | hold |
| watch | [AT2026amrv](https://www.wis-tns.org/object/2026amrv) | transient_candidate | 7 | 20.1 | Lynds Bright Nebula 639 (LBN639) (HII) | 1.53708° | near-field match | 35 | hold |
| watch | [AT2026amtq](https://www.wis-tns.org/object/2026amtq) | transient_candidate | 7 | 20.06 | Sharpless 260 (SH2-260) (HII) | 1.65126° | near-field match | 35 | hold |
| watch | [AT2026amww](https://www.wis-tns.org/object/2026amww) | transient_candidate | 9 | 20.23 | NGC1147 (Nebula) | 1.64827° | near-field match | 35 | hold |
| watch | [AT2026amxg](https://www.wis-tns.org/object/2026amxg) | transient_candidate | 9 | 19.98 | IC 2808 (Star) | 1.60760° | near-field match | 35 | hold |
| watch | [AT2026amyc](https://www.wis-tns.org/object/2026amyc) | transient_candidate | 8 | 20.35 | NGC7565 (Nebula) | 1.96816° | near-field match | 35 | hold |
| watch | [AT2026amye](https://www.wis-tns.org/object/2026amye) | transient_candidate | 18 | 23.31 | IC2055 (Nebula) | 1.08180° | near-field match | 35 | hold |
| watch | [AT2026anfj](https://www.wis-tns.org/object/2026anfj) | transient_candidate | 9 | 22.71 | NGC3123 (Nebula) | 1.32850° | near-field match | 35 | hold |
| watch | [AT2026anfq](https://www.wis-tns.org/object/2026anfq) | transient_candidate | 9 | 20 | Eight Burst Nebula (Planetary nebula) | 1.92323° | near-field match | 35 | hold |
| watch | [AT2026ankc](https://www.wis-tns.org/object/2026ankc) | transient_candidate | 9 | 20.24 | Spiral Cluster (Open cluster) | 1.64734° | near-field match | 35 | hold |
| watch | [AT2026anlf](https://www.wis-tns.org/object/2026anlf) | transient_candidate | 9 | 24.51 | Robin's Egg Nebula (Planetary nebula) | 1.68574° | near-field match | 35 | hold |
| watch | [AT2026anlo](https://www.wis-tns.org/object/2026anlo) | transient_candidate | 9 | 20.69 | Collinder 120 (CR120) (Open cluster) | 1.91812° | near-field match | 35 | hold |
| watch | [AT2026amyi](https://www.wis-tns.org/object/2026amyi) | transient_candidate | 9 | 20.25 | Lynds Bright Nebula 919 (LBN919) (HII) | 0.99973° | near-field match | 34 | hold |
| watch | [AT2026amro](https://www.wis-tns.org/object/2026amro) | transient_candidate | 10 | 20.26 | Lynds Bright Nebula 1069 (LBN1069) (HII) | 1.53288° | near-field match | 27 | hold |
| watch | [AT2026amtg](https://www.wis-tns.org/object/2026amtg) | transient_candidate | 9 | 19.69 | Lynds Bright Nebula 1087 (LBN1087) (HII) | 1.32112° | near-field match | 27 | hold |
| watch | [AT2026amvn](https://www.wis-tns.org/object/2026amvn) | transient_candidate | 9 | 19.95 | Barnard 5 (B5) (Dark nebula) | 1.51897° | near-field match | 27 | hold |
| watch | [AT2026amys](https://www.wis-tns.org/object/2026amys) | transient_candidate | 10 | 20.44 | Lynds Bright Nebula 945 (LBN945) (HII) | 1.38481° | near-field match | 27 | hold |
| watch | [AT2026amyu](https://www.wis-tns.org/object/2026amyu) | transient_candidate | 27 | 19.93 | Lynds Bright Nebula 464 (LBN464) (HII) | 1.43326° | near-field match | 27 | hold |
| watch | [AT2026angd](https://www.wis-tns.org/object/2026angd) | transient_candidate | 11 | 19.64 | Lynds Bright Nebula 397 (LBN397) (HII) | 1.84534° | near-field match | 27 | hold |
| watch | [AT2026anke](https://www.wis-tns.org/object/2026anke) | transient_candidate | 8 | 20.21 | Lynds Bright Nebula 525 (LBN525) (HII) | 1.30927° | near-field match | 27 | hold |
| watch | [TDE2026ainl](https://www.wis-tns.org/object/2026ainl) | TDE-H-He | 42 | 19.67 | IC 2973 (Galaxy) | 1.85833° | near-field match | 23 | hold |
| watch | [AT2026ankr](https://www.wis-tns.org/object/2026ankr) | transient_candidate | 37 | 24.05 | IC2055 (Nebula) | 0.10496° | near-field match | 18 | hold |
| watch | [AT2026aitm](https://www.wis-tns.org/object/2026aitm) | transient_candidate | 41 | 19.81 | NGC3675 (Galaxy) | 0.94771° | near-field match | 15 | hold |
| watch | [AT2026amqv](https://www.wis-tns.org/object/2026amqv) | transient_candidate | 65 | 23.61 | IC2000 (Galaxy) | 0.96680° | near-field match | 15 | hold |
| watch | [AT2026amsh](https://www.wis-tns.org/object/2026amsh) | transient_candidate | 37 | 23.65 | IC2000 (Galaxy) | 0.28728° | near-field match | 15 | hold |
| watch | [AT2026amta](https://www.wis-tns.org/object/2026amta) | transient_candidate | 43 | 20.11 | NGC1187 (Galaxy) | 0.78362° | near-field match | 15 | hold |
| watch | [AT2026amtf](https://www.wis-tns.org/object/2026amtf) | transient_candidate | 50 | 22.69 | ESO 444-46 (Galaxy) | 0.53447° | near-field match | 15 | hold |
| watch | [AT2026amup](https://www.wis-tns.org/object/2026amup) | transient_candidate | 85 | 22.2 | NGC1340 (Galaxy) | 0.33405° | near-field match | 15 | hold |
| watch | [AT2026anks](https://www.wis-tns.org/object/2026anks) | transient_candidate | 40 | 23.48 | IC2000 (Galaxy) | 0.64912° | near-field match | 15 | hold |
| watch | [SN2026aiop](https://www.wis-tns.org/object/2026aiop) | SN Ia | 40 | 20.23 | Lynds Bright Nebula 773 (LBN773) (HII) | 0.84763° | near-field match | 12 | hold |
| watch | [AT2026amtw](https://www.wis-tns.org/object/2026amtw) | transient_candidate | 44 | 20.02 | NGC1617 (Galaxy) | 1.77128° | near-field match | 8 | hold |
| watch | [AT2026amuj](https://www.wis-tns.org/object/2026amuj) | transient_candidate | 85 | 21.42 | NGC1425 (Galaxy) | 1.63374° | near-field match | 8 | hold |
| watch | [AT2026amun](https://www.wis-tns.org/object/2026amun) | transient_candidate | 45 | 22.71 | NGC1340 (Galaxy) | 1.38405° | near-field match | 8 | hold |
| watch | [AT2026amvk](https://www.wis-tns.org/object/2026amvk) | transient_candidate | 46 | 22.65 | NGC1425 (Galaxy) | 1.53282° | near-field match | 8 | hold |
| watch | [AT2026amwe](https://www.wis-tns.org/object/2026amwe) | transient_candidate | 47 | 26.58 | NGC6340 (Galaxy) | 1.96172° | near-field match | 8 | hold |
| watch | [AT2026anfs](https://www.wis-tns.org/object/2026anfs) | transient_candidate | 45 | 23.15 | IC2000 (Galaxy) | 1.23633° | near-field match | 8 | hold |
| watch | [AT2026anft](https://www.wis-tns.org/object/2026anft) | transient_candidate | 37 | 23.37 | IC2000 (Galaxy) | 1.47571° | near-field match | 8 | hold |
| watch | [AT2026anko](https://www.wis-tns.org/object/2026anko) | transient_candidate | 31 | 22.72 | NGC1425 (Galaxy) | 1.91481° | near-field match | 8 | hold |
| watch | [AT2026ankt](https://www.wis-tns.org/object/2026ankt) | transient_candidate | 36 | 23.3 | NGC1398 (Galaxy) | 1.53317° | near-field match | 8 | hold |
| watch | [AT2026anku](https://www.wis-tns.org/object/2026anku) | transient_candidate | 34 | 23.8 | NGC1425 (Galaxy) | 1.64067° | near-field match | 8 | hold |
| watch | [SN2026acjc](https://www.wis-tns.org/object/2026acjc) | SN Ib | 87 | 19.85 | Lynds Dark Nebula 1648 (LDN1648) (Dark nebula) | 1.97714° | near-field match | 5 | hold |
| watch | [AT2026aiog](https://www.wis-tns.org/object/2026aiog) | transient_candidate | 42 | 20.42 | Cleopatra's eye (Planetary nebula) | 0.80689° | near-field match | 5 | hold |
| watch | [AT2026anjt](https://www.wis-tns.org/object/2026anjt) | transient_candidate | 46 | 23.25 | IC2055 (Nebula) | 0.61193° | near-field match | 5 | hold |
| watch | [AT2026anky](https://www.wis-tns.org/object/2026anky) | transient_candidate | 46 | 23.71 | IC2055 (Nebula) | 0.86958° | near-field match | 5 | hold |
| watch | [AT2026amsm](https://www.wis-tns.org/object/2026amsm) | transient_candidate | 46 | 22.2 | NGC894 (Nebula) | 1.53895° | near-field match | 0 | hold |
| watch | [AT2026amsn](https://www.wis-tns.org/object/2026amsn) | transient_candidate | 46 | 22.65 | NGC894 (Nebula) | 1.17103° | near-field match | 0 | hold |
| watch | [AT2026amzg](https://www.wis-tns.org/object/2026amzg) | transient_candidate | 66 | 27.24 | Robin's Egg Nebula (Planetary nebula) | 1.91959° | near-field match | 0 | hold |
| watch | [AT2026ankq](https://www.wis-tns.org/object/2026ankq) | transient_candidate | 45 | 22.86 | IC2055 (Nebula) | 1.08521° | near-field match | 0 | hold |
| watch | [AT2026ankw](https://www.wis-tns.org/object/2026ankw) | transient_candidate | 36 | 22.75 | Robin's Egg Nebula (Planetary nebula) | 1.62890° | near-field match | 0 | hold |

## Candidate dossiers

### 1. [SN2026alzj](https://www.wis-tns.org/object/2026alzj) near IC3253

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 100/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC3253 as this object's host. The 1.95025° (117.02′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.00983 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T01:26:24Z · 10 days · 14.7 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4951....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4951....1S/abstract) |
| Classification references | [2026TNSCR4986....1d](https://ui.adsabs.harvard.edu/abs/2026TNSCR4986....1d/abstract) |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC3253** · `IC3253` |
| Catalog display name | IC3253 |
| Type / constellation | Galaxy · Centaurus |
| Catalog magnitude / angular size | 12.1 · 3.02′ × 1.2′ |
| Distance | — |
| Separation | 1.95025° · 117.02′ |
| Catalog description | extremely, excessively faint, very large, much / magnitude extended 20deg , little (adv.); long (adj.) brighter middle, or in the middle |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude ≤16.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alzj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=183.8957429%20-35.6296979&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 2. [AT2026anfz](https://www.wis-tns.org/object/2026anfz) near Great Nebula in Andromeda

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 100/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Great Nebula in Andromeda as this object's host. The 0.01389° (0.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-13T12:47:34Z · 2 days · 18.27 Clear |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5160....1X](https://ui.adsabs.harvard.edu/abs/2026TNSTR5160....1X/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Great Nebula in Andromeda** · `NGC224` |
| Catalog display name | Great Nebula in Andromeda |
| Type / constellation | Galaxy · Andromeda |
| Catalog magnitude / angular size | 3.4 · 177.83′ × 69.66′ |
| Distance | 674.509 kpc |
| Separation | 0.01389° · 0.83′ |
| Catalog description | The Andromeda Galaxy is a barred spiral galaxy and is the nearest major galaxy to the Milky Way. It was originally named the Andromeda Nebula and is cataloged as Messier 31, M31, and NGC 224. Andromeda has a D25 isophotal diameter of about 46.56 kiloparsecs (152,000 light-years) and is approximately 765 kpc (2.5 million light-years) from Earth. The galaxy's name stems from the area of Earth's sky in which it appears, the constellation of Andromeda, which itself is named after the princess who was the wife of Perseus in Greek mythology. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anfz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=10.668614%2041.277459&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 3. [AT2026amvi](https://www.wis-tns.org/object/2026amvi) near IC 1857

**Recommendation:** `hold` · **Priority:** `urgent` · **Score:** 93/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1857 as this object's host. The 1.23464° (74.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T18:01:50Z · 7 days · 14.7 Other |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1857** · `IC 1857` |
| Catalog display name | NGC 4688 |
| Type / constellation | Galaxy · Ari |
| Catalog magnitude / angular size | — · 0.79′ × 0.43′ |
| Distance | — |
| Separation | 1.23464° · 74.08′ |
| Catalog description | NGC 4688 is a barred spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 1,318±23 km/s, which corresponds to a Hubble distance of 63.4 ± 4.6 Mly (19.44 ± 1.40 Mpc). However, five non-redshift measurements give a much closer mean distance of 24.79 ± 8.02 Mly (7.600 ± 2.458 Mpc). It was discovered by German-British astronomer William Herschel on 17 April 1786. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1857 has the different designation NGC 4688 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤16.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amvi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=42.484958%2015.852444&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 4. [SN2026akod](https://www.wis-tns.org/object/2026akod) near Collinder 166 (CR166)

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 87/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 166 (CR166) as this object's host. The 0.68541° (41.12′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN IIn |
| Redshift | 0.028 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T03:30:25Z · 23 days · 18.26 wide |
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
| Subject | **Collinder 166 (CR166)** · `CR166` |
| Catalog display name | Collinder 166 (CR166) |
| Type / constellation | Open cluster · Puppis |
| Catalog magnitude / angular size | 7.3 · 6.6′ × 6.6′ |
| Distance | 1.343 kpc |
| Separation | 0.68541° · 41.12′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude ≤18.5; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akod) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=119.5395688%20-24.1870062&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 5. [AT2026amru](https://www.wis-tns.org/object/2026amru) near NGC4709

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4709 as this object's host. The 1.53872° (92.32′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T06:44:31Z · 7 days · 17.4 Other |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4709** · `NGC4709` |
| Catalog display name | NGC4709 |
| Type / constellation | Galaxy · Centaurus |
| Catalog magnitude / angular size | 11.1 · 3.09′ × 1.51′ |
| Distance | 37,650 kpc |
| Separation | 1.53872° · 92.32′ |
| Catalog description | NGC 4709 is an elliptical galaxy located in the constellation Centaurus. It is considered to be a member of the Centaurus Cluster and is the dominant member of a small group of galaxies known as "Cen 45" which is currently merging with the main Centaurus Cluster even though the two subclusters'line of sight redshift velocities differ by about 1500 km/s. NGC 4709 was discovered by astronomer James Dunlop on May 7, 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amru) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=194.456833%20-41.888&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 6. [AT2026amzo](https://www.wis-tns.org/object/2026amzo) near IC4280

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4280 as this object's host. The 1.38479° (83.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T15:13:57Z · 4 days · 17.41 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC4280** · `IC4280` |
| Catalog display name | IC4280 |
| Type / constellation | Galaxy · Hydra |
| Catalog magnitude / angular size | 12.8 · 1.13′ × 0.76′ |
| Distance | — |
| Separation | 1.38479° · 83.09′ |
| Catalog description | extremely, excessively faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, a single star north following, very faint a single star north |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amzo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=203.5556856%20-22.9122967&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 7. [AT2026amzp](https://www.wis-tns.org/object/2026amzp) near IC 4248

**Recommendation:** `hold` · **Priority:** `urgent` · **Score:** 83/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 4248 as this object's host. The 1.10623° (66.37′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T15:13:18Z · 4 days · 18.05 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 4248** · `IC 4248` |
| Catalog display name | NGC 5135 |
| Type / constellation | Galaxy · Hya |
| Catalog magnitude / angular size | — · 1.04′ × 0.65′ |
| Distance | 194 ly |
| Separation | 1.10623° · 66.37′ |
| Catalog description | NGC 5135 is a barred spiral galaxy located in the constellation Hydra. It is located at a distance of about 200 million light years from Earth. It was discovered by John Herschel on May 8, 1834. It is a Seyfert galaxy. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 4248 has the different designation NGC 5135 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amzp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=202.0852733%20-30.93563&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 8. [AT2026amzs](https://www.wis-tns.org/object/2026amzs) near NGC5068

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5068 as this object's host. The 1.18983° (71.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T14:44:59Z · 4 days · 18.45 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC5068** · `NGC5068` |
| Catalog display name | NGC5068 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 10.1 · 7.48′ × 6.7′ |
| Distance | — |
| Separation | 1.18983° · 71.39′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amzs) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=198.605885%20-21.88378&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 9. [AT2026anfu](https://www.wis-tns.org/object/2026anfu) near IC1864

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1864 as this object's host. The 1.47874° (88.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-13T07:56:52Z · 2 days · 18.01 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1864** · `IC1864` |
| Catalog display name | IC1864 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 12.7 · 1.3′ × 0.76′ |
| Distance | — |
| Separation | 1.47874° · 88.72′ |
| Catalog description | extremely, excessively faint, small in angular size, round |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anfu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=41.6369773%20-34.03645&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 10. [AT2026anlr](https://www.wis-tns.org/object/2026anlr) near IC 855

**Recommendation:** `hold` · **Priority:** `urgent` · **Score:** 83/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 855 as this object's host. The 1.29807° (77.88′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T13:23:01Z · 5 days · 18.25 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 855** · `IC 855` |
| Catalog display name | IC 1101 |
| Type / constellation | Galaxy · Vir |
| Catalog magnitude / angular size | — · 0.72′ × 0.63′ |
| Distance | — |
| Separation | 1.29807° · 77.88′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 855 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anlr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=198.6469597%20-3.6457817&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 11. [AT2026amiz](https://www.wis-tns.org/object/2026amiz) near IC5332

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 75/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5332 as this object's host. The 1.66321° (99.79′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T01:03:04Z · 11 days · 18.47 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4991....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4991....1T/abstract) |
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
| Separation | 1.66321° · 99.79′ |
| Catalog description | IC 5332, also known as PGC 71775, is an intermediate spiral galaxy about 30 million light-years away in the constellation Sculptor. It was discovered by American astronomer Lewis Swift on 19 November 1897. IC 5332 is too faint to be visible to the naked eye, with an apparent magnitude of 10.72. Viewed from earth, it is nearly face on. It has a very small central bulge and open spiral arms accounting for its SABc classification. The galaxy lies in the direction of the galactic south pole. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amiz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=353.5865035%20-37.7641635&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 12. [AT2026amtd](https://www.wis-tns.org/object/2026amtd) near Collinder 113 (CR113)

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 113 (CR113) as this object's host. The 1.88849° (113.31′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T10:44:37Z · 7 days · 16.62 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.88849° · 113.31′ |
| Catalog description | NGC 2266 is an open cluster of stars in the constellation of Gemini. It was discovered by German-British astronomer William Herschel on 7 December 1785. This is a relatively dim cluster with an integrated visual magnitude of 9.5 and an angular size of 5.0′. The stellar members can be readily resolved with an amateur telescope. NGC 2266 is located at a distance of 10,603 ly (3,251.0 pc) from the Sun. It is located close to the opposite part of the sky from the Galactic Center, or the anti-center. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amtd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=101.0803205%2028.8449599&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 13. [AT2026amjc](https://www.wis-tns.org/object/2026amjc) near NGC6892

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6892 as this object's host. The 0.72659° (43.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T06:46:10Z · 9 days · 18.27 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4991....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4991....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC6892** · `NGC6892` |
| Catalog display name | NGC6892 |
| Type / constellation | Nebula · Sagitta |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.72659° · 43.60′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude ≤18.5; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amjc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=304.7455443%2017.8591086&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 14. [SN2026amtm](https://www.wis-tns.org/object/2026amtm) near IC240

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 98/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC240 as this object's host. The 0.24612° (14.77′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.014 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T08:46:22Z · 6 days · 19.26 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5048....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR5048....1T/abstract) |
| Classification references | [2026TNSCR5122....1R](https://ui.adsabs.harvard.edu/abs/2026TNSCR5122....1R/abstract) |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC240** · `IC240` |
| Catalog display name | IC240 |
| Type / constellation | Nebula · Perseus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.24612° · 14.77′ |
| Catalog description | very faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size |

**Why it ranked:** confirmed high-interest transient class; discovered within 7 days; discovery magnitude in watch band; separation ≤0.25°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amtm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=39.8604367%2041.48988&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 15. [SN2026akru](https://www.wis-tns.org/object/2026akru) near NGC3953

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 87/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3953 as this object's host. The 0.41812° (25.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN IIn |
| Redshift | 0.071 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-25T14:11:30Z · 20 days · 18.8 orange |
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

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akru) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=178.0500584%2052.6666896&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 16. [SN2026alxc](https://www.wis-tns.org/object/2026alxc) near NGC3898

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 87/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3898 as this object's host. The 0.84646° (50.79′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia-91bg-like |
| Redshift | 0.052 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T13:35:21Z · 11 days · 19.44 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4952....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4952....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3898** · `NGC3898` |
| Catalog display name | NGC3898 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 10.7 · 3.47′ × 2.11′ |
| Distance | — |
| Separation | 0.84646° · 50.79′ |
| Catalog description | NGC 3898 is a spiral galaxy in the constellation Ursa Major that was discovered by William Herschel on April 14, 1789. It is positioned 1.5° northwest of NGC 3998 and is barely visible in a small telescope. The galaxy has an apparent visual magnitude of 10.7 and an angular size of 3.3′ × 1.5′. It is located at a distance of 72 ± 6 million light-years (22.08 ± 1.79 Mpc) from the Milky Way, and is receding with a heliocentric radial velocity of 1,142.7±13.9 km/s. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alxc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=175.8703631%2055.8299163&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 17. [AT2026amhs](https://www.wis-tns.org/object/2026amhs) near IC2627

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 85/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2627 as this object's host. The 0.02358° (1.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:28:07Z · 9 days · 18.98 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4991....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4991....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2627** · `IC2627` |
| Catalog display name | IC2627 |
| Type / constellation | Galaxy · Crater |
| Catalog magnitude / angular size | 12 · 2.4′ × 1.7′ |
| Distance | — |
| Separation | 0.02358° · 1.41′ |
| Catalog description | extremely, excessively faint, large, round, stellar, pointlike nucleus, or to a nucleus |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amhs) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=167.2413133%20-23.6944633&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 18. [SN2026alri](https://www.wis-tns.org/object/2026alri) near Lynds Bright Nebula 964 (LBN964)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 82/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 964 (LBN964) as this object's host. The 0.13890° (8.33′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.062 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T00:26:29Z · 13 days · 19.48 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4918....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4918....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 964 (LBN964)** · `LBN964` |
| Catalog display name | Lynds Bright Nebula 964 (LBN964) |
| Type / constellation | HII · Orion |
| Catalog magnitude / angular size | — · 110′ × 60′ |
| Distance | — |
| Separation | 0.13890° · 8.33′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤0.25°.

[TNS object](https://www.wis-tns.org/object/2026alri) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=80.4881602%20-5.6449359&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 19. [SN2026algc](https://www.wis-tns.org/object/2026algc) near SN 1994I

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify SN 1994I as this object's host. The 1.58027° (94.82′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.085 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T08:22:05Z · 15 days · 18.93 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4886....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4886....1T/abstract) |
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
| Separation | 1.58027° · 94.82′ |
| Catalog description | SN 1994I is a Type Ic supernova discovered on April 2, 1994 in the Whirlpool Galaxy by amateur astronomers Tim Puckett and Jerry Armstrong of the Atlanta Astronomy Club. Type Ic supernova are a rare type of supernova that result from the explosion of a very massive star that has shed its outer layers of hydrogen and helium. The explosion results in a highly luminous burst of radiation that then dims over the course of weeks or months. SN 1994I was a relatively nearby supernova, and provided an important addition to the then small collection of known Type Ic supernova. Very early images were captured of SN 1994I, as two high school students in Oil City, Pennsylvania serendipitously took images of the Whirlpool Galaxy using the 30-inch telescope at Leuschner Observatory on March 31, 1994, which included SN 1994I just after it began to brighten. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026algc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=1.8605888%2032.3839168&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 20. [SN2026amwc](https://www.wis-tns.org/object/2026amwc) near NGC4982

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 78/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4982 as this object's host. The 1.47431° (88.46′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.011 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T05:57:39Z · 5 days · 19.05 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5080....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR5080....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4982** · `NGC4982` |
| Catalog display name | NGC4982 |
| Type / constellation | Nebula · Virgo |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.47431° · 88.46′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amwc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=196.002818%20-11.489824&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 21. [AT2026alvd](https://www.wis-tns.org/object/2026alvd) near NGC737

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 75/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC737 as this object's host. The 0.21281° (12.77′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T17:40:54Z · 13 days · 18.66 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4942....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4942....1S/abstract) |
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
| Separation | 0.21281° · 12.77′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤0.25°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alvd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=29.4202867%2033.0590494&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 22. [AT2026amtj](https://www.wis-tns.org/object/2026amtj) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 0.10256° (6.15′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:04:20Z · 6 days · 23.81 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2207 / IC 2163** · `IC 2060` |
| Catalog display name | NGC 2207 / IC 2163 |
| Type / constellation | Galaxy · Ret |
| Catalog magnitude / angular size | — · 1.25′ × 0.82′ |
| Distance | 81 ly |
| Separation | 0.10256° · 6.15′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amtj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=64.651425%20-56.6448&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 23. [AT2026amwa](https://www.wis-tns.org/object/2026amwa) near IC5362

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5362 as this object's host. The 1.03656° (62.19′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T19:33:04Z · 6 days · 18.83 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5362** · `IC5362` |
| Catalog display name | IC5362 |
| Type / constellation | Galaxy · Sculptor |
| Catalog magnitude / angular size | 12.8 · 1.56′ × 1.43′ |
| Distance | 113,000 kpc |
| Separation | 1.03656° · 62.19′ |
| Catalog description | most extremely faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, a star of 8th magnitude south following |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amwa) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=358.8144575%20-27.714655&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 24. [AT2026amwr](https://www.wis-tns.org/object/2026amwr) near IC 659

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 659 as this object's host. The 1.77992° (106.80′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T11:33:22Z · 5 days · 19.49 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 659** · `IC 659` |
| Catalog display name | IC 1101 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | — · 1.24′ × 0.86′ |
| Distance | — |
| Separation | 1.77992° · 106.80′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 659 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amwr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=166.034354%20-7.206414&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 25. [AT2026amxx](https://www.wis-tns.org/object/2026amxx) near NGC3621

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3621 as this object's host. The 1.04984° (62.99′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T17:33:02Z · 5 days · 19.43 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5105....1R](https://ui.adsabs.harvard.edu/abs/2026TNSTR5105....1R/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3621** · `NGC3621` |
| Catalog display name | NGC3621 |
| Type / constellation | Galaxy · Hydra |
| Catalog magnitude / angular size | 9.6 · 9.79′ × 4.03′ |
| Distance | — |
| Separation | 1.04984° · 62.99′ |
| Catalog description | NGC 3621 is a disk spiral galaxy about 22 Mly (6.7 Mpc) away in the equatorial constellation of Hydra. It was discovered by German-British astronomer William Herschel on 17 February 1790. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amxx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=168.898399%20-33.702828&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 26. [AT2026amzq](https://www.wis-tns.org/object/2026amzq) near NGC1537

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1537 as this object's host. The 1.37993° (82.80′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T05:14:20Z · 6 days · 19.08 cyan |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.37993° · 82.80′ |
| Catalog description | NGC 1537 is an elliptical galaxy located around 64 million light-years away in the constellation Eridanus. NGC 1537 is south of the celestial equator and it was discovered by John Herschel in 1835. NGC 1537 is not known to have much star-formation, and it is not known to have an active galactic nucleus. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amzq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.974166%20-31.023977&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 27. [AT2026amzr](https://www.wis-tns.org/object/2026amzr) near NGC1400

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1400 as this object's host. The 1.45336° (87.20′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:24:14Z · 6 days · 19.26 cyan |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.45336° · 87.20′ |
| Catalog description | NGC 1400 is an elliptical galaxy in the constellation Eridanus. At a distance of 65 million light-years from Earth, it was discovered by John Herschel in 1786. It is a member of the NGC 1407 group, whose brightest member is NGC 1407. The NGC 1407 group is part of the Eridanus Cluster, a cluster of 200 galaxies. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amzr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.4673125%20-18.11523&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 28. [AT2026aneq](https://www.wis-tns.org/object/2026aneq) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.83520° (110.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T12:26:09Z · 3 days · 19.46 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5124....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR5124....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2207 / IC 2163** · `IC 2544` |
| Catalog display name | NGC 2207 / IC 2163 |
| Type / constellation | Galaxy · LMi |
| Catalog magnitude / angular size | — · 0.52′ × 0.4′ |
| Distance | 81 ly |
| Separation | 1.83520° · 110.11′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aneq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=153.0138387%2035.0274838&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 29. [AT2026anfv](https://www.wis-tns.org/object/2026anfv) near Caldwell 17 (C17)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Caldwell 17 (C17) as this object's host. The 1.41876° (85.13′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-13T07:25:59Z · 2 days · 19.45 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Caldwell 17 (C17)** · `C17` |
| Catalog display name | Caldwell 17 (C17) |
| Type / constellation | Galaxy · Cassiopeia |
| Catalog magnitude / angular size | 9.3 · 13′ × 8′ |
| Distance | — |
| Separation | 1.41876° · 85.13′ |
| Catalog description | NGC 147 is a dwarf spheroidal galaxy about 2.58 Mly away in the constellation Cassiopeia. NGC 147 is a member of the Local Group of galaxies and a satellite galaxy of the Andromeda Galaxy (M31). It forms a physical pair with the nearby galaxy NGC 185, another remote satellite of M31. It was discovered by John Herschel in September 1829. Visually it is both fainter and slightly larger than NGC 185. This means that NGC 147 is more difficult to see than NGC 185, which is visible in small telescopes. In the Webb Society Deep-Sky Observer's Handbook, the visual appearance of NGC 147 is described as follows: Large, quite faint, irregularly round; it brightens in the middle to a stellar nucleus. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anfv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=8.1102257%2047.0957314&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 30. [AT2026angb](https://www.wis-tns.org/object/2026angb) near Perseus Lenticular Galaxy

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Perseus Lenticular Galaxy as this object's host. The 1.70327° (102.20′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-13T08:23:11Z · 2 days · 19.47 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5145....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR5145....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Perseus Lenticular Galaxy** · `NGC1023` |
| Catalog display name | Perseus Lenticular Galaxy |
| Type / constellation | Galaxy · Perseus |
| Catalog magnitude / angular size | 9.3 · 7.4′ × 3.06′ |
| Distance | — |
| Separation | 1.70327° · 102.20′ |
| Catalog description | NGC 1023, also known as the Perseus Lenticular Galaxy, is a barred lenticular galaxy, a member of the NGC 1023 group of galaxies in the Local Supercluster. Distance measurements vary from 9.3 to 19.7 million parsecs (30 to 64 million light-years). The supermassive black hole at the core has a mass of (4.4±0.5)×107 M☉. The black hole was discovered by analyzing the dynamics of the galaxy. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026angb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=42.2827166%2038.9120821&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 31. [AT2026anie](https://www.wis-tns.org/object/2026anie) near NGC1350

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1350 as this object's host. The 1.77201° (106.32′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T07:01:22Z · 1 days · 19.05 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5185....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR5185....1S/abstract) |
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
| Separation | 1.77201° · 106.32′ |
| Catalog description | NGC 1350 is a spiral galaxy located 87 million light years away in the southern constellation Fornax. It was discovered by Scottish astronomer James Dunlop on 24 November 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anie) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=51.5802356%20-35.0962344&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 32. [AT2026anmd](https://www.wis-tns.org/object/2026anmd) near IC4296

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4296 as this object's host. The 1.57354° (94.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:56:59Z · 0 days · 18.73 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC4296** · `IC4296` |
| Catalog display name | IC4296 |
| Type / constellation | Galaxy · Centaurus |
| Catalog magnitude / angular size | 10.5 · 4.62′ × 2.43′ |
| Distance | — |
| Separation | 1.57354° · 94.41′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anmd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=202.6231225%20-33.0554737&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 33. [AT2026alzc](https://www.wis-tns.org/object/2026alzc) near IC2507

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2507 as this object's host. The 0.71997° (43.20′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T17:00:09Z · 10 days · 19.22 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4953....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4953....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2507** · `IC2507` |
| Catalog display name | IC2507 |
| Type / constellation | Galaxy · Antlia |
| Catalog magnitude / angular size | 13.3 · 1.74′ × 0.86′ |
| Distance | — |
| Separation | 0.71997° · 43.20′ |
| Catalog description | very faint, small in angular size, round, a single star 12.5 near north following, a star of 9th magnitude north preceding |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alzc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=145.30618%20-31.9308167&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 34. [AT2026amgv](https://www.wis-tns.org/object/2026amgv) near NGC5746

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5746 as this object's host. The 0.75150° (45.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T13:27:58Z · 9 days · 18.72 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4968....1F](https://ui.adsabs.harvard.edu/abs/2026TNSTR4968....1F/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC5746** · `NGC5746` |
| Catalog display name | NGC5746 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 10.6 · 7.24′ × 1.08′ |
| Distance | — |
| Separation | 0.75150° · 45.09′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amgv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=221.0368353%201.1994048&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 35. [AT2026amlf](https://www.wis-tns.org/object/2026amlf) near IC 943

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 72/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 943 as this object's host. The 0.89027° (53.42′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T13:20:27Z · 18 days · 18.8 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5002....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR5002....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 943** · `IC 943` |
| Catalog display name | NGC 502 |
| Type / constellation | Galaxy · Vir |
| Catalog magnitude / angular size | — · 0.86′ × 0.82′ |
| Distance | 113 ly |
| Separation | 0.89027° · 53.42′ |
| Catalog description | NGC 502, also occasionally referred to as PGC 5034 or UGC 922, is a lenticular galaxy in the constellation Pisces. It is located approximately 113 million light-years from the Solar System and was discovered on 25 September 1862 by German astronomer Heinrich Louis d'Arrest. When the Morphological Catalogue of Galaxies was published between 1962 and 1974, the identifications of NGC 502 and NGC 505 were reversed. In reality, NGC 502 is equal to MGC +01-04-041 and not MCG +01-04-043 as noted in the catalogue. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 943 has the different designation NGC 502 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amlf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=207.692514%202.3058215&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 36. [AT2026anfp](https://www.wis-tns.org/object/2026anfp) near NGC2640

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2640 as this object's host. The 0.58706° (35.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T16:48:04Z · 10 days · 19.37 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2640** · `NGC2640` |
| Catalog display name | NGC2640 |
| Type / constellation | Galaxy · Carina |
| Catalog magnitude / angular size | 11 · 4.67′ × 4′ |
| Distance | — |
| Separation | 0.58706° · 35.22′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anfp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=130.271433%20-54.868273&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 37. [SN2026alsr](https://www.wis-tns.org/object/2026alsr) near NGC1146

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 70/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1146 as this object's host. The 1.00479° (60.29′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.032232 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-03T21:36:38Z · 12 days · 19.38 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4936....1R](https://ui.adsabs.harvard.edu/abs/2026TNSTR4936....1R/abstract) |
| Classification references | [2026TNSCR5008....1B](https://ui.adsabs.harvard.edu/abs/2026TNSCR5008....1B/abstract) |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1146** · `NGC1146` |
| Catalog display name | NGC1146 |
| Type / constellation | Nebula · Perseus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.00479° · 60.29′ |
| Catalog description | A galaxy is a system of stars, stellar remnants, interstellar gas, dust, and dark matter bound together by gravity. The word is derived from the Greek galaxias (γαλαξίας), literally'milky', a reference to the Milky Way galaxy that contains the Solar System. Galaxies, averaging an estimated 100 million stars, range in size from dwarfs with less than a thousand stars, to the largest galaxies known – supergiants with one hundred trillion stars, each orbiting its galaxy's centre of mass. Most of the mass in a typical galaxy is in the form of dark matter, with only a few percent of that mass visible in the form of stars and nebulae. Supermassive black holes are a common feature at the centres of galaxies. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alsr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=43.8415139%2045.5013837&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 38. [SN2026alst](https://www.wis-tns.org/object/2026alst) near Collinder 113 (CR113)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 70/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 113 (CR113) as this object's host. The 1.44635° (86.78′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.032 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T03:10:28Z · 11 days · 19.01 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4936....1R](https://ui.adsabs.harvard.edu/abs/2026TNSTR4936....1R/abstract) |
| Classification references | [2026TNSCR5010....1S](https://ui.adsabs.harvard.edu/abs/2026TNSCR5010....1S/abstract) |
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
| Separation | 1.44635° · 86.78′ |
| Catalog description | NGC 2266 is an open cluster of stars in the constellation of Gemini. It was discovered by German-British astronomer William Herschel on 7 December 1785. This is a relatively dim cluster with an integrated visual magnitude of 9.5 and an angular size of 5.0′. The stellar members can be readily resolved with an amateur telescope. NGC 2266 is located at a distance of 10,603 ly (3,251.0 pc) from the Sun. It is located close to the opposite part of the sky from the Galactic Center, or the anti-center. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alst) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=99.5386985%2027.8525242&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 39. [SN2026amkr](https://www.wis-tns.org/object/2026amkr) near Eskimo or Clown Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 70/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Eskimo or Clown Nebula as this object's host. The 1.95356° (117.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ic |
| Redshift | 0.027729 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T10:07:01Z · 10 days · 19.09 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5004....1R](https://ui.adsabs.harvard.edu/abs/2026TNSTR5004....1R/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Eskimo or Clown Nebula** · `C39` |
| Catalog display name | Eskimo or Clown Nebula |
| Type / constellation | Planetary nebula · Gemini |
| Catalog magnitude / angular size | 9.9 · 0.7′ × 0.2′ |
| Distance | 1.6 kpc |
| Separation | 1.95356° · 117.21′ |
| Catalog description | The Eskimo Nebula, also known as the Clown Face Nebula, Lion Nebula, or Caldwell 39, is a bipolar double-shell planetary nebula (PN). It was discovered by astronomer William Herschel in 1787. The formation resembles a person's head surrounded by a parka hood. It is surrounded by gas that composed the outer layers of a Sun-like star. The visible inner filaments are ejected by a strong wind of particles from the central star. The outer disk contains unusual, light-year-long filaments. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amkr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=111.3358961%2019.176814&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 40. [SN2026ampd](https://www.wis-tns.org/object/2026ampd) near IC2013

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 70/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2013 as this object's host. The 1.67137° (100.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia-91T-like |
| Redshift | 0.02513 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T15:22:16Z · 10 days · 18.65 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5020....1P](https://ui.adsabs.harvard.edu/abs/2026TNSTR5020....1P/abstract) |
| Classification references | [2026TNSCR5138....1P](https://ui.adsabs.harvard.edu/abs/2026TNSCR5138....1P/abstract) |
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
| Separation | 1.67137° · 100.28′ |
| Catalog description | considerably bright, considerably large, much / magnitude extended 170deg , considerably brighter middle, or in the middle, suspected |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ampd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.29214%20-18.7776583&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 41. [SN2026amom](https://www.wis-tns.org/object/2026amom) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 67/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.72662° (43.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia-91T-like |
| Redshift | 0.089 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:50:49Z · 14 days · 21.61 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5024....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR5024....1T/abstract) |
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
| Separation | 0.72662° · 43.60′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amom) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.7605946%20-48.5876012&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 42. [AT2026amhu](https://www.wis-tns.org/object/2026amhu) near NGC1399

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1399 as this object's host. The 0.07355° (4.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T00:55:35Z · 8 days · 22.25 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4998....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4998....1S/abstract) |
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
| Separation | 0.07355° · 4.41′ |
| Catalog description | NGC 1399 is a large elliptical galaxy in the Southern constellation Fornax, the central galaxy in the Fornax Cluster.   The galaxy is 66 million light-years away from Earth. With a diameter of approximately 365,000 light-years, it is one of the largest galaxies in the Fornax Cluster and considerably larger than the Milky Way. William Herschel discovered this galaxy on October 22, 1835. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amhu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.531256%20-35.441489&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 43. [AT2026amok](https://www.wis-tns.org/object/2026amok) near NGC3556

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3556 as this object's host. The 1.43901° (86.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T15:23:12Z · 8 days · 19.04 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5016....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR5016....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3556** · `NGC3556` |
| Catalog display name | NGC3556 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 10.1 · 3.98′ × 1.66′ |
| Distance | 13,796.779 kpc |
| Separation | 1.43901° · 86.34′ |
| Catalog description | Messier 108 is a barred spiral galaxy about 46 million light-years away from Earth in the northern constellation Ursa Major. It was discovered by Pierre Méchain in 1781 or 1782. From the Earth, this galaxy is seen almost edge-on. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amok) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=165.8388382%2056.5586517&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 44. [AT2026amvm](https://www.wis-tns.org/object/2026amvm) near NGC3705

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3705 as this object's host. The 1.97370° (118.42′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T11:51:48Z · 9 days · 19.42 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3705** · `NGC3705` |
| Catalog display name | NGC3705 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | 11 · 4.31′ × 1.74′ |
| Distance | — |
| Separation | 1.97370° · 118.42′ |
| Catalog description | NGC 3705 is a barred spiral galaxy in the constellation Leo. It was discovered by William Herschel on Jan 18, 1784. It is a member of the Leo II Groups, a series of galaxies and galaxy clusters strung out from the right edge of the Virgo Supercluster. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amvm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=173.3590325%207.4817872&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 45. [AT2026amxh](https://www.wis-tns.org/object/2026amxh) near NGC5363

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5363 as this object's host. The 1.02084° (61.25′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T13:25:23Z · 8 days · 19.05 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC5363** · `NGC5363` |
| Catalog display name | NGC5363 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 10.2 · 4.17′ × 2.75′ |
| Distance | — |
| Separation | 1.02084° · 61.25′ |
| Catalog description | NGC 5363 is a lenticular galaxy located in the constellation Virgo. It is located at a distance of circa 65 million light years from Earth, which, given its apparent dimensions, means that NGC 5363 is about 100,000 light years across. It was discovered by William Herschel on January 19, 1784. It is a member of the NGC 5364 Group of galaxies, itself one of the Virgo III Groups strung out to the east of the Virgo Supercluster of galaxies. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amxh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=208.3397326%206.010673&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 46. [AT2026amsy](https://www.wis-tns.org/object/2026amsy) near IC2195

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2195 as this object's host. The 1.68077° (100.85′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T05:49:39Z · 7 days · 19.32 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2195** · `IC2195` |
| Catalog display name | IC2195 |
| Type / constellation | Nebula · Carina |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.68077° · 100.85′ |
| Catalog description | considerably bright, small in angular size, round, brighter middle, or in the middle, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amsy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=109.80465%20-50.419982&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 47. [AT2026ange](https://www.wis-tns.org/object/2026ange) near IC5366

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5366 as this object's host. The 1.06009° (63.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T06:59:15Z · 3 days · 18.62 orange |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.06009° · 63.61′ |
| Catalog description | extremely, excessively large, much / magnitude extended (30'by 10') |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ange) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=358.5251214%2051.882205&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 48. [AT2026ankb](https://www.wis-tns.org/object/2026ankb) near NGC1927

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1927 as this object's host. The 1.36868° (82.12′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T09:03:46Z · 3 days · 19.33 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1927** · `NGC1927` |
| Catalog display name | NGC1927 |
| Type / constellation | Nebula · Orion |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.36868° · 82.12′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ankb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=82.9945%20-9.480917&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 49. [AT2026alyo](https://www.wis-tns.org/object/2026alyo) near NGC3317

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 62/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3317 as this object's host. The 0.68837° (41.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T16:10:36Z · 16 days · 18.94 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4953....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4953....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3317** · `NGC3317` |
| Catalog display name | NGC3317 |
| Type / constellation | Nebula · Hydra |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.68837° · 41.30′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alyo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=159.506321%20-28.204589&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 50. [AT2026amvh](https://www.wis-tns.org/object/2026amvh) near Barnard 2 (B2)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 62/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Barnard 2 (B2) as this object's host. The 0.28023° (16.81′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T16:10:50Z · 6 days · 19.25 Clear |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Barnard 2 (B2)** · `B2` |
| Catalog display name | Barnard 2 (B2) |
| Type / constellation | Dark nebula · Perseus |
| Catalog magnitude / angular size | — · 20′ × 20′ |
| Distance | — |
| Separation | 0.28023° · 16.81′ |
| Catalog description | Indefinite; elongated SE and NW |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026amvh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.298458%2032.043389&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 51. [AT2026amwn](https://www.wis-tns.org/object/2026amwn) near NGC5242

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 62/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5242 as this object's host. The 0.28812° (17.29′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T13:26:49Z · 8 days · 19 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC5242** · `NGC5242` |
| Catalog display name | NGC5242 |
| Type / constellation | Nebula · Virgo |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.28812° · 17.29′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amwn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=204.2311106%202.4864927&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 52. [AT2026angc](https://www.wis-tns.org/object/2026angc) near Lynds Dark Nebula 1274 (LDN1274)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 62/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Dark Nebula 1274 (LDN1274) as this object's host. The 0.80514° (48.31′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-13T07:20:08Z · 2 days · 19.29 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Dark Nebula 1274 (LDN1274)** · `LDN1274` |
| Catalog display name | Lynds Dark Nebula 1274 (LDN1274) |
| Type / constellation | Dark nebula · Cepheus |
| Catalog magnitude / angular size | — · 12.11′ × 12.11′ |
| Distance | — |
| Separation | 0.80514° · 48.31′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026angc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=357.9242375%2071.61684&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 53. [SN2026allr](https://www.wis-tns.org/object/2026allr) near NGC772

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC772 as this object's host. The 1.18481° (71.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.113 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T21:30:36Z · 16 days · 19.69 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4887....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4887....1O/abstract) |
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
| Separation | 1.18481° · 71.09′ |
| Catalog description | NGC 772 is a large unbarred spiral galaxy approximately 106 million light-years away in the constellation Aries. It was discovered by German-British astronomer William Herschel on 29 November 1785. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026allr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=30.693468%2018.1516032&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 54. [SN2026alxp](https://www.wis-tns.org/object/2026alxp) near NGC3193

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3193 as this object's host. The 1.67103° (100.26′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.13119 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T13:03:36Z · 23 days · 20.75 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4964....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4964....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3193** · `NGC3193` |
| Catalog display name | NGC3193 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | 11 · 2.36′ × 2.16′ |
| Distance | — |
| Separation | 1.67103° · 100.26′ |
| Catalog description | NGC 3193 is an elliptical galaxy in the constellation Leo. The galaxy lies about 90 million light years away from Earth, which means, given its apparent dimensions, that NGC 3193 is approximately 80,000 light years across. It was discovered by William Herschel on March 12, 1784. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alxp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=153.8739515%2023.4248132&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 55. [AT2026amry](https://www.wis-tns.org/object/2026amry) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.82619° (49.57′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:45:29Z · 6 days · 22.55 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.82619° · 49.57′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amry) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.5040031%20-49.047033&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 56. [AT2026amsb](https://www.wis-tns.org/object/2026amsb) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.32513° (19.51′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:45:29Z · 6 days · 22.22 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.32513° · 19.51′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amsb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=57.3173549%20-49.1823572&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 57. [AT2026amsr](https://www.wis-tns.org/object/2026amsr) near IC 2445

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 2445 as this object's host. The 0.31543° (18.93′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T03:24:35Z · 6 days · 19.52 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 2445** · `IC 2445` |
| Catalog display name | NGC 5493 |
| Type / constellation | Galaxy · Cnc |
| Catalog magnitude / angular size | — · 0.76′ × 0.41′ |
| Distance | — |
| Separation | 0.31543° · 18.93′ |
| Catalog description | NGC 5493 is a peculiar lenticular galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 2,929±19 km/s, which corresponds to a Hubble distance of 140.9 ± 9.9 Mly (43.20 ± 3.04 Mpc). However, three non-redshift measurements give a much closer mean distance of 64.73 ± 31.32 Mly (19.847 ± 9.602 Mpc). It was discovered by German-British astronomer William Herschel on 22 February 1787. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 2445 has the different designation NGC 5493 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amsr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=137.9400417%2031.8763317&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 58. [AT2026amtk](https://www.wis-tns.org/object/2026amtk) near NGC1532

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1532 as this object's host. The 0.53941° (32.36′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:04:20Z · 6 days · 22.17 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.53941° · 32.36′ |
| Catalog description | NGC 1532, also known as Haley's Coronet, is an edge-on barred spiral galaxy located approximately 58 million light-years from the Solar System in the constellation Eridanus. The galaxy was discovered by James Dunlop on 29 October 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amtk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=63.60031%20-33.100718&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 59. [AT2026amwk](https://www.wis-tns.org/object/2026amwk) near IC148

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC148 as this object's host. The 0.63292° (37.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T00:00:53Z · 6 days · 19.73 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC148** · `IC148` |
| Catalog display name | IC148 |
| Type / constellation | Galaxy · Pisces |
| Catalog magnitude / angular size | 13.8 · 1.82′ × 0.57′ |
| Distance | 9,245 kpc |
| Separation | 0.63292° · 37.98′ |
| Catalog description | most extremely faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, very difficult, 660 south following |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amwk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=25.7719057%2014.5897743&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 60. [AT2026amyj](https://www.wis-tns.org/object/2026amyj) near IC438

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC438 as this object's host. The 0.54926° (32.96′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T12:27:19Z · 6 days · 20.3 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC438** · `IC438` |
| Catalog display name | IC438 |
| Type / constellation | Galaxy · Lepus |
| Catalog magnitude / angular size | 12.1 · 2.8′ × 1.82′ |
| Distance | — |
| Separation | 0.54926° · 32.96′ |
| Catalog description | IC 438 is a spiral galaxy in the constellation of Lepus. Its velocity with respect to the cosmic microwave background is 3,199±6 km/s, which corresponds to a Hubble distance of 153.9 ± 10.8 Mly (47.18 ± 3.30 Mpc). However, 17 non-redshift measurements give a much closer distance of 136.45 ± 4.29 Mly (41.835 ± 1.314 Mpc). It was discovered by American astronomer Lewis Swift on 7 January 1891. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amyj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=88.338257%20-18.418904&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 61. [AT2026amyr](https://www.wis-tns.org/object/2026amyr) near NGC7213

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7213 as this object's host. The 0.63690° (38.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T10:36:23Z · 4 days · 19.9 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7213** · `NGC7213` |
| Catalog display name | NGC7213 |
| Type / constellation | Galaxy · Grus |
| Catalog magnitude / angular size | 11.2 · 4.84′ × 3.89′ |
| Distance | — |
| Separation | 0.63690° · 38.21′ |
| Catalog description | NGC 7213 is a lenticular galaxy located in the constellation Grus. It is located at a distance of circa 70 million light-years from Earth, which, given its apparent dimensions, means that NGC 7213 is about 75,000 light-years across. It was discovered by John Herschel on September 30, 1834. It is an active galaxy with characteristics between a type I Seyfert galaxy and LINER. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amyr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=331.584361%20-47.566154&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 62. [AT2026anit](https://www.wis-tns.org/object/2026anit) near IC 3994

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 3994 as this object's host. The 0.66875° (40.12′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T14:48:02Z · 1 days · 19.64 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5167....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR5167....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 3994** · `IC 3994` |
| Catalog display name | NGC 3994 |
| Type / constellation | Galaxy · Com |
| Catalog magnitude / angular size | — · 0.3′ × 0.23′ |
| Distance | 161 ly |
| Separation | 0.66875° · 40.12′ |
| Catalog description | NGC 3994 is an unbarred spiral galaxy in the constellation Ursa Major. The galaxy lies about 160 million light years away from Earth, which means, given its apparent dimensions, that NGC 3994 is approximately 70,000 light years across. It was discovered by Heinrich d'Arrest on April 6, 1864. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 3994 has the different designation NGC 3994 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anit) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=195.0122662%2022.049624&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 63. [AT2026anjm](https://www.wis-tns.org/object/2026anjm) near NGC2549

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2549 as this object's host. The 0.93344° (56.01′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T11:14:15Z · 3 days · 20.96 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2549** · `NGC2549` |
| Catalog display name | NGC2549 |
| Type / constellation | Galaxy · Lynx |
| Catalog magnitude / angular size | 11.1 · 3.63′ × 0.92′ |
| Distance | — |
| Separation | 0.93344° · 56.01′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anjm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=124.1671278%2056.9225384&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 64. [AT2026anlb](https://www.wis-tns.org/object/2026anlb) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.59375° (35.62′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T03:45:55Z · 0 days · 22.31 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.59375° · 35.62′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anlb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.0470637%20-48.548812&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 65. [AT2026anli](https://www.wis-tns.org/object/2026anli) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.77654° (46.59′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T03:42:40Z · 7 days · 24.09 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.77654° · 46.59′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anli) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=63.061%20-47.467556&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 66. [AT2026anlq](https://www.wis-tns.org/object/2026anlq) near IC 659

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 659 as this object's host. The 0.49285° (29.57′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T12:05:10Z · 3 days · 20 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 659** · `IC 659` |
| Catalog display name | IC 1101 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | — · 1.24′ × 0.86′ |
| Distance | — |
| Separation | 0.49285° · 29.57′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 659 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anlq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=164.7411265%20-6.6997319&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 67. [AT2026anlu](https://www.wis-tns.org/object/2026anlu) near NGC5363

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5363 as this object's host. The 0.71113° (42.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T13:24:23Z · 5 days · 20.05 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC5363** · `NGC5363` |
| Catalog display name | NGC5363 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 10.2 · 4.17′ × 2.75′ |
| Distance | — |
| Separation | 0.71113° · 42.67′ |
| Catalog description | NGC 5363 is a lenticular galaxy located in the constellation Virgo. It is located at a distance of circa 65 million light years from Earth, which, given its apparent dimensions, means that NGC 5363 is about 100,000 light years across. It was discovered by William Herschel on January 19, 1784. It is a member of the NGC 5364 Group of galaxies, itself one of the Virgo III Groups strung out to the east of the Virgo Supercluster of galaxies. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anlu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=208.3167273%205.3040949&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 68. [AT2026anly](https://www.wis-tns.org/object/2026anly) near IC343

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC343 as this object's host. The 0.53025° (31.82′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:00:26Z · 0 days · 20.18 Clear |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC343** · `IC343` |
| Catalog display name | IC343 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 13.2 · 1.51′ × 0.66′ |
| Distance | 28,450 kpc |
| Separation | 0.53025° · 31.82′ |
| Catalog description | extremely, excessively faint, very small in angular size, little (adv.); long (adj.) extended 90deg , diffused |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anly) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.768367%20-17.974651&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 69. [AT2026anmq](https://www.wis-tns.org/object/2026anmq) near NGC1374

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1374 as this object's host. The 0.76393° (45.84′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:00:26Z · 0 days · 22.03 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.76393° · 45.84′ |
| Catalog description | NGC 1374 is a low-luminosity elliptical galaxy in the southern constellation Fornax. It was discovered by John Herschel on November 29, 1837. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anmq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.914812%20-35.027452&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 70. [AT2026amsp](https://www.wis-tns.org/object/2026amsp) near Lynds Bright Nebula 908 (LBN908)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 57/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 908 (LBN908) as this object's host. The 1.92926° (115.76′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T15:41:43Z · 9 days · 18.4 Clear |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 908 (LBN908)** · `LBN908` |
| Catalog display name | Lynds Bright Nebula 908 (LBN908) |
| Type / constellation | HII · Orion |
| Catalog magnitude / angular size | — · 240′ × 90′ |
| Distance | — |
| Separation | 1.92926° · 115.76′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude ≤18.5; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amsp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=90.468292%206.872194&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 71. [AT2026amks](https://www.wis-tns.org/object/2026amks) near IC765

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC765 as this object's host. The 1.72648° (103.59′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T11:21:12Z · 18 days · 19.28 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5004....1R](https://ui.adsabs.harvard.edu/abs/2026TNSTR5004....1R/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC765** · `IC765` |
| Catalog display name | IC765 |
| Type / constellation | Nebula · Coma Berenices |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.72648° · 103.59′ |
| Catalog description | very faint, suspected 6'north of 4152 |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amks) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=180.8634879%2016.4852895&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 72. [AT2026amsw](https://www.wis-tns.org/object/2026amsw) near Lynds Bright Nebula 254 (LBN254)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 254 (LBN254) as this object's host. The 1.04216° (62.53′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T05:32:34Z · 7 days · 18.73 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 254 (LBN254)** · `LBN254` |
| Catalog display name | Lynds Bright Nebula 254 (LBN254) |
| Type / constellation | HII · Cygnus |
| Catalog magnitude / angular size | — · 100′ × 20′ |
| Distance | — |
| Separation | 1.04216° · 62.53′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amsw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=318.8972358%2031.4509181&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 73. [AT2026amty](https://www.wis-tns.org/object/2026amty) near IC2988

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2988 as this object's host. The 1.88516° (113.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T12:12:17Z · 8 days · 19.02 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.88516° · 113.11′ |
| Catalog description | extremely, excessively faint, resolvable (mottled, not resolved), a single star 11.5 south following 2'.7 |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amty) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=179.04126%203.29666&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 74. [AT2026amft](https://www.wis-tns.org/object/2026amft) near Sharpless 130 (SH2-130)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 54/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Sharpless 130 (SH2-130) as this object's host. The 0.30871° (18.52′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T02:00:34Z · 9 days · 19.02 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4983....1R](https://ui.adsabs.harvard.edu/abs/2026TNSTR4983....1R/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Sharpless 130 (SH2-130)** · `SH2-130` |
| Catalog display name | Sharpless 130 (SH2-130) |
| Type / constellation | HII · Cepheus |
| Catalog magnitude / angular size | — · 3′ × 3′ |
| Distance | — |
| Separation | 0.30871° · 18.52′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026amft) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=310.3016862%2063.5122953&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 75. [AT2026amrz](https://www.wis-tns.org/object/2026amrz) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.33753° (80.25′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:20:47Z · 6 days · 22.5 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.33753° · 80.25′ |
| Catalog description | NGC 1425, also known as IC 1988, is a spiral galaxy around 71 million light-years away in the constellation Fornax. It was discovered by William Herschel on Oct 9, 1790, and it belongs to the Fornax cluster. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amrz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.295935%20-29.1150647&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 76. [AT2026amsa](https://www.wis-tns.org/object/2026amsa) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.13980° (68.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:45:29Z · 6 days · 22.73 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.13980° · 68.39′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amsa) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.6248594%20-48.1481098&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 77. [AT2026amsd](https://www.wis-tns.org/object/2026amsd) near NGC3166

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3166 as this object's host. The 1.86335° (111.80′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:49:12Z · 6 days · 22.92 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3166** · `NGC3166` |
| Catalog display name | NGC3166 |
| Type / constellation | Galaxy · Sextans |
| Catalog magnitude / angular size | 10.6 · 4.5′ × 2.84′ |
| Distance | 22,000 kpc |
| Separation | 1.86335° · 111.80′ |
| Catalog description | NGC 3166 is a lenticular galaxy in the constellation Sextans. The galaxy lies about 65 million light years away from Earth, which means, given its apparent dimensions, that NGC 3166 is approximately 105,000 light years across. It was discovered by William Herschel on December 19, 1783. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amsd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=151.7537444%202.6216124&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 78. [AT2026amse](https://www.wis-tns.org/object/2026amse) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.15285° (69.17′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:45:29Z · 6 days · 21.32 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.15285° · 69.17′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amse) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=60.5811175%20-48.4475757&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 79. [AT2026amsg](https://www.wis-tns.org/object/2026amsg) near Fornax A

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Fornax A as this object's host. The 1.84500° (110.70′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:04:20Z · 6 days · 23.19 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.84500° · 110.70′ |
| Catalog description | NGC 1316 is a lenticular galaxy about 60 million light-years away in the constellation Fornax. It is a radio galaxy and at 1400 MHz the fourth-brightest radio source in the sky. It was discovered by Scottish astronomer James Dunlop on 2 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amsg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=51.283636%20-35.169295&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 80. [AT2026amst](https://www.wis-tns.org/object/2026amst) near NGC3189

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3189 as this object's host. The 1.17869° (70.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T03:59:36Z · 6 days · 19.89 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3189** · `NGC3189` |
| Catalog display name | NGC3189 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | 11.1 · 3.64′ × 1.22′ |
| Distance | 24,100 kpc |
| Separation | 1.17869° · 70.72′ |
| Catalog description | NGC 3190 is a spiral galaxy with tightly wound arms and lying in the constellation Leo. It was discovered by William Herschel in 1784. NGC 3190 is member of Hickson 44 galaxy group, estimated at around 80 million light years away, and consisting of four galaxies in a tight group - NGC 3193 is fairly featureless, NGC 3187 is a dim but striking spiral galaxy and NGC 3185 has a barred spiral structure with an outer ring. It is also a member of the NGC 3190 Group of galaxies, which is a member of the Leo II Groups, a series of galaxies and galaxy clusters strung out from the right edge of the Virgo Supercluster. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amst) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=153.8383262%2020.8397487&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 81. [AT2026amtt](https://www.wis-tns.org/object/2026amtt) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.23742° (74.25′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T11:43:34Z · 6 days · 19.97 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2207 / IC 2163** · `IC 2119` |
| Catalog display name | NGC 2207 / IC 2163 |
| Type / constellation | Galaxy · Lep |
| Catalog magnitude / angular size | — · 1.2′ × 0.63′ |
| Distance | 81 ly |
| Separation | 1.23742° · 74.25′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amtt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=75.592975%20-19.693134&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 82. [AT2026amtx](https://www.wis-tns.org/object/2026amtx) near IC1875

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1875 as this object's host. The 1.03841° (62.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T11:03:48Z · 6 days · 20.21 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1875** · `IC1875` |
| Catalog display name | IC1875 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 12.6 · 1.57′ × 0.87′ |
| Distance | — |
| Separation | 1.03841° · 62.30′ |
| Catalog description | extremely, excessively faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, faint double a single star south following irregular north little (adv.); long (adj.) irregular north extremely, excessively |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amtx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=44.848265%20-38.889216&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 83. [AT2026amwh](https://www.wis-tns.org/object/2026amwh) near NGC1427

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1427 as this object's host. The 1.16110° (69.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T07:02:07Z · 5 days · 22.42 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.16110° · 69.67′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amwh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=55.835624%20-36.561228&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 84. [AT2026amxt](https://www.wis-tns.org/object/2026amxt) near NGC1269

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1269 as this object's host. The 1.79523° (107.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T11:24:00Z · 6 days · 20.31 L |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.79523° · 107.71′ |
| Catalog description | NGC 1291, also known as NGC 1269, is a ring galaxy with an unusual inner bar and outer ring structure located about 33 million light-years away in the constellation Eridanus. It was discovered by James Dunlop in 1826 and subsequently entered into the New General Catalogue as NGC 1291 by Johan Ludvig Emil Dreyer. John Herschel then observed the same object in 1836 and entered it into the catalog as NGC 1269 without realizing that it was a duplicate. This galaxy was cited as an example of a "transitional galaxy" by NASA's Galaxy Evolution Explorer team in 2007. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amxt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=48.776429%20-42.856373&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 85. [AT2026amyt](https://www.wis-tns.org/object/2026amyt) near NGC1964

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1964 as this object's host. The 1.64716° (98.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T11:59:15Z · 6 days · 19.99 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1964** · `NGC1964` |
| Catalog display name | NGC1964 |
| Type / constellation | Galaxy · Lepus |
| Catalog magnitude / angular size | 10.9 · 5.16′ × 2.33′ |
| Distance | — |
| Separation | 1.64716° · 98.83′ |
| Catalog description | NGC 1964 is a barred spiral galaxy in the constellation Lepus. The galaxy lies 65 million light years away from Earth, which means, given its apparent dimensions, that NGC 1964 is approximately 150,000 light years across. At its center lies a supermassive black hole, with estimated mass 2.5 × 107 M☉. The galaxy features two tightly wound inner spiral arms within a disk with high surface brightness and two outer, more open spiral arms that originate near the inner ring. The outer arms feature few small HII regions. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amyt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=81.816432%20-21.102571&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 86. [AT2026amzc](https://www.wis-tns.org/object/2026amzc) near IC 523

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 523 as this object's host. The 1.23802° (74.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T16:34:09Z · 4 days · 19.86 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 523** · `IC 523` |
| Catalog display name | NGC 4329 |
| Type / constellation | Galaxy · Cnc |
| Catalog magnitude / angular size | — · 0.86′ × 0.56′ |
| Distance | — |
| Separation | 1.23802° · 74.28′ |
| Catalog description | NGC 4329 is an elliptical galaxy located 144 million light-years away in the constellation Corvus. The galaxy was discovered by astronomer John Herschel on March 9, 1828. NGC 4329 is host a supermassive black hole with an estimated mass of 3.1×108 solar masses. NGC 4329 is a member of a group of 5 galaxies known as [T2015] nest 100478. NGC 4329 is the brightest member of this group and the group includes the galaxies IC 785, IC 786, MCG-02-32-006, and LEDA 170189. The redshift of NGC 4329 places it in the within the bounds of the Hydra-Centaurus supercluster. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 523 has the different designation NGC 4329 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amzc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=132.1844%209.720645&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 87. [AT2026anfi](https://www.wis-tns.org/object/2026anfi) near IC 1880

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1880 as this object's host. The 1.05828° (63.50′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T04:34:27Z · 4 days · 20.59 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1880** · `IC 1880` |
| Catalog display name | NGC 1198 |
| Type / constellation | Galaxy · Eri |
| Catalog magnitude / angular size | — · 1.85′ × 1.09′ |
| Distance | — |
| Separation | 1.05828° · 63.50′ |
| Catalog description | NGC 1198 is an elliptical galaxy in the constellation of Perseus. Its velocity with respect to the cosmic microwave background is 1419 ± 14 km/s, which corresponds to a Hubble distance of 20.92 ± 1.48 Mpc. It was discovered by French astronomer Édouard Stephan on 6 December 1880. This galaxy was also observed by the American astronomer Lewis Swift on 27 October 1888, and was later added to the Index Catalogue as IC 282. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1880 has the different designation NGC 1198 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anfi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=46.261917%20-8.733694&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 88. [AT2026angf](https://www.wis-tns.org/object/2026angf) near IC5152

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5152 as this object's host. The 1.63195° (97.92′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T10:36:23Z · 4 days · 20.06 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5152** · `IC5152` |
| Catalog display name | IC5152 |
| Type / constellation | Galaxy · Indus |
| Catalog magnitude / angular size | 10.7 · 5.13′ × 3.6′ |
| Distance | — |
| Separation | 1.63195° · 97.92′ |
| Catalog description | IC 5152 is an irregular galaxy 5.8 million light-years from Earth in the constellation Indus. It was discovered by DeLisle Stewart in 1908. It is an open question as to whether it is an outlying member of the Local Group. It is one of the easiest galaxies to resolve into stars, but there is a bright foreground star right in front of it that makes deep observations difficult. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026angf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=332.116595%20-49.946575&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 89. [AT2026anjw](https://www.wis-tns.org/object/2026anjw) near IC 1639

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1639 as this object's host. The 1.11905° (67.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T02:59:04Z · 1 days · 19.71 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1639** · `IC 1639` |
| Catalog display name | NGC5042 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 0.76′ × 0.7′ |
| Distance | — |
| Separation | 1.11905° · 67.14′ |
| Catalog description | NGC 5042 is an intermediate spiral galaxy in the constellation of Hydra. Its velocity with respect to the cosmic microwave background for is 1,697±22 km/s, which corresponds to a Hubble distance of 81.6 ± 5.8 Mly (25.03 ± 1.78 Mpc). However, 15 non redshift measurements give a much closer distance of 47.88 ± 2.37 Mly (14.680 ± 0.726 Mpc). It was discovered by British astronomer John Herschel on 25 March 1836. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1639 has the different designation NGC5042 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anjw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=17.160792%20-1.463833&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 90. [AT2026anjy](https://www.wis-tns.org/object/2026anjy) near IC48

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC48 as this object's host. The 1.48525° (89.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T03:36:28Z · 1 days · 19.59 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.48525° · 89.11′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) faint, small in angular size (var brightness?) |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anjy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=11.268333%20-6.748972&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 91. [AT2026ankh](https://www.wis-tns.org/object/2026ankh) near NGC1302

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1302 as this object's host. The 1.67808° (100.68′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T03:44:34Z · 0 days · 23.1 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1302** · `NGC1302` |
| Catalog display name | NGC1302 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 10.6 · 4.27′ × 3.9′ |
| Distance | 8,455 kpc |
| Separation | 1.67808° · 100.68′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ankh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=51.2392408%20-27.2911041&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 92. [AT2026ankz](https://www.wis-tns.org/object/2026ankz) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.07241° (64.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T03:45:55Z · 0 days · 21.74 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.07241° · 64.34′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ankz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.4819834%20-48.8878213&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 93. [AT2026anll](https://www.wis-tns.org/object/2026anll) near IC598

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC598 as this object's host. The 1.02821° (61.69′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T09:56:42Z · 5 days · 20.55 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC598** · `IC598` |
| Catalog display name | IC598 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 13.7 · 1.65′ × 0.41′ |
| Distance | — |
| Separation | 1.02821° · 61.69′ |
| Catalog description | very faint, very small in angular size, round, brighter middle, or in the middle, almost stellar, pointlike |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anll) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=151.9579752%2043.6381427&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 94. [AT2026anlm](https://www.wis-tns.org/object/2026anlm) near NGC3198

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3198 as this object's host. The 1.56181° (93.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T11:15:12Z · 3 days · 19.88 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3198** · `NGC3198` |
| Catalog display name | NGC3198 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 10.4 · 6.46′ × 1.84′ |
| Distance | — |
| Separation | 1.56181° · 93.71′ |
| Catalog description | NGC 3198, also known as Herschel 146 is a barred spiral galaxy in the constellation Ursa Major. It was discovered by German-British astronomer William Herschel on 15 January 1788. NGC 3198 is located in the Leo Spur, which is part of the Virgo Supercluster, and is approximately 47 million light years away. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anlm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=155.7087929%2044.0770818&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 95. [AT2026anlw](https://www.wis-tns.org/object/2026anlw) near NGC4030

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4030 as this object's host. The 1.69835° (101.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T12:27:25Z · 0 days · 19.9 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4030** · `NGC4030` |
| Catalog display name | NGC4030 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 10.5 · 3.78′ × 2.65′ |
| Distance | — |
| Separation | 1.69835° · 101.90′ |
| Catalog description | NGC 4030 is a grand design spiral galaxy located about 64 million light years away in the constellation Virgo. It is a member of the NGC 4030 Group of galaxies, which is a member of the Virgo II Groups, a series of galaxies and galaxy clusters strung out from the southern edge of the Virgo Supercluster. With an apparent visual magnitude of 10.6, it is visible with a small telescope as a 3 arc minute wide feature about 4.75° to the southeast of the star Beta Virginis. It is inclined by an angle of 47.1° to the line of sight from the Earth and is receding at a velocity of 1,465 km/s. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anlw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=181.6495595%20-0.4139498&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 96. [AT2026anma](https://www.wis-tns.org/object/2026anma) near SN 1994I

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify SN 1994I as this object's host. The 1.91785° (115.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T05:00:22Z · 0 days · 20.08 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.91785° · 115.07′ |
| Catalog description | SN 1994I is a Type Ic supernova discovered on April 2, 1994 in the Whirlpool Galaxy by amateur astronomers Tim Puckett and Jerry Armstrong of the Atlanta Astronomy Club. Type Ic supernova are a rare type of supernova that result from the explosion of a very massive star that has shed its outer layers of hydrogen and helium. The explosion results in a highly luminous burst of radiation that then dims over the course of weeks or months. SN 1994I was a relatively nearby supernova, and provided an important addition to the then small collection of known Type Ic supernova. Very early images were captured of SN 1994I, as two high school students in Oil City, Pennsylvania serendipitously took images of the Whirlpool Galaxy using the 30-inch telescope at Leuschner Observatory on March 31, 1994, which included SN 1994I just after it began to brighten. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anma) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=359.5990248%2034.7109228&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 97. [AT2026anmh](https://www.wis-tns.org/object/2026anmh) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.49964° (89.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:31:53Z · 6 days · 24.08 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.49964° · 89.98′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anmh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=60.692926%20-49.0714436&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 98. [AT2026alkq](https://www.wis-tns.org/object/2026alkq) near NGC1187

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1187 as this object's host. The 0.89452° (53.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T11:18:29Z · 16 days · 20.03 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4887....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4887....1O/abstract) |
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
| Separation | 0.89452° · 53.67′ |
| Catalog description | NGC 1187 is a barred spiral galaxy located about 60 million light-years away in the constellation of Eridanus. It was discovered on December 9, 1784 by the astronomer William Herschel. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alkq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=44.6873367%20-22.78905&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 99. [AT2026alvn](https://www.wis-tns.org/object/2026alvn) near NGC797

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC797 as this object's host. The 0.82636° (49.58′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T06:28:35Z · 28 days · 19.87 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4938....1C](https://ui.adsabs.harvard.edu/abs/2026TNSTR4938....1C/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC797** · `IC 700 NED01` |
| Catalog display name | NGC797 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | — · 0.2′ × 0.13′ |
| Distance | — |
| Separation | 0.82636° · 49.58′ |
| Catalog description | NGC 797 is a barred spiral galaxy in the constellation of Andromeda. Its velocity with respect to the cosmic microwave background is 5,414±17 km/s, which corresponds to a Hubble distance of 260.4 ± 18.3 Mly (79.85 ± 5.60 Mpc). However, three non-redshift measurements give a much farther mean distance of 369.64 ± 4.35 Mly (113.333 ± 1.333 Mpc). It was discovered by German-British astronomer William Herschel on 21 September 1786. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alvn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=171.469385%2020.8381538&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 100. [AT2026amrn](https://www.wis-tns.org/object/2026amrn) near NGC2859

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2859 as this object's host. The 0.79073° (47.44′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T10:17:23Z · 10 days · 19.92 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2859** · `NGC2859` |
| Catalog display name | NGC2859 |
| Type / constellation | Galaxy · Leo Minor |
| Catalog magnitude / angular size | 10.9 · 3.19′ × 2.78′ |
| Distance | — |
| Separation | 0.79073° · 47.44′ |
| Catalog description | NGC 2859 is a barred lenticular galaxy located some 83 million light years away in the constellation Leo Minor. The morphological classification is (R)SB(r)0+, where the S0+ notation indicates a well-defined physical structure that is lacking in visible spiral arms. It has a strong bar (B) of the "ansae" type, which means it grows brighter or wider toward the tips. A faint, secondary bar is positioned at nearly a right angle to the main bar. These features are surrounded by a weak inner ring (r) that appears diffuse. The outer region of the galaxy hosts a prominent, detached ring (R) that includes a series of blue-hued knots along the eastern side. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amrn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=140.1167158%2034.4750879&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 101. [AT2026amrt](https://www.wis-tns.org/object/2026amrt) near IC 1749

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1749 as this object's host. The 0.84007° (50.40′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T03:13:42Z · 10 days · 20.29 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.84007° · 50.40′ |
| Catalog description | NGC 1701, also known as the Trekkie Galaxy, is a large unbarred spiral galaxy located in the constellation Caelum. Its speed relative to the cosmic microwave background is 5,836 ± 24 km/s, which corresponds to a Hubble distance of 86.1 ± 6.0 Mpc. It was discovered by the British astronomer John Herschel in 1834. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1749 has the different designation NGC 1701 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amrt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=29.7045542%206.2178082&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 102. [AT2026amwm](https://www.wis-tns.org/object/2026amwm) near IC 3021

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 3021 as this object's host. The 0.45821° (27.49′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T12:51:35Z · 9 days · 20.14 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 3021** · `IC 3021` |
| Catalog display name | IC 2006 |
| Type / constellation | Galaxy · Vir |
| Catalog magnitude / angular size | — · 1.29′ × 0.81′ |
| Distance | — |
| Separation | 0.45821° · 27.49′ |
| Catalog description | IC 2006 is an elliptical galaxy in the constellation Eridanus. The galaxy was discovered on 3 October 1897 by the American astronomer Lewis A. Swift. It is estimated to be around 60 to 70 million light years away, in the Fornax Cluster. The galaxy is one of the smaller in the Fornax cluster, with a diameter of only 35 000 light-years. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 3021 has the different designation IC 2006 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amwm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=182.399953%2013.5019463&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 103. [AT2026amwu](https://www.wis-tns.org/object/2026amwu) near IC 1894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1894 as this object's host. The 0.79812° (47.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T05:59:42Z · 16 days · 20.16 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 0.79812° · 47.89′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1894 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amwu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=48.243484%2019.081885&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 104. [AT2026amxb](https://www.wis-tns.org/object/2026amxb) near NGC5204

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5204 as this object's host. The 0.68838° (41.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T12:16:37Z · 18 days · 19.51 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC5204** · `NGC5204` |
| Catalog display name | NGC5204 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 11.3 · 4.5′ × 2.82′ |
| Distance | — |
| Separation | 0.68838° · 41.30′ |
| Catalog description | NCG 5204 is a Magellanic spiral galaxy located about 14.5 million light-years away from Earth in the constellation of Ursa Major and is a member of the M101 Group of galaxies. It has a galaxy morphological classification of SA(s)m and is highly irregular, with only the barest indication of any spiral arm structure. The galaxy's most prominent feature is an extremely powerful X-ray source designated NGC 5204 X-1. This has resulted in the galaxy being the target of several studies due to the strength of the source and its relative proximity to Earth. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amxb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=202.8715661%2057.7770304&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 105. [AT2026amxi](https://www.wis-tns.org/object/2026amxi) near NGC797

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC797 as this object's host. The 0.89725° (53.84′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T10:17:21Z · 9 days · 19.97 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC797** · `IC 700 NED01` |
| Catalog display name | NGC797 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | — · 0.2′ × 0.13′ |
| Distance | — |
| Separation | 0.89725° · 53.84′ |
| Catalog description | NGC 797 is a barred spiral galaxy in the constellation of Andromeda. Its velocity with respect to the cosmic microwave background is 5,414±17 km/s, which corresponds to a Hubble distance of 260.4 ± 18.3 Mly (79.85 ± 5.60 Mpc). However, three non-redshift measurements give a much farther mean distance of 369.64 ± 4.35 Mly (113.333 ± 1.333 Mpc). It was discovered by German-British astronomer William Herschel on 21 September 1786. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amxi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=171.9455771%2019.7512452&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 106. [AT2026amxq](https://www.wis-tns.org/object/2026amxq) near NGC1433

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1433 as this object's host. The 0.98013° (58.81′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T12:32:20Z · 10 days · 20.52 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5105....1R](https://ui.adsabs.harvard.edu/abs/2026TNSTR5105....1R/abstract) |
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
| Separation | 0.98013° · 58.81′ |
| Catalog description | NGC 1433 is a barred spiral galaxy with a double ring structure located in the constellation of Horologium. It was discovered by James Dunlop on 28 September 1826, and lies a distance of 46 million light-years from Earth. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amxq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.845535%20-46.3518575&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 107. [AT2026amxw](https://www.wis-tns.org/object/2026amxw) near IC1898

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1898 as this object's host. The 0.87604° (52.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T12:04:25Z · 10 days · 20.44 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1898** · `IC1898` |
| Catalog display name | IC1898 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 13.6 · 3.66′ × 0.65′ |
| Distance | 20,100 kpc |
| Separation | 0.87604° · 52.56′ |
| Catalog description | nebula little (adv.); long (adj.) irregular north extremely, excessively at 60deg , suspected |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amxw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=48.524876%20-22.352648&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 108. [AT2026amzi](https://www.wis-tns.org/object/2026amzi) near IC 197

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 197 as this object's host. The 0.52583° (31.55′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T04:05:36Z · 8 days · 20.22 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.52583° · 31.55′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 197 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amzi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=31.0282991%202.2610603&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 109. [AT2026amzm](https://www.wis-tns.org/object/2026amzm) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 0.45391° (27.23′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T12:26:55Z · 9 days · 20.32 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2207 / IC 2163** · `IC 2775` |
| Catalog display name | NGC 2207 / IC 2163 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | — · 0.32′ × 0.25′ |
| Distance | 81 ly |
| Separation | 0.45391° · 27.23′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amzm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=170.987333%2012.185222&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 110. [AT2026anlt](https://www.wis-tns.org/object/2026anlt) near IC277

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC277 as this object's host. The 0.75315° (45.19′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:11:48Z · 9 days · 20.13 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC277** · `IC277` |
| Catalog display name | IC277 |
| Type / constellation | Galaxy · Cetus |
| Catalog magnitude / angular size | 13.8 · 1′ × 0.89′ |
| Distance | 49,400 kpc |
| Separation | 0.75315° · 45.19′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) bright, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, nucleus, or to a nucleus = 12.5 |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anlt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=44.557042%202.038611&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 111. [AT2026anmg](https://www.wis-tns.org/object/2026anmg) near NGC4414

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4414 as this object's host. The 0.93338° (56.00′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T06:28:15Z · 13 days · 19.71 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4414** · `NGC4414` |
| Catalog display name | NGC4414 |
| Type / constellation | Galaxy · Coma Berenices |
| Catalog magnitude / angular size | 10.2 · 1.95′ × 1.12′ |
| Distance | — |
| Separation | 0.93338° · 56.00′ |
| Catalog description | NGC 4414, also known as the Dusty Spiral Galaxy, is an unbarred spiral galaxy about 62 million light-years away in the constellation Coma Berenices. It was discovered by German-British astronomer William Herschel on 13 March 1785. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anmg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=187.703242%2031.193303&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 112. [SN2026aijt](https://www.wis-tns.org/object/2026aijt) near IC 673

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 673 as this object's host. The 0.58117° (34.87′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.088 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-03T12:53:54Z · 42 days · 19.16 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4480....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4480....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 673** · `IC 673` |
| Catalog display name | NGC673 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | — · 1.29′ × 0.59′ |
| Distance | — |
| Separation | 0.58117° · 34.87′ |
| Catalog description | NGC 673 is an intermediate spiral galaxy in the constellation of Aries. Its velocity with respect to the cosmic microwave background is 4894 ± 20 km/s, which corresponds to a Hubble distance of 235.4 ± 16.5 Mly (72.18 ± 5.06 Mpc). In addition, 31 non redshift measurements give a closer distance of 206.09 ± 5.54 Mly (63.187 ± 1.699 Mpc). The galaxy was discovered by German-British astronomer William Herschel on 4 September 1786. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 673 has the different designation NGC673 as its display name.

**Why it ranked:** confirmed high-interest transient class; older than 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aijt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=167.1827248%200.4571874&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 113. [SN2026akhj](https://www.wis-tns.org/object/2026akhj) near IC2328

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2328 as this object's host. The 1.00650° (60.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.080270448207812 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T03:36:43Z · 28 days · 19.63 wide |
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
| Subject | **IC2328** · `IC2328` |
| Catalog display name | IC2328 |
| Type / constellation | Nebula · Cancer |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.00650° · 60.39′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) bright, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, much / magnitude extended 65deg |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akhj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=124.8309665%2020.3441485&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 114. [SN2026alyg](https://www.wis-tns.org/object/2026alyg) near NGC3229

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3229 as this object's host. The 1.83185° (109.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.092 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T10:40:37Z · 10 days · 19.54 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4964....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4964....1S/abstract) |
| Classification references | [2026TNSCR5141....1J](https://ui.adsabs.harvard.edu/abs/2026TNSCR5141....1J/abstract) |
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
| Separation | 1.83185° · 109.91′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alyg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=156.4142742%201.8076082&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 115. [AT2026amsu](https://www.wis-tns.org/object/2026amsu) near Intergalactic Wanderer

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Intergalactic Wanderer as this object's host. The 0.92040° (55.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T02:27:17Z · 6 days · 19.6 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Intergalactic Wanderer** · `C25` |
| Catalog display name | Intergalactic Wanderer |
| Type / constellation | Globular cluster · Lynx |
| Catalog magnitude / angular size | 10.4 · 4.1′ × 4.1′ |
| Distance | 84.2 kpc |
| Separation | 0.92040° · 55.22′ |
| Catalog description | NGC 2419 is a globular cluster in the constellation Lynx. It was discovered by William Herschel on December 31, 1788. NGC 2419 is at a distance of about 300,000 light years from the Solar System and at the same distance from the Galactic Center. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amsu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=114.68605%2037.96781&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 116. [AT2026anlk](https://www.wis-tns.org/object/2026anlk) near IC656

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC656 as this object's host. The 0.83512° (50.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T04:29:40Z · 0 days · 20.32 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 0.83512° · 50.11′ |
| Catalog description | very small in angular size, cluster, neb? |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anlk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=163.195359%2016.994585&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 117. [AT2026alsl](https://www.wis-tns.org/object/2026alsl) near NGC7741

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7741 as this object's host. The 1.10874° (66.52′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T19:38:49Z · 16 days · 20.22 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4919....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4919....1O/abstract) |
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
| Separation | 1.10874° · 66.52′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alsl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=354.6532054%2025.5622088&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 118. [AT2026alvt](https://www.wis-tns.org/object/2026alvt) near NGC2090

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2090 as this object's host. The 1.30955° (78.57′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T13:44:49Z · 14 days · 20.12 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4934....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4934....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2090** · `NGC2090` |
| Catalog display name | NGC2090 |
| Type / constellation | Galaxy · Columba |
| Catalog magnitude / angular size | 10.9 · 4.47′ × 1.67′ |
| Distance | — |
| Separation | 1.30955° · 78.57′ |
| Catalog description | NGC 2090 is a spiral galaxy located in the constellation Columba. Its velocity with respect to the cosmic microwave background is 994 ± 5 km/s, which corresponds to a Hubble distance of 47.8 ± 3.4 Mly (14.65 ± 1.03 Mpc). However, 51 non-redshift measurements give a distance of 42.46 ± 0.64 Mly (13.018 ± 0.197 Mpc). It was discovered on 29 October 1826 by Scottish astronomer James Dunlop. NGC 2090 was studied to refine the Hubble constant to an accuracy within ±10%. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alvt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=86.1065075%20-33.0571663&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 119. [AT2026alwu](https://www.wis-tns.org/object/2026alwu) near IC676

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC676 as this object's host. The 1.86236° (111.74′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T05:16:31Z · 11 days · 19.53 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4956....1P](https://ui.adsabs.harvard.edu/abs/2026TNSTR4956....1P/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC676** · `IC676` |
| Catalog display name | IC676 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | 13.4 · 1.85′ × 1.31′ |
| Distance | 20,000 kpc |
| Separation | 1.86236° · 111.74′ |
| Catalog description | very faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, little (adv.); long (adj.) extended, between 2 distance, or distant stars (pl.) |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alwu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=166.76932%207.803139&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 120. [AT2026alyu](https://www.wis-tns.org/object/2026alyu) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.44369° (86.62′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T04:02:27Z · 10 days · 19.81 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4955....1P](https://ui.adsabs.harvard.edu/abs/2026TNSTR4955....1P/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2207 / IC 2163** · `IC 2404` |
| Catalog display name | NGC 2207 / IC 2163 |
| Type / constellation | Galaxy · Cnc |
| Catalog magnitude / angular size | — · 0.76′ × 0.55′ |
| Distance | 81 ly |
| Separation | 1.44369° · 86.62′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alyu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=131.533985%2028.1184475&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 121. [AT2026alza](https://www.wis-tns.org/object/2026alza) near IC625

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC625 as this object's host. The 1.41563° (84.94′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T17:31:56Z · 10 days · 19.62 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4953....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4953....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC625** · `IC625` |
| Catalog display name | IC625 |
| Type / constellation | Galaxy · Hydra |
| Catalog magnitude / angular size | 13.8 · 2.25′ × 0.53′ |
| Distance | 12,800 kpc |
| Separation | 1.41563° · 84.94′ |
| Catalog description | extremely, excessively faint, preceding (westward) / pretty (adv., before F. B. L, S) large, extended 110deg , diffused |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alza) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=161.32798%20-22.66056&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 122. [AT2026amfv](https://www.wis-tns.org/object/2026amfv) near IC983

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC983 as this object's host. The 1.62227° (97.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T13:25:51Z · 9 days · 19.73 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4982....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4982....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC983** · `IC983` |
| Catalog display name | IC983 |
| Type / constellation | Galaxy · Bootes |
| Catalog magnitude / angular size | 12 · 2.32′ × 2.01′ |
| Distance | — |
| Separation | 1.62227° · 97.34′ |
| Catalog description | extremely, excessively small in angular size, round, nucleus, or to a nucleus = 11m |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amfv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=212.6002225%2016.1135388&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 123. [AT2026amtb](https://www.wis-tns.org/object/2026amtb) near NGC908

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC908 as this object's host. The 1.33743° (80.25′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T11:18:29Z · 10 days · 20.3 L |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.33743° · 80.25′ |
| Catalog description | NGC 908 is an unbarred spiral galaxy in the constellation Cetus. It was discovered on 20 September 1786 by William Herschel. This galaxy is 56 million light years away from Earth. It is the main galaxy in the NGC 908 group, which also includes NGC 899, NGC 907, and IC 223. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amtb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.654148%20-22.567209&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 124. [AT2026amtr](https://www.wis-tns.org/object/2026amtr) near IC2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2163 as this object's host. The 1.20842° (72.51′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T16:58:27Z · 9 days · 20.31 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2163** · `IC2163` |
| Catalog display name | IC2163 |
| Type / constellation | Galaxy · Canis Major |
| Catalog magnitude / angular size | 11.1 · 3.37′ × 0.95′ |
| Distance | 21,100 kpc |
| Separation | 1.20842° · 72.51′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amtr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=94.646271%20-20.275233&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 125. [AT2026amvp](https://www.wis-tns.org/object/2026amvp) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.78429° (107.06′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:32:15Z · 14 days · 23.98 F106 |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC6340** · `NGC6340` |
| Catalog display name | NGC6340 |
| Type / constellation | Galaxy · Draco |
| Catalog magnitude / angular size | 11.1 · 3.04′ × 2.88′ |
| Distance | 18,900 kpc |
| Separation | 1.78429° · 107.06′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amvp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.039825%2073.055394&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 126. [AT2026amwf](https://www.wis-tns.org/object/2026amwf) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.71043° (102.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:20:38Z · 18 days · 23.31 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.71043° · 102.63′ |
| Catalog description | NGC 1425, also known as IC 1988, is a spiral galaxy around 71 million light-years away in the constellation Fornax. It was discovered by William Herschel on Oct 9, 1790, and it belongs to the Fornax cluster. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amwf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.991617%20-28.848731&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 127. [AT2026amwg](https://www.wis-tns.org/object/2026amwg) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 1.87372° (112.42′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T05:23:27Z · 16 days · 23.61 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.87372° · 112.42′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amwg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=51.916108%20-29.199764&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 128. [AT2026amwx](https://www.wis-tns.org/object/2026amwx) near NGC 7448

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 7448 as this object's host. The 1.68454° (101.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T02:15:52Z · 8 days · 19.88 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 7448** · `NGC 7448` |
| Catalog display name | NGC 7448 |
| Type / constellation | Galaxy · Peg |
| Catalog magnitude / angular size | 11.69 · 2.07′ × 0.81′ |
| Distance | — |
| Separation | 1.68454° · 101.07′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amwx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=343.7608438%2017.1605301&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 129. [AT2026amxf](https://www.wis-tns.org/object/2026amxf) near NGC3079

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3079 as this object's host. The 1.81489° (108.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T10:20:10Z · 10 days · 20.09 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.81489° · 108.89′ |
| Catalog description | NGC 3079 is a barred spiral galaxy about 50 million light-years away, and located in the constellation Ursa Major. The galaxy was discovered by German-British astronomer William Herschel on 1 April 1790. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amxf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=153.6937561%2055.5536096&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 130. [AT2026amxz](https://www.wis-tns.org/object/2026amxz) near NGC2986

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2986 as this object's host. The 1.64335° (98.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T15:42:29Z · 10 days · 20.26 L |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.64335° · 98.60′ |
| Catalog description | NGC 2986 is an elliptical galaxy in the constellation of Hydra. Its velocity with respect to the cosmic microwave background is 2,637±24 km/s, which corresponds to a Hubble distance of 126.8 ± 9.0 Mly (38.89 ± 2.75 Mpc). Additionally, 18 non-redshift measurements give a distance of 116.31 ± 8.30 Mly (35.661 ± 2.544 Mpc). It was discovered by German-British astronomer William Herschel on 10 March 1785. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amxz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=146.419094%20-19.668153&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 131. [AT2026amyb](https://www.wis-tns.org/object/2026amyb) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.80828° (108.50′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:54:06Z · 14 days · 23.78 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.80828° · 108.50′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amyb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.929079%20-49.369781&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 132. [AT2026amza](https://www.wis-tns.org/object/2026amza) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.11642° (66.99′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T10:49:55Z · 16 days · 20.25 L |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.11642° · 66.99′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amza) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=32.93638%20-7.91115&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 133. [AT2026amzk](https://www.wis-tns.org/object/2026amzk) near NGC4293

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4293 as this object's host. The 1.24182° (74.51′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T10:40:53Z · 9 days · 20.51 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4293** · `NGC4293` |
| Catalog display name | NGC4293 |
| Type / constellation | Galaxy · Coma Berenices |
| Catalog magnitude / angular size | 10.2 · 6.24′ × 3.72′ |
| Distance | 15,900 kpc |
| Separation | 1.24182° · 74.51′ |
| Catalog description | NGC 4293 is a lenticular galaxy in the northern constellation of Coma Berenices. It was discovered by English astronomer William Herschel on March 14, 1784, who described it as "large, extended, resolvable, 6 or 7′ long". This galaxy is positioned to the north-northwest of the star 11 Comae Berenices and is a member of the Virgo Cluster of galaxies. It is assumed to lie at the same distance as the Virgo Cluster itself: around 54 million light years away. The galaxy spans an apparent area of 5.3 × 3.1 arc minutes. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amzk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=185.1916608%2019.619973&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 134. [AT2026anfr](https://www.wis-tns.org/object/2026anfr) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.26250° (75.75′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:22:42Z · 18 days · 22.8 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.26250° · 75.75′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anfr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=60.2404%20-47.712764&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 135. [AT2026amts](https://www.wis-tns.org/object/2026amts) near IC2084

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2084 as this object's host. The 1.61819° (97.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T12:08:25Z · 7 days · 20.21 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2084** · `IC2084` |
| Catalog display name | IC2084 |
| Type / constellation | Nebula · Caelum |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.61819° · 97.09′ |
| Catalog description | faint, small in angular size, round, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amts) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=69.073708%20-46.833021&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 136. [AT2026amvs](https://www.wis-tns.org/object/2026amvs) near NGC1498

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1498 as this object's host. The 1.11651° (66.99′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T11:27:45Z · 6 days · 20.26 L |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.11651° · 66.99′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amvs) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=60.411735%20-10.951839&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 137. [AT2026anjo](https://www.wis-tns.org/object/2026anjo) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.82280° (109.37′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T07:37:33Z · 1 days · 23.01 u |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.82280° · 109.37′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anjo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=150.499058%201.389111&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 138. [AT2026anjx](https://www.wis-tns.org/object/2026anjx) near Melotte 3 (MEL3)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Melotte 3 (MEL3) as this object's host. The 1.45445° (87.27′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T03:32:51Z · 4 days · 19.65 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Melotte 3 (MEL3)** · `MEL3` |
| Catalog display name | Melotte 3 (MEL3) |
| Type / constellation | Globular cluster · Sculptor |
| Catalog magnitude / angular size | 8.1 · 9.6′ × 9.6′ |
| Distance | 8.8 kpc |
| Separation | 1.45445° · 87.27′ |
| Catalog description | NGC 288 is a globular cluster in the constellation Sculptor. Its visual appearance was described by John Dreyer in 1888. It is located about 1.8° southeast of the galaxy NGC 253, 37′ north-northeast of the South Galactic Pole, 15′ south-southeast of a 9th magnitude star, and encompassed by a half-circular chain of stars that opens on its southwest side. It can be observed through binoculars. It is not very concentrated and has a well resolved, large 3′ dense core that is surrounded by a much more diffuse and irregular 9′ diameter ring. Peripheral members extend farther outward towards the south and especially southwest. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anjx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=13.770667%20-25.230444&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 139. [AT2026ankf](https://www.wis-tns.org/object/2026ankf) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.08411° (65.05′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T03:28:23Z · 0 days · 22.49 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.08411° · 65.05′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ankf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.8326896%20-4.5800257&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 140. [AT2026ankj](https://www.wis-tns.org/object/2026ankj) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.24292° (74.58′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T03:28:23Z · 0 days · 22.83 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.24292° · 74.58′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ankj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.0671454%20-4.3100967&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 141. [AT2026ankk](https://www.wis-tns.org/object/2026ankk) near IC2069

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2069 as this object's host. The 1.88045° (112.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T03:46:33Z · 0 days · 22.52 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.88045° · 112.83′ |
| Catalog description | most extremely faint, small in angular size, round, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ankk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=65.3686925%20-46.485867&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 142. [AT2026anla](https://www.wis-tns.org/object/2026anla) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.07672° (64.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:13:33Z · 0 days · 22.61 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.07672° · 64.60′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anla) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=151.2761766%201.0319576&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 143. [AT2026anmb](https://www.wis-tns.org/object/2026anmb) near IC1538

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1538 as this object's host. The 1.61908° (97.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T05:01:00Z · 0 days · 19.81 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1538** · `IC1538` |
| Catalog display name | IC1538 |
| Type / constellation | Nebula · Andromeda |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.61908° · 97.14′ |
| Catalog description | extremely, excessively faint |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anmb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=2.998134%2030.9978372&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 144. [AT2026anmc](https://www.wis-tns.org/object/2026anmc) near NGC7526

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7526 as this object's host. The 1.56065° (93.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T06:01:35Z · 4 days · 20.43 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.56065° · 93.64′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anmc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=349.557228%20-10.3910044&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 145. [AT2026anmi](https://www.wis-tns.org/object/2026anmi) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.43547° (86.13′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T05:56:49Z · 0 days · 22.77 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.43547° · 86.13′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anmi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=150.7170171%201.0596183&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 146. [AT2026anmj](https://www.wis-tns.org/object/2026anmj) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.36506° (81.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:01:33Z · 0 days · 23.8 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.36506° · 81.90′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anmj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=150.9406702%201.1633614&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 147. [AT2026alsf](https://www.wis-tns.org/object/2026alsf) near IC1606

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1606 as this object's host. The 0.86860° (52.12′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T10:14:06Z · 16 days · 20.33 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4919....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4919....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1606** · `IC1606` |
| Catalog display name | IC1606 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.86860° · 52.12′ |
| Catalog description | extremely, excessively faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, nearly between a star of 7th magnitude preceding (westward) / pretty (adv., before F. B. L, S) and a star of 9th magnitude north following |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alsf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=15.2998089%20-12.7041189&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 148. [AT2026amfz](https://www.wis-tns.org/object/2026amfz) near NGC2973

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2973 as this object's host. The 0.65712° (39.43′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T16:56:06Z · 9 days · 20.13 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4971....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4971....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2973** · `NGC2973` |
| Catalog display name | NGC2973 |
| Type / constellation | Nebula · Antlia |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.65712° · 39.43′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amfz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=145.593375%20-30.6820475&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 149. [AT2026amga](https://www.wis-tns.org/object/2026amga) near Ghost of Jupiter

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Ghost of Jupiter as this object's host. The 0.72961° (43.78′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T16:30:44Z · 10 days · 20.02 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4971....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4971....1O/abstract) |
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
| Separation | 0.72961° · 43.78′ |
| Catalog description | NGC 3242 is a planetary nebula located in the constellation Hydra. NGC 3242 (also known as the Ghost of Jupiter, Eye Nebula or Caldwell 59) is a planetary nebula located  in the constellation Hydra. William Herschel discovered the nebula on February 7, 1785, and catalogued it as H IV.27. John Herschel observed it from the Cape of Good Hope, South Africa, in the 1830s, and numbered it as h 3248, and included it in the 1864 General Catalogue as GC 2102; this became NGC 3242 in J. L. E. Dreyer's New General Catalogue of 1888. This planetary nebula is most frequently called the Ghost of Jupiter, or Jupiter's Ghost due to its similar shape to the planet, but it is also sometimes referred to as the Eye Nebula. The nebula measures around two light years long from end to end, and contains a central white dwarf with an apparent magnitude of 11. The inner layers of the nebula were formed some 1,500 years ago. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amga) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=156.008278%20-19.3579282&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 150. [AT2026amia](https://www.wis-tns.org/object/2026amia) near IC5275

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5275 as this object's host. The 0.96100° (57.66′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T02:20:10Z · 18 days · 20.67 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5002....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR5002....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5275** · `IC5275` |
| Catalog display name | IC5275 |
| Type / constellation | Nebula · Pegasus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.96100° · 57.66′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) faint, very small in angular size, diffused |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amia) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=344.399337%2019.7908889&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 151. [AT2026amua](https://www.wis-tns.org/object/2026amua) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 0.86808° (52.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T03:36:45Z · 16 days · 24.08 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.86808° · 52.08′ |
| Catalog description | faint, small in angular size, considerably extended north-south, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amua) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=63.164958%20-49.133028&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 152. [AT2026anil](https://www.wis-tns.org/object/2026anil) near IC2997

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2997 as this object's host. The 0.90889° (54.53′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T13:06:48Z · 10 days · 20.02 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5176....1A](https://ui.adsabs.harvard.edu/abs/2026TNSTR5176....1A/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2997** · `IC2997` |
| Catalog display name | IC2997 |
| Type / constellation | Nebula · Coma Berenices |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.90889° · 54.53′ |
| Catalog description | extremely, excessively faint, a star of 12th magnitude south following 2'; = 4090? |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anil) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=182.1954824%2019.7212373&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 153. [AT2026ankp](https://www.wis-tns.org/object/2026ankp) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 0.96498° (57.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:22:48Z · 18 days · 22.18 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.96498° · 57.90′ |
| Catalog description | faint, small in angular size, considerably extended north-south, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ankp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=64.889301%20-48.004145&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 154. [AT2026anls](https://www.wis-tns.org/object/2026anls) near Goblet of Fire nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Goblet of Fire nebula as this object's host. The 0.86668° (52.00′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T03:06:58Z · 6 days · 20.26 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.86668° · 52.00′ |
| Catalog description | Constance Elaine Trimmer "Connie" Willis is an American science fiction and fantasy writer. She has won more major genre awards than any other writer, including eleven Hugo Awards and seven Nebula Awards. Most recently, she won the "Best Novel" Hugo and Nebula Awards for Blackout/All Clear (2010). She was inducted by the Science Fiction Hall of Fame in 2009 and the Science Fiction Writers of America named her its 28th SFWA Grand Master in 2011. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026anls) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=32.296875%2029.330111&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 155. [AT2026amrv](https://www.wis-tns.org/object/2026amrv) near Lynds Bright Nebula 639 (LBN639)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 639 (LBN639) as this object's host. The 1.53708° (92.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T13:23:39Z · 7 days · 20.1 Other |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5054....1Z](https://ui.adsabs.harvard.edu/abs/2026TNSTR5054....1Z/abstract) |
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
| Separation | 1.53708° · 92.22′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amrv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=18.0619723%2015.1959849&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 156. [AT2026amtq](https://www.wis-tns.org/object/2026amtq) near Sharpless 260 (SH2-260)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Sharpless 260 (SH2-260) as this object's host. The 1.65126° (99.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T13:01:32Z · 7 days · 20.06 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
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
| Separation | 1.65126° · 99.08′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amtq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=72.32029%206.489927&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 157. [AT2026amww](https://www.wis-tns.org/object/2026amww) near NGC1147

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1147 as this object's host. The 1.64827° (98.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:10:25Z · 9 days · 20.23 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1147** · `NGC1147` |
| Catalog display name | NGC1147 |
| Type / constellation | Nebula · Eridanus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.64827° · 98.90′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amww) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=44.3131105%20-7.555555&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 158. [AT2026amxg](https://www.wis-tns.org/object/2026amxg) near IC 2808

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 2808 as this object's host. The 1.60760° (96.46′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T12:53:38Z · 9 days · 19.98 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 2808** · `IC 2808` |
| Catalog display name | NGC 2808 |
| Type / constellation | Star · Leo |
| Catalog magnitude / angular size | — · 13.8′ × 13.8′ |
| Distance | — |
| Separation | 1.60760° · 96.46′ |
| Catalog description | NGC 2808 is a globular cluster in the constellation Carina. The cluster currently belongs to the Milky Way, although it was likely stolen from a dwarf galaxy that collided with the Milky Way. NGC 2808 is one of the Milky Way's most massive clusters, containing more than a million stars. It is estimated to be 12.5 billion years old. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 2808 has the different designation NGC 2808 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amxg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=171.9390771%207.6292363&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 159. [AT2026amyc](https://www.wis-tns.org/object/2026amyc) near NGC7565

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7565 as this object's host. The 1.96816° (118.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T12:25:55Z · 8 days · 20.35 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5115....1X](https://ui.adsabs.harvard.edu/abs/2026TNSTR5115....1X/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7565** · `NGC7565` |
| Catalog display name | NGC7565 |
| Type / constellation | Nebula · Pisces |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.96816° · 118.09′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amyc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=347.287042%20-0.872364&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 160. [AT2026amye](https://www.wis-tns.org/object/2026amye) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 1.08180° (64.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:22:48Z · 18 days · 23.31 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.08180° · 64.91′ |
| Catalog description | faint, small in angular size, considerably extended north-south, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amye) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=62.821479%20-49.095258&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 161. [AT2026anfj](https://www.wis-tns.org/object/2026anfj) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.32850° (79.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T06:21:36Z · 9 days · 22.71 u |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.32850° · 79.71′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anfj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=151.381179%201.342214&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 162. [AT2026anfq](https://www.wis-tns.org/object/2026anfq) near Eight Burst Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Eight Burst Nebula as this object's host. The 1.92323° (115.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T17:12:01Z · 9 days · 20 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Eight Burst Nebula** · `C74` |
| Catalog display name | Eight Burst Nebula |
| Type / constellation | Planetary nebula · Vela |
| Catalog magnitude / angular size | 8.2 · 0.8′ × 0.8′ |
| Distance | 0.67 kpc |
| Separation | 1.92323° · 115.39′ |
| Catalog description | NGC 3132 is a bright and extensively studied planetary nebula in the constellation Vela. Its distance from Earth is estimated at 613 pc or 2,000 light-years. From Earth, it appears to have a strongly elliptical shape. Three-dimensional modeling of the nebula has found that NGC 3132 is a bipolar nebula, with its major axis inclined about twenty degrees from the line of sight. The central low-density cavity is surrounded by multiple ring-like structures. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anfq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=154.22819%20-40.855331&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 163. [AT2026ankc](https://www.wis-tns.org/object/2026ankc) near Spiral Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Spiral Cluster as this object's host. The 1.64734° (98.84′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:26:13Z · 9 days · 20.24 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Spiral Cluster** · `NGC1039` |
| Catalog display name | Spiral Cluster |
| Type / constellation | Open cluster · Perseus |
| Catalog magnitude / angular size | 5.2 · 22.5′ × 22.5′ |
| Distance | 0.499 kpc |
| Separation | 1.64734° · 98.84′ |
| Catalog description | Messier 34 is a large and relatively near open cluster in Perseus. It was probably discovered by Giovanni Batista Hodierna before 1654 and included by Charles Messier in his catalog of comet-like objects in 1764. Messier described it as, "A cluster of small stars a little below the parallel of γ (Andromedae). In an ordinary telescope of 3 feet one can distinguish the stars." |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ankc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=42.7035011%2043.1725084&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 164. [AT2026anlf](https://www.wis-tns.org/object/2026anlf) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.68574° (101.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:22:22Z · 9 days · 24.51 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.68574° · 101.14′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anlf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.0189%20-27.106878&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 165. [AT2026anlo](https://www.wis-tns.org/object/2026anlo) near Collinder 120 (CR120)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 120 (CR120) as this object's host. The 1.91812° (115.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T12:19:08Z · 9 days · 20.69 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Collinder 120 (CR120)** · `CR120` |
| Catalog display name | Collinder 120 (CR120) |
| Type / constellation | Open cluster · Gemini |
| Catalog magnitude / angular size | 10 · 4.8′ × 4.8′ |
| Distance | 4.4 kpc |
| Separation | 1.91812° · 115.09′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anlo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=102.2367975%2016.7820961&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 166. [AT2026amyi](https://www.wis-tns.org/object/2026amyi) near Lynds Bright Nebula 919 (LBN919)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 34/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 919 (LBN919) as this object's host. The 0.99973° (59.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T12:39:46Z · 9 days · 20.25 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 919 (LBN919)** · `LBN919` |
| Catalog display name | Lynds Bright Nebula 919 (LBN919) |
| Type / constellation | HII · Orion |
| Catalog magnitude / angular size | — · 50′ × 15′ |
| Distance | — |
| Separation | 0.99973° · 59.98′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026amyi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=79.90842%20-0.779566&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 167. [AT2026amro](https://www.wis-tns.org/object/2026amro) near Lynds Bright Nebula 1069 (LBN1069)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 1069 (LBN1069) as this object's host. The 1.53288° (91.97′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T13:12:14Z · 10 days · 20.26 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.53288° · 91.97′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amro) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=146.1762453%20-6.1322344&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 168. [AT2026amtg](https://www.wis-tns.org/object/2026amtg) near Lynds Bright Nebula 1087 (LBN1087)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 1087 (LBN1087) as this object's host. The 1.32112° (79.27′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T16:32:07Z · 9 days · 19.69 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 1087 (LBN1087)** · `LBN1087` |
| Catalog display name | Lynds Bright Nebula 1087 (LBN1087) |
| Type / constellation | HII · Pyxis |
| Catalog magnitude / angular size | — · 75′ × 30′ |
| Distance | — |
| Separation | 1.32112° · 79.27′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amtg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=139.734947%20-29.824962&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 169. [AT2026amvn](https://www.wis-tns.org/object/2026amvn) near Barnard 5 (B5)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Barnard 5 (B5) as this object's host. The 1.51897° (91.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T04:16:58Z · 9 days · 19.95 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Barnard 5 (B5)** · `B5` |
| Catalog display name | Barnard 5 (B5) |
| Type / constellation | Dark nebula · Perseus |
| Catalog magnitude / angular size | — · 60′ × 60′ |
| Distance | — |
| Separation | 1.51897° · 91.14′ |
| Catalog description | Indefinite; elongated NE and SW; Eta Persei (BD +32 667, mag 5.8) near NE side |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amvn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=55.7652362%2034.161362&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 170. [AT2026amys](https://www.wis-tns.org/object/2026amys) near Lynds Bright Nebula 945 (LBN945)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 945 (LBN945) as this object's host. The 1.38481° (83.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T12:50:25Z · 10 days · 20.44 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 945 (LBN945)** · `LBN945` |
| Catalog display name | Lynds Bright Nebula 945 (LBN945) |
| Type / constellation | HII · Orion |
| Catalog magnitude / angular size | — · 90′ × 60′ |
| Distance | — |
| Separation | 1.38481° · 83.09′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amys) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=77.505281%20-5.550852&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 171. [AT2026amyu](https://www.wis-tns.org/object/2026amyu) near Lynds Bright Nebula 464 (LBN464)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 464 (LBN464) as this object's host. The 1.43326° (86.00′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T19:34:20Z · 27 days · 19.93 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 464 (LBN464)** · `LBN464` |
| Catalog display name | Lynds Bright Nebula 464 (LBN464) |
| Type / constellation | HII · Draco |
| Catalog magnitude / angular size | — · 70′ × 15′ |
| Distance | — |
| Separation | 1.43326° · 86.00′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amyu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=294.450065%2068.632214&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 172. [AT2026angd](https://www.wis-tns.org/object/2026angd) near Lynds Bright Nebula 397 (LBN397)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 397 (LBN397) as this object's host. The 1.84534° (110.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T07:22:37Z · 11 days · 19.64 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 397 (LBN397)** · `LBN397` |
| Catalog display name | Lynds Bright Nebula 397 (LBN397) |
| Type / constellation | HII · Cygnus |
| Catalog magnitude / angular size | — · 2′ × 2′ |
| Distance | — |
| Separation | 1.84534° · 110.72′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026angd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=326.4900833%2038.753035&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 173. [AT2026anke](https://www.wis-tns.org/object/2026anke) near Lynds Bright Nebula 525 (LBN525)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 525 (LBN525) as this object's host. The 1.30927° (78.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T02:05:39Z · 8 days · 20.21 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 525 (LBN525)** · `LBN525` |
| Catalog display name | Lynds Bright Nebula 525 (LBN525) |
| Type / constellation | HII · Pegasus |
| Catalog magnitude / angular size | — · 30′ × 18′ |
| Distance | — |
| Separation | 1.30927° · 78.56′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026anke) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=3.0458622%2021.9762552&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 174. [TDE2026ainl](https://www.wis-tns.org/object/2026ainl) near IC 2973

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 23/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 2973 as this object's host. The 1.85833° (111.50′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | TDE-H-He |
| Redshift | 0.14 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-03T11:46:04Z · 42 days · 19.67 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4498....1P](https://ui.adsabs.harvard.edu/abs/2026TNSTR4498....1P/abstract) |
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
| Separation | 1.85833° · 111.50′ |
| Catalog description | NGC 623 is a large elliptical galaxy located in the Sculptor constellation at a distance of about 400 million light-years away from the Milky Way. It was discovered by British astronomer John Herschel on 30 November 1837. NGC 623 is a large elliptical galaxy located in the Sculptor constellation at a distance of about 400 million light-years away from the Milky Way. It was discovered by British astronomer John Herschel on 30 November 1837. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 2973 has the different designation NGC 623 as its display name.

**Why it ranked:** confirmed high-interest transient class; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ainl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=177.9516113%2031.5576422&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 175. [AT2026ankr](https://www.wis-tns.org/object/2026ankr) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 18/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 0.10496° (6.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-08T07:50:04Z · 37 days · 24.05 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.10496° · 6.30′ |
| Catalog description | faint, small in angular size, considerably extended north-south, suspected |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤0.25°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ankr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=64.608035%20-48.908906&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 176. [AT2026aitm](https://www.wis-tns.org/object/2026aitm) near NGC3675

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3675 as this object's host. The 0.94771° (56.86′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-04T11:18:04Z · 41 days · 19.81 g |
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
| Subject | **NGC3675** · `NGC3675` |
| Catalog display name | NGC3675 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 10.1 · 5.9′ × 3.27′ |
| Distance | — |
| Separation | 0.94771° · 56.86′ |
| Catalog description | NGC 3675 is a spiral galaxy located in the constellation Ursa Major. It is located at a distance of about 50 million light years from Earth, which, given its apparent dimensions, means that NGC 3675 is about 100,000 light years across. It was discovered by German-British astronomer William Herschel on 14 January 1788. NGC 3675 belongs to the Ursa Major Cluster, part of the Virgo Supercluster. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aitm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=171.501649%2042.6384911&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 177. [AT2026amqv](https://www.wis-tns.org/object/2026amqv) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.96680° (58.01′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-11T17:20:46Z · 65 days · 23.61 F062 |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5029....1L](https://ui.adsabs.harvard.edu/abs/2026TNSTR5029....1L/abstract) |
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
| Separation | 0.96680° · 58.01′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amqv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.50544%20-49.397472&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 178. [AT2026amsh](https://www.wis-tns.org/object/2026amsh) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.28728° (17.24′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-08T08:16:57Z · 37 days · 23.65 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.28728° · 17.24′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amsh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=56.895729%20-48.721384&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 179. [AT2026amta](https://www.wis-tns.org/object/2026amta) near NGC1187

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1187 as this object's host. The 0.78362° (47.02′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-02T13:50:58Z · 43 days · 20.11 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5050....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR5050....1O/abstract) |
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
| Separation | 0.78362° · 47.02′ |
| Catalog description | NGC 1187 is a barred spiral galaxy located about 60 million light-years away in the constellation of Eridanus. It was discovered on December 9, 1784 by the astronomer William Herschel. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amta) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=45.704035%20-22.0849&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 180. [AT2026amtf](https://www.wis-tns.org/object/2026amtf) near ESO 444-46

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify ESO 444-46 as this object's host. The 0.53447° (32.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-26T22:10:15Z · 50 days · 22.69 F062 |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **ESO 444-46** · `IC 1940` |
| Catalog display name | ESO 444-46 |
| Type / constellation | Galaxy · Hor |
| Catalog magnitude / angular size | — · 0.96′ × 0.87′ |
| Distance | — |
| Separation | 0.53447° · 32.07′ |
| Catalog description | ESO 444-46 is a class E4 supergiant elliptical galaxy; the dominant and brightest member of the Abell 3558 galaxy cluster around 200.8 megaparsecs away in the constellation Centaurus. It lies within the core of the massive Shapley Supercluster, one of the closest neighboring superclusters. It is one of the largest galaxies in the local universe, and possibly contains one of the most massive black holes known. The black hole's mass is very uncertain, with estimates ranging from as low as 501 million M☉, to as high as 77.6 billion M☉. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amtf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.537445%20-52.521848&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 181. [AT2026amup](https://www.wis-tns.org/object/2026amup) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 0.33405° (20.04′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-21T08:39:23Z · 85 days · 22.2 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.33405° · 20.04′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amup) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.2757914%20-30.7798346&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 182. [AT2026anks](https://www.wis-tns.org/object/2026anks) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.64912° (38.95′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T04:38:31Z · 40 days · 23.48 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.64912° · 38.95′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anks) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.058947%20-49.258528&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 183. [SN2026aiop](https://www.wis-tns.org/object/2026aiop) near Lynds Bright Nebula 773 (LBN773)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 12/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 773 (LBN773) as this object's host. The 0.84763° (50.86′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.062 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T07:58:48Z · 40 days · 20.23 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4513....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4513....1S/abstract) |
| Classification references | [2026TNSCR4698....1F](https://ui.adsabs.harvard.edu/abs/2026TNSCR4698....1F/abstract) |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 773 (LBN773)** · `LBN773` |
| Catalog display name | Lynds Bright Nebula 773 (LBN773) |
| Type / constellation | HII · Taurus |
| Catalog magnitude / angular size | — · 150′ × 120′ |
| Distance | — |
| Separation | 0.84763° · 50.86′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; older than 30 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026aiop) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=56.4124598%2022.7493932&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 184. [AT2026amtw](https://www.wis-tns.org/object/2026amtw) near NGC1617

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1617 as this object's host. The 1.77128° (106.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T14:45:59Z · 44 days · 20.02 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5050....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR5050....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1617** · `NGC1617` |
| Catalog display name | NGC1617 |
| Type / constellation | Galaxy · Dorado |
| Catalog magnitude / angular size | 10.4 · 5.24′ × 2.5′ |
| Distance | 13,400 kpc |
| Separation | 1.77128° · 106.28′ |
| Catalog description | NGC 1617 is a spiral galaxy in the constellation Dorado. The galaxy lies about 45 million light years away from Earth, which means, given its apparent dimensions, that NGC 1617 is approximately 70,000 light years across. It was discovered by James Dunlop on November 5, 1826. It is a member of the Dorado Group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amtw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=70.5033%20-55.571483&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 185. [AT2026amuj](https://www.wis-tns.org/object/2026amuj) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.63374° (98.02′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-21T08:37:37Z · 85 days · 21.42 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.63374° · 98.02′ |
| Catalog description | NGC 1425, also known as IC 1988, is a spiral galaxy around 71 million light-years away in the constellation Fornax. It was discovered by William Herschel on Oct 9, 1790, and it belongs to the Fornax cluster. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amuj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.110534%20-28.8423415&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 186. [AT2026amun](https://www.wis-tns.org/object/2026amun) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 1.38405° (83.04′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-31T04:09:25Z · 45 days · 22.71 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.38405° · 83.04′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amun) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=51.6758499%20-29.7285397&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 187. [AT2026amvk](https://www.wis-tns.org/object/2026amvk) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.53282° (91.97′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:15:38Z · 46 days · 22.65 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.53282° · 91.97′ |
| Catalog description | NGC 1425, also known as IC 1988, is a spiral galaxy around 71 million light-years away in the constellation Fornax. It was discovered by William Herschel on Oct 9, 1790, and it belongs to the Fornax cluster. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amvk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.801129%20-29.656139&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 188. [AT2026amwe](https://www.wis-tns.org/object/2026amwe) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.96172° (117.70′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-29T13:16:00Z · 47 days · 26.58 F158 |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC6340** · `NGC6340` |
| Catalog display name | NGC6340 |
| Type / constellation | Galaxy · Draco |
| Catalog magnitude / angular size | 11.1 · 3.04′ × 2.88′ |
| Distance | 18,900 kpc |
| Separation | 1.96172° · 117.70′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amwe) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.448993%2073.226181&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 189. [AT2026anfs](https://www.wis-tns.org/object/2026anfs) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.23633° (74.18′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-31T04:26:35Z · 45 days · 23.15 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.23633° · 74.18′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anfs) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.08365%20-49.217689&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 190. [AT2026anft](https://www.wis-tns.org/object/2026anft) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.47571° (88.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-08T07:50:03Z · 37 days · 23.37 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.47571° · 88.54′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anft) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.447833%20-48.501044&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 191. [AT2026anko](https://www.wis-tns.org/object/2026anko) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.91481° (114.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-14T06:24:54Z · 31 days · 22.72 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.91481° · 114.89′ |
| Catalog description | NGC 1425, also known as IC 1988, is a spiral galaxy around 71 million light-years away in the constellation Fornax. It was discovered by William Herschel on Oct 9, 1790, and it belongs to the Fornax cluster. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anko) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.566493%20-29.058207&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 192. [AT2026ankt](https://www.wis-tns.org/object/2026ankt) near NGC1398

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1398 as this object's host. The 1.53317° (91.99′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T05:45:40Z · 36 days · 23.3 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.53317° · 91.99′ |
| Catalog description | NGC 1398 is an isolated barred spiral galaxy exhibiting a double ring structure. It is located 65 million light years from the Earth, in the constellation of Fornax. The galaxy, with a diameter of approximately 292,000 light years, is bigger than the Milky Way. Over 100 billion stars are in the galaxy. The discovery credit for NGC 1398 is often given to Friedrich Winnecke of Karlsruhe, Germany, who observed it on 17 December 1868, while he was searching for comets. German astronomer Wilhelm Tempel had first observed it on 9 October 1861, but he did not publish his observation until 1882. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ankt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.380833%20-27.841568&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 193. [AT2026anku](https://www.wis-tns.org/object/2026anku) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.64067° (98.44′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-11T05:39:18Z · 34 days · 23.8 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.64067° · 98.44′ |
| Catalog description | NGC 1425, also known as IC 1988, is a spiral galaxy around 71 million light-years away in the constellation Fornax. It was discovered by William Herschel on Oct 9, 1790, and it belongs to the Fornax cluster. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anku) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.317475%20-28.650843&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 194. [SN2026acjc](https://www.wis-tns.org/object/2026acjc) near Lynds Dark Nebula 1648 (LDN1648)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Dark Nebula 1648 (LDN1648) as this object's host. The 1.97714° (118.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ib |
| Redshift | 0.023 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-19T18:54:31Z · 87 days · 19.85 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR3788....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR3788....1O/abstract) |
| Classification references | [2026TNSCR4119....1S](https://ui.adsabs.harvard.edu/abs/2026TNSCR4119....1S/abstract) |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Dark Nebula 1648 (LDN1648)** · `LDN1648` |
| Catalog display name | Lynds Dark Nebula 1648 (LDN1648) |
| Type / constellation | Dark nebula · Orion |
| Catalog magnitude / angular size | — · 92.09′ × 92.09′ |
| Distance | — |
| Separation | 1.97714° · 118.63′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; older than 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026acjc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=88.0427969%20-11.1266929&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 195. [AT2026aiog](https://www.wis-tns.org/object/2026aiog) near Cleopatra's eye

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Cleopatra's eye as this object's host. The 0.80689° (48.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-03T07:14:48Z · 42 days · 20.42 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4514....1H](https://ui.adsabs.harvard.edu/abs/2026TNSTR4514....1H/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Cleopatra's eye** · `NGC 1535` |
| Catalog display name | Cleopatra's eye |
| Type / constellation | Planetary nebula · Eri |
| Catalog magnitude / angular size | — · 0.33′ × 0.28′ |
| Distance | — |
| Separation | 0.80689° · 48.41′ |
| Catalog description | NGC 1535, also known as Cleopatra's Eye, is a planetary nebula in the constellation of Eridanus, discovered by William Herschel on February 1, 1785. It is very similar to the Eskimo Nebula in both color and structure but the central star can be quite difficult to observe visually. The object is included in the Astronomical League's Herschel 400 Observing Program. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aiog) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=63.8584391%20-11.9769033&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 196. [AT2026anjt](https://www.wis-tns.org/object/2026anjt) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 0.61193° (36.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:23:14Z · 46 days · 23.25 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.61193° · 36.72′ |
| Catalog description | faint, small in angular size, considerably extended north-south, suspected |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anjt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=64.264061%20-48.324647&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 197. [AT2026anky](https://www.wis-tns.org/object/2026anky) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 0.86958° (52.17′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:23:14Z · 46 days · 23.71 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.86958° · 52.17′ |
| Catalog description | faint, small in angular size, considerably extended north-south, suspected |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anky) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=63.127875%20-48.971497&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 198. [AT2026amsm](https://www.wis-tns.org/object/2026amsm) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.53895° (92.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:13:02Z · 46 days · 22.2 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.53895° · 92.34′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amsm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=36.77465%20-4.823728&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 199. [AT2026amsn](https://www.wis-tns.org/object/2026amsn) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.17103° (70.26′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:13:02Z · 46 days · 22.65 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.17103° · 70.26′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amsn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.868904%20-4.461367&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 200. [AT2026amzg](https://www.wis-tns.org/object/2026amzg) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.91959° (115.18′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-10T00:00:00Z · 66 days · 27.24 F200W |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.91959° · 115.18′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amzg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.130125%20-27.780947&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 201. [AT2026ankq](https://www.wis-tns.org/object/2026ankq) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 1.08521° (65.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-31T04:26:39Z · 45 days · 22.86 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.08521° · 65.11′ |
| Catalog description | faint, small in angular size, considerably extended north-south, suspected |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ankq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=64.671231%20-47.848896&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 202. [AT2026ankw](https://www.wis-tns.org/object/2026ankw) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.62890° (97.73′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T05:46:20Z · 36 days · 22.75 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.62890° · 97.73′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ankw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.638085%20-27.38637&fov=0.5&survey=P%2FDSS2%2Fcolor)

## Policy notes

- Discovery magnitude is not a current magnitude; candidates may have faded.
- Confirmed high-interest classifications, age ≤30 days, discovery magnitude ≤18.5, separation ≤0.25°, nearby galaxies, and recognizable catalog subjects raise the score.
- The 18.5–19.5 magnitude band remains lower-priority watch material.
- Known CVs, variable stars, AGN/QSOs, asteroids/minor planets, and artifacts are rejected.
- Candidates outside AstroGuide's catalog fields are not necessarily uninteresting; they are outside this deliberately scoped queue.
