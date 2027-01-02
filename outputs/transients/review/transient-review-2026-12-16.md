# TNS transient opportunity review — 2026-12-16

> Review queue only. Nothing in this report is published as app-facing metadata or a notification.

AstroGuide catalog proximity is a smart-scope relevance filter. A **near-field match** is angular proximity only; it is not a host or physical association unless TNS explicitly supplies matching host evidence.

**Review evidence hash:** `b7d660d5023c4b75`. This dated queue remains immutable evidence and keeps `reviewDecision` pending. Curated status lives in `transient-review-decisions-v1.json`; changed evidence resets an existing decision to pending. The generated runtime package includes only still-active approved decisions, so merging a synchronized review PR publishes that approved set through dynamic metadata.

## Summary

- 224 review opportunities: 12 urgent, 212 watch, 0 expired
- Recommendations: 9 approve, 215 hold, 0 reject
- 224 eligible opportunities retained; requested summary limit: all (no candidate truncation)
- 571 staged rows collapsed to 538 unique TNS objects (33 duplicate/change rows)
- 2 known contaminants rejected before cross-match

## Review queue

| Priority | Candidate | Type | Age | Disc. mag | AstroGuide subject | Separation | Relationship | Score | Action |
|---|---|---|---:|---:|---|---:|---|---:|---|
| urgent | [SN2026alzj](https://www.wis-tns.org/object/2026alzj) | SN Ia | 11 | 14.7 | IC3253 (Galaxy) | 1.95025° | near-field match | 100 | approve |
| urgent | [AT2026anfz](https://www.wis-tns.org/object/2026anfz) | transient_candidate | 3 | 18.27 | Great Nebula in Andromeda (Galaxy) | 0.01389° | near-field match | 100 | approve |
| urgent | [AT2026amvi](https://www.wis-tns.org/object/2026amvi) | transient_candidate | 8 | 14.7 | IC 1857 (Galaxy) | 1.23464° | near-field match | 85 | hold |
| urgent | [AT2026amzo](https://www.wis-tns.org/object/2026amzo) | transient_candidate | 5 | 17.41 | IC4280 (Galaxy) | 1.38479° | near-field match | 83 | approve |
| urgent | [AT2026amzp](https://www.wis-tns.org/object/2026amzp) | transient_candidate | 5 | 18.05 | IC 4248 (Galaxy) | 1.10623° | near-field match | 83 | hold |
| urgent | [AT2026amzs](https://www.wis-tns.org/object/2026amzs) | transient_candidate | 5 | 18.45 | NGC5068 (Galaxy) | 1.18983° | near-field match | 83 | approve |
| urgent | [AT2026anfu](https://www.wis-tns.org/object/2026anfu) | transient_candidate | 3 | 18.01 | IC1864 (Galaxy) | 1.47874° | near-field match | 83 | approve |
| urgent | [AT2026anlr](https://www.wis-tns.org/object/2026anlr) | transient_candidate | 6 | 18.25 | IC 855 (Galaxy) | 1.29807° | near-field match | 83 | hold |
| urgent | [AT2026anmz](https://www.wis-tns.org/object/2026anmz) | transient_candidate | 1 | 18.49 | IC4180 (Galaxy) | 1.89849° | near-field match | 83 | approve |
| urgent | [AT2026annd](https://www.wis-tns.org/object/2026annd) | transient_candidate | 5 | 18.35 | NGC5018 (Galaxy) | 1.51517° | near-field match | 83 | approve |
| urgent | [AT2026amiz](https://www.wis-tns.org/object/2026amiz) | transient_candidate | 12 | 18.47 | IC5332 (Galaxy) | 1.66321° | near-field match | 75 | approve |
| urgent | [AT2026amjc](https://www.wis-tns.org/object/2026amjc) | transient_candidate | 10 | 18.27 | NGC6892 (Nebula) | 0.72659° | near-field match | 72 | approve |
| watch | [SN2026amtm](https://www.wis-tns.org/object/2026amtm) | SN Ia | 7 | 19.26 | IC240 (Nebula) | 0.24612° | near-field match | 98 | hold |
| watch | [SN2026alxc](https://www.wis-tns.org/object/2026alxc) | SN Ia-91bg-like | 12 | 19.44 | NGC3898 (Galaxy) | 0.84646° | near-field match | 87 | hold |
| watch | [AT2026amhs](https://www.wis-tns.org/object/2026amhs) | transient_candidate | 10 | 18.98 | IC2627 (Galaxy) | 0.02358° | near-field match | 85 | hold |
| watch | [SN2026alri](https://www.wis-tns.org/object/2026alri) | SN Ia | 14 | 19.48 | Lynds Bright Nebula 964 (LBN964) (HII) | 0.13890° | near-field match | 82 | hold |
| watch | [SN2026algc](https://www.wis-tns.org/object/2026algc) | SN Ia | 16 | 18.93 | SN 1994I (Galaxy) | 1.58027° | near-field match | 80 | hold |
| watch | [AT2026anep](https://www.wis-tns.org/object/2026anep) | transient_candidate | 4 | 19.29 | IC 3075 (Galaxy) | 0.52714° | near-field match | 80 | hold |
| watch | [AT2026anna](https://www.wis-tns.org/object/2026anna) | transient_candidate | 1 | 18.68 | IC 4243 (Galaxy) | 0.96144° | near-field match | 80 | hold |
| watch | [AT2026annb](https://www.wis-tns.org/object/2026annb) | transient_candidate | 1 | 19.35 | IC 173 (Galaxy) | 0.34176° | near-field match | 80 | hold |
| watch | [AT2026anop](https://www.wis-tns.org/object/2026anop) | transient_candidate | 1 | 18.89 | IC 4168 (Galaxy) | 0.54215° | near-field match | 80 | hold |
| watch | [AT2026anor](https://www.wis-tns.org/object/2026anor) | transient_candidate | 1 | 19.12 | NGC1385 (Galaxy) | 0.48922° | near-field match | 80 | hold |
| watch | [AT2026anqk](https://www.wis-tns.org/object/2026anqk) | transient_candidate | 4 | 19.05 | NGC3718 (Galaxy) | 0.83471° | near-field match | 80 | hold |
| watch | [SN2026amwc](https://www.wis-tns.org/object/2026amwc) | SN II | 6 | 19.05 | NGC4982 (Nebula) | 1.47424° | near-field match | 78 | hold |
| watch | [AT2026amwa](https://www.wis-tns.org/object/2026amwa) | transient_candidate | 7 | 18.83 | IC5362 (Galaxy) | 1.03656° | near-field match | 73 | hold |
| watch | [AT2026amwr](https://www.wis-tns.org/object/2026amwr) | transient_candidate | 6 | 19.49 | IC 659 (Galaxy) | 1.77992° | near-field match | 73 | hold |
| watch | [AT2026amxx](https://www.wis-tns.org/object/2026amxx) | transient_candidate | 6 | 19.43 | NGC3621 (Galaxy) | 1.04984° | near-field match | 73 | hold |
| watch | [AT2026amzq](https://www.wis-tns.org/object/2026amzq) | transient_candidate | 7 | 19.08 | NGC1537 (Galaxy) | 1.37993° | near-field match | 73 | hold |
| watch | [AT2026amzr](https://www.wis-tns.org/object/2026amzr) | transient_candidate | 7 | 19.26 | NGC1400 (Galaxy) | 1.45362° | near-field match | 73 | hold |
| watch | [AT2026aneq](https://www.wis-tns.org/object/2026aneq) | transient_candidate | 4 | 19.46 | NGC 2207 / IC 2163 (Galaxy) | 1.83520° | near-field match | 73 | hold |
| watch | [AT2026anfv](https://www.wis-tns.org/object/2026anfv) | transient_candidate | 3 | 19.45 | Caldwell 17 (C17) (Galaxy) | 1.41876° | near-field match | 73 | hold |
| watch | [AT2026angb](https://www.wis-tns.org/object/2026angb) | transient_candidate | 3 | 19.47 | Perseus Lenticular Galaxy (Galaxy) | 1.70327° | near-field match | 73 | hold |
| watch | [AT2026anie](https://www.wis-tns.org/object/2026anie) | transient_candidate | 2 | 19.05 | NGC1350 (Galaxy) | 1.77201° | near-field match | 73 | hold |
| watch | [AT2026anmd](https://www.wis-tns.org/object/2026anmd) | transient_candidate | 1 | 18.73 | IC4296 (Galaxy) | 1.57354° | near-field match | 73 | hold |
| watch | [AT2026anok](https://www.wis-tns.org/object/2026anok) | transient_candidate | 6 | 18.83 | IC971 (Galaxy) | 1.40691° | near-field match | 73 | hold |
| watch | [AT2026anos](https://www.wis-tns.org/object/2026anos) | transient_candidate | 1 | 18.74 | IC4299 (Galaxy) | 1.63187° | near-field match | 73 | hold |
| watch | [AT2026alzc](https://www.wis-tns.org/object/2026alzc) | transient_candidate | 11 | 19.22 | IC2507 (Galaxy) | 0.71997° | near-field match | 72 | hold |
| watch | [AT2026amgv](https://www.wis-tns.org/object/2026amgv) | transient_candidate | 10 | 18.72 | NGC5746 (Galaxy) | 0.75150° | near-field match | 72 | hold |
| watch | [AT2026amlf](https://www.wis-tns.org/object/2026amlf) | transient_candidate | 19 | 18.8 | IC 943 (Galaxy) | 0.89027° | near-field match | 72 | hold |
| watch | [AT2026anfp](https://www.wis-tns.org/object/2026anfp) | transient_candidate | 11 | 19.37 | NGC2640 (Galaxy) | 0.58706° | near-field match | 72 | hold |
| watch | [SN2026amkr](https://www.wis-tns.org/object/2026amkr) | SN Ic | 11 | 19.09 | Eskimo or Clown Nebula (Planetary nebula) | 1.95356° | near-field match | 70 | hold |
| watch | [SN2026ampd](https://www.wis-tns.org/object/2026ampd) | SN Ia-91T-like | 11 | 18.65 | IC2013 (Nebula) | 1.67138° | near-field match | 70 | hold |
| watch | [SN2026alyc](https://www.wis-tns.org/object/2026alyc) | SN Ia | 18 | 20.02 | NGC2787 (Galaxy) | 0.29550° | near-field match | 67 | hold |
| watch | [SN2026amom](https://www.wis-tns.org/object/2026amom) | SN Ia-91T-like | 15 | 21.61 | NGC1527 (Galaxy) | 0.72662° | near-field match | 67 | hold |
| watch | [AT2026alis](https://www.wis-tns.org/object/2026alis) | transient_candidate | 17 | 18.82 | Atoms For Peace Galaxy (Galaxy) | 1.84454° | near-field match | 65 | hold |
| watch | [AT2026amhu](https://www.wis-tns.org/object/2026amhu) | transient_candidate | 9 | 22.25 | NGC1399 (Galaxy) | 0.07355° | near-field match | 65 | hold |
| watch | [AT2026amok](https://www.wis-tns.org/object/2026amok) | transient_candidate | 9 | 19.04 | NGC3556 (Galaxy) | 1.43901° | near-field match | 65 | hold |
| watch | [AT2026amvm](https://www.wis-tns.org/object/2026amvm) | transient_candidate | 10 | 19.42 | NGC3705 (Galaxy) | 1.97370° | near-field match | 65 | hold |
| watch | [AT2026amxh](https://www.wis-tns.org/object/2026amxh) | transient_candidate | 9 | 19.05 | NGC5363 (Galaxy) | 1.02084° | near-field match | 65 | hold |
| watch | [AT2026ange](https://www.wis-tns.org/object/2026ange) | transient_candidate | 4 | 18.62 | IC5366 (Nebula) | 1.06009° | near-field match | 63 | hold |
| watch | [AT2026ankb](https://www.wis-tns.org/object/2026ankb) | transient_candidate | 4 | 19.33 | NGC1927 (Nebula) | 1.36868° | near-field match | 63 | hold |
| watch | [AT2026anpd](https://www.wis-tns.org/object/2026anpd) | transient_candidate | 1 | 18.92 | Collinder 79 (CR79) (Open cluster) | 1.80413° | near-field match | 63 | hold |
| watch | [AT2026alyo](https://www.wis-tns.org/object/2026alyo) | transient_candidate | 17 | 18.94 | NGC3317 (Nebula) | 0.68837° | near-field match | 62 | hold |
| watch | [AT2026amvh](https://www.wis-tns.org/object/2026amvh) | transient_candidate | 7 | 19.25 | Barnard 2 (B2) (Dark nebula) | 0.28023° | near-field match | 62 | hold |
| watch | [AT2026amwn](https://www.wis-tns.org/object/2026amwn) | transient_candidate | 9 | 19 | NGC5242 (Nebula) | 0.28812° | near-field match | 62 | hold |
| watch | [AT2026angc](https://www.wis-tns.org/object/2026angc) | transient_candidate | 3 | 19.29 | Lynds Dark Nebula 1274 (LDN1274) (Dark nebula) | 0.80514° | near-field match | 62 | hold |
| watch | [SN2026ajcp](https://www.wis-tns.org/object/2026ajcp) | SN II | 36 | 17.76 | NGC 4517 (Galaxy) | 0.80621° | near-field match | 60 | hold |
| watch | [SN2026allr](https://www.wis-tns.org/object/2026allr) | SN Ia | 17 | 19.69 | NGC772 (Galaxy) | 1.18481° | near-field match | 60 | hold |
| watch | [SN2026alxp](https://www.wis-tns.org/object/2026alxp) | SN Ia | 24 | 20.75 | NGC3193 (Galaxy) | 1.67103° | near-field match | 60 | hold |
| watch | [AT2026amwk](https://www.wis-tns.org/object/2026amwk) | transient_candidate | 7 | 19.73 | IC148 (Galaxy) | 0.63292° | near-field match | 60 | hold |
| watch | [AT2026amyj](https://www.wis-tns.org/object/2026amyj) | transient_candidate | 7 | 20.3 | IC438 (Galaxy) | 0.54926° | near-field match | 60 | hold |
| watch | [AT2026amyr](https://www.wis-tns.org/object/2026amyr) | transient_candidate | 5 | 19.9 | NGC7213 (Galaxy) | 0.63690° | near-field match | 60 | hold |
| watch | [AT2026anit](https://www.wis-tns.org/object/2026anit) | transient_candidate | 2 | 19.64 | IC 3994 (Galaxy) | 0.66875° | near-field match | 60 | hold |
| watch | [AT2026anjm](https://www.wis-tns.org/object/2026anjm) | transient_candidate | 4 | 20.96 | NGC2549 (Galaxy) | 0.93344° | near-field match | 60 | hold |
| watch | [AT2026anlb](https://www.wis-tns.org/object/2026anlb) | transient_candidate | 1 | 22.31 | IC2000 (Galaxy) | 0.59375° | near-field match | 60 | hold |
| watch | [AT2026anlq](https://www.wis-tns.org/object/2026anlq) | transient_candidate | 4 | 20 | IC 659 (Galaxy) | 0.49285° | near-field match | 60 | hold |
| watch | [AT2026anlu](https://www.wis-tns.org/object/2026anlu) | transient_candidate | 6 | 20.05 | NGC5363 (Galaxy) | 0.71113° | near-field match | 60 | hold |
| watch | [AT2026anly](https://www.wis-tns.org/object/2026anly) | transient_candidate | 1 | 20.18 | IC343 (Galaxy) | 0.53025° | near-field match | 60 | hold |
| watch | [AT2026anmq](https://www.wis-tns.org/object/2026anmq) | transient_candidate | 1 | 22.03 | NGC1374 (Galaxy) | 0.76393° | near-field match | 60 | hold |
| watch | [AT2026annt](https://www.wis-tns.org/object/2026annt) | transient_candidate | 1 | 19.54 | IC1558 (Galaxy) | 0.95657° | near-field match | 60 | hold |
| watch | [AT2026annw](https://www.wis-tns.org/object/2026annw) | transient_candidate | 5 | 20.78 | Silver Sliver Galaxy (Galaxy) | 0.56181° | near-field match | 60 | hold |
| watch | [AT2026anpb](https://www.wis-tns.org/object/2026anpb) | transient_candidate | 4 | 20.71 | NGC 2207 / IC 2163 (Galaxy) | 0.50096° | near-field match | 60 | hold |
| watch | [AT2026anqa](https://www.wis-tns.org/object/2026anqa) | transient_candidate | 4 | 20.33 | NGC4013 (Galaxy) | 0.40218° | near-field match | 60 | hold |
| watch | [AT2026anqx](https://www.wis-tns.org/object/2026anqx) | transient_candidate | 4 | 20.34 | IC724 (Galaxy) | 0.31778° | near-field match | 60 | hold |
| watch | [AT2026anrc](https://www.wis-tns.org/object/2026anrc) | transient_candidate | 4 | 19.97 | IC651 (Galaxy) | 0.69093° | near-field match | 60 | hold |
| watch | [AT2026amks](https://www.wis-tns.org/object/2026amks) | transient_candidate | 19 | 19.28 | IC765 (Nebula) | 1.72648° | near-field match | 55 | hold |
| watch | [AT2026anoa](https://www.wis-tns.org/object/2026anoa) | transient_candidate | 10 | 19.37 | Messier 30 (M30) (Globular cluster) | 1.15981° | near-field match | 55 | hold |
| watch | [AT2026amft](https://www.wis-tns.org/object/2026amft) | transient_candidate | 10 | 19.02 | Sharpless 130 (SH2-130) (HII) | 0.30871° | near-field match | 54 | hold |
| watch | [SN2026agvn](https://www.wis-tns.org/object/2026agvn) | SN II | 52 | 18.12 | NGC3486 (Galaxy) | 1.16840° | near-field match | 53 | hold |
| watch | [AT2026amwh](https://www.wis-tns.org/object/2026amwh) | transient_candidate | 6 | 22.42 | NGC1427 (Galaxy) | 1.16110° | near-field match | 53 | hold |
| watch | [AT2026amxt](https://www.wis-tns.org/object/2026amxt) | transient_candidate | 7 | 20.31 | NGC1269 (Galaxy) | 1.79523° | near-field match | 53 | hold |
| watch | [AT2026amyt](https://www.wis-tns.org/object/2026amyt) | transient_candidate | 7 | 19.99 | NGC1964 (Galaxy) | 1.64716° | near-field match | 53 | hold |
| watch | [AT2026amzc](https://www.wis-tns.org/object/2026amzc) | transient_candidate | 5 | 19.86 | IC 523 (Galaxy) | 1.23802° | near-field match | 53 | hold |
| watch | [AT2026anfi](https://www.wis-tns.org/object/2026anfi) | transient_candidate | 5 | 20.59 | IC 1880 (Galaxy) | 1.05828° | near-field match | 53 | hold |
| watch | [AT2026angf](https://www.wis-tns.org/object/2026angf) | transient_candidate | 5 | 20.06 | IC5152 (Galaxy) | 1.63195° | near-field match | 53 | hold |
| watch | [AT2026anjw](https://www.wis-tns.org/object/2026anjw) | transient_candidate | 2 | 19.71 | IC 1639 (Galaxy) | 1.11905° | near-field match | 53 | hold |
| watch | [AT2026anjy](https://www.wis-tns.org/object/2026anjy) | transient_candidate | 2 | 19.59 | IC48 (Galaxy) | 1.48525° | near-field match | 53 | hold |
| watch | [AT2026ankh](https://www.wis-tns.org/object/2026ankh) | transient_candidate | 1 | 23.1 | NGC1302 (Galaxy) | 1.67808° | near-field match | 53 | hold |
| watch | [AT2026ankz](https://www.wis-tns.org/object/2026ankz) | transient_candidate | 1 | 21.74 | NGC1527 (Galaxy) | 1.07241° | near-field match | 53 | hold |
| watch | [AT2026anll](https://www.wis-tns.org/object/2026anll) | transient_candidate | 6 | 20.55 | IC598 (Galaxy) | 1.02821° | near-field match | 53 | hold |
| watch | [AT2026anlm](https://www.wis-tns.org/object/2026anlm) | transient_candidate | 4 | 19.88 | NGC3198 (Galaxy) | 1.56181° | near-field match | 53 | hold |
| watch | [AT2026anlw](https://www.wis-tns.org/object/2026anlw) | transient_candidate | 1 | 19.9 | NGC4030 (Galaxy) | 1.69835° | near-field match | 53 | hold |
| watch | [AT2026anma](https://www.wis-tns.org/object/2026anma) | transient_candidate | 1 | 20.08 | SN 1994I (Galaxy) | 1.91785° | near-field match | 53 | hold |
| watch | [AT2026anmh](https://www.wis-tns.org/object/2026anmh) | transient_candidate | 7 | 24.08 | NGC1527 (Galaxy) | 1.49964° | near-field match | 53 | hold |
| watch | [AT2026anmt](https://www.wis-tns.org/object/2026anmt) | transient_candidate | 1 | 19.88 | NGC4179 (Galaxy) | 1.14000° | near-field match | 53 | hold |
| watch | [AT2026anmu](https://www.wis-tns.org/object/2026anmu) | transient_candidate | 6 | 19.75 | NGC4802 (Galaxy) | 1.61219° | near-field match | 53 | hold |
| watch | [AT2026anmx](https://www.wis-tns.org/object/2026anmx) | transient_candidate | 1 | 19.71 | IC 3591 (Galaxy) | 1.71841° | near-field match | 53 | hold |
| watch | [AT2026annc](https://www.wis-tns.org/object/2026annc) | transient_candidate | 1 | 19.75 | IC 2947 (Galaxy) | 1.20222° | near-field match | 53 | hold |
| watch | [AT2026anns](https://www.wis-tns.org/object/2026anns) | transient_candidate | 2 | 20.58 | NGC 2207 / IC 2163 (Galaxy) | 1.99088° | near-field match | 53 | hold |
| watch | [AT2026annu](https://www.wis-tns.org/object/2026annu) | transient_candidate | 5 | 20.06 | IC 1568 (Galaxy) | 1.70469° | near-field match | 53 | hold |
| watch | [AT2026anoe](https://www.wis-tns.org/object/2026anoe) | transient_candidate | 0 | 22.29 | NGC1425 (Galaxy) | 1.96957° | near-field match | 53 | hold |
| watch | [AT2026anox](https://www.wis-tns.org/object/2026anox) | transient_candidate | 4 | 20.75 | NGC3189 (Galaxy) | 1.09603° | near-field match | 53 | hold |
| watch | [AT2026anqo](https://www.wis-tns.org/object/2026anqo) | transient_candidate | 1 | 19.72 | IC 892 (Galaxy) | 1.50479° | near-field match | 53 | hold |
| watch | [AT2026anqr](https://www.wis-tns.org/object/2026anqr) | transient_candidate | 6 | 19.97 | Superwind Galaxy (Galaxy) | 1.49967° | near-field match | 53 | hold |
| watch | [AT2026alkq](https://www.wis-tns.org/object/2026alkq) | transient_candidate | 17 | 20.03 | NGC1187 (Galaxy) | 0.89452° | near-field match | 52 | hold |
| watch | [AT2026alvn](https://www.wis-tns.org/object/2026alvn) | transient_candidate | 29 | 19.87 | NGC797 (Galaxy) | 0.82636° | near-field match | 52 | hold |
| watch | [AT2026amwm](https://www.wis-tns.org/object/2026amwm) | transient_candidate | 10 | 20.14 | IC 3021 (Galaxy) | 0.45821° | near-field match | 52 | hold |
| watch | [AT2026amwu](https://www.wis-tns.org/object/2026amwu) | transient_candidate | 17 | 20.16 | IC 1894 (Galaxy) | 0.79812° | near-field match | 52 | hold |
| watch | [AT2026amxb](https://www.wis-tns.org/object/2026amxb) | transient_candidate | 19 | 19.51 | NGC5204 (Galaxy) | 0.68838° | near-field match | 52 | hold |
| watch | [AT2026amxi](https://www.wis-tns.org/object/2026amxi) | transient_candidate | 10 | 19.97 | NGC797 (Galaxy) | 0.89725° | near-field match | 52 | hold |
| watch | [AT2026amxq](https://www.wis-tns.org/object/2026amxq) | transient_candidate | 11 | 20.52 | NGC1433 (Galaxy) | 0.98013° | near-field match | 52 | hold |
| watch | [AT2026amxw](https://www.wis-tns.org/object/2026amxw) | transient_candidate | 11 | 20.44 | IC1898 (Galaxy) | 0.87604° | near-field match | 52 | hold |
| watch | [AT2026amzi](https://www.wis-tns.org/object/2026amzi) | transient_candidate | 9 | 20.22 | IC 197 (Galaxy) | 0.52583° | near-field match | 52 | hold |
| watch | [AT2026amzm](https://www.wis-tns.org/object/2026amzm) | transient_candidate | 10 | 20.32 | NGC 2207 / IC 2163 (Galaxy) | 0.45391° | near-field match | 52 | hold |
| watch | [AT2026anli](https://www.wis-tns.org/object/2026anli) | transient_candidate | 8 | 24.09 | NGC1527 (Galaxy) | 0.77654° | near-field match | 52 | hold |
| watch | [AT2026anlt](https://www.wis-tns.org/object/2026anlt) | transient_candidate | 10 | 20.13 | IC277 (Galaxy) | 0.75315° | near-field match | 52 | hold |
| watch | [AT2026anmg](https://www.wis-tns.org/object/2026anmg) | transient_candidate | 14 | 19.71 | NGC4414 (Galaxy) | 0.93338° | near-field match | 52 | hold |
| watch | [AT2026annx](https://www.wis-tns.org/object/2026annx) | transient_candidate | 9 | 20.62 | IC 1568 (Galaxy) | 0.48818° | near-field match | 52 | hold |
| watch | [SN2026aijt](https://www.wis-tns.org/object/2026aijt) | SN Ia | 43 | 19.16 | IC 673 (Galaxy) | 0.58117° | near-field match | 50 | hold |
| watch | [SN2026akhj](https://www.wis-tns.org/object/2026akhj) | SN Ia | 29 | 19.63 | IC2328 (Nebula) | 1.00650° | near-field match | 50 | hold |
| watch | [SN2026alyg](https://www.wis-tns.org/object/2026alyg) | SN Ia | 11 | 19.54 | NGC3229 (Nebula) | 1.83185° | near-field match | 50 | hold |
| watch | [SN2026amkm](https://www.wis-tns.org/object/2026amkm) | SN Ia | 9 | 19.75 | Witch Head nebula (Duplicate) | 1.91845° | near-field match | 50 | hold |
| watch | [AT2026anlk](https://www.wis-tns.org/object/2026anlk) | transient_candidate | 1 | 20.32 | IC656 (Nebula) | 0.83512° | near-field match | 50 | hold |
| watch | [AT2026anoo](https://www.wis-tns.org/object/2026anoo) | transient_candidate | 1 | 20.01 | IC 2109 (Star) | 0.49280° | near-field match | 50 | hold |
| watch | [AT2026anoq](https://www.wis-tns.org/object/2026anoq) | transient_candidate | 6 | 19.67 | IC 489 (Star) | 0.94241° | near-field match | 50 | hold |
| watch | [AT2026anpz](https://www.wis-tns.org/object/2026anpz) | transient_candidate | 1 | 19.89 | IC3133 (Nebula) | 0.79515° | near-field match | 50 | hold |
| watch | [AT2026anqn](https://www.wis-tns.org/object/2026anqn) | transient_candidate | 1 | 19.54 | NGC5665 (Nebula) | 0.84557° | near-field match | 50 | hold |
| watch | [AT2026alvt](https://www.wis-tns.org/object/2026alvt) | transient_candidate | 15 | 20.12 | NGC2090 (Galaxy) | 1.30955° | near-field match | 45 | hold |
| watch | [AT2026alvu](https://www.wis-tns.org/object/2026alvu) | transient_candidate | 12 | 20.04 | IC2152 (Galaxy) | 1.99872° | near-field match | 45 | hold |
| watch | [AT2026alwu](https://www.wis-tns.org/object/2026alwu) | transient_candidate | 12 | 19.53 | IC676 (Galaxy) | 1.86236° | near-field match | 45 | hold |
| watch | [AT2026alza](https://www.wis-tns.org/object/2026alza) | transient_candidate | 11 | 19.62 | IC625 (Galaxy) | 1.41563° | near-field match | 45 | hold |
| watch | [AT2026amfv](https://www.wis-tns.org/object/2026amfv) | transient_candidate | 10 | 19.73 | IC983 (Galaxy) | 1.62227° | near-field match | 45 | hold |
| watch | [AT2026amvp](https://www.wis-tns.org/object/2026amvp) | transient_candidate | 15 | 23.98 | NGC6340 (Galaxy) | 1.78429° | near-field match | 45 | hold |
| watch | [AT2026amwf](https://www.wis-tns.org/object/2026amwf) | transient_candidate | 19 | 23.31 | NGC1425 (Galaxy) | 1.71043° | near-field match | 45 | hold |
| watch | [AT2026amwg](https://www.wis-tns.org/object/2026amwg) | transient_candidate | 17 | 23.61 | NGC1340 (Galaxy) | 1.87372° | near-field match | 45 | hold |
| watch | [AT2026amwx](https://www.wis-tns.org/object/2026amwx) | transient_candidate | 9 | 19.88 | NGC 7448 (Galaxy) | 1.68454° | near-field match | 45 | hold |
| watch | [AT2026amxf](https://www.wis-tns.org/object/2026amxf) | transient_candidate | 11 | 20.09 | NGC3079 (Galaxy) | 1.81489° | near-field match | 45 | hold |
| watch | [AT2026amxz](https://www.wis-tns.org/object/2026amxz) | transient_candidate | 11 | 20.26 | NGC2986 (Galaxy) | 1.64335° | near-field match | 45 | hold |
| watch | [AT2026amyb](https://www.wis-tns.org/object/2026amyb) | transient_candidate | 15 | 23.78 | IC2000 (Galaxy) | 1.80828° | near-field match | 45 | hold |
| watch | [AT2026amza](https://www.wis-tns.org/object/2026amza) | transient_candidate | 17 | 20.25 | NGC 2207 / IC 2163 (Galaxy) | 1.11642° | near-field match | 45 | hold |
| watch | [AT2026amzk](https://www.wis-tns.org/object/2026amzk) | transient_candidate | 10 | 20.51 | NGC4293 (Galaxy) | 1.24182° | near-field match | 45 | hold |
| watch | [AT2026anfr](https://www.wis-tns.org/object/2026anfr) | transient_candidate | 19 | 22.8 | NGC1527 (Galaxy) | 1.26250° | near-field match | 45 | hold |
| watch | [AT2026annf](https://www.wis-tns.org/object/2026annf) | transient_candidate | 15 | 24.5 | NGC6340 (Galaxy) | 1.86000° | near-field match | 45 | hold |
| watch | [AT2026anni](https://www.wis-tns.org/object/2026anni) | transient_candidate | 15 | 24.43 | NGC6340 (Galaxy) | 1.90595° | near-field match | 45 | hold |
| watch | [AT2026anpw](https://www.wis-tns.org/object/2026anpw) | transient_candidate | 10 | 20.08 | IC3391 (Galaxy) | 1.17487° | near-field match | 45 | hold |
| watch | [AT2026anqi](https://www.wis-tns.org/object/2026anqi) | transient_candidate | 10 | 23.77 | NGC1340 (Galaxy) | 1.86953° | near-field match | 45 | hold |
| watch | [AT2026anqv](https://www.wis-tns.org/object/2026anqv) | transient_candidate | 19 | 23.25 | NGC1527 (Galaxy) | 1.09878° | near-field match | 45 | hold |
| watch | [AT2026anqy](https://www.wis-tns.org/object/2026anqy) | transient_candidate | 15 | 24 | NGC6340 (Galaxy) | 1.38469° | near-field match | 45 | hold |
| watch | [SN2026afkm](https://www.wis-tns.org/object/2026afkm) | SN Ia | 63 | 19.82 | IC 1827 (Galaxy) | 0.19950° | near-field match | 43 | hold |
| watch | [AT2026amvs](https://www.wis-tns.org/object/2026amvs) | transient_candidate | 7 | 20.26 | NGC1498 (Open cluster) | 1.11651° | near-field match | 43 | hold |
| watch | [AT2026anjo](https://www.wis-tns.org/object/2026anjo) | transient_candidate | 2 | 23.01 | NGC3123 (Nebula) | 1.82280° | near-field match | 43 | hold |
| watch | [AT2026anjx](https://www.wis-tns.org/object/2026anjx) | transient_candidate | 5 | 19.65 | Melotte 3 (MEL3) (Globular cluster) | 1.45445° | near-field match | 43 | hold |
| watch | [AT2026ankf](https://www.wis-tns.org/object/2026ankf) | transient_candidate | 1 | 22.49 | NGC894 (Nebula) | 1.08411° | near-field match | 43 | hold |
| watch | [AT2026ankj](https://www.wis-tns.org/object/2026ankj) | transient_candidate | 1 | 22.83 | NGC894 (Nebula) | 1.24292° | near-field match | 43 | hold |
| watch | [AT2026ankk](https://www.wis-tns.org/object/2026ankk) | transient_candidate | 1 | 22.52 | IC2069 (Nebula) | 1.88045° | near-field match | 43 | hold |
| watch | [AT2026anla](https://www.wis-tns.org/object/2026anla) | transient_candidate | 1 | 22.61 | NGC3123 (Nebula) | 1.07672° | near-field match | 43 | hold |
| watch | [AT2026anmb](https://www.wis-tns.org/object/2026anmb) | transient_candidate | 1 | 19.81 | IC1538 (Nebula) | 1.61908° | near-field match | 43 | hold |
| watch | [AT2026anmc](https://www.wis-tns.org/object/2026anmc) | transient_candidate | 5 | 20.43 | NGC7526 (Nebula) | 1.56065° | near-field match | 43 | hold |
| watch | [AT2026anmi](https://www.wis-tns.org/object/2026anmi) | transient_candidate | 1 | 22.77 | NGC3123 (Nebula) | 1.43547° | near-field match | 43 | hold |
| watch | [AT2026anmj](https://www.wis-tns.org/object/2026anmj) | transient_candidate | 1 | 23.8 | NGC3123 (Nebula) | 1.36506° | near-field match | 43 | hold |
| watch | [AT2026anod](https://www.wis-tns.org/object/2026anod) | transient_candidate | 0 | 21.59 | NGC894 (Nebula) | 1.87564° | near-field match | 43 | hold |
| watch | [AT2026anol](https://www.wis-tns.org/object/2026anol) | transient_candidate | 1 | 19.63 | NGC2433 (Nebula) | 1.40051° | near-field match | 43 | hold |
| watch | [AT2026anou](https://www.wis-tns.org/object/2026anou) | transient_candidate | 7 | 22.98 | IC1992 (Nebula) | 1.38696° | near-field match | 43 | hold |
| watch | [AT2026anow](https://www.wis-tns.org/object/2026anow) | transient_candidate | 4 | 19.85 | NGC4982 (Nebula) | 1.06446° | near-field match | 43 | hold |
| watch | [AT2026anqh](https://www.wis-tns.org/object/2026anqh) | transient_candidate | 2 | 20.3 | NGC305 (Nebula) | 1.81060° | near-field match | 43 | hold |
| watch | [AT2026anrd](https://www.wis-tns.org/object/2026anrd) | transient_candidate | 7 | 19.77 | NGC1252 (Open cluster) | 1.16298° | near-field match | 43 | hold |
| watch | [AT2026alsf](https://www.wis-tns.org/object/2026alsf) | transient_candidate | 17 | 20.33 | IC1606 (Nebula) | 0.86860° | near-field match | 42 | hold |
| watch | [AT2026amfz](https://www.wis-tns.org/object/2026amfz) | transient_candidate | 10 | 20.13 | NGC2973 (Nebula) | 0.65712° | near-field match | 42 | hold |
| watch | [AT2026amga](https://www.wis-tns.org/object/2026amga) | transient_candidate | 11 | 20.02 | Ghost of Jupiter (Planetary nebula) | 0.72961° | near-field match | 42 | hold |
| watch | [AT2026amia](https://www.wis-tns.org/object/2026amia) | transient_candidate | 19 | 20.67 | IC5275 (Nebula) | 0.96100° | near-field match | 42 | hold |
| watch | [AT2026anil](https://www.wis-tns.org/object/2026anil) | transient_candidate | 11 | 20.02 | IC2997 (Nebula) | 0.90889° | near-field match | 42 | hold |
| watch | [AT2026ankp](https://www.wis-tns.org/object/2026ankp) | transient_candidate | 19 | 22.18 | IC2055 (Nebula) | 0.96498° | near-field match | 42 | hold |
| watch | [AT2026anls](https://www.wis-tns.org/object/2026anls) | transient_candidate | 7 | 20.26 | Goblet of Fire nebula (Planetary nebula) | 0.86668° | near-field match | 42 | hold |
| watch | [SN2026afre](https://www.wis-tns.org/object/2026afre) | SN II | 60 | 19.18 | IC1376 (Nebula) | 0.91086° | near-field match | 40 | hold |
| watch | [AT2026amww](https://www.wis-tns.org/object/2026amww) | transient_candidate | 10 | 20.23 | NGC1147 (Nebula) | 1.64827° | near-field match | 35 | hold |
| watch | [AT2026amxg](https://www.wis-tns.org/object/2026amxg) | transient_candidate | 10 | 19.98 | IC 2808 (Star) | 1.60760° | near-field match | 35 | hold |
| watch | [AT2026amyc](https://www.wis-tns.org/object/2026amyc) | transient_candidate | 9 | 20.35 | NGC7565 (Nebula) | 1.96816° | near-field match | 35 | hold |
| watch | [AT2026amye](https://www.wis-tns.org/object/2026amye) | transient_candidate | 19 | 23.31 | IC2055 (Nebula) | 1.08180° | near-field match | 35 | hold |
| watch | [AT2026anfj](https://www.wis-tns.org/object/2026anfj) | transient_candidate | 10 | 22.71 | NGC3123 (Nebula) | 1.32850° | near-field match | 35 | hold |
| watch | [AT2026anfq](https://www.wis-tns.org/object/2026anfq) | transient_candidate | 10 | 20 | Eight Burst Nebula (Planetary nebula) | 1.92323° | near-field match | 35 | hold |
| watch | [AT2026ankc](https://www.wis-tns.org/object/2026ankc) | transient_candidate | 10 | 20.24 | Spiral Cluster (Open cluster) | 1.64734° | near-field match | 35 | hold |
| watch | [AT2026anlf](https://www.wis-tns.org/object/2026anlf) | transient_candidate | 10 | 24.51 | Robin's Egg Nebula (Planetary nebula) | 1.68574° | near-field match | 35 | hold |
| watch | [AT2026anlo](https://www.wis-tns.org/object/2026anlo) | transient_candidate | 10 | 20.69 | Collinder 120 (CR120) (Open cluster) | 1.91812° | near-field match | 35 | hold |
| watch | [AT2026anoi](https://www.wis-tns.org/object/2026anoi) | transient_candidate | 5 | 20.29 | Lynds Bright Nebula 870 (LBN870) (HII) | 1.21065° | near-field match | 35 | hold |
| watch | [AT2026anpq](https://www.wis-tns.org/object/2026anpq) | transient_candidate | 11 | 20.71 | Collinder 154 (CR154) (Open cluster) | 1.33787° | near-field match | 35 | hold |
| watch | [AT2026anqb](https://www.wis-tns.org/object/2026anqb) | transient_candidate | 6 | 20.55 | Boomerang nebula (Planetary nebula) | 1.65845° | near-field match | 35 | hold |
| watch | [AT2026anqw](https://www.wis-tns.org/object/2026anqw) | transient_candidate | 9 | 20.52 | NGC3709 (Nebula) | 1.61460° | near-field match | 35 | hold |
| watch | [AT2026amyi](https://www.wis-tns.org/object/2026amyi) | transient_candidate | 10 | 20.25 | Lynds Bright Nebula 919 (LBN919) (HII) | 0.99973° | near-field match | 34 | hold |
| watch | [AT2026annv](https://www.wis-tns.org/object/2026annv) | transient_candidate | 11 | 20.11 | Lynds Bright Nebula 612 (LBN612) (HII) | 0.55627° | near-field match | 34 | hold |
| watch | [AT2026ajig](https://www.wis-tns.org/object/2026ajig) | transient_candidate | 34 | 19.78 | IC 38 (Galaxy) | 0.00563° | near-field match | 28 | hold |
| watch | [AT2026amrv](https://www.wis-tns.org/object/2026amrv) | transient_candidate | 8 | 20.1 | Lynds Bright Nebula 639 (LBN639) (HII) | 1.53708° | near-field match | 27 | hold |
| watch | [AT2026amvn](https://www.wis-tns.org/object/2026amvn) | transient_candidate | 10 | 19.95 | Barnard 5 (B5) (Dark nebula) | 1.51897° | near-field match | 27 | hold |
| watch | [AT2026amys](https://www.wis-tns.org/object/2026amys) | transient_candidate | 11 | 20.44 | Lynds Bright Nebula 945 (LBN945) (HII) | 1.38481° | near-field match | 27 | hold |
| watch | [AT2026amyu](https://www.wis-tns.org/object/2026amyu) | transient_candidate | 28 | 19.93 | Lynds Bright Nebula 464 (LBN464) (HII) | 1.43326° | near-field match | 27 | hold |
| watch | [AT2026angd](https://www.wis-tns.org/object/2026angd) | transient_candidate | 12 | 19.64 | Lynds Bright Nebula 397 (LBN397) (HII) | 1.84534° | near-field match | 27 | hold |
| watch | [AT2026anke](https://www.wis-tns.org/object/2026anke) | transient_candidate | 9 | 20.21 | Lynds Bright Nebula 525 (LBN525) (HII) | 1.30927° | near-field match | 27 | hold |
| watch | [SN2026afve](https://www.wis-tns.org/object/2026afve) | SN Ia | 59 | 20.21 | IC 1931 (Galaxy) | 1.91599° | near-field match | 23 | hold |
| watch | [SN2026agvw](https://www.wis-tns.org/object/2026agvw) | SN Ia | 61 | 20.25 | IC 489 (Star) | 0.73338° | near-field match | 20 | hold |
| watch | [AT2026ankr](https://www.wis-tns.org/object/2026ankr) | transient_candidate | 38 | 24.05 | IC2055 (Nebula) | 0.10496° | near-field match | 18 | hold |
| watch | [AT2026aitm](https://www.wis-tns.org/object/2026aitm) | transient_candidate | 42 | 19.81 | NGC3675 (Galaxy) | 0.94771° | near-field match | 15 | hold |
| watch | [AT2026amta](https://www.wis-tns.org/object/2026amta) | transient_candidate | 44 | 20.11 | NGC1187 (Galaxy) | 0.78362° | near-field match | 15 | hold |
| watch | [AT2026anks](https://www.wis-tns.org/object/2026anks) | transient_candidate | 41 | 23.48 | IC2000 (Galaxy) | 0.64912° | near-field match | 15 | hold |
| watch | [SN2026aiop](https://www.wis-tns.org/object/2026aiop) | SN Ia | 41 | 20.23 | Lynds Bright Nebula 773 (LBN773) (HII) | 0.84763° | near-field match | 12 | hold |
| watch | [AT2026amtw](https://www.wis-tns.org/object/2026amtw) | transient_candidate | 45 | 20.02 | NGC1617 (Galaxy) | 1.77128° | near-field match | 8 | hold |
| watch | [AT2026amvk](https://www.wis-tns.org/object/2026amvk) | transient_candidate | 47 | 22.65 | NGC1425 (Galaxy) | 1.53282° | near-field match | 8 | hold |
| watch | [AT2026amwe](https://www.wis-tns.org/object/2026amwe) | transient_candidate | 48 | 26.58 | NGC6340 (Galaxy) | 1.96172° | near-field match | 8 | hold |
| watch | [AT2026anfs](https://www.wis-tns.org/object/2026anfs) | transient_candidate | 46 | 23.15 | IC2000 (Galaxy) | 1.23633° | near-field match | 8 | hold |
| watch | [AT2026anft](https://www.wis-tns.org/object/2026anft) | transient_candidate | 38 | 23.37 | IC2000 (Galaxy) | 1.47571° | near-field match | 8 | hold |
| watch | [AT2026anko](https://www.wis-tns.org/object/2026anko) | transient_candidate | 32 | 22.72 | NGC1425 (Galaxy) | 1.91481° | near-field match | 8 | hold |
| watch | [AT2026ankt](https://www.wis-tns.org/object/2026ankt) | transient_candidate | 37 | 23.3 | NGC1398 (Galaxy) | 1.53317° | near-field match | 8 | hold |
| watch | [AT2026anku](https://www.wis-tns.org/object/2026anku) | transient_candidate | 35 | 23.8 | NGC1425 (Galaxy) | 1.64067° | near-field match | 8 | hold |
| watch | [AT2026anms](https://www.wis-tns.org/object/2026anms) | transient_candidate | 66 | 26.73 | IC2000 (Galaxy) | 1.04671° | near-field match | 8 | hold |
| watch | [AT2026anpe](https://www.wis-tns.org/object/2026anpe) | transient_candidate | 40 | 25.9 | NGC6340 (Galaxy) | 1.95940° | near-field match | 8 | hold |
| watch | [AT2026anpk](https://www.wis-tns.org/object/2026anpk) | transient_candidate | 63 | 28.5 | NGC6340 (Galaxy) | 1.81320° | near-field match | 8 | hold |
| watch | [AT2026anpx](https://www.wis-tns.org/object/2026anpx) | transient_candidate | 66 | 25.6 | IC2000 (Galaxy) | 1.42337° | near-field match | 8 | hold |
| watch | [AT2026anqt](https://www.wis-tns.org/object/2026anqt) | transient_candidate | 47 | 23.3 | IC2000 (Galaxy) | 1.38678° | near-field match | 8 | hold |
| watch | [AT2026anrl](https://www.wis-tns.org/object/2026anrl) | transient_candidate | 74 | 25.9 | NGC6340 (Galaxy) | 1.99008° | near-field match | 8 | hold |
| watch | [AT2026aiog](https://www.wis-tns.org/object/2026aiog) | transient_candidate | 43 | 20.42 | Cleopatra's eye (Planetary nebula) | 0.80689° | near-field match | 5 | hold |
| watch | [AT2026anjt](https://www.wis-tns.org/object/2026anjt) | transient_candidate | 47 | 23.25 | IC2055 (Nebula) | 0.61193° | near-field match | 5 | hold |
| watch | [AT2026anky](https://www.wis-tns.org/object/2026anky) | transient_candidate | 47 | 23.71 | IC2055 (Nebula) | 0.86958° | near-field match | 5 | hold |
| watch | [AT2026anrg](https://www.wis-tns.org/object/2026anrg) | transient_candidate | 37 | 23.07 | IC2055 (Nebula) | 0.76061° | near-field match | 5 | hold |
| watch | [AT2026amzg](https://www.wis-tns.org/object/2026amzg) | transient_candidate | 67 | 27.24 | Robin's Egg Nebula (Planetary nebula) | 1.91959° | near-field match | 0 | hold |
| watch | [AT2026ankq](https://www.wis-tns.org/object/2026ankq) | transient_candidate | 46 | 22.86 | IC2055 (Nebula) | 1.08521° | near-field match | 0 | hold |
| watch | [AT2026ankw](https://www.wis-tns.org/object/2026ankw) | transient_candidate | 37 | 22.75 | Robin's Egg Nebula (Planetary nebula) | 1.62890° | near-field match | 0 | hold |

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
| Discovery | 2026-12-05T01:26:24Z · 11 days · 14.7 g |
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
| Discovery | 2026-12-13T12:47:34Z · 3 days · 18.27 Clear |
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

**Recommendation:** `hold` · **Priority:** `urgent` · **Score:** 85/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1857 as this object's host. The 1.23464° (74.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T18:01:50Z · 8 days · 14.7 Other |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude ≤16.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amvi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=42.484958%2015.852444&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 4. [AT2026amzo](https://www.wis-tns.org/object/2026amzo) near IC4280

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4280 as this object's host. The 1.38479° (83.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T15:13:57Z · 5 days · 17.41 orange |
| Latest public photometry | Not available in the staged feed |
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

### 5. [AT2026amzp](https://www.wis-tns.org/object/2026amzp) near IC 4248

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
| Discovery | 2026-12-11T15:13:18Z · 5 days · 18.05 orange |
| Latest public photometry | Not available in the staged feed |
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

### 6. [AT2026amzs](https://www.wis-tns.org/object/2026amzs) near NGC5068

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5068 as this object's host. The 1.18983° (71.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T14:44:59Z · 5 days · 18.45 orange |
| Latest public photometry | Not available in the staged feed |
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

### 7. [AT2026anfu](https://www.wis-tns.org/object/2026anfu) near IC1864

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1864 as this object's host. The 1.47874° (88.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-13T07:56:52Z · 3 days · 18.01 orange |
| Latest public photometry | Not available in the staged feed |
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

### 8. [AT2026anlr](https://www.wis-tns.org/object/2026anlr) near IC 855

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
| Discovery | 2026-12-10T13:23:01Z · 6 days · 18.25 r |
| Latest public photometry | Not available in the staged feed |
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

### 9. [AT2026anmz](https://www.wis-tns.org/object/2026anmz) near IC4180

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4180 as this object's host. The 1.89849° (113.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:47:14Z · 1 days · 18.49 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC4180** · `IC4180` |
| Catalog display name | IC4180 |
| Type / constellation | Galaxy · Hydra |
| Catalog magnitude / angular size | 13.6 · 1.38′ × 1.02′ |
| Distance | — |
| Separation | 1.89849° · 113.91′ |
| Catalog description | most extremely faint, extremely, excessively small in angular size, round, 1st of 3 |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anmz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=195.0389311%20-25.2729344&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 10. [AT2026annd](https://www.wis-tns.org/object/2026annd) near NGC5018

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5018 as this object's host. The 1.51517° (90.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T14:44:59Z · 5 days · 18.35 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC5018** · `NGC5018` |
| Catalog display name | NGC5018 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 10.8 · 3.49′ × 2.17′ |
| Distance | — |
| Separation | 1.51517° · 90.91′ |
| Catalog description | NGC 5018 is an elliptical galaxy located in the constellation of Virgo at an approximate distance of 132.51 Mly. NGC 5018 was discovered in 1788 by William Herschel. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026annd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=197.6954938%20-20.9397985&fov=0.5&survey=P%2FDSS2%2Fcolor)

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
| Discovery | 2026-12-04T01:03:04Z · 12 days · 18.47 cyan |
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

### 12. [AT2026amjc](https://www.wis-tns.org/object/2026amjc) near NGC6892

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6892 as this object's host. The 0.72659° (43.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T06:46:10Z · 10 days · 18.27 cyan |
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

### 13. [SN2026amtm](https://www.wis-tns.org/object/2026amtm) near IC240

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 98/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC240 as this object's host. The 0.24612° (14.77′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.014 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T08:46:22Z · 7 days · 19.26 cyan |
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

### 14. [SN2026alxc](https://www.wis-tns.org/object/2026alxc) near NGC3898

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 87/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3898 as this object's host. The 0.84646° (50.79′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia-91bg-like |
| Redshift | 0.052 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T13:35:21Z · 12 days · 19.44 orange |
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

### 15. [AT2026amhs](https://www.wis-tns.org/object/2026amhs) near IC2627

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 85/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2627 as this object's host. The 0.02358° (1.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:28:07Z · 10 days · 18.98 wide |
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

### 16. [SN2026alri](https://www.wis-tns.org/object/2026alri) near Lynds Bright Nebula 964 (LBN964)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 82/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 964 (LBN964) as this object's host. The 0.13890° (8.33′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.062 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T00:26:29Z · 14 days · 19.48 wide |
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

### 17. [SN2026algc](https://www.wis-tns.org/object/2026algc) near SN 1994I

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify SN 1994I as this object's host. The 1.58027° (94.82′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.085 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T08:22:05Z · 16 days · 18.93 cyan |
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

### 18. [AT2026anep](https://www.wis-tns.org/object/2026anep) near IC 3075

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 3075 as this object's host. The 0.52714° (31.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T14:38:42Z · 4 days · 19.29 cyan |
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
| Subject | **IC 3075** · `IC 3075` |
| Catalog display name | NGC 4213 |
| Type / constellation | Galaxy · Com |
| Catalog magnitude / angular size | — · 0.93′ × 0.55′ |
| Distance | — |
| Separation | 0.52714° · 31.63′ |
| Catalog description | NGC 4213 is a elliptical galaxy located 344 million light-years away in the constellation Coma Berenices. It was discovered on April 10, 1785, by astronomer William Herschel. NGC 4213 is a member of the NGC 4213 Group, which is part of the Coma Supercluster. Other members of the group are IC 772, IC 3075, IC 3089, 2MASX J12140497+2404021, and 2MFGC 9641. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 3075 has the different designation NGC 4213 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anep) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=183.5940486%2023.204776&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 19. [AT2026anna](https://www.wis-tns.org/object/2026anna) near IC 4243

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 4243 as this object's host. The 0.96144° (57.69′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:55:01Z · 1 days · 18.68 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 4243** · `IC 4243` |
| Catalog display name | NGC 4329 |
| Type / constellation | Galaxy · Hya |
| Catalog magnitude / angular size | — · 0.5′ × 0.38′ |
| Distance | — |
| Separation | 0.96144° · 57.69′ |
| Catalog description | NGC 4329 is an elliptical galaxy located 144 million light-years away in the constellation Corvus. The galaxy was discovered by astronomer John Herschel on March 9, 1828. NGC 4329 is host a supermassive black hole with an estimated mass of 3.1×108 solar masses. NGC 4329 is a member of a group of 5 galaxies known as [T2015] nest 100478. NGC 4329 is the brightest member of this group and the group includes the galaxies IC 785, IC 786, MCG-02-32-006, and LEDA 170189. The redshift of NGC 4329 places it in the within the bounds of the Hydra-Centaurus supercluster. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 4243 has the different designation NGC 4329 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anna) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=200.8257833%20-28.4062667&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 20. [AT2026annb](https://www.wis-tns.org/object/2026annb) near IC 173

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 173 as this object's host. The 0.34176° (20.51′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:49:03Z · 1 days · 19.35 orange |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.34176° · 20.51′ |
| Catalog description | IC 3418 is a galaxy in the constellation Virgo. It is most well noted for its tidal tail, which formed after the galaxy collided with the Virgo Cluster some 54 million light years from Earth. The galaxy is home to many starburst regions. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 173 has the different designation IC 3418 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026annb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=29.3024546%201.1508392&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 21. [AT2026anop](https://www.wis-tns.org/object/2026anop) near IC 4168

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 4168 as this object's host. The 0.54215° (32.53′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T06:26:58Z · 1 days · 18.89 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 0.54215° · 32.53′ |
| Catalog description | NGC 4930 is a barred spiral galaxy in the constellation Centaurus. The galaxy lies about 80 million light years away from Earth, which means, given its apparent dimensions, that NGC 4930 is approximately 80,000 light years across. It was discovered by John Herschel on June 8, 1834. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 4168 has the different designation NGC 4930 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anop) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=196.994869%2040.133111&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 22. [AT2026anor](https://www.wis-tns.org/object/2026anor) near NGC1385

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1385 as this object's host. The 0.48922° (29.35′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T22:31:22Z · 1 days · 19.12 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1385** · `NGC1385` |
| Catalog display name | NGC1385 |
| Type / constellation | Galaxy · Fornax |
| Catalog magnitude / angular size | 11 · 3.4′ × 2.13′ |
| Distance | 11,400 kpc |
| Separation | 0.48922° · 29.35′ |
| Catalog description | NGC 1385 is a barred spiral galaxy in the constellation of Fornax. Its velocity with respect to the cosmic microwave background is 1381 ± 9 km/s, which corresponds to a Hubble distance of 66.4 ± 4.7 Mly (20.37 ± 1.43 Mpc). However, 30 non redshift measurements give a closer distance of 52.18 ± 7.22 Mly (15.999 ± 2.215 Mpc). The galaxy was discovered by German-British astronomer William Herschel on 17 November 1784. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anor) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.9042883%20-24.4984283&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 23. [AT2026anqk](https://www.wis-tns.org/object/2026anqk) near NGC3718

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3718 as this object's host. The 0.83471° (50.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T13:44:33Z · 4 days · 19.05 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3718** · `NGC3718` |
| Catalog display name | NGC3718 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 10.7 · 4.7′ × 2.34′ |
| Distance | — |
| Separation | 0.83471° · 50.08′ |
| Catalog description | NGC 3718, also called Arp 214, is a galaxy located approximately 52 million light years from Earth in the constellation Ursa Major. Near NGC 3718 is the galaxy NGC 3729, a peculiar barred spiral galaxy. It is either a lenticular or spiral galaxy. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anqk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=172.3009315%2053.73539&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 24. [SN2026amwc](https://www.wis-tns.org/object/2026amwc) near NGC4982

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 78/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4982 as this object's host. The 1.47424° (88.45′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.011 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T05:57:39Z · 6 days · 19.05 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5080....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR5080....1T/abstract) |
| Classification references | [2026TNSCR5211....1H](https://ui.adsabs.harvard.edu/abs/2026TNSCR5211....1H/abstract) |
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
| Separation | 1.47424° · 88.45′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amwc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=196.0029147%20-11.4898237&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 25. [AT2026amwa](https://www.wis-tns.org/object/2026amwa) near IC5362

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5362 as this object's host. The 1.03656° (62.19′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T19:33:04Z · 7 days · 18.83 wide |
| Latest public photometry | Not available in the staged feed |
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

### 26. [AT2026amwr](https://www.wis-tns.org/object/2026amwr) near IC 659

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
| Discovery | 2026-12-10T11:33:22Z · 6 days · 19.49 g |
| Latest public photometry | Not available in the staged feed |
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

### 27. [AT2026amxx](https://www.wis-tns.org/object/2026amxx) near NGC3621

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3621 as this object's host. The 1.04984° (62.99′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T17:33:02Z · 6 days · 19.43 L |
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

### 28. [AT2026amzq](https://www.wis-tns.org/object/2026amzq) near NGC1537

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1537 as this object's host. The 1.37993° (82.80′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T05:14:20Z · 7 days · 19.08 cyan |
| Latest public photometry | Not available in the staged feed |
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

### 29. [AT2026amzr](https://www.wis-tns.org/object/2026amzr) near NGC1400

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1400 as this object's host. The 1.45362° (87.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:24:14Z · 7 days · 19.26 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5101....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR5101....1T/abstract) |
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
| Separation | 1.45362° · 87.22′ |
| Catalog description | NGC 1400 is an elliptical galaxy in the constellation Eridanus. At a distance of 65 million light-years from Earth, it was discovered by John Herschel in 1786. It is a member of the NGC 1407 group, whose brightest member is NGC 1407. The NGC 1407 group is part of the Eridanus Cluster, a cluster of 200 galaxies. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amzr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.4670238%20-18.1151949&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 30. [AT2026aneq](https://www.wis-tns.org/object/2026aneq) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.83520° (110.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T12:26:09Z · 4 days · 19.46 cyan |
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

### 31. [AT2026anfv](https://www.wis-tns.org/object/2026anfv) near Caldwell 17 (C17)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Caldwell 17 (C17) as this object's host. The 1.41876° (85.13′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-13T07:25:59Z · 3 days · 19.45 cyan |
| Latest public photometry | Not available in the staged feed |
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

### 32. [AT2026angb](https://www.wis-tns.org/object/2026angb) near Perseus Lenticular Galaxy

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Perseus Lenticular Galaxy as this object's host. The 1.70327° (102.20′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-13T08:23:11Z · 3 days · 19.47 cyan |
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

### 33. [AT2026anie](https://www.wis-tns.org/object/2026anie) near NGC1350

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1350 as this object's host. The 1.77201° (106.32′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T07:01:22Z · 2 days · 19.05 r |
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

### 34. [AT2026anmd](https://www.wis-tns.org/object/2026anmd) near IC4296

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4296 as this object's host. The 1.57354° (94.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:56:59Z · 1 days · 18.73 cyan |
| Latest public photometry | Not available in the staged feed |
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

### 35. [AT2026anok](https://www.wis-tns.org/object/2026anok) near IC971

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC971 as this object's host. The 1.40691° (84.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T13:27:23Z · 6 days · 18.83 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC971** · `IC971` |
| Catalog display name | IC971 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 12.9 · 2.26′ × 1.29′ |
| Distance | 36,200 kpc |
| Separation | 1.40691° · 84.41′ |
| Catalog description | following (eastward) irregular north extremely, excessively spiral, preceding (westward) / pretty (adv., before F. B. L, S) large, much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anok) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=209.383804%20-10.549347&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 36. [AT2026anos](https://www.wis-tns.org/object/2026anos) near IC4299

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4299 as this object's host. The 1.63187° (97.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:56:59Z · 1 days · 18.74 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC4299** · `IC4299` |
| Catalog display name | IC4299 |
| Type / constellation | Galaxy · Centaurus |
| Catalog magnitude / angular size | 12.7 · 1.87′ × 0.81′ |
| Distance | — |
| Separation | 1.63187° · 97.91′ |
| Catalog description | IC 4271 is a spiral galaxy located some 800 million light-years away in the Canes Venatici constellation. It is 157,000 light-years in diameter. IC 4271 was first located on July 10, 1896, by Stephane Javelle, a French astronomer. It hosts a Seyfert type 2 nucleus, containing an acceleration disc around its supermassive black hole which releases large amounts of radiation, hence its bright appearance. IC 4271 appears to be interacting with its smaller neighboring galaxy, PGC 3096774. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anos) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=205.2877433%20-35.4289433&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 37. [AT2026alzc](https://www.wis-tns.org/object/2026alzc) near IC2507

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2507 as this object's host. The 0.71997° (43.20′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T17:00:09Z · 11 days · 19.22 L |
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

### 38. [AT2026amgv](https://www.wis-tns.org/object/2026amgv) near NGC5746

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5746 as this object's host. The 0.75150° (45.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T13:27:58Z · 10 days · 18.72 r |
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

### 39. [AT2026amlf](https://www.wis-tns.org/object/2026amlf) near IC 943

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
| Discovery | 2026-11-27T13:20:27Z · 19 days · 18.8 r |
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

### 40. [AT2026anfp](https://www.wis-tns.org/object/2026anfp) near NGC2640

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2640 as this object's host. The 0.58706° (35.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T16:48:04Z · 11 days · 19.37 L |
| Latest public photometry | Not available in the staged feed |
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

### 41. [SN2026amkr](https://www.wis-tns.org/object/2026amkr) near Eskimo or Clown Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 70/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Eskimo or Clown Nebula as this object's host. The 1.95356° (117.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ic |
| Redshift | 0.027729 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T10:07:01Z · 11 days · 19.09 g |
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

### 42. [SN2026ampd](https://www.wis-tns.org/object/2026ampd) near IC2013

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 70/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2013 as this object's host. The 1.67138° (100.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia-91T-like |
| Redshift | 0.02513 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T15:22:16Z · 11 days · 18.65 L |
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
| Separation | 1.67138° · 100.28′ |
| Catalog description | considerably bright, considerably large, much / magnitude extended 170deg , considerably brighter middle, or in the middle, suspected |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ampd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.2921651%20-18.7776745&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 43. [SN2026alyc](https://www.wis-tns.org/object/2026alyc) near NGC2787

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 67/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2787 as this object's host. The 0.29550° (17.73′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.09 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T09:47:02Z · 18 days · 20.02 g |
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
| Subject | **NGC2787** · `NGC2787` |
| Catalog display name | NGC2787 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 11.2 · 3.24′ × 1.81′ |
| Distance | — |
| Separation | 0.29550° · 17.73′ |
| Catalog description | NGC 2787 is a barred lenticular galaxy approximately 24 million light-years away in the northern constellation of Ursa Major. It was discovered on December 3, 1788 by German-born astronomer William Herschel. J. L. E. Dreyer described it as, "bright, pretty large, a little extended 90°, much brighter middle, mottled but not resolved, very small (faint) star involved to the southeast". The visible galaxy has an angular size of 2.5 × 1.5 arcminutes or 3.24 × 1.81 arcminutes and an apparent visual magnitude of 11.8. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alyc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=140.3354647%2068.9706083&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 44. [SN2026amom](https://www.wis-tns.org/object/2026amom) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 67/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.72662° (43.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia-91T-like |
| Redshift | 0.089 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:50:49Z · 15 days · 21.61 g |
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

### 45. [AT2026alis](https://www.wis-tns.org/object/2026alis) near Atoms For Peace Galaxy

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Atoms For Peace Galaxy as this object's host. The 1.84454° (110.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T05:36:10Z · 17 days · 18.82 orange |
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
| Subject | **Atoms For Peace Galaxy** · `NGC7252` |
| Catalog display name | Atoms For Peace Galaxy |
| Type / constellation | Galaxy · Aquarius |
| Catalog magnitude / angular size | 11.4 · 1.85′ × 1.71′ |
| Distance | — |
| Separation | 1.84454° · 110.67′ |
| Catalog description | NGC 7252 is a peculiar galaxy resulting from an interaction between two galaxies that started a billion years ago. It is located 220 million light years away in the constellation Aquarius. It is also called Atoms for Peace Galaxy, a nickname which comes from its loop-like structure, made of stars, that resembles a classic diagram of an electron orbiting an atomic nucleus. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alis) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=333.1757603%20-24.9651774&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 46. [AT2026amhu](https://www.wis-tns.org/object/2026amhu) near NGC1399

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1399 as this object's host. The 0.07355° (4.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T00:55:35Z · 9 days · 22.25 g |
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

### 47. [AT2026amok](https://www.wis-tns.org/object/2026amok) near NGC3556

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3556 as this object's host. The 1.43901° (86.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T15:23:12Z · 9 days · 19.04 cyan |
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

### 48. [AT2026amvm](https://www.wis-tns.org/object/2026amvm) near NGC3705

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3705 as this object's host. The 1.97370° (118.42′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T11:51:48Z · 10 days · 19.42 i |
| Latest public photometry | Not available in the staged feed |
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

### 49. [AT2026amxh](https://www.wis-tns.org/object/2026amxh) near NGC5363

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5363 as this object's host. The 1.02084° (61.25′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T13:25:23Z · 9 days · 19.05 r |
| Latest public photometry | Not available in the staged feed |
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

### 50. [AT2026ange](https://www.wis-tns.org/object/2026ange) near IC5366

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5366 as this object's host. The 1.06009° (63.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T06:59:15Z · 4 days · 18.62 orange |
| Latest public photometry | Not available in the staged feed |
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

### 51. [AT2026ankb](https://www.wis-tns.org/object/2026ankb) near NGC1927

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1927 as this object's host. The 1.36868° (82.12′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T09:03:46Z · 4 days · 19.33 i |
| Latest public photometry | Not available in the staged feed |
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

### 52. [AT2026anpd](https://www.wis-tns.org/object/2026anpd) near Collinder 79 (CR79)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 79 (CR79) as this object's host. The 1.80413° (108.25′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T18:41:23Z · 1 days · 18.92 Clear |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Collinder 79 (CR79)** · `CR79` |
| Catalog display name | Collinder 79 (CR79) |
| Type / constellation | Open cluster · Orion |
| Catalog magnitude / angular size | 9.4 · 5.4′ × 5.4′ |
| Distance | 4.033 kpc |
| Separation | 1.80413° · 108.25′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anpd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=89.91975%2012.145389&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 53. [AT2026alyo](https://www.wis-tns.org/object/2026alyo) near NGC3317

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 62/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3317 as this object's host. The 0.68837° (41.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T16:10:36Z · 17 days · 18.94 L |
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

### 54. [AT2026amvh](https://www.wis-tns.org/object/2026amvh) near Barnard 2 (B2)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 62/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Barnard 2 (B2) as this object's host. The 0.28023° (16.81′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T16:10:50Z · 7 days · 19.25 Clear |
| Latest public photometry | Not available in the staged feed |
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

### 55. [AT2026amwn](https://www.wis-tns.org/object/2026amwn) near NGC5242

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 62/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5242 as this object's host. The 0.28812° (17.29′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T13:26:49Z · 9 days · 19 r |
| Latest public photometry | Not available in the staged feed |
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

### 56. [AT2026angc](https://www.wis-tns.org/object/2026angc) near Lynds Dark Nebula 1274 (LDN1274)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 62/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Dark Nebula 1274 (LDN1274) as this object's host. The 0.80514° (48.31′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-13T07:20:08Z · 3 days · 19.29 cyan |
| Latest public photometry | Not available in the staged feed |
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

### 57. [SN2026ajcp](https://www.wis-tns.org/object/2026ajcp) near NGC 4517

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 4517 as this object's host. The 0.80621° (48.37′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.023 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-10T13:09:16Z · 36 days · 17.76 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4548....1M](https://ui.adsabs.harvard.edu/abs/2026TNSTR4548....1M/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 4517** · `NGC4517` |
| Catalog display name | NGC 4517 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | — · 10.73′ × 1.72′ |
| Distance | — |
| Separation | 0.80621° · 48.37′ |
| Catalog description | NGC 4517 is a spiral galaxy located approximately 40 million light-years away in the constellation of Virgo. It was discovered in 1784 by William Herschel. It is a member of the Virgo II Groups, a series of galaxies and galaxy clusters strung out from the southern edge of the Virgo Supercluster. |

**Why it ranked:** confirmed high-interest transient class; older than 30 days; discovery magnitude ≤18.5; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ajcp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=188.9257748%20-0.2144061&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 58. [SN2026allr](https://www.wis-tns.org/object/2026allr) near NGC772

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC772 as this object's host. The 1.18481° (71.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.113 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T21:30:36Z · 17 days · 19.69 L |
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

### 59. [SN2026alxp](https://www.wis-tns.org/object/2026alxp) near NGC3193

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3193 as this object's host. The 1.67103° (100.26′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.13119 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T13:03:36Z · 24 days · 20.75 g |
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

### 60. [AT2026amwk](https://www.wis-tns.org/object/2026amwk) near IC148

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC148 as this object's host. The 0.63292° (37.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T00:00:53Z · 7 days · 19.73 wide |
| Latest public photometry | Not available in the staged feed |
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

### 61. [AT2026amyj](https://www.wis-tns.org/object/2026amyj) near IC438

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC438 as this object's host. The 0.54926° (32.96′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T12:27:19Z · 7 days · 20.3 L |
| Latest public photometry | Not available in the staged feed |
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

### 62. [AT2026amyr](https://www.wis-tns.org/object/2026amyr) near NGC7213

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7213 as this object's host. The 0.63690° (38.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T10:36:23Z · 5 days · 19.9 L |
| Latest public photometry | Not available in the staged feed |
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

### 63. [AT2026anit](https://www.wis-tns.org/object/2026anit) near IC 3994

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
| Discovery | 2026-12-14T14:48:02Z · 2 days · 19.64 cyan |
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

### 64. [AT2026anjm](https://www.wis-tns.org/object/2026anjm) near NGC2549

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2549 as this object's host. The 0.93344° (56.01′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T11:14:15Z · 4 days · 20.96 w |
| Latest public photometry | Not available in the staged feed |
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

### 65. [AT2026anlb](https://www.wis-tns.org/object/2026anlb) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.59375° (35.62′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T03:45:55Z · 1 days · 22.31 i |
| Latest public photometry | Not available in the staged feed |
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
| Discovery | 2026-12-12T12:05:10Z · 4 days · 20 r |
| Latest public photometry | Not available in the staged feed |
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
| Discovery | 2026-12-10T13:24:23Z · 6 days · 20.05 r |
| Latest public photometry | Not available in the staged feed |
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
| Discovery | 2026-12-15T07:00:26Z · 1 days · 20.18 Clear |
| Latest public photometry | Not available in the staged feed |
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
| Discovery | 2026-12-15T07:00:26Z · 1 days · 22.03 r |
| Latest public photometry | Not available in the staged feed |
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

### 70. [AT2026annt](https://www.wis-tns.org/object/2026annt) near IC1558

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1558 as this object's host. The 0.95657° (57.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T02:30:59Z · 1 days · 19.54 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1558** · `IC1558` |
| Catalog display name | IC1558 |
| Type / constellation | Galaxy · Sculptor |
| Catalog magnitude / angular size | 12.5 · 2.8′ × 1.52′ |
| Distance | 9,830 kpc |
| Separation | 0.95657° · 57.39′ |
| Catalog description | extended 160deg , a single star north, perhaps south preceding irregular resolvable (mottled, not resolved) |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026annt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=8.058375%20-24.855444&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 71. [AT2026annw](https://www.wis-tns.org/object/2026annw) near Silver Sliver Galaxy

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Silver Sliver Galaxy as this object's host. The 0.56181° (33.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T03:22:34Z · 5 days · 20.78 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Silver Sliver Galaxy** · `C23` |
| Catalog display name | Silver Sliver Galaxy |
| Type / constellation | Galaxy · Andromeda |
| Catalog magnitude / angular size | 9.9 · 14′ × 2′ |
| Distance | — |
| Separation | 0.56181° · 33.71′ |
| Catalog description | NGC 891 is an edge-on unbarred spiral galaxy about 30 million light-years away in the constellation Andromeda. It was discovered by William Herschel on October 6, 1784. The galaxy is a member of the NGC 1023 group of galaxies in the Local Supercluster. It has an H II nucleus. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026annw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.8569945%2041.8114638&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 72. [AT2026anpb](https://www.wis-tns.org/object/2026anpb) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 0.50096° (30.06′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T14:06:02Z · 4 days · 20.71 w |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.50096° · 30.06′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anpb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=170.7549883%2012.0188466&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 73. [AT2026anqa](https://www.wis-tns.org/object/2026anqa) near NGC4013

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4013 as this object's host. The 0.40218° (24.13′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T11:12:12Z · 4 days · 20.33 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4013** · `NGC4013` |
| Catalog display name | NGC4013 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 11.3 · 4.89′ × 1.23′ |
| Distance | — |
| Separation | 0.40218° · 24.13′ |
| Catalog description | NGC 4013 is an edge-on barred spiral galaxy about 55 million light-years away in the constellation Ursa Major. The disk of NGC 4013 shows a distinct "peanut"-shaped bulge in long exposure photographs that N-body computer simulations suggest is consistent with a stellar bar seen perpendicular to the line of sight. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anqa) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=179.0720874%2043.9183184&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 74. [AT2026anqx](https://www.wis-tns.org/object/2026anqx) near IC724

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC724 as this object's host. The 0.31778° (19.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T12:10:37Z · 4 days · 20.34 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC724** · `IC724` |
| Catalog display name | IC724 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 13.7 · 2.39′ × 0.73′ |
| Distance | 70,800 kpc |
| Separation | 0.31778° · 19.07′ |
| Catalog description | NGC 3521, also known as the Bubble Galaxy, is a flocculent intermediate spiral galaxy located in the constellation Leo. Its velocity with respect to the cosmic microwave background is 1167 ± 26 km/s, which corresponds to a Hubble distance of 56.1 ± 4.1 Mly (17.21 ± 1.26 Mpc). However, 26 non-redshift measurements give a much closer distance of 37.17 ± 1.83 Mly (11.395 ± 0.56 Mpc). It was discovered by German-British astronomer William Herschel on 22 February 1784. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anqx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=176.2038068%208.865765&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 75. [AT2026anrc](https://www.wis-tns.org/object/2026anrc) near IC651

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC651 as this object's host. The 0.69093° (41.46′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T13:20:10Z · 4 days · 19.97 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC651** · `IC651` |
| Catalog display name | IC651 |
| Type / constellation | Galaxy · Sextans |
| Catalog magnitude / angular size | 13.1 · 0.72′ × 0.71′ |
| Distance | — |
| Separation | 0.69093° · 41.46′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) bright, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, gradually brighter middle, or in the middle, resolvable (mottled, not resolved) |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anrc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=162.5398171%20-2.8397869&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 76. [AT2026amks](https://www.wis-tns.org/object/2026amks) near IC765

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC765 as this object's host. The 1.72648° (103.59′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T11:21:12Z · 19 days · 19.28 g |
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

### 77. [AT2026anoa](https://www.wis-tns.org/object/2026anoa) near Messier 30 (M30)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Messier 30 (M30) as this object's host. The 1.15981° (69.59′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T01:55:49Z · 10 days · 19.37 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Messier 30 (M30)** · `M30` |
| Catalog display name | Messier 30 (M30) |
| Type / constellation | Globular cluster · Capricornus |
| Catalog magnitude / angular size | 7.2 · 11′ × 11′ |
| Distance | 8.002 kpc |
| Separation | 1.15981° · 69.59′ |
| Catalog description | Messier 30 is a globular cluster of stars in the southeast of the southern constellation of Capricornus, at about the declination of the Sun when the latter is at December solstice. It was discovered by the French astronomer Charles Messier in 1764, who described it as a circular nebula without a star. In the New General Catalogue, compiled during the 1880s, it was described as a "remarkable globular, bright, large, slightly oval." It can be easily viewed with a pair of 10×50 binoculars, forming a patch of hazy light some 4 arcminutes wide that is slightly elongated along the east–west axis. With a larger instrument, individual stars can be resolved and the cluster will cover an angle of up to 12 arcminutes across graduating into a compressed core about one arcminute wide that has further star density within. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anoa) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=323.8382359%20-23.1789361&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 78. [AT2026amft](https://www.wis-tns.org/object/2026amft) near Sharpless 130 (SH2-130)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 54/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Sharpless 130 (SH2-130) as this object's host. The 0.30871° (18.52′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T02:00:34Z · 10 days · 19.02 r |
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

### 79. [SN2026agvn](https://www.wis-tns.org/object/2026agvn) near NGC3486

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3486 as this object's host. The 1.16840° (70.10′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.03155 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-25T12:50:15Z · 52 days · 18.12 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4273....1F](https://ui.adsabs.harvard.edu/abs/2026TNSTR4273....1F/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3486** · `NGC3486` |
| Catalog display name | NGC3486 |
| Type / constellation | Galaxy · Leo Minor |
| Catalog magnitude / angular size | 10.6 · 5.82′ × 4.12′ |
| Distance | — |
| Separation | 1.16840° · 70.10′ |
| Catalog description | NGC 3486 is an intermediate barred spiral galaxy located about 27.4 million light years away in the constellation of Leo Minor. It has a morphological classification of SAB(r)c, which indicates it is a weakly barred spiral with an inner ring and loosely wound arms. This is a borderline, low-luminosity Seyfert galaxy with an active nucleus. However, no radio or X-ray emission has been detected from the core, and it may only have a small supermassive black hole with less than a million times the mass of the Sun. |

**Why it ranked:** confirmed high-interest transient class; older than 30 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026agvn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=166.4182933%2029.1451089&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 80. [AT2026amwh](https://www.wis-tns.org/object/2026amwh) near NGC1427

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1427 as this object's host. The 1.16110° (69.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T07:02:07Z · 6 days · 22.42 g |
| Latest public photometry | Not available in the staged feed |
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

### 81. [AT2026amxt](https://www.wis-tns.org/object/2026amxt) near NGC1269

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1269 as this object's host. The 1.79523° (107.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T11:24:00Z · 7 days · 20.31 L |
| Latest public photometry | Not available in the staged feed |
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

### 82. [AT2026amyt](https://www.wis-tns.org/object/2026amyt) near NGC1964

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1964 as this object's host. The 1.64716° (98.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T11:59:15Z · 7 days · 19.99 L |
| Latest public photometry | Not available in the staged feed |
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

### 83. [AT2026amzc](https://www.wis-tns.org/object/2026amzc) near IC 523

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
| Discovery | 2026-12-11T16:34:09Z · 5 days · 19.86 L |
| Latest public photometry | Not available in the staged feed |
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

### 84. [AT2026anfi](https://www.wis-tns.org/object/2026anfi) near IC 1880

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
| Discovery | 2026-12-11T04:34:27Z · 5 days · 20.59 g |
| Latest public photometry | Not available in the staged feed |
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

### 85. [AT2026angf](https://www.wis-tns.org/object/2026angf) near IC5152

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5152 as this object's host. The 1.63195° (97.92′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T10:36:23Z · 5 days · 20.06 L |
| Latest public photometry | Not available in the staged feed |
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

### 86. [AT2026anjw](https://www.wis-tns.org/object/2026anjw) near IC 1639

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
| Discovery | 2026-12-14T02:59:04Z · 2 days · 19.71 r |
| Latest public photometry | Not available in the staged feed |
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

### 87. [AT2026anjy](https://www.wis-tns.org/object/2026anjy) near IC48

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC48 as this object's host. The 1.48525° (89.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T03:36:28Z · 2 days · 19.59 g |
| Latest public photometry | Not available in the staged feed |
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

### 88. [AT2026ankh](https://www.wis-tns.org/object/2026ankh) near NGC1302

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1302 as this object's host. The 1.67808° (100.68′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T03:44:34Z · 1 days · 23.1 i |
| Latest public photometry | Not available in the staged feed |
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

### 89. [AT2026ankz](https://www.wis-tns.org/object/2026ankz) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.07241° (64.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T03:45:55Z · 1 days · 21.74 i |
| Latest public photometry | Not available in the staged feed |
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

### 90. [AT2026anll](https://www.wis-tns.org/object/2026anll) near IC598

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC598 as this object's host. The 1.02821° (61.69′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T09:56:42Z · 6 days · 20.55 g |
| Latest public photometry | Not available in the staged feed |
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

### 91. [AT2026anlm](https://www.wis-tns.org/object/2026anlm) near NGC3198

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3198 as this object's host. The 1.56181° (93.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T11:15:12Z · 4 days · 19.88 g |
| Latest public photometry | Not available in the staged feed |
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

### 92. [AT2026anlw](https://www.wis-tns.org/object/2026anlw) near NGC4030

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4030 as this object's host. The 1.69835° (101.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T12:27:25Z · 1 days · 19.9 r |
| Latest public photometry | Not available in the staged feed |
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

### 93. [AT2026anma](https://www.wis-tns.org/object/2026anma) near SN 1994I

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify SN 1994I as this object's host. The 1.91785° (115.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T05:00:22Z · 1 days · 20.08 r |
| Latest public photometry | Not available in the staged feed |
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

### 94. [AT2026anmh](https://www.wis-tns.org/object/2026anmh) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.49964° (89.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:31:53Z · 7 days · 24.08 g |
| Latest public photometry | Not available in the staged feed |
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

### 95. [AT2026anmt](https://www.wis-tns.org/object/2026anmt) near NGC4179

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4179 as this object's host. The 1.14000° (68.40′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T12:26:45Z · 1 days · 19.88 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4179** · `NGC4179` |
| Catalog display name | NGC4179 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 10.9 · 4.48′ × 1.22′ |
| Distance | — |
| Separation | 1.14000° · 68.40′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anmt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=181.864667%201.194028&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 96. [AT2026anmu](https://www.wis-tns.org/object/2026anmu) near NGC4802

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4802 as this object's host. The 1.61219° (96.73′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T13:22:19Z · 6 days · 19.75 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4802** · `NGC4802` |
| Catalog display name | NGC4802 |
| Type / constellation | Galaxy · Corvus |
| Catalog magnitude / angular size | 11.3 · 2.64′ × 2.3′ |
| Distance | 11,550 kpc |
| Separation | 1.61219° · 96.73′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anmu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=192.316333%20-12.243722&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 97. [AT2026anmx](https://www.wis-tns.org/object/2026anmx) near IC 3591

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 3591 as this object's host. The 1.71841° (103.10′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T12:26:04Z · 1 days · 19.71 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 3591** · `IC 3591` |
| Catalog display name | NGC 945 |
| Type / constellation | Galaxy · Vir |
| Catalog magnitude / angular size | — · 0.79′ × 0.49′ |
| Distance | — |
| Separation | 1.71841° · 103.10′ |
| Catalog description | NGC 945 is a barred spiral galaxy in the constellation Cetus, located south of the celestial equator. It is estimated to be 200 million light-years from the Milky Way, and about 135,000 light-years in diameter. The object was discovered by astronomer William Herschel on November 28, 1785. It is near NGC 948, with which it forms a gravitationally bound pair of galaxies. In the same area of the sky there are the galaxies NGC 942, NGC 943, NGC 950, and IC 230. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 3591 has the different designation NGC 945 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anmx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=189.694667%205.262778&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 98. [AT2026annc](https://www.wis-tns.org/object/2026annc) near IC 2947

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 2947 as this object's host. The 1.20222° (72.13′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T03:46:09Z · 1 days · 19.75 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 2947** · `IC 2947` |
| Catalog display name | NGC 635 |
| Type / constellation | Galaxy · UMa |
| Catalog magnitude / angular size | — · 0.75′ × 0.56′ |
| Distance | — |
| Separation | 1.20222° · 72.13′ |
| Catalog description | NGC 635 is a spiral galaxy located in the constellation of Cetus about 626 million light years from the Milky Way. NGC 635 was discovered by the American astronomer Francis Leavenworth in 1885. It is also known as MCG-04-05-002 or PGC 6062, although in SIMBAD its New General Catalogue designation is not recognized. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 2947 has the different designation NGC 635 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026annc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=174.5185543%2032.5587129&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 99. [AT2026anns](https://www.wis-tns.org/object/2026anns) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.99088° (119.45′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T04:40:49Z · 2 days · 20.58 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2207 / IC 2163** · `IC 115` |
| Catalog display name | NGC 2207 / IC 2163 |
| Type / constellation | Galaxy · Psc |
| Catalog magnitude / angular size | — · 0.76′ × 0.76′ |
| Distance | 81 ly |
| Separation | 1.99088° · 119.45′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anns) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=23.614125%2020.112&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 100. [AT2026annu](https://www.wis-tns.org/object/2026annu) near IC 1568

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1568 as this object's host. The 1.70469° (102.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T03:48:27Z · 5 days · 20.06 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.70469° · 102.28′ |
| Catalog description | NGC 4378 is a spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 2,903±24 km/s, which corresponds to a Hubble distance of 139.7 ± 9.8 Mly (42.82 ± 3.02 Mpc). Also, six non-redshift measurements give a similar distance of 136.50 ± 16.23 Mly (41.850 ± 4.975 Mpc). It was discovered by German-British astronomer William Herschel on 2 February 1786. It is a member of the Virgo Cluster, listed as VCC 785. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1568 has the different designation NGC4378 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026annu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=11.3967419%205.8829828&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 101. [AT2026anoe](https://www.wis-tns.org/object/2026anoe) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.96957° (118.17′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T04:29:32Z · 0 days · 22.29 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.96957° · 118.17′ |
| Catalog description | NGC 1425, also known as IC 1988, is a spiral galaxy around 71 million light-years away in the constellation Fornax. It was discovered by William Herschel on Oct 9, 1790, and it belongs to the Fornax cluster. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anoe) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.2350333%20-28.2910231&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 102. [AT2026anox](https://www.wis-tns.org/object/2026anox) near NGC3189

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3189 as this object's host. The 1.09603° (65.76′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T12:48:31Z · 4 days · 20.75 w |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.09603° · 65.76′ |
| Catalog description | NGC 3190 is a spiral galaxy with tightly wound arms and lying in the constellation Leo. It was discovered by William Herschel in 1784. NGC 3190 is member of Hickson 44 galaxy group, estimated at around 80 million light years away, and consisting of four galaxies in a tight group - NGC 3193 is fairly featureless, NGC 3187 is a dim but striking spiral galaxy and NGC 3185 has a barred spiral structure with an outer ring. It is also a member of the NGC 3190 Group of galaxies, which is a member of the Leo II Groups, a series of galaxies and galaxy clusters strung out from the right edge of the Virgo Supercluster. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anox) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=153.7466723%2022.6616857&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 103. [AT2026anqo](https://www.wis-tns.org/object/2026anqo) near IC 892

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 892 as this object's host. The 1.50479° (90.29′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T13:30:52Z · 1 days · 19.72 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.50479° · 90.29′ |
| Catalog description | NGC 7300 is an intermediate spiral galaxy in the constellation of Aquarius. Its velocity with respect to the cosmic microwave background is 4,566±24 km/s, which corresponds to a Hubble distance of 219.7 ± 15.4 Mly (67.35 ± 4.73 Mpc). However, 15 non-redshift measurements give a closer mean distance of 181.89 ± 10.31 Mly (55.767 ± 3.162 Mpc). It was discovered by British astronomer John Herschel on 26 July 1830. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 892 has the different designation NGC 7300 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anqo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=204.1963606%20-3.5458776&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 104. [AT2026anqr](https://www.wis-tns.org/object/2026anqr) near Superwind Galaxy

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Superwind Galaxy as this object's host. The 1.49967° (89.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T13:19:07Z · 6 days · 19.97 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Superwind Galaxy** · `NGC4666` |
| Catalog display name | Superwind Galaxy |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 10.8 · 4.97′ × 1.97′ |
| Distance | — |
| Separation | 1.49967° · 89.98′ |
| Catalog description | NGC 4666 is a spiral galaxy in the equatorial constellation of Virgo, located at a distance of approximately 55 megalight-years from the Milky Way. It was discovered by the German-born astronomer William Herschel on February 22, 1784. It is a member of the Virgo II Groups, a series of galaxies and galaxy clusters strung out from the southern edge of the Virgo Supercluster. John L. E. Dreyer described it as "bright, very large, much extended 45°±, pretty suddenly brighter middle". It is a member of an interacting system with NGC 4668 and a dwarf galaxy, and belongs to a small group that also includes NGC 4632, that is known as the NGC 4666 Group. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anqr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=190.972699%20-1.9290536&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 105. [AT2026alkq](https://www.wis-tns.org/object/2026alkq) near NGC1187

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1187 as this object's host. The 0.89452° (53.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T11:18:29Z · 17 days · 20.03 L |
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

### 106. [AT2026alvn](https://www.wis-tns.org/object/2026alvn) near NGC797

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC797 as this object's host. The 0.82636° (49.58′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T06:28:35Z · 29 days · 19.87 L |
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

### 107. [AT2026amwm](https://www.wis-tns.org/object/2026amwm) near IC 3021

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
| Discovery | 2026-12-06T12:51:35Z · 10 days · 20.14 r |
| Latest public photometry | Not available in the staged feed |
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

### 108. [AT2026amwu](https://www.wis-tns.org/object/2026amwu) near IC 1894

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
| Discovery | 2026-11-29T05:59:42Z · 17 days · 20.16 r |
| Latest public photometry | Not available in the staged feed |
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

### 109. [AT2026amxb](https://www.wis-tns.org/object/2026amxb) near NGC5204

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5204 as this object's host. The 0.68838° (41.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T12:16:37Z · 19 days · 19.51 r |
| Latest public photometry | Not available in the staged feed |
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

### 110. [AT2026amxi](https://www.wis-tns.org/object/2026amxi) near NGC797

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC797 as this object's host. The 0.89725° (53.84′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T10:17:21Z · 10 days · 19.97 g |
| Latest public photometry | Not available in the staged feed |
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

### 111. [AT2026amxq](https://www.wis-tns.org/object/2026amxq) near NGC1433

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1433 as this object's host. The 0.98013° (58.81′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T12:32:20Z · 11 days · 20.52 L |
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

### 112. [AT2026amxw](https://www.wis-tns.org/object/2026amxw) near IC1898

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1898 as this object's host. The 0.87604° (52.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T12:04:25Z · 11 days · 20.44 L |
| Latest public photometry | Not available in the staged feed |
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

### 113. [AT2026amzi](https://www.wis-tns.org/object/2026amzi) near IC 197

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
| Discovery | 2026-12-07T04:05:36Z · 9 days · 20.22 i |
| Latest public photometry | Not available in the staged feed |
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

### 114. [AT2026amzm](https://www.wis-tns.org/object/2026amzm) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 0.45391° (27.23′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T12:26:55Z · 10 days · 20.32 r |
| Latest public photometry | Not available in the staged feed |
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

### 115. [AT2026anli](https://www.wis-tns.org/object/2026anli) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.77654° (46.59′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T03:42:40Z · 8 days · 24.09 r |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anli) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=63.061%20-47.467556&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 116. [AT2026anlt](https://www.wis-tns.org/object/2026anlt) near IC277

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC277 as this object's host. The 0.75315° (45.19′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:11:48Z · 10 days · 20.13 r |
| Latest public photometry | Not available in the staged feed |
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

### 117. [AT2026anmg](https://www.wis-tns.org/object/2026anmg) near NGC4414

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4414 as this object's host. The 0.93338° (56.00′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T06:28:15Z · 14 days · 19.71 L |
| Latest public photometry | Not available in the staged feed |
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

### 118. [AT2026annx](https://www.wis-tns.org/object/2026annx) near IC 1568

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1568 as this object's host. The 0.48818° (29.29′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T03:02:21Z · 9 days · 20.62 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 0.48818° · 29.29′ |
| Catalog description | NGC 4378 is a spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 2,903±24 km/s, which corresponds to a Hubble distance of 139.7 ± 9.8 Mly (42.82 ± 3.02 Mpc). Also, six non-redshift measurements give a similar distance of 136.50 ± 16.23 Mly (41.850 ± 4.975 Mpc). It was discovered by German-British astronomer William Herschel on 2 February 1786. It is a member of the Virgo Cluster, listed as VCC 785. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1568 has the different designation NGC4378 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026annx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=9.5230046%207.0207968&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 119. [SN2026aijt](https://www.wis-tns.org/object/2026aijt) near IC 673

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
| Discovery | 2026-11-03T12:53:54Z · 43 days · 19.16 r |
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

### 120. [SN2026akhj](https://www.wis-tns.org/object/2026akhj) near IC2328

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2328 as this object's host. The 1.00650° (60.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.080270448207812 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T03:36:43Z · 29 days · 19.63 wide |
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

### 121. [SN2026alyg](https://www.wis-tns.org/object/2026alyg) near NGC3229

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3229 as this object's host. The 1.83185° (109.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.092 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T10:40:37Z · 11 days · 19.54 g |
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

### 122. [SN2026amkm](https://www.wis-tns.org/object/2026amkm) near Witch Head nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Witch Head nebula as this object's host. The 1.91845° (115.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T03:47:37Z · 9 days · 19.75 cyan |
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
| Subject | **Witch Head nebula** · `LBN959` |
| Catalog display name | Witch Head nebula |
| Type / constellation | Duplicate · Eridanus |
| Catalog magnitude / angular size | — · 180′ × 60′ |
| Distance | — |
| Separation | 1.91845° · 115.11′ |
| Catalog description | faint, extremely, excessively large, irregular figure, 1779 involved, involving suddenly (abruptly) / south |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amkm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=77.9244111%20-7.0640265&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 123. [AT2026anlk](https://www.wis-tns.org/object/2026anlk) near IC656

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC656 as this object's host. The 0.83512° (50.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T04:29:40Z · 1 days · 20.32 L |
| Latest public photometry | Not available in the staged feed |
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

### 124. [AT2026anoo](https://www.wis-tns.org/object/2026anoo) near IC 2109

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 2109 as this object's host. The 0.49280° (29.57′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T04:07:30Z · 1 days · 20.01 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 2109** · `IC 2109` |
| Catalog display name | IC 418 |
| Type / constellation | Star · Ori |
| Catalog magnitude / angular size | — · — |
| Distance | 3.6 ly |
| Separation | 0.49280° · 29.57′ |
| Catalog description | IC 418, also known as the Spirograph Nebula, is a bright planetary nebula located in the constellation of Lepus about 3,600 ly away from Earth. It spans 0.3 light-years across. The central star of the planetary nebula, HD 35914, is an O-type star with a spectral type of O7fp. The nebula formed a few thousand years ago during the star's last stages of its red giant phase. Material from the star's outer layers was ejected from the star into the surrounding space. The nebula's glow is caused by the central star's ultraviolet radiation interacting with the gas. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 2109 has the different designation IC 418 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anoo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=74.4801326%200.1092465&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 125. [AT2026anoq](https://www.wis-tns.org/object/2026anoq) near IC 489

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 489 as this object's host. The 0.94241° (56.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T01:52:13Z · 6 days · 19.67 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 0.94241° · 56.54′ |
| Catalog description | IC 348 is a star-forming region in the constellation Perseus located about 1,000 light years from the Sun. Together with NGC 1333 it is part of the Perseus molecular cloud. It consists of nebulosity and an associated 2-million-year-old cluster of roughly 400 stars within an angular diameter of 20″. A later work found an older age of about 5 Million years. The most massive stars in the cluster are the binary star system HD 281159 (BD+31°643), which has a combined spectral class of B5, and is surrounded by an accretion disk. This binary is surrounded by an incomplete spherical shell open to the northwest, 50,000 AU in diameter, seen in infrared images of Spitzer and JWST. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 489 has the different designation IC 348 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anoq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=121.45046%2026.094752&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 126. [AT2026anpz](https://www.wis-tns.org/object/2026anpz) near IC3133

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC3133 as this object's host. The 0.79515° (47.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T12:26:45Z · 1 days · 19.89 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC3133** · `IC3133` |
| Catalog display name | IC3133 |
| Type / constellation | Nebula · Virgo |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.79515° · 47.71′ |
| Catalog description | extremely, excessively faint, small in angular size, diffused |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anpz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=184.4599358%208.4274976&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 127. [AT2026anqn](https://www.wis-tns.org/object/2026anqn) near NGC5665

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5665 as this object's host. The 0.84557° (50.73′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T13:33:04Z · 1 days · 19.54 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.84557° · 50.73′ |
| Catalog description | NGC 5665 is a spiral galaxy in the northern constellation of Boötes. It was discovered on January 30, 1784 by German-British astronomer William Herschel. This galaxy is located at a distance of 53.6 ± 7.7 million light-years (16.44 ± 2.37 Mpc), and is receding with a heliocentric radial velocity of 2,237 km/s. It is cataloged in Halton Arp's Atlas of Peculiar Galaxies as object number 49. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anqn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=218.9298881%208.2954189&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 128. [AT2026alvt](https://www.wis-tns.org/object/2026alvt) near NGC2090

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2090 as this object's host. The 1.30955° (78.57′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T13:44:49Z · 15 days · 20.12 L |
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

### 129. [AT2026alvu](https://www.wis-tns.org/object/2026alvu) near IC2152

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2152 as this object's host. The 1.99872° (119.92′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T14:16:54Z · 12 days · 20.04 L |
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
| Subject | **IC2152** · `IC2152` |
| Catalog display name | IC2152 |
| Type / constellation | Galaxy · Lepus |
| Catalog magnitude / angular size | 13.5 · 1.65′ × 1.15′ |
| Distance | 29,000 kpc |
| Separation | 1.99872° · 119.92′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) bright, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, several bright stars (pl.) following (eastward) |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alvu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=89.16117%20-25.1637467&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 130. [AT2026alwu](https://www.wis-tns.org/object/2026alwu) near IC676

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC676 as this object's host. The 1.86236° (111.74′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T05:16:31Z · 12 days · 19.53 L |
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

### 131. [AT2026alza](https://www.wis-tns.org/object/2026alza) near IC625

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC625 as this object's host. The 1.41563° (84.94′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T17:31:56Z · 11 days · 19.62 L |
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

### 132. [AT2026amfv](https://www.wis-tns.org/object/2026amfv) near IC983

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC983 as this object's host. The 1.62227° (97.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T13:25:51Z · 10 days · 19.73 r |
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

### 133. [AT2026amvp](https://www.wis-tns.org/object/2026amvp) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.78429° (107.06′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:32:15Z · 15 days · 23.98 F106 |
| Latest public photometry | Not available in the staged feed |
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

### 134. [AT2026amwf](https://www.wis-tns.org/object/2026amwf) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.71043° (102.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:20:38Z · 19 days · 23.31 i |
| Latest public photometry | Not available in the staged feed |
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

### 135. [AT2026amwg](https://www.wis-tns.org/object/2026amwg) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 1.87372° (112.42′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T05:23:27Z · 17 days · 23.61 i |
| Latest public photometry | Not available in the staged feed |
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

### 136. [AT2026amwx](https://www.wis-tns.org/object/2026amwx) near NGC 7448

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 7448 as this object's host. The 1.68454° (101.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T02:15:52Z · 9 days · 19.88 g |
| Latest public photometry | Not available in the staged feed |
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

### 137. [AT2026amxf](https://www.wis-tns.org/object/2026amxf) near NGC3079

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3079 as this object's host. The 1.81489° (108.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T10:20:10Z · 11 days · 20.09 g |
| Latest public photometry | Not available in the staged feed |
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

### 138. [AT2026amxz](https://www.wis-tns.org/object/2026amxz) near NGC2986

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2986 as this object's host. The 1.64335° (98.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T15:42:29Z · 11 days · 20.26 L |
| Latest public photometry | Not available in the staged feed |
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

### 139. [AT2026amyb](https://www.wis-tns.org/object/2026amyb) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.80828° (108.50′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:54:06Z · 15 days · 23.78 i |
| Latest public photometry | Not available in the staged feed |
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

### 140. [AT2026amza](https://www.wis-tns.org/object/2026amza) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.11642° (66.99′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T10:49:55Z · 17 days · 20.25 L |
| Latest public photometry | Not available in the staged feed |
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

### 141. [AT2026amzk](https://www.wis-tns.org/object/2026amzk) near NGC4293

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4293 as this object's host. The 1.24182° (74.51′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T10:40:53Z · 10 days · 20.51 g |
| Latest public photometry | Not available in the staged feed |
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

### 142. [AT2026anfr](https://www.wis-tns.org/object/2026anfr) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.26250° (75.75′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:22:42Z · 19 days · 22.8 i |
| Latest public photometry | Not available in the staged feed |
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

### 143. [AT2026annf](https://www.wis-tns.org/object/2026annf) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.86000° (111.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:26:16Z · 15 days · 24.5 F106 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.86000° · 111.60′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026annf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.4240531%2072.9694671&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 144. [AT2026anni](https://www.wis-tns.org/object/2026anni) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.90595° (114.36′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:32:05Z · 15 days · 24.43 F106 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.90595° · 114.36′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anni) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.4947234%2073.0499918&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 145. [AT2026anpw](https://www.wis-tns.org/object/2026anpw) near IC3391

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC3391 as this object's host. The 1.17487° (70.49′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T12:50:55Z · 10 days · 20.08 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC3391** · `IC3391` |
| Catalog display name | IC3391 |
| Type / constellation | Galaxy · Coma Berenices |
| Catalog magnitude / angular size | 13.7 · 1.03′ × 0.83′ |
| Distance | 29,100 kpc |
| Separation | 1.17487° · 70.49′ |
| Catalog description | considerably small in angular size, very little (adv.); long (adj.) extended, suddenly (abruptly) / south brighter middle, or in the middle faint a single star; spir? |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anpw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=187.2441685%2019.583288&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 146. [AT2026anqi](https://www.wis-tns.org/object/2026anqi) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 1.86953° (112.17′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:22:59Z · 10 days · 23.77 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.86953° · 112.17′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anqi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=51.786017%20-29.215906&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 147. [AT2026anqv](https://www.wis-tns.org/object/2026anqv) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.09878° (65.93′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:23:02Z · 19 days · 23.25 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.09878° · 65.93′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anqv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=60.569146%20-48.299631&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 148. [AT2026anqy](https://www.wis-tns.org/object/2026anqy) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.38469° (83.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:35:00Z · 15 days · 24 F106 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.38469° · 83.08′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anqy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=261.566608%2073.026737&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 149. [SN2026afkm](https://www.wis-tns.org/object/2026afkm) near IC 1827

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1827 as this object's host. The 0.19950° (11.97′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.076 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-14T07:54:38Z · 63 days · 19.82 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4138....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4138....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1827** · `IC 1827` |
| Catalog display name | NGC 2804 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 1.09′ × 0.23′ |
| Distance | — |
| Separation | 0.19950° · 11.97′ |
| Catalog description | NGC 2804 is a lenticular galaxy in the constellation of Cancer. Its velocity with respect to the cosmic microwave background is 8580 ± 20 km/s, which corresponds to a Hubble distance of 	126.55 ± 8.86 Mpc. It was discovered by British astronomer John Herschel on 24 February 1827. This galaxy was also observed by the French astronomer Stéphane Javelle on 9 April 1896, and was later added to the Index Catalogue as IC 2455. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1827 has the different designation NGC 2804 as its display name.

**Why it ranked:** confirmed high-interest transient class; older than 30 days; fainter than watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026afkm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=39.9103375%201.3615625&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 150. [AT2026amvs](https://www.wis-tns.org/object/2026amvs) near NGC1498

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1498 as this object's host. The 1.11651° (66.99′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T11:27:45Z · 7 days · 20.26 L |
| Latest public photometry | Not available in the staged feed |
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

### 151. [AT2026anjo](https://www.wis-tns.org/object/2026anjo) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.82280° (109.37′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T07:37:33Z · 2 days · 23.01 u |
| Latest public photometry | Not available in the staged feed |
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

### 152. [AT2026anjx](https://www.wis-tns.org/object/2026anjx) near Melotte 3 (MEL3)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Melotte 3 (MEL3) as this object's host. The 1.45445° (87.27′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T03:32:51Z · 5 days · 19.65 i |
| Latest public photometry | Not available in the staged feed |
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

### 153. [AT2026ankf](https://www.wis-tns.org/object/2026ankf) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.08411° (65.05′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T03:28:23Z · 1 days · 22.49 i |
| Latest public photometry | Not available in the staged feed |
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

### 154. [AT2026ankj](https://www.wis-tns.org/object/2026ankj) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.24292° (74.58′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T03:28:23Z · 1 days · 22.83 i |
| Latest public photometry | Not available in the staged feed |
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

### 155. [AT2026ankk](https://www.wis-tns.org/object/2026ankk) near IC2069

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2069 as this object's host. The 1.88045° (112.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T03:46:33Z · 1 days · 22.52 i |
| Latest public photometry | Not available in the staged feed |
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

### 156. [AT2026anla](https://www.wis-tns.org/object/2026anla) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.07672° (64.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:13:33Z · 1 days · 22.61 i |
| Latest public photometry | Not available in the staged feed |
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

### 157. [AT2026anmb](https://www.wis-tns.org/object/2026anmb) near IC1538

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1538 as this object's host. The 1.61908° (97.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T05:01:00Z · 1 days · 19.81 r |
| Latest public photometry | Not available in the staged feed |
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

### 158. [AT2026anmc](https://www.wis-tns.org/object/2026anmc) near NGC7526

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7526 as this object's host. The 1.56065° (93.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T06:01:35Z · 5 days · 20.43 g |
| Latest public photometry | Not available in the staged feed |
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

### 159. [AT2026anmi](https://www.wis-tns.org/object/2026anmi) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.43547° (86.13′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T05:56:49Z · 1 days · 22.77 i |
| Latest public photometry | Not available in the staged feed |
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

### 160. [AT2026anmj](https://www.wis-tns.org/object/2026anmj) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.36506° (81.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:01:33Z · 1 days · 23.8 r |
| Latest public photometry | Not available in the staged feed |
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

### 161. [AT2026anod](https://www.wis-tns.org/object/2026anod) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.87564° (112.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T04:09:20Z · 0 days · 21.59 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.87564° · 112.54′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anod) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.7738568%20-3.6736707&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 162. [AT2026anol](https://www.wis-tns.org/object/2026anol) near NGC2433

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2433 as this object's host. The 1.40051° (84.03′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T02:14:15Z · 1 days · 19.63 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2433** · `NGC2433` |
| Catalog display name | NGC2433 |
| Type / constellation | Nebula · Canis Minor |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.40051° · 84.03′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anol) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=116.7275169%208.3168734&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 163. [AT2026anou](https://www.wis-tns.org/object/2026anou) near IC1992

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1992 as this object's host. The 1.38696° (83.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:44:54Z · 7 days · 22.98 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.38696° · 83.22′ |
| Catalog description | stellar, pointlike |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anou) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.415846%20-50.672692&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 164. [AT2026anow](https://www.wis-tns.org/object/2026anow) near NGC4982

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4982 as this object's host. The 1.06446° (63.87′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T15:14:13Z · 4 days · 19.85 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.06446° · 63.87′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anow) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=197.9258883%20-9.8070588&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 165. [AT2026anqh](https://www.wis-tns.org/object/2026anqh) near NGC305

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC305 as this object's host. The 1.81060° (108.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T03:38:30Z · 2 days · 20.3 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.81060° · 108.64′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anqh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=12.244708%2012.284417&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 166. [AT2026anrd](https://www.wis-tns.org/object/2026anrd) near NGC1252

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1252 as this object's host. The 1.16298° (69.78′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T12:40:11Z · 7 days · 19.77 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1252** · `NGC1252` |
| Catalog display name | NGC1252 |
| Type / constellation | Open cluster · Horologium |
| Catalog magnitude / angular size | — · 7.2′ × 7.2′ |
| Distance | 0.79 kpc |
| Separation | 1.16298° · 69.78′ |
| Catalog description | NGC 1252 is a metal-poor, possible open cluster or open cluster remnant located in the constellation Horologium, containing around 20 stars. Discovered in 1834 by John Herschel, it was described by John Louis Emil Dreyer as an 8th-magnitude star surrounded by a group of 18 or 20 stars. Stars TW Horologii and HD 20286 were once considered to be part of NGC 1252, but this is now not likely. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anrd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=49.804371%20-58.045684&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 167. [AT2026alsf](https://www.wis-tns.org/object/2026alsf) near IC1606

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1606 as this object's host. The 0.86860° (52.12′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T10:14:06Z · 17 days · 20.33 L |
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

### 168. [AT2026amfz](https://www.wis-tns.org/object/2026amfz) near NGC2973

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2973 as this object's host. The 0.65712° (39.43′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T16:56:06Z · 10 days · 20.13 L |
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

### 169. [AT2026amga](https://www.wis-tns.org/object/2026amga) near Ghost of Jupiter

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Ghost of Jupiter as this object's host. The 0.72961° (43.78′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T16:30:44Z · 11 days · 20.02 L |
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

### 170. [AT2026amia](https://www.wis-tns.org/object/2026amia) near IC5275

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5275 as this object's host. The 0.96100° (57.66′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T02:20:10Z · 19 days · 20.67 g |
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

### 171. [AT2026anil](https://www.wis-tns.org/object/2026anil) near IC2997

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2997 as this object's host. The 0.90889° (54.53′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T13:06:48Z · 11 days · 20.02 r |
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

### 172. [AT2026ankp](https://www.wis-tns.org/object/2026ankp) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 0.96498° (57.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:22:48Z · 19 days · 22.18 i |
| Latest public photometry | Not available in the staged feed |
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

### 173. [AT2026anls](https://www.wis-tns.org/object/2026anls) near Goblet of Fire nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Goblet of Fire nebula as this object's host. The 0.86668° (52.00′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T03:06:58Z · 7 days · 20.26 r |
| Latest public photometry | Not available in the staged feed |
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

### 174. [SN2026afre](https://www.wis-tns.org/object/2026afre) near IC1376

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 40/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1376 as this object's host. The 0.91086° (54.65′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.02499 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-17T04:19:12Z · 60 days · 19.18 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4188....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4188....1S/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1376** · `IC1376` |
| Catalog display name | IC1376 |
| Type / constellation | Nebula · Aquarius |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.91086° · 54.65′ |
| Catalog description | no descr |

**Why it ranked:** confirmed high-interest transient class; older than 30 days; discovery magnitude in watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026afre) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=321.1869815%20-4.8317229&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 175. [AT2026amww](https://www.wis-tns.org/object/2026amww) near NGC1147

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1147 as this object's host. The 1.64827° (98.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:10:25Z · 10 days · 20.23 r |
| Latest public photometry | Not available in the staged feed |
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

### 176. [AT2026amxg](https://www.wis-tns.org/object/2026amxg) near IC 2808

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
| Discovery | 2026-12-06T12:53:38Z · 10 days · 19.98 r |
| Latest public photometry | Not available in the staged feed |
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

### 177. [AT2026amyc](https://www.wis-tns.org/object/2026amyc) near NGC7565

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7565 as this object's host. The 1.96816° (118.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T12:25:55Z · 9 days · 20.35 g |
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

### 178. [AT2026amye](https://www.wis-tns.org/object/2026amye) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 1.08180° (64.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:22:48Z · 19 days · 23.31 i |
| Latest public photometry | Not available in the staged feed |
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

### 179. [AT2026anfj](https://www.wis-tns.org/object/2026anfj) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.32850° (79.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T06:21:36Z · 10 days · 22.71 u |
| Latest public photometry | Not available in the staged feed |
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

### 180. [AT2026anfq](https://www.wis-tns.org/object/2026anfq) near Eight Burst Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Eight Burst Nebula as this object's host. The 1.92323° (115.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T17:12:01Z · 10 days · 20 L |
| Latest public photometry | Not available in the staged feed |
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

### 181. [AT2026ankc](https://www.wis-tns.org/object/2026ankc) near Spiral Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Spiral Cluster as this object's host. The 1.64734° (98.84′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:26:13Z · 10 days · 20.24 r |
| Latest public photometry | Not available in the staged feed |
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

### 182. [AT2026anlf](https://www.wis-tns.org/object/2026anlf) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.68574° (101.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:22:22Z · 10 days · 24.51 r |
| Latest public photometry | Not available in the staged feed |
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

### 183. [AT2026anlo](https://www.wis-tns.org/object/2026anlo) near Collinder 120 (CR120)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 120 (CR120) as this object's host. The 1.91812° (115.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T12:19:08Z · 10 days · 20.69 r |
| Latest public photometry | Not available in the staged feed |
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

### 184. [AT2026anoi](https://www.wis-tns.org/object/2026anoi) near Lynds Bright Nebula 870 (LBN870)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 870 (LBN870) as this object's host. The 1.21065° (72.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T04:36:30Z · 5 days · 20.29 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.21065° · 72.64′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026anoi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.1512345%20-8.1152831&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 185. [AT2026anpq](https://www.wis-tns.org/object/2026anpq) near Collinder 154 (CR154)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 154 (CR154) as this object's host. The 1.33787° (80.27′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T10:09:04Z · 11 days · 20.71 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Collinder 154 (CR154)** · `CR154` |
| Catalog display name | Collinder 154 (CR154) |
| Type / constellation | Open cluster · Gemini |
| Catalog magnitude / angular size | 8.3 · 7.5′ × 7.5′ |
| Distance | 2.48 kpc |
| Separation | 1.33787° · 80.27′ |
| Catalog description | NGC 2420 is an open cluster in the constellation Gemini. It was discovered by German-British astronomer William Herschel on 19 November 1783. The cluster is about two billion years old and it is located 10,000 light years away. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anpq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=115.9570582%2022.0126922&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 186. [AT2026anqb](https://www.wis-tns.org/object/2026anqb) near Boomerang nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Boomerang nebula as this object's host. The 1.65845° (99.51′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T12:15:58Z · 6 days · 20.55 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Boomerang nebula** · `eso172-07` |
| Catalog display name | Boomerang nebula |
| Type / constellation | Planetary nebula · Cen |
| Catalog magnitude / angular size | — · 1.45′ × 0.72′ |
| Distance | 5,000 ly |
| Separation | 1.65845° · 99.51′ |
| Catalog description | The Boomerang Nebula is a bipolar reflection young planetary nebula located approximately 5,000 light-years from Earth in the constellation Centaurus. The Boomerang Nebula (canonical name ) is a bipolar reflection young planetary nebula located approximately 5,000 light-years from Earth in the constellation Centaurus. Holmberg & Lauberts (Uppsala Observatory) and Schuster & West (European Southern Observatory (ESO))  in their survey of 1976 or earlier discovered the existence of an object at the location. Before or during 1978 I.S. Glass  discovered the object as a nebula  with G. Wegner, both of South African Astronomical Observatory, from data of the ESO Quick Blue Survey. Wegner and Glass in their paper of 1979 mentioned a "butterfly" or "bow-tie" like shape. K. N. R. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026anqb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=189.1904465%2055.7002178&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 187. [AT2026anqw](https://www.wis-tns.org/object/2026anqw) near NGC3709

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3709 as this object's host. The 1.61460° (96.88′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T12:54:52Z · 9 days · 20.52 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3709** · `NGC3709` |
| Catalog display name | NGC3709 |
| Type / constellation | Nebula · Leo |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.61460° · 96.88′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anqw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=173.4189666%20-4.6833163&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 188. [AT2026amyi](https://www.wis-tns.org/object/2026amyi) near Lynds Bright Nebula 919 (LBN919)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 34/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 919 (LBN919) as this object's host. The 0.99973° (59.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T12:39:46Z · 10 days · 20.25 L |
| Latest public photometry | Not available in the staged feed |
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

### 189. [AT2026annv](https://www.wis-tns.org/object/2026annv) near Lynds Bright Nebula 612 (LBN612)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 34/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 612 (LBN612) as this object's host. The 0.55627° (33.38′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T03:51:39Z · 11 days · 20.11 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 612 (LBN612)** · `LBN612` |
| Catalog display name | Lynds Bright Nebula 612 (LBN612) |
| Type / constellation | HII · Cassiopeia |
| Catalog magnitude / angular size | — · 13′ × 3′ |
| Distance | — |
| Separation | 0.55627° · 33.38′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026annv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=11.3838113%2050.5957383&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 190. [AT2026ajig](https://www.wis-tns.org/object/2026ajig) near IC 38

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 28/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 38 as this object's host. The 0.00563° (0.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T10:08:29Z · 34 days · 19.78 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4597....1M](https://ui.adsabs.harvard.edu/abs/2026TNSTR4597....1M/abstract) |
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
| Separation | 0.00563° · 0.34′ |
| Catalog description | IC 10 is an irregular galaxy in the constellation Cassiopeia. It was discovered by American astronomer Lewis Swift on 8 October 1887. In 1935 Nicholas Mayall became the first to suggest that the object is extragalactic. Edwin Hubble suspected it might belong to the Local Group of galaxies, but its status remained uncertain for decades. The radial velocity of IC 10 was measured in 1962, and it was found to be approaching the Milky Way at approximately 350 km/s, strengthening the evidence for its membership in the Local Group. Its membership in the group was finally confirmed in 1996 by direct measurements of its distance based on observations of Cepheids; most estimates place the galaxy 2–3 million light years from Earth, with some estimates ranging from 1.5–4.5 million light years. Despite its closeness, the galaxy is rather difficult to study because it lies near the plane of the Milky Way and is therefore  heavily obscured by interstellar matter. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 38 has the different designation IC 10 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ajig) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=9.6669921%20-15.4179125&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 191. [AT2026amrv](https://www.wis-tns.org/object/2026amrv) near Lynds Bright Nebula 639 (LBN639)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 639 (LBN639) as this object's host. The 1.53708° (92.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T13:23:39Z · 8 days · 20.1 Other |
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

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amrv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=18.0619723%2015.1959849&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 192. [AT2026amvn](https://www.wis-tns.org/object/2026amvn) near Barnard 5 (B5)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Barnard 5 (B5) as this object's host. The 1.51897° (91.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T04:16:58Z · 10 days · 19.95 i |
| Latest public photometry | Not available in the staged feed |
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

### 193. [AT2026amys](https://www.wis-tns.org/object/2026amys) near Lynds Bright Nebula 945 (LBN945)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 945 (LBN945) as this object's host. The 1.38481° (83.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T12:50:25Z · 11 days · 20.44 L |
| Latest public photometry | Not available in the staged feed |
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

### 194. [AT2026amyu](https://www.wis-tns.org/object/2026amyu) near Lynds Bright Nebula 464 (LBN464)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 464 (LBN464) as this object's host. The 1.43326° (86.00′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T19:34:20Z · 28 days · 19.93 L |
| Latest public photometry | Not available in the staged feed |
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

### 195. [AT2026angd](https://www.wis-tns.org/object/2026angd) near Lynds Bright Nebula 397 (LBN397)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 397 (LBN397) as this object's host. The 1.84534° (110.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T07:22:37Z · 12 days · 19.64 cyan |
| Latest public photometry | Not available in the staged feed |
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

### 196. [AT2026anke](https://www.wis-tns.org/object/2026anke) near Lynds Bright Nebula 525 (LBN525)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 525 (LBN525) as this object's host. The 1.30927° (78.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T02:05:39Z · 9 days · 20.21 g |
| Latest public photometry | Not available in the staged feed |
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

### 197. [SN2026afve](https://www.wis-tns.org/object/2026afve) near IC 1931

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 23/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1931 as this object's host. The 1.91599° (114.96′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.04 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-18T09:53:06Z · 59 days · 20.21 r |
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
| Subject | **IC 1931** · `IC 1931` |
| Catalog display name | NGC5162 |
| Type / constellation | Galaxy · Tau |
| Catalog magnitude / angular size | — · 0.8′ × 0.76′ |
| Distance | — |
| Separation | 1.91599° · 114.96′ |
| Catalog description | NGC 5162 is a very large spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 7125 ± 20 km/s, which corresponds to a Hubble distance of 342.8 ± 24.0 Mly (105.09 ± 7.36 Mpc). In addition, 11 non redshift measurements give a distance of 303.71 ± 12.41 Mly (93.118 ± 3.806 Mpc). The galaxy was discovered by German-British astronomer William Herschel on 15 March 1784. It was also observed by Lewis Swift on 19 April 1887, resulting in the galaxy being included twice in the New General Catalogue, as both NGC 5162 and NGC 5174. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1931 has the different designation NGC5162 as its display name.

**Why it ranked:** confirmed high-interest transient class; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026afve) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.419504%203.2619141&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 198. [SN2026agvw](https://www.wis-tns.org/object/2026agvw) near IC 489

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 20/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 489 as this object's host. The 0.73338° (44.00′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.0732 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-16T12:03:45Z · 61 days · 20.25 r |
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
| Subject | **IC 489** · `IC 489` |
| Catalog display name | IC 348 |
| Type / constellation | Star · Cnc |
| Catalog magnitude / angular size | — · 20′ × 20′ |
| Distance | — |
| Separation | 0.73338° · 44.00′ |
| Catalog description | IC 348 is a star-forming region in the constellation Perseus located about 1,000 light years from the Sun. Together with NGC 1333 it is part of the Perseus molecular cloud. It consists of nebulosity and an associated 2-million-year-old cluster of roughly 400 stars within an angular diameter of 20″. A later work found an older age of about 5 Million years. The most massive stars in the cluster are the binary star system HD 281159 (BD+31°643), which has a combined spectral class of B5, and is surrounded by an accretion disk. This binary is surrounded by an incomplete spherical shell open to the northwest, 50,000 AU in diameter, seen in infrared images of Spitzer and JWST. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 489 has the different designation IC 348 as its display name.

**Why it ranked:** confirmed high-interest transient class; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026agvw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=120.9868655%2025.4813625&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 199. [AT2026ankr](https://www.wis-tns.org/object/2026ankr) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 18/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 0.10496° (6.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-08T07:50:04Z · 38 days · 24.05 r |
| Latest public photometry | Not available in the staged feed |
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

### 200. [AT2026aitm](https://www.wis-tns.org/object/2026aitm) near NGC3675

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3675 as this object's host. The 0.94771° (56.86′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-04T11:18:04Z · 42 days · 19.81 g |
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

### 201. [AT2026amta](https://www.wis-tns.org/object/2026amta) near NGC1187

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1187 as this object's host. The 0.78362° (47.02′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-02T13:50:58Z · 44 days · 20.11 L |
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

### 202. [AT2026anks](https://www.wis-tns.org/object/2026anks) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.64912° (38.95′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T04:38:31Z · 41 days · 23.48 r |
| Latest public photometry | Not available in the staged feed |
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

### 203. [SN2026aiop](https://www.wis-tns.org/object/2026aiop) near Lynds Bright Nebula 773 (LBN773)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 12/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 773 (LBN773) as this object's host. The 0.84763° (50.86′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.062 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T07:58:48Z · 41 days · 20.23 r |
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

### 204. [AT2026amtw](https://www.wis-tns.org/object/2026amtw) near NGC1617

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1617 as this object's host. The 1.77128° (106.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T14:45:59Z · 45 days · 20.02 L |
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

### 205. [AT2026amvk](https://www.wis-tns.org/object/2026amvk) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.53282° (91.97′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:15:38Z · 47 days · 22.65 i |
| Latest public photometry | Not available in the staged feed |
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

### 206. [AT2026amwe](https://www.wis-tns.org/object/2026amwe) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.96172° (117.70′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-29T13:16:00Z · 48 days · 26.58 F158 |
| Latest public photometry | Not available in the staged feed |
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

### 207. [AT2026anfs](https://www.wis-tns.org/object/2026anfs) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.23633° (74.18′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-31T04:26:35Z · 46 days · 23.15 r |
| Latest public photometry | Not available in the staged feed |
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

### 208. [AT2026anft](https://www.wis-tns.org/object/2026anft) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.47571° (88.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-08T07:50:03Z · 38 days · 23.37 r |
| Latest public photometry | Not available in the staged feed |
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

### 209. [AT2026anko](https://www.wis-tns.org/object/2026anko) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.91481° (114.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-14T06:24:54Z · 32 days · 22.72 r |
| Latest public photometry | Not available in the staged feed |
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

### 210. [AT2026ankt](https://www.wis-tns.org/object/2026ankt) near NGC1398

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1398 as this object's host. The 1.53317° (91.99′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T05:45:40Z · 37 days · 23.3 i |
| Latest public photometry | Not available in the staged feed |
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

### 211. [AT2026anku](https://www.wis-tns.org/object/2026anku) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.64067° (98.44′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-11T05:39:18Z · 35 days · 23.8 i |
| Latest public photometry | Not available in the staged feed |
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

### 212. [AT2026anms](https://www.wis-tns.org/object/2026anms) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.04671° (62.80′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-11T17:20:47Z · 66 days · 26.73 F062 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.04671° · 62.80′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anms) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.66332%20-49.38262&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 213. [AT2026anpe](https://www.wis-tns.org/object/2026anpe) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.95940° (117.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T07:12:00Z · 40 days · 25.9 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.95940° · 117.56′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anpe) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.748663%2072.998747&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 214. [AT2026anpk](https://www.wis-tns.org/object/2026anpk) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.81320° (108.79′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-14T08:09:00Z · 63 days · 28.5 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.81320° · 108.79′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anpk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.21989%2072.999292&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 215. [AT2026anpx](https://www.wis-tns.org/object/2026anpx) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.42337° (85.40′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-11T21:43:00Z · 66 days · 25.6 F087 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.42337° · 85.40′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anpx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.125141%20-49.615443&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 216. [AT2026anqt](https://www.wis-tns.org/object/2026anqt) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.38678° (83.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:23:08Z · 47 days · 23.3 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.38678° · 83.21′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anqt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.282896%20-49.306461&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 217. [AT2026anrl](https://www.wis-tns.org/object/2026anrl) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.99008° (119.40′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-03T22:07:00Z · 74 days · 25.9 F129 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.99008° · 119.40′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anrl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.931842%2072.92534&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 218. [AT2026aiog](https://www.wis-tns.org/object/2026aiog) near Cleopatra's eye

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Cleopatra's eye as this object's host. The 0.80689° (48.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-03T07:14:48Z · 43 days · 20.42 g |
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

### 219. [AT2026anjt](https://www.wis-tns.org/object/2026anjt) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 0.61193° (36.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:23:14Z · 47 days · 23.25 g |
| Latest public photometry | Not available in the staged feed |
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

### 220. [AT2026anky](https://www.wis-tns.org/object/2026anky) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 0.86958° (52.17′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:23:14Z · 47 days · 23.71 g |
| Latest public photometry | Not available in the staged feed |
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

### 221. [AT2026anrg](https://www.wis-tns.org/object/2026anrg) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 0.76061° (45.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T05:11:33Z · 37 days · 23.07 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.76061° · 45.64′ |
| Catalog description | faint, small in angular size, considerably extended north-south, suspected |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anrg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=64.41595%20-48.163836&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 222. [AT2026amzg](https://www.wis-tns.org/object/2026amzg) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.91959° (115.18′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-10T00:00:00Z · 67 days · 27.24 F200W |
| Latest public photometry | Not available in the staged feed |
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

### 223. [AT2026ankq](https://www.wis-tns.org/object/2026ankq) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 1.08521° (65.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-31T04:26:39Z · 46 days · 22.86 r |
| Latest public photometry | Not available in the staged feed |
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

### 224. [AT2026ankw](https://www.wis-tns.org/object/2026ankw) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.62890° (97.73′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T05:46:20Z · 37 days · 22.75 i |
| Latest public photometry | Not available in the staged feed |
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
