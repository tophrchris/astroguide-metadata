# TNS transient opportunity review — 2026-12-18

> Review queue only. Nothing in this report is published as app-facing metadata or a notification.

AstroGuide catalog proximity is a smart-scope relevance filter. A **near-field match** is angular proximity only; it is not a host or physical association unless TNS explicitly supplies matching host evidence.

**Review evidence hash:** `592d61b5abf02c89`. This dated queue remains immutable evidence and keeps `reviewDecision` pending. Curated status lives in `transient-review-decisions-v1.json`; changed evidence resets an existing decision to pending. The generated runtime package includes only still-active approved decisions, so merging a synchronized review PR publishes that approved set through dynamic metadata.

## Summary

- 324 review opportunities: 11 urgent, 313 watch, 0 expired
- Recommendations: 10 approve, 314 hold, 0 reject
- 324 eligible opportunities retained; requested summary limit: all (no candidate truncation)
- 812 staged rows collapsed to 783 unique TNS objects (29 duplicate/change rows)
- 2 known contaminants rejected before cross-match

## Review queue

| Priority | Candidate | Type | Age | Disc. mag | AstroGuide subject | Separation | Relationship | Score | Action |
|---|---|---|---:|---:|---|---:|---|---:|---|
| urgent | [SN2026alzj](https://www.wis-tns.org/object/2026alzj) | SN Ia | 13 | 14.7 | IC3253 (Galaxy) | 1.95025° | near-field match | 100 | approve |
| urgent | [AT2026anfz](https://www.wis-tns.org/object/2026anfz) | transient_candidate | 5 | 18.27 | Great Nebula in Andromeda (Galaxy) | 0.01389° | near-field match | 100 | approve |
| urgent | [SN2026amiz](https://www.wis-tns.org/object/2026amiz) | SN Ia | 14 | 18.47 | IC5332 (Galaxy) | 1.66321° | near-field match | 90 | approve |
| urgent | [AT2026anfu](https://www.wis-tns.org/object/2026anfu) | transient_candidate | 5 | 18.01 | IC1864 (Galaxy) | 1.47874° | near-field match | 83 | approve |
| urgent | [AT2026anmz](https://www.wis-tns.org/object/2026anmz) | transient_candidate | 3 | 18.49 | IC4180 (Galaxy) | 1.89849° | near-field match | 83 | approve |
| urgent | [AT2026annd](https://www.wis-tns.org/object/2026annd) | transient_candidate | 7 | 18.35 | NGC5018 (Galaxy) | 1.51517° | near-field match | 83 | approve |
| urgent | [AT2026anwx](https://www.wis-tns.org/object/2026anwx) | transient_candidate | 2 | 18.28 | NGC4546 (Galaxy) | 1.56484° | near-field match | 83 | approve |
| urgent | [AT2026anxf](https://www.wis-tns.org/object/2026anxf) | transient_candidate | 3 | 18.35 | NGC 157 (Galaxy) | 1.09026° | near-field match | 83 | approve |
| urgent | [AT2026anlr](https://www.wis-tns.org/object/2026anlr) | transient_candidate | 8 | 18.25 | IC 855 (Galaxy) | 1.29807° | near-field match | 75 | hold |
| urgent | [AT2026anxl](https://www.wis-tns.org/object/2026anxl) | transient_candidate | 11 | 18.13 | IC2977 (Galaxy) | 1.53242° | near-field match | 75 | approve |
| urgent | [AT2026amjc](https://www.wis-tns.org/object/2026amjc) | transient_candidate | 12 | 18.27 | NGC6892 (Nebula) | 0.72659° | near-field match | 72 | approve |
| watch | [SN2026amtm](https://www.wis-tns.org/object/2026amtm) | SN Ia | 9 | 19.26 | IC240 (Nebula) | 0.24612° | near-field match | 90 | hold |
| watch | [SN2026anie](https://www.wis-tns.org/object/2026anie) | SN II | 4 | 19.05 | NGC1350 (Galaxy) | 1.77201° | near-field match | 88 | hold |
| watch | [SN2026alxc](https://www.wis-tns.org/object/2026alxc) | SN Ia-91bg-like | 14 | 19.44 | NGC3898 (Galaxy) | 0.84646° | near-field match | 87 | hold |
| watch | [AT2026amhs](https://www.wis-tns.org/object/2026amhs) | transient_candidate | 12 | 18.98 | IC2627 (Galaxy) | 0.02358° | near-field match | 85 | hold |
| watch | [SN2026alri](https://www.wis-tns.org/object/2026alri) | SN Ia | 16 | 19.48 | Lynds Bright Nebula 964 (LBN964) (HII) | 0.13890° | near-field match | 82 | hold |
| watch | [SN2026aktt](https://www.wis-tns.org/object/2026aktt) | SN II | 22 | 18.86 | NGC2986 (Galaxy) | 1.04778° | near-field match | 80 | hold |
| watch | [AT2026anep](https://www.wis-tns.org/object/2026anep) | transient_candidate | 6 | 19.29 | IC 3075 (Galaxy) | 0.52714° | near-field match | 80 | hold |
| watch | [AT2026anna](https://www.wis-tns.org/object/2026anna) | transient_candidate | 3 | 18.68 | IC 4243 (Galaxy) | 0.96144° | near-field match | 80 | hold |
| watch | [AT2026annb](https://www.wis-tns.org/object/2026annb) | transient_candidate | 3 | 19.35 | IC 173 (Galaxy) | 0.34179° | near-field match | 80 | hold |
| watch | [AT2026anop](https://www.wis-tns.org/object/2026anop) | transient_candidate | 3 | 18.89 | IC 4168 (Galaxy) | 0.54224° | near-field match | 80 | hold |
| watch | [AT2026anor](https://www.wis-tns.org/object/2026anor) | transient_candidate | 3 | 19.12 | NGC1385 (Galaxy) | 0.48922° | near-field match | 80 | hold |
| watch | [AT2026anqk](https://www.wis-tns.org/object/2026anqk) | transient_candidate | 6 | 19.05 | NGC3718 (Galaxy) | 0.83471° | near-field match | 80 | hold |
| watch | [AT2026anru](https://www.wis-tns.org/object/2026anru) | transient_candidate | 1 | 18.56 | IC 1417 (Galaxy) | 0.37760° | near-field match | 80 | hold |
| watch | [SN2026akll](https://www.wis-tns.org/object/2026akll) | SN Ic | 30 | 19.48 | Skull Nebula (Planetary nebula) | 0.58796° | near-field match | 77 | hold |
| watch | [SN2026anlq](https://www.wis-tns.org/object/2026anlq) | SN Ia | 6 | 20 | IC 659 (Galaxy) | 0.49285° | near-field match | 75 | hold |
| watch | [AT2026aneq](https://www.wis-tns.org/object/2026aneq) | transient_candidate | 6 | 19.46 | NGC 2207 / IC 2163 (Galaxy) | 1.83520° | near-field match | 73 | hold |
| watch | [AT2026anfv](https://www.wis-tns.org/object/2026anfv) | transient_candidate | 5 | 19.45 | Caldwell 17 (C17) (Galaxy) | 1.41876° | near-field match | 73 | hold |
| watch | [AT2026angb](https://www.wis-tns.org/object/2026angb) | transient_candidate | 5 | 19.47 | Perseus Lenticular Galaxy (Galaxy) | 1.70327° | near-field match | 73 | hold |
| watch | [AT2026anjg](https://www.wis-tns.org/object/2026anjg) | transient_candidate | 4 | 19.48 | IC 173 (Galaxy) | 1.45944° | near-field match | 73 | hold |
| watch | [AT2026anmd](https://www.wis-tns.org/object/2026anmd) | transient_candidate | 3 | 18.73 | IC4296 (Galaxy) | 1.57354° | near-field match | 73 | hold |
| watch | [AT2026anos](https://www.wis-tns.org/object/2026anos) | transient_candidate | 3 | 18.74 | IC4299 (Galaxy) | 1.63187° | near-field match | 73 | hold |
| watch | [AT2026anwq](https://www.wis-tns.org/object/2026anwq) | transient_candidate | 3 | 19.44 | IC2367 (Galaxy) | 1.27181° | near-field match | 73 | hold |
| watch | [AT2026anxg](https://www.wis-tns.org/object/2026anxg) | transient_candidate | 1 | 18.68 | NGC1340 (Galaxy) | 1.06418° | near-field match | 73 | hold |
| watch | [AT2026anyp](https://www.wis-tns.org/object/2026anyp) | transient_candidate | 1 | 19.36 | IC522 (Galaxy) | 1.76619° | near-field match | 73 | hold |
| watch | [AT2026alzc](https://www.wis-tns.org/object/2026alzc) | transient_candidate | 13 | 19.22 | IC2507 (Galaxy) | 0.71997° | near-field match | 72 | hold |
| watch | [AT2026amgv](https://www.wis-tns.org/object/2026amgv) | transient_candidate | 12 | 18.72 | NGC5746 (Galaxy) | 0.75150° | near-field match | 72 | hold |
| watch | [AT2026amlf](https://www.wis-tns.org/object/2026amlf) | transient_candidate | 21 | 18.8 | IC 943 (Galaxy) | 0.89027° | near-field match | 72 | hold |
| watch | [AT2026anfp](https://www.wis-tns.org/object/2026anfp) | transient_candidate | 13 | 19.37 | NGC2640 (Galaxy) | 0.58706° | near-field match | 72 | hold |
| watch | [SN2026amkr](https://www.wis-tns.org/object/2026amkr) | SN Ic | 13 | 19.09 | Eskimo or Clown Nebula (Planetary nebula) | 1.95356° | near-field match | 70 | hold |
| watch | [SN2026ampd](https://www.wis-tns.org/object/2026ampd) | SN Ia-91T-like | 13 | 18.65 | IC2013 (Nebula) | 1.67138° | near-field match | 70 | hold |
| watch | [SN2026amwc](https://www.wis-tns.org/object/2026amwc) | SN II | 8 | 19.05 | NGC4982 (Nebula) | 1.47424° | near-field match | 70 | hold |
| watch | [AT2026anwr](https://www.wis-tns.org/object/2026anwr) | transient_candidate | 3 | 19.12 | Collinder 153 (CR153) (Open cluster) | 0.77714° | near-field match | 70 | hold |
| watch | [SN2026alyc](https://www.wis-tns.org/object/2026alyc) | SN Ia | 20 | 20.02 | NGC2787 (Galaxy) | 0.29550° | near-field match | 67 | hold |
| watch | [SN2026amom](https://www.wis-tns.org/object/2026amom) | SN Ia-91T-like | 17 | 21.61 | NGC1527 (Galaxy) | 0.72662° | near-field match | 67 | hold |
| watch | [AT2026alis](https://www.wis-tns.org/object/2026alis) | transient_candidate | 19 | 18.82 | Atoms For Peace Galaxy (Galaxy) | 1.84454° | near-field match | 65 | hold |
| watch | [AT2026alzk](https://www.wis-tns.org/object/2026alzk) | transient_candidate | 13 | 19.39 | NGC7184 (Galaxy) | 1.80814° | near-field match | 65 | hold |
| watch | [AT2026amhu](https://www.wis-tns.org/object/2026amhu) | transient_candidate | 11 | 22.25 | NGC1399 (Galaxy) | 0.07355° | near-field match | 65 | hold |
| watch | [AT2026amxx](https://www.wis-tns.org/object/2026amxx) | transient_candidate | 8 | 19.43 | NGC3621 (Galaxy) | 1.04981° | near-field match | 65 | hold |
| watch | [AT2026amzr](https://www.wis-tns.org/object/2026amzr) | transient_candidate | 9 | 19.26 | NGC1400 (Galaxy) | 1.45362° | near-field match | 65 | hold |
| watch | [AT2026anok](https://www.wis-tns.org/object/2026anok) | transient_candidate | 8 | 18.83 | IC971 (Galaxy) | 1.40691° | near-field match | 65 | hold |
| watch | [AT2026anxu](https://www.wis-tns.org/object/2026anxu) | transient_candidate | 5 | 17.55 | van den Bergh 151 (VDB151) (Nebula) | 1.46967° | near-field match | 65 | hold |
| watch | [AT2026ange](https://www.wis-tns.org/object/2026ange) | transient_candidate | 6 | 18.62 | IC5366 (Nebula) | 1.06009° | near-field match | 63 | hold |
| watch | [AT2026ankb](https://www.wis-tns.org/object/2026ankb) | transient_candidate | 6 | 19.33 | NGC1927 (Nebula) | 1.36868° | near-field match | 63 | hold |
| watch | [AT2026anpd](https://www.wis-tns.org/object/2026anpd) | transient_candidate | 3 | 18.92 | Collinder 79 (CR79) (Open cluster) | 1.80413° | near-field match | 63 | hold |
| watch | [AT2026anrq](https://www.wis-tns.org/object/2026anrq) | transient_candidate | 2 | 18.74 | NGC2248 (Nebula) | 1.60729° | near-field match | 63 | hold |
| watch | [AT2026anwn](https://www.wis-tns.org/object/2026anwn) | transient_candidate | 3 | 19.83 | IC2997 (Nebula) | 0.24396° | near-field match | 63 | hold |
| watch | [AT2026anwo](https://www.wis-tns.org/object/2026anwo) | transient_candidate | 1 | 19.11 | NGC2901 (Nebula) | 1.01583° | near-field match | 63 | hold |
| watch | [AT2026anww](https://www.wis-tns.org/object/2026anww) | transient_candidate | 1 | 19.1 | IC 3800 (CiG) | 1.04868° | near-field match | 63 | hold |
| watch | [AT2026anxd](https://www.wis-tns.org/object/2026anxd) | transient_candidate | 2 | 19.14 | IC884 (Nebula) | 1.45056° | near-field match | 63 | hold |
| watch | [AT2026anzb](https://www.wis-tns.org/object/2026anzb) | transient_candidate | 2 | 18.84 | NGC7134 (Nebula) | 1.29581° | near-field match | 63 | hold |
| watch | [AT2026anzp](https://www.wis-tns.org/object/2026anzp) | transient_candidate | 0 | 19.06 | IC1538 (Nebula) | 1.71084° | near-field match | 63 | hold |
| watch | [SN2026akud](https://www.wis-tns.org/object/2026akud) | SN Ia | 26 | 19.47 | Lynds Bright Nebula 853 (LBN853) (HII) | 1.82500° | near-field match | 62 | hold |
| watch | [AT2026alzl](https://www.wis-tns.org/object/2026alzl) | transient_candidate | 13 | 18.54 | NGC7134 (Nebula) | 0.84642° | near-field match | 62 | hold |
| watch | [AT2026angc](https://www.wis-tns.org/object/2026angc) | transient_candidate | 5 | 19.29 | Lynds Dark Nebula 1274 (LDN1274) (Dark nebula) | 0.80514° | near-field match | 62 | hold |
| watch | [AT2026anyr](https://www.wis-tns.org/object/2026anyr) | transient_candidate | 1 | 19.45 | Lynds Bright Nebula 715 (LBN715) (HII) | 0.84386° | near-field match | 62 | hold |
| watch | [SN2026ajcp](https://www.wis-tns.org/object/2026ajcp) | SN II | 38 | 17.76 | NGC 4517 (Galaxy) | 0.80621° | near-field match | 60 | hold |
| watch | [SN2026allr](https://www.wis-tns.org/object/2026allr) | SN Ia | 19 | 19.69 | NGC772 (Galaxy) | 1.18481° | near-field match | 60 | hold |
| watch | [SN2026alwq](https://www.wis-tns.org/object/2026alwq) | SN Ia | 13 | 19.62 | IC 1738 (Galaxy) | 1.06565° | near-field match | 60 | hold |
| watch | [SN2026alxp](https://www.wis-tns.org/object/2026alxp) | SN Ia | 26 | 20.75 | NGC3193 (Galaxy) | 1.67103° | near-field match | 60 | hold |
| watch | [AT2026anit](https://www.wis-tns.org/object/2026anit) | transient_candidate | 4 | 19.64 | IC 3994 (Galaxy) | 0.66875° | near-field match | 60 | hold |
| watch | [AT2026anjm](https://www.wis-tns.org/object/2026anjm) | transient_candidate | 6 | 20.96 | NGC2549 (Galaxy) | 0.93344° | near-field match | 60 | hold |
| watch | [AT2026anlb](https://www.wis-tns.org/object/2026anlb) | transient_candidate | 3 | 22.31 | IC2000 (Galaxy) | 0.59375° | near-field match | 60 | hold |
| watch | [AT2026anly](https://www.wis-tns.org/object/2026anly) | transient_candidate | 3 | 20.18 | IC343 (Galaxy) | 0.53025° | near-field match | 60 | hold |
| watch | [AT2026anmq](https://www.wis-tns.org/object/2026anmq) | transient_candidate | 3 | 22.03 | NGC1374 (Galaxy) | 0.76393° | near-field match | 60 | hold |
| watch | [AT2026annt](https://www.wis-tns.org/object/2026annt) | transient_candidate | 3 | 19.54 | IC1558 (Galaxy) | 0.95657° | near-field match | 60 | hold |
| watch | [AT2026annw](https://www.wis-tns.org/object/2026annw) | transient_candidate | 7 | 20.78 | Silver Sliver Galaxy (Galaxy) | 0.56181° | near-field match | 60 | hold |
| watch | [AT2026anpb](https://www.wis-tns.org/object/2026anpb) | transient_candidate | 6 | 20.71 | NGC 2207 / IC 2163 (Galaxy) | 0.50096° | near-field match | 60 | hold |
| watch | [AT2026anqa](https://www.wis-tns.org/object/2026anqa) | transient_candidate | 6 | 20.33 | NGC4013 (Galaxy) | 0.40218° | near-field match | 60 | hold |
| watch | [AT2026anqx](https://www.wis-tns.org/object/2026anqx) | transient_candidate | 6 | 20.34 | IC724 (Galaxy) | 0.31778° | near-field match | 60 | hold |
| watch | [AT2026anrc](https://www.wis-tns.org/object/2026anrc) | transient_candidate | 6 | 19.97 | IC651 (Galaxy) | 0.69093° | near-field match | 60 | hold |
| watch | [AT2026anrt](https://www.wis-tns.org/object/2026anrt) | transient_candidate | 2 | 21.62 | NGC1574 (Galaxy) | 0.67035° | near-field match | 60 | hold |
| watch | [AT2026anrx](https://www.wis-tns.org/object/2026anrx) | transient_candidate | 7 | 20.26 | NGC 2207 / IC 2163 (Galaxy) | 0.41160° | near-field match | 60 | hold |
| watch | [AT2026anti](https://www.wis-tns.org/object/2026anti) | transient_candidate | 2 | 23.04 | NGC1672 (Galaxy) | 0.69919° | near-field match | 60 | hold |
| watch | [AT2026ants](https://www.wis-tns.org/object/2026ants) | transient_candidate | 1 | 22.83 | IC2006 (Galaxy) | 0.51746° | near-field match | 60 | hold |
| watch | [AT2026anwv](https://www.wis-tns.org/object/2026anwv) | transient_candidate | 1 | 19.66 | IC 3263 (Galaxy) | 0.25463° | near-field match | 60 | hold |
| watch | [AT2026aobj](https://www.wis-tns.org/object/2026aobj) | transient_candidate | 2 | 19.65 | NGC4457 (Galaxy) | 0.61991° | near-field match | 60 | hold |
| watch | [AT2026aobv](https://www.wis-tns.org/object/2026aobv) | transient_candidate | 2 | 19.59 | IC 1938 (Galaxy) | 0.51381° | near-field match | 60 | hold |
| watch | [AT2026aoby](https://www.wis-tns.org/object/2026aoby) | transient_candidate | 7 | 19.98 | IC65 (Galaxy) | 0.62994° | near-field match | 60 | hold |
| watch | [AT2026amks](https://www.wis-tns.org/object/2026amks) | transient_candidate | 21 | 19.28 | IC765 (Nebula) | 1.72648° | near-field match | 55 | hold |
| watch | [AT2026anoa](https://www.wis-tns.org/object/2026anoa) | transient_candidate | 12 | 19.37 | Messier 30 (M30) (Globular cluster) | 1.15981° | near-field match | 55 | hold |
| watch | [AT2026anrr](https://www.wis-tns.org/object/2026anrr) | transient_candidate | 2 | 18.72 | Sharpless 285 (SH2-285) (HII) | 1.18726° | near-field match | 55 | hold |
| watch | [AT2026anws](https://www.wis-tns.org/object/2026anws) | transient_candidate | 2 | 19.32 | Sharpless 313 (SH2-313) (HII) | 1.27849° | near-field match | 55 | hold |
| watch | [AT2026anyw](https://www.wis-tns.org/object/2026anyw) | transient_candidate | 12 | 18.66 | Caldwell 47 (C47) (Globular cluster) | 1.98747° | near-field match | 55 | hold |
| watch | [AT2026amft](https://www.wis-tns.org/object/2026amft) | transient_candidate | 12 | 19.02 | Sharpless 130 (SH2-130) (HII) | 0.30871° | near-field match | 54 | hold |
| watch | [SN2026agvn](https://www.wis-tns.org/object/2026agvn) | SN II | 54 | 18.12 | NGC3486 (Galaxy) | 1.16840° | near-field match | 53 | hold |
| watch | [AT2026anfi](https://www.wis-tns.org/object/2026anfi) | transient_candidate | 7 | 20.59 | IC 1880 (Galaxy) | 1.05828° | near-field match | 53 | hold |
| watch | [AT2026angf](https://www.wis-tns.org/object/2026angf) | transient_candidate | 7 | 20.06 | IC5152 (Galaxy) | 1.63195° | near-field match | 53 | hold |
| watch | [AT2026anjw](https://www.wis-tns.org/object/2026anjw) | transient_candidate | 4 | 19.71 | IC 1639 (Galaxy) | 1.11905° | near-field match | 53 | hold |
| watch | [AT2026anjy](https://www.wis-tns.org/object/2026anjy) | transient_candidate | 4 | 19.59 | IC48 (Galaxy) | 1.48525° | near-field match | 53 | hold |
| watch | [AT2026ankh](https://www.wis-tns.org/object/2026ankh) | transient_candidate | 3 | 23.1 | NGC1302 (Galaxy) | 1.67808° | near-field match | 53 | hold |
| watch | [AT2026ankz](https://www.wis-tns.org/object/2026ankz) | transient_candidate | 3 | 21.74 | NGC1527 (Galaxy) | 1.07241° | near-field match | 53 | hold |
| watch | [AT2026anlm](https://www.wis-tns.org/object/2026anlm) | transient_candidate | 6 | 19.88 | NGC3198 (Galaxy) | 1.56182° | near-field match | 53 | hold |
| watch | [AT2026anlw](https://www.wis-tns.org/object/2026anlw) | transient_candidate | 3 | 19.9 | NGC4030 (Galaxy) | 1.69835° | near-field match | 53 | hold |
| watch | [AT2026anma](https://www.wis-tns.org/object/2026anma) | transient_candidate | 3 | 20.08 | SN 1994I (Galaxy) | 1.91785° | near-field match | 53 | hold |
| watch | [AT2026anmt](https://www.wis-tns.org/object/2026anmt) | transient_candidate | 3 | 19.88 | NGC4179 (Galaxy) | 1.14000° | near-field match | 53 | hold |
| watch | [AT2026anmx](https://www.wis-tns.org/object/2026anmx) | transient_candidate | 3 | 19.71 | IC 3591 (Galaxy) | 1.71841° | near-field match | 53 | hold |
| watch | [AT2026annc](https://www.wis-tns.org/object/2026annc) | transient_candidate | 3 | 19.75 | IC 2947 (Galaxy) | 1.20222° | near-field match | 53 | hold |
| watch | [AT2026anns](https://www.wis-tns.org/object/2026anns) | transient_candidate | 4 | 20.58 | NGC 2207 / IC 2163 (Galaxy) | 1.99088° | near-field match | 53 | hold |
| watch | [AT2026annu](https://www.wis-tns.org/object/2026annu) | transient_candidate | 7 | 20.06 | IC 1568 (Galaxy) | 1.70469° | near-field match | 53 | hold |
| watch | [AT2026anoe](https://www.wis-tns.org/object/2026anoe) | transient_candidate | 2 | 22.29 | NGC1425 (Galaxy) | 1.96957° | near-field match | 53 | hold |
| watch | [AT2026anox](https://www.wis-tns.org/object/2026anox) | transient_candidate | 6 | 20.75 | NGC3189 (Galaxy) | 1.09603° | near-field match | 53 | hold |
| watch | [AT2026anqo](https://www.wis-tns.org/object/2026anqo) | transient_candidate | 3 | 19.72 | IC 892 (Galaxy) | 1.50479° | near-field match | 53 | hold |
| watch | [AT2026anse](https://www.wis-tns.org/object/2026anse) | transient_candidate | 3 | 20.15 | IC 1880 (Galaxy) | 1.18990° | near-field match | 53 | hold |
| watch | [AT2026antv](https://www.wis-tns.org/object/2026antv) | transient_candidate | 1 | 23.18 | IC2006 (Galaxy) | 1.51416° | near-field match | 53 | hold |
| watch | [AT2026anue](https://www.wis-tns.org/object/2026anue) | transient_candidate | 1 | 23.12 | NGC1425 (Galaxy) | 1.19452° | near-field match | 53 | hold |
| watch | [AT2026anxe](https://www.wis-tns.org/object/2026anxe) | transient_candidate | 2 | 20.32 | NGC797 (Galaxy) | 1.58033° | near-field match | 53 | hold |
| watch | [AT2026anxm](https://www.wis-tns.org/object/2026anxm) | transient_candidate | 3 | 19.67 | NGC3621 (Galaxy) | 1.66620° | near-field match | 53 | hold |
| watch | [AT2026anxr](https://www.wis-tns.org/object/2026anxr) | transient_candidate | 3 | 20.17 | IC651 (Galaxy) | 1.86246° | near-field match | 53 | hold |
| watch | [AT2026anxy](https://www.wis-tns.org/object/2026anxy) | transient_candidate | 1 | 19.55 | IC2582 (Galaxy) | 1.53900° | near-field match | 53 | hold |
| watch | [AT2026anyq](https://www.wis-tns.org/object/2026anyq) | transient_candidate | 2 | 20.08 | Caldwell 45 (C45) (Galaxy) | 1.27667° | near-field match | 53 | hold |
| watch | [AT2026anyx](https://www.wis-tns.org/object/2026anyx) | transient_candidate | 2 | 19.84 | IC 963 (Galaxy) | 1.19206° | near-field match | 53 | hold |
| watch | [AT2026anyy](https://www.wis-tns.org/object/2026anyy) | transient_candidate | 1 | 22.75 | NGC1340 (Galaxy) | 1.99434° | near-field match | 53 | hold |
| watch | [AT2026anzo](https://www.wis-tns.org/object/2026anzo) | transient_candidate | 4 | 20.3 | NGC821 (Galaxy) | 1.42677° | near-field match | 53 | hold |
| watch | [AT2026anzu](https://www.wis-tns.org/object/2026anzu) | transient_candidate | 7 | 22.27 | NGC3423 (Galaxy) | 1.54777° | near-field match | 53 | hold |
| watch | [AT2026aobe](https://www.wis-tns.org/object/2026aobe) | transient_candidate | 0 | 23.38 | NGC1398 (Galaxy) | 1.08882° | near-field match | 53 | hold |
| watch | [AT2026amxq](https://www.wis-tns.org/object/2026amxq) | transient_candidate | 13 | 20.52 | NGC1433 (Galaxy) | 0.98013° | near-field match | 52 | hold |
| watch | [AT2026amxw](https://www.wis-tns.org/object/2026amxw) | transient_candidate | 13 | 20.44 | IC1898 (Galaxy) | 0.87616° | near-field match | 52 | hold |
| watch | [AT2026amyj](https://www.wis-tns.org/object/2026amyj) | transient_candidate | 9 | 20.3 | IC438 (Galaxy) | 0.54929° | near-field match | 52 | hold |
| watch | [AT2026anli](https://www.wis-tns.org/object/2026anli) | transient_candidate | 10 | 24.09 | NGC1527 (Galaxy) | 0.77654° | near-field match | 52 | hold |
| watch | [AT2026anlt](https://www.wis-tns.org/object/2026anlt) | transient_candidate | 12 | 20.13 | IC277 (Galaxy) | 0.75315° | near-field match | 52 | hold |
| watch | [AT2026anlu](https://www.wis-tns.org/object/2026anlu) | transient_candidate | 8 | 20.05 | NGC5363 (Galaxy) | 0.71113° | near-field match | 52 | hold |
| watch | [AT2026anmg](https://www.wis-tns.org/object/2026anmg) | transient_candidate | 16 | 19.71 | NGC4414 (Galaxy) | 0.93338° | near-field match | 52 | hold |
| watch | [AT2026annx](https://www.wis-tns.org/object/2026annx) | transient_candidate | 11 | 20.62 | IC 1568 (Galaxy) | 0.48818° | near-field match | 52 | hold |
| watch | [AT2026anup](https://www.wis-tns.org/object/2026anup) | transient_candidate | 30 | 21.38 | NGC3521 (Galaxy) | 0.67503° | near-field match | 52 | hold |
| watch | [AT2026anuu](https://www.wis-tns.org/object/2026anuu) | transient_candidate | 11 | 20.28 | IC 632 (Galaxy) | 0.31995° | near-field match | 52 | hold |
| watch | [AT2026anuz](https://www.wis-tns.org/object/2026anuz) | transient_candidate | 20 | 21.95 | IC 1749 (Galaxy) | 0.64562° | near-field match | 52 | hold |
| watch | [AT2026anvh](https://www.wis-tns.org/object/2026anvh) | transient_candidate | 9 | 22.59 | IC 1481 (Galaxy) | 0.86143° | near-field match | 52 | hold |
| watch | [AT2026anvj](https://www.wis-tns.org/object/2026anvj) | transient_candidate | 9 | 22.37 | IC 70 (Galaxy) | 0.33591° | near-field match | 52 | hold |
| watch | [AT2026anwf](https://www.wis-tns.org/object/2026anwf) | transient_candidate | 16 | 21.69 | NGC3953 (Galaxy) | 0.89435° | near-field match | 52 | hold |
| watch | [AT2026anwg](https://www.wis-tns.org/object/2026anwg) | transient_candidate | 16 | 21.31 | NGC4026 (Galaxy) | 0.83989° | near-field match | 52 | hold |
| watch | [AT2026anwj](https://www.wis-tns.org/object/2026anwj) | transient_candidate | 11 | 20.94 | NGC2841 (Galaxy) | 0.90992° | near-field match | 52 | hold |
| watch | [AT2026aoap](https://www.wis-tns.org/object/2026aoap) | transient_candidate | 16 | 21.46 | NGC2950 (Galaxy) | 0.55095° | near-field match | 52 | hold |
| watch | [AT2026aobz](https://www.wis-tns.org/object/2026aobz) | transient_candidate | 19 | 23.46 | NGC1398 (Galaxy) | 0.89720° | near-field match | 52 | hold |
| watch | [SN2026aijt](https://www.wis-tns.org/object/2026aijt) | SN Ia | 45 | 19.16 | IC 673 (Galaxy) | 0.58117° | near-field match | 50 | hold |
| watch | [SN2026alyg](https://www.wis-tns.org/object/2026alyg) | SN Ia | 13 | 19.54 | NGC3229 (Nebula) | 1.83185° | near-field match | 50 | hold |
| watch | [SN2026amkm](https://www.wis-tns.org/object/2026amkm) | SN Ia | 11 | 19.75 | Witch Head nebula (Duplicate) | 1.91847° | near-field match | 50 | hold |
| watch | [AT2026anlk](https://www.wis-tns.org/object/2026anlk) | transient_candidate | 3 | 20.32 | IC656 (Nebula) | 0.83512° | near-field match | 50 | hold |
| watch | [AT2026anoo](https://www.wis-tns.org/object/2026anoo) | transient_candidate | 3 | 20.01 | IC 2109 (Star) | 0.49280° | near-field match | 50 | hold |
| watch | [AT2026anpz](https://www.wis-tns.org/object/2026anpz) | transient_candidate | 3 | 19.89 | IC3133 (Nebula) | 0.79515° | near-field match | 50 | hold |
| watch | [AT2026anqn](https://www.wis-tns.org/object/2026anqn) | transient_candidate | 3 | 19.54 | NGC5665 (Nebula) | 0.84557° | near-field match | 50 | hold |
| watch | [AT2026ansi](https://www.wis-tns.org/object/2026ansi) | transient_candidate | 1 | 22.53 | NGC894 (Nebula) | 0.62490° | near-field match | 50 | hold |
| watch | [AT2026ansl](https://www.wis-tns.org/object/2026ansl) | transient_candidate | 1 | 22.75 | NGC894 (Nebula) | 0.99978° | near-field match | 50 | hold |
| watch | [AT2026alhu](https://www.wis-tns.org/object/2026alhu) | transient_candidate | 17 | 19.72 | Caldwell 70 (C70) (Galaxy) | 1.18634° | near-field match | 45 | hold |
| watch | [AT2026alvu](https://www.wis-tns.org/object/2026alvu) | transient_candidate | 14 | 20.04 | IC2152 (Galaxy) | 1.99872° | near-field match | 45 | hold |
| watch | [AT2026alwu](https://www.wis-tns.org/object/2026alwu) | transient_candidate | 14 | 19.53 | IC676 (Galaxy) | 1.86236° | near-field match | 45 | hold |
| watch | [AT2026alza](https://www.wis-tns.org/object/2026alza) | transient_candidate | 13 | 19.62 | IC625 (Galaxy) | 1.41563° | near-field match | 45 | hold |
| watch | [AT2026amfv](https://www.wis-tns.org/object/2026amfv) | transient_candidate | 12 | 19.73 | IC983 (Galaxy) | 1.62227° | near-field match | 45 | hold |
| watch | [AT2026amge](https://www.wis-tns.org/object/2026amge) | transient_candidate | 18 | 20.23 | NGC779 (Galaxy) | 1.86986° | near-field match | 45 | hold |
| watch | [AT2026amtr](https://www.wis-tns.org/object/2026amtr) | transient_candidate | 12 | 20.31 | IC2163 (Galaxy) | 1.20836° | near-field match | 45 | hold |
| watch | [AT2026amxf](https://www.wis-tns.org/object/2026amxf) | transient_candidate | 13 | 20.09 | NGC3079 (Galaxy) | 1.81488° | near-field match | 45 | hold |
| watch | [AT2026amyt](https://www.wis-tns.org/object/2026amyt) | transient_candidate | 9 | 19.99 | NGC1964 (Galaxy) | 1.64697° | near-field match | 45 | hold |
| watch | [AT2026anfr](https://www.wis-tns.org/object/2026anfr) | transient_candidate | 21 | 22.8 | NGC1527 (Galaxy) | 1.26250° | near-field match | 45 | hold |
| watch | [AT2026anll](https://www.wis-tns.org/object/2026anll) | transient_candidate | 8 | 20.55 | IC598 (Galaxy) | 1.02821° | near-field match | 45 | hold |
| watch | [AT2026anmh](https://www.wis-tns.org/object/2026anmh) | transient_candidate | 9 | 24.08 | NGC1527 (Galaxy) | 1.49964° | near-field match | 45 | hold |
| watch | [AT2026anmu](https://www.wis-tns.org/object/2026anmu) | transient_candidate | 8 | 19.75 | NGC4802 (Galaxy) | 1.61219° | near-field match | 45 | hold |
| watch | [AT2026annf](https://www.wis-tns.org/object/2026annf) | transient_candidate | 17 | 24.5 | NGC6340 (Galaxy) | 1.86000° | near-field match | 45 | hold |
| watch | [AT2026anni](https://www.wis-tns.org/object/2026anni) | transient_candidate | 17 | 24.43 | NGC6340 (Galaxy) | 1.90595° | near-field match | 45 | hold |
| watch | [AT2026anpw](https://www.wis-tns.org/object/2026anpw) | transient_candidate | 12 | 20.08 | IC3391 (Galaxy) | 1.17487° | near-field match | 45 | hold |
| watch | [AT2026anqi](https://www.wis-tns.org/object/2026anqi) | transient_candidate | 12 | 23.77 | NGC1340 (Galaxy) | 1.86953° | near-field match | 45 | hold |
| watch | [AT2026anqr](https://www.wis-tns.org/object/2026anqr) | transient_candidate | 8 | 19.97 | Superwind Galaxy (Galaxy) | 1.49967° | near-field match | 45 | hold |
| watch | [AT2026anqv](https://www.wis-tns.org/object/2026anqv) | transient_candidate | 21 | 23.25 | NGC1527 (Galaxy) | 1.09878° | near-field match | 45 | hold |
| watch | [AT2026anqy](https://www.wis-tns.org/object/2026anqy) | transient_candidate | 17 | 24 | NGC6340 (Galaxy) | 1.38469° | near-field match | 45 | hold |
| watch | [AT2026ansa](https://www.wis-tns.org/object/2026ansa) | transient_candidate | 11 | 20.64 | NGC 1954 (Galaxy) | 1.58031° | near-field match | 45 | hold |
| watch | [AT2026ansz](https://www.wis-tns.org/object/2026ansz) | transient_candidate | 17 | 25.9 | NGC6340 (Galaxy) | 1.82790° | near-field match | 45 | hold |
| watch | [AT2026anta](https://www.wis-tns.org/object/2026anta) | transient_candidate | 17 | 26.6 | NGC6340 (Galaxy) | 1.73649° | near-field match | 45 | hold |
| watch | [AT2026anto](https://www.wis-tns.org/object/2026anto) | transient_candidate | 11 | 20.24 | Caldwell 7 (C7) (Galaxy) | 1.78056° | near-field match | 45 | hold |
| watch | [AT2026anui](https://www.wis-tns.org/object/2026anui) | transient_candidate | 8 | 22.03 | Local Group (Galaxy) | 1.79018° | near-field match | 45 | hold |
| watch | [AT2026anum](https://www.wis-tns.org/object/2026anum) | transient_candidate | 26 | 21.8 | Local Group (Galaxy) | 1.10054° | near-field match | 45 | hold |
| watch | [AT2026anuy](https://www.wis-tns.org/object/2026anuy) | transient_candidate | 16 | 22.05 | IC 1507 (Galaxy) | 1.07665° | near-field match | 45 | hold |
| watch | [AT2026anvb](https://www.wis-tns.org/object/2026anvb) | transient_candidate | 16 | 22.73 | IC 5374 (Galaxy) | 1.23432° | near-field match | 45 | hold |
| watch | [AT2026anvk](https://www.wis-tns.org/object/2026anvk) | transient_candidate | 9 | 22.49 | IC 74 (Galaxy) | 1.31219° | near-field match | 45 | hold |
| watch | [AT2026anvm](https://www.wis-tns.org/object/2026anvm) | transient_candidate | 8 | 22.22 | IC 5374 (Galaxy) | 1.84847° | near-field match | 45 | hold |
| watch | [AT2026anwc](https://www.wis-tns.org/object/2026anwc) | transient_candidate | 19 | 21.3 | NGC3556 (Galaxy) | 1.95686° | near-field match | 45 | hold |
| watch | [AT2026anwk](https://www.wis-tns.org/object/2026anwk) | transient_candidate | 9 | 21.55 | NGC2549 (Galaxy) | 1.93806° | near-field match | 45 | hold |
| watch | [AT2026anwl](https://www.wis-tns.org/object/2026anwl) | transient_candidate | 8 | 20.34 | NGC4689 (Galaxy) | 1.57289° | near-field match | 45 | hold |
| watch | [AT2026anyn](https://www.wis-tns.org/object/2026anyn) | transient_candidate | 17 | 26.31 | NGC6340 (Galaxy) | 1.75286° | near-field match | 45 | hold |
| watch | [AT2026anzk](https://www.wis-tns.org/object/2026anzk) | transient_candidate | 13 | 20.34 | NGC 2782 (Galaxy) | 1.65222° | near-field match | 45 | hold |
| watch | [AT2026anzy](https://www.wis-tns.org/object/2026anzy) | transient_candidate | 14 | 20.91 | IC 673 (Galaxy) | 1.29389° | near-field match | 45 | hold |
| watch | [AT2026anzz](https://www.wis-tns.org/object/2026anzz) | transient_candidate | 14 | 22.35 | IC 673 (Galaxy) | 1.87263° | near-field match | 45 | hold |
| watch | [AT2026aoaa](https://www.wis-tns.org/object/2026aoaa) | transient_candidate | 14 | 21.16 | IC 673 (Galaxy) | 1.23253° | near-field match | 45 | hold |
| watch | [AT2026aoae](https://www.wis-tns.org/object/2026aoae) | transient_candidate | 9 | 21.96 | IC 632 (Galaxy) | 1.91359° | near-field match | 45 | hold |
| watch | [AT2026aoaq](https://www.wis-tns.org/object/2026aoaq) | transient_candidate | 16 | 21.93 | NGC 2903 (Galaxy) | 1.84266° | near-field match | 45 | hold |
| watch | [SN2026afkm](https://www.wis-tns.org/object/2026afkm) | SN Ia | 65 | 19.82 | IC 1827 (Galaxy) | 0.19950° | near-field match | 43 | hold |
| watch | [SN2026ajyd](https://www.wis-tns.org/object/2026ajyd) | SN II | 32 | 19.16 | IC600 (Galaxy) | 1.36880° | near-field match | 43 | hold |
| watch | [AT2026anjo](https://www.wis-tns.org/object/2026anjo) | transient_candidate | 4 | 23.01 | NGC3123 (Nebula) | 1.82280° | near-field match | 43 | hold |
| watch | [AT2026anjx](https://www.wis-tns.org/object/2026anjx) | transient_candidate | 7 | 19.65 | Melotte 3 (MEL3) (Globular cluster) | 1.45445° | near-field match | 43 | hold |
| watch | [AT2026ankf](https://www.wis-tns.org/object/2026ankf) | transient_candidate | 3 | 22.49 | NGC894 (Nebula) | 1.08411° | near-field match | 43 | hold |
| watch | [AT2026ankj](https://www.wis-tns.org/object/2026ankj) | transient_candidate | 3 | 22.83 | NGC894 (Nebula) | 1.24292° | near-field match | 43 | hold |
| watch | [AT2026ankk](https://www.wis-tns.org/object/2026ankk) | transient_candidate | 3 | 22.52 | IC2069 (Nebula) | 1.88045° | near-field match | 43 | hold |
| watch | [AT2026anla](https://www.wis-tns.org/object/2026anla) | transient_candidate | 3 | 22.61 | NGC3123 (Nebula) | 1.07672° | near-field match | 43 | hold |
| watch | [AT2026anmb](https://www.wis-tns.org/object/2026anmb) | transient_candidate | 3 | 19.81 | IC1538 (Nebula) | 1.61908° | near-field match | 43 | hold |
| watch | [AT2026anmc](https://www.wis-tns.org/object/2026anmc) | transient_candidate | 7 | 20.43 | NGC7526 (Nebula) | 1.56065° | near-field match | 43 | hold |
| watch | [AT2026anmi](https://www.wis-tns.org/object/2026anmi) | transient_candidate | 3 | 22.77 | NGC3123 (Nebula) | 1.43547° | near-field match | 43 | hold |
| watch | [AT2026anmj](https://www.wis-tns.org/object/2026anmj) | transient_candidate | 3 | 23.8 | NGC3123 (Nebula) | 1.36506° | near-field match | 43 | hold |
| watch | [AT2026anod](https://www.wis-tns.org/object/2026anod) | transient_candidate | 2 | 21.59 | NGC894 (Nebula) | 1.87564° | near-field match | 43 | hold |
| watch | [AT2026anol](https://www.wis-tns.org/object/2026anol) | transient_candidate | 3 | 19.63 | NGC2433 (Nebula) | 1.40051° | near-field match | 43 | hold |
| watch | [AT2026anow](https://www.wis-tns.org/object/2026anow) | transient_candidate | 6 | 19.85 | NGC4982 (Nebula) | 1.06446° | near-field match | 43 | hold |
| watch | [AT2026anqh](https://www.wis-tns.org/object/2026anqh) | transient_candidate | 4 | 20.3 | NGC305 (Nebula) | 1.81060° | near-field match | 43 | hold |
| watch | [AT2026ansf](https://www.wis-tns.org/object/2026ansf) | transient_candidate | 1 | 21.69 | NGC894 (Nebula) | 1.58943° | near-field match | 43 | hold |
| watch | [AT2026ansg](https://www.wis-tns.org/object/2026ansg) | transient_candidate | 1 | 22.47 | NGC894 (Nebula) | 1.34329° | near-field match | 43 | hold |
| watch | [AT2026ansh](https://www.wis-tns.org/object/2026ansh) | transient_candidate | 1 | 22.36 | NGC894 (Nebula) | 1.72465° | near-field match | 43 | hold |
| watch | [AT2026antq](https://www.wis-tns.org/object/2026antq) | transient_candidate | 6 | 20.48 | Collinder 116 (CR116) (Open cluster) | 1.15333° | near-field match | 43 | hold |
| watch | [AT2026anub](https://www.wis-tns.org/object/2026anub) | transient_candidate | 1 | 23.52 | NGC3123 (Nebula) | 1.10402° | near-field match | 43 | hold |
| watch | [AT2026anwt](https://www.wis-tns.org/object/2026anwt) | transient_candidate | 1 | 19.6 | IC 4287 (CiG) | 1.74115° | near-field match | 43 | hold |
| watch | [AT2026aoai](https://www.wis-tns.org/object/2026aoai) | transient_candidate | 7 | 22.99 | NGC3387 (Nebula) | 1.80979° | near-field match | 43 | hold |
| watch | [AT2026aoaj](https://www.wis-tns.org/object/2026aoaj) | transient_candidate | 2 | 21.48 | NGC3229 (Nebula) | 1.59348° | near-field match | 43 | hold |
| watch | [AT2026aobu](https://www.wis-tns.org/object/2026aobu) | transient_candidate | 1 | 19.7 | NGC2886 (Nebula) | 1.34579° | near-field match | 43 | hold |
| watch | [AT2026amfz](https://www.wis-tns.org/object/2026amfz) | transient_candidate | 12 | 20.13 | NGC2973 (Nebula) | 0.65712° | near-field match | 42 | hold |
| watch | [AT2026amia](https://www.wis-tns.org/object/2026amia) | transient_candidate | 21 | 20.67 | IC5275 (Nebula) | 0.96100° | near-field match | 42 | hold |
| watch | [AT2026anil](https://www.wis-tns.org/object/2026anil) | transient_candidate | 13 | 20.02 | IC2997 (Nebula) | 0.90889° | near-field match | 42 | hold |
| watch | [AT2026ankp](https://www.wis-tns.org/object/2026ankp) | transient_candidate | 21 | 22.18 | IC2055 (Nebula) | 0.96498° | near-field match | 42 | hold |
| watch | [AT2026anoq](https://www.wis-tns.org/object/2026anoq) | transient_candidate | 8 | 19.67 | IC 489 (Star) | 0.94241° | near-field match | 42 | hold |
| watch | [AT2026antm](https://www.wis-tns.org/object/2026antm) | transient_candidate | 11 | 20.32 | IC2013 (Nebula) | 0.74670° | near-field match | 42 | hold |
| watch | [AT2026anyz](https://www.wis-tns.org/object/2026anyz) | transient_candidate | 1 | 20.48 | Lynds Dark Nebula 1561 (LDN1561) (Dark nebula) | 0.36260° | near-field match | 42 | hold |
| watch | [AT2026aoal](https://www.wis-tns.org/object/2026aoal) | transient_candidate | 20 | 20.77 | NGC3180 (HII) | 0.56171° | near-field match | 42 | hold |
| watch | [AT2026aoax](https://www.wis-tns.org/object/2026aoax) | transient_candidate | 9 | 21.29 | NGC 2207 / IC 2163 (CiG) | 0.89892° | near-field match | 42 | hold |
| watch | [SN2026afre](https://www.wis-tns.org/object/2026afre) | SN II | 62 | 19.18 | IC1376 (Nebula) | 0.91086° | near-field match | 40 | hold |
| watch | [AT2026amyc](https://www.wis-tns.org/object/2026amyc) | transient_candidate | 11 | 20.35 | NGC7565 (Nebula) | 1.96816° | near-field match | 35 | hold |
| watch | [AT2026anfj](https://www.wis-tns.org/object/2026anfj) | transient_candidate | 12 | 22.71 | NGC3123 (Nebula) | 1.32850° | near-field match | 35 | hold |
| watch | [AT2026anfq](https://www.wis-tns.org/object/2026anfq) | transient_candidate | 12 | 20 | Eight Burst Nebula (Planetary nebula) | 1.92323° | near-field match | 35 | hold |
| watch | [AT2026ankc](https://www.wis-tns.org/object/2026ankc) | transient_candidate | 12 | 20.24 | Spiral Cluster (Open cluster) | 1.64734° | near-field match | 35 | hold |
| watch | [AT2026anlf](https://www.wis-tns.org/object/2026anlf) | transient_candidate | 12 | 24.51 | Robin's Egg Nebula (Planetary nebula) | 1.68574° | near-field match | 35 | hold |
| watch | [AT2026anlo](https://www.wis-tns.org/object/2026anlo) | transient_candidate | 12 | 20.69 | Collinder 120 (CR120) (Open cluster) | 1.91812° | near-field match | 35 | hold |
| watch | [AT2026anoi](https://www.wis-tns.org/object/2026anoi) | transient_candidate | 7 | 20.29 | Lynds Bright Nebula 870 (LBN870) (HII) | 1.21065° | near-field match | 35 | hold |
| watch | [AT2026anou](https://www.wis-tns.org/object/2026anou) | transient_candidate | 9 | 22.98 | IC1992 (Nebula) | 1.38696° | near-field match | 35 | hold |
| watch | [AT2026anpq](https://www.wis-tns.org/object/2026anpq) | transient_candidate | 13 | 20.71 | Collinder 154 (CR154) (Open cluster) | 1.33787° | near-field match | 35 | hold |
| watch | [AT2026anqw](https://www.wis-tns.org/object/2026anqw) | transient_candidate | 11 | 20.52 | NGC3709 (Nebula) | 1.61460° | near-field match | 35 | hold |
| watch | [AT2026anrd](https://www.wis-tns.org/object/2026anrd) | transient_candidate | 9 | 19.77 | NGC1252 (Open cluster) | 1.16298° | near-field match | 35 | hold |
| watch | [AT2026antj](https://www.wis-tns.org/object/2026antj) | transient_candidate | 10 | 23.31 | NGC3123 (Nebula) | 1.23886° | near-field match | 35 | hold |
| watch | [AT2026antn](https://www.wis-tns.org/object/2026antn) | transient_candidate | 3 | 19.73 | Lynds Bright Nebula 981 (LBN981) (HII) | 1.19717° | near-field match | 35 | hold |
| watch | [AT2026anuq](https://www.wis-tns.org/object/2026anuq) | transient_candidate | 29 | 21.76 | NGC3708 (Nebula) | 1.27569° | near-field match | 35 | hold |
| watch | [AT2026anus](https://www.wis-tns.org/object/2026anus) | transient_candidate | 11 | 21.51 | NGC3123 (Nebula) | 1.95923° | near-field match | 35 | hold |
| watch | [AT2026anzw](https://www.wis-tns.org/object/2026anzw) | transient_candidate | 16 | 21.77 | NGC3229 (Nebula) | 1.74621° | near-field match | 35 | hold |
| watch | [AT2026anzx](https://www.wis-tns.org/object/2026anzx) | transient_candidate | 16 | 21.41 | NGC3229 (Nebula) | 1.09786° | near-field match | 35 | hold |
| watch | [AT2026aoam](https://www.wis-tns.org/object/2026aoam) | transient_candidate | 19 | 21.28 | Owl Nebula (Planetary nebula) | 1.04818° | near-field match | 35 | hold |
| watch | [AT2026aoca](https://www.wis-tns.org/object/2026aoca) | transient_candidate | 19 | 23.82 | Robin's Egg Nebula (Planetary nebula) | 1.08838° | near-field match | 35 | hold |
| watch | [AT2026aocb](https://www.wis-tns.org/object/2026aocb) | transient_candidate | 19 | 23.68 | Robin's Egg Nebula (Planetary nebula) | 1.09603° | near-field match | 35 | hold |
| watch | [AT2026aocd](https://www.wis-tns.org/object/2026aocd) | transient_candidate | 19 | 23.09 | Robin's Egg Nebula (Planetary nebula) | 1.73491° | near-field match | 35 | hold |
| watch | [AT2026anls](https://www.wis-tns.org/object/2026anls) | transient_candidate | 9 | 20.26 | Goblet of Fire nebula (Planetary nebula) | 0.86668° | near-field match | 34 | hold |
| watch | [AT2026annv](https://www.wis-tns.org/object/2026annv) | transient_candidate | 13 | 20.11 | Lynds Bright Nebula 612 (LBN612) (HII) | 0.55627° | near-field match | 34 | hold |
| watch | [AT2026anvf](https://www.wis-tns.org/object/2026anvf) | transient_candidate | 9 | 22.74 | Lynds Bright Nebula 188 (LBN188) (HII) | 0.54279° | near-field match | 34 | hold |
| watch | [AT2026ajig](https://www.wis-tns.org/object/2026ajig) | transient_candidate | 36 | 19.78 | IC 38 (Galaxy) | 0.00563° | near-field match | 28 | hold |
| watch | [AT2026anyj](https://www.wis-tns.org/object/2026anyj) | transient_candidate | 32 | 24.68 | NGC1433 (Galaxy) | 0.04227° | near-field match | 28 | hold |
| watch | [AT2026aobf](https://www.wis-tns.org/object/2026aobf) | transient_candidate | 32 | 24.58 | NGC1433 (Galaxy) | 0.15261° | near-field match | 28 | hold |
| watch | [AT2026amro](https://www.wis-tns.org/object/2026amro) | transient_candidate | 13 | 20.26 | Lynds Bright Nebula 1069 (LBN1069) (HII) | 1.53289° | near-field match | 27 | hold |
| watch | [AT2026angd](https://www.wis-tns.org/object/2026angd) | transient_candidate | 14 | 19.64 | Lynds Bright Nebula 397 (LBN397) (HII) | 1.84534° | near-field match | 27 | hold |
| watch | [AT2026anke](https://www.wis-tns.org/object/2026anke) | transient_candidate | 11 | 20.21 | Lynds Bright Nebula 525 (LBN525) (HII) | 1.30927° | near-field match | 27 | hold |
| watch | [AT2026anqb](https://www.wis-tns.org/object/2026anqb) | transient_candidate | 8 | 20.55 | Boomerang nebula (Planetary nebula) | 1.65845° | near-field match | 27 | hold |
| watch | [AT2026anvg](https://www.wis-tns.org/object/2026anvg) | transient_candidate | 9 | 22.88 | Lynds Bright Nebula 188 (LBN188) (HII) | 1.25092° | near-field match | 27 | hold |
| watch | [AT2026anwh](https://www.wis-tns.org/object/2026anwh) | transient_candidate | 12 | 20.59 | Lynds Bright Nebula 811 (LBN811) (HII) | 1.03332° | near-field match | 27 | hold |
| watch | [AT2026aoan](https://www.wis-tns.org/object/2026aoan) | transient_candidate | 16 | 21.78 | Lynds Bright Nebula 891 (LBN891) (HII) | 1.73522° | near-field match | 27 | hold |
| watch | [AT2026aoas](https://www.wis-tns.org/object/2026aoas) | transient_candidate | 16 | 22 | Lynds Bright Nebula 733 (LBN733) (HII) | 1.06563° | near-field match | 27 | hold |
| watch | [AT2026aoba](https://www.wis-tns.org/object/2026aoba) | transient_candidate | 9 | 20.47 | Collinder 285 (CR285) (Open cluster) | 1.89150° | near-field match | 27 | hold |
| watch | [SN2026afve](https://www.wis-tns.org/object/2026afve) | SN Ia | 61 | 20.21 | IC 1931 (Galaxy) | 1.91599° | near-field match | 23 | hold |
| watch | [SN2026afgc](https://www.wis-tns.org/object/2026afgc) | SN Ia | 73 | 19.84 | IC1465 (Nebula) | 0.88404° | near-field match | 20 | hold |
| watch | [SN2026agvw](https://www.wis-tns.org/object/2026agvw) | SN Ia | 63 | 20.25 | IC 489 (Star) | 0.73338° | near-field match | 20 | hold |
| watch | [AT2026ankr](https://www.wis-tns.org/object/2026ankr) | transient_candidate | 40 | 24.05 | IC2055 (Nebula) | 0.10496° | near-field match | 18 | hold |
| watch | [AT2026aitm](https://www.wis-tns.org/object/2026aitm) | transient_candidate | 44 | 19.81 | NGC3675 (Galaxy) | 0.94771° | near-field match | 15 | hold |
| watch | [AT2026anks](https://www.wis-tns.org/object/2026anks) | transient_candidate | 43 | 23.48 | IC2000 (Galaxy) | 0.64912° | near-field match | 15 | hold |
| watch | [AT2026anvt](https://www.wis-tns.org/object/2026anvt) | transient_candidate | 47 | 21.03 | NGC3631 (Galaxy) | 0.79141° | near-field match | 15 | hold |
| watch | [AT2026aobg](https://www.wis-tns.org/object/2026aobg) | transient_candidate | 32 | 24.91 | NGC1433 (Galaxy) | 0.29011° | near-field match | 15 | hold |
| watch | [SN2026akhj](https://www.wis-tns.org/object/2026akhj) | SN Ia | 31 | 19.63 | IC2328 (Nebula) | 1.00650° | near-field match | 13 | hold |
| watch | [SN2026aiop](https://www.wis-tns.org/object/2026aiop) | SN Ia | 43 | 20.23 | Lynds Bright Nebula 773 (LBN773) (HII) | 0.84763° | near-field match | 12 | hold |
| watch | [AT2026amtw](https://www.wis-tns.org/object/2026amtw) | transient_candidate | 47 | 20.02 | NGC1617 (Galaxy) | 1.77128° | near-field match | 8 | hold |
| watch | [AT2026anfs](https://www.wis-tns.org/object/2026anfs) | transient_candidate | 48 | 23.15 | IC2000 (Galaxy) | 1.23633° | near-field match | 8 | hold |
| watch | [AT2026anft](https://www.wis-tns.org/object/2026anft) | transient_candidate | 40 | 23.37 | IC2000 (Galaxy) | 1.47571° | near-field match | 8 | hold |
| watch | [AT2026anko](https://www.wis-tns.org/object/2026anko) | transient_candidate | 34 | 22.72 | NGC1425 (Galaxy) | 1.91481° | near-field match | 8 | hold |
| watch | [AT2026ankt](https://www.wis-tns.org/object/2026ankt) | transient_candidate | 39 | 23.3 | NGC1398 (Galaxy) | 1.53317° | near-field match | 8 | hold |
| watch | [AT2026anku](https://www.wis-tns.org/object/2026anku) | transient_candidate | 37 | 23.8 | NGC1425 (Galaxy) | 1.64067° | near-field match | 8 | hold |
| watch | [AT2026anms](https://www.wis-tns.org/object/2026anms) | transient_candidate | 68 | 26.73 | IC2000 (Galaxy) | 1.04671° | near-field match | 8 | hold |
| watch | [AT2026anpe](https://www.wis-tns.org/object/2026anpe) | transient_candidate | 42 | 25.9 | NGC6340 (Galaxy) | 1.95940° | near-field match | 8 | hold |
| watch | [AT2026anpk](https://www.wis-tns.org/object/2026anpk) | transient_candidate | 65 | 28.5 | NGC6340 (Galaxy) | 1.81320° | near-field match | 8 | hold |
| watch | [AT2026anpx](https://www.wis-tns.org/object/2026anpx) | transient_candidate | 68 | 25.6 | IC2000 (Galaxy) | 1.42337° | near-field match | 8 | hold |
| watch | [AT2026anqt](https://www.wis-tns.org/object/2026anqt) | transient_candidate | 49 | 23.3 | IC2000 (Galaxy) | 1.38678° | near-field match | 8 | hold |
| watch | [AT2026anrl](https://www.wis-tns.org/object/2026anrl) | transient_candidate | 76 | 25.9 | NGC6340 (Galaxy) | 1.99008° | near-field match | 8 | hold |
| watch | [AT2026anso](https://www.wis-tns.org/object/2026anso) | transient_candidate | 76 | 24.1 | NGC6340 (Galaxy) | 1.78136° | near-field match | 8 | hold |
| watch | [AT2026ansq](https://www.wis-tns.org/object/2026ansq) | transient_candidate | 42 | 26.2 | NGC6340 (Galaxy) | 1.66419° | near-field match | 8 | hold |
| watch | [AT2026ansr](https://www.wis-tns.org/object/2026ansr) | transient_candidate | 78 | 25.4 | NGC6340 (Galaxy) | 1.95448° | near-field match | 8 | hold |
| watch | [AT2026anst](https://www.wis-tns.org/object/2026anst) | transient_candidate | 65 | 27.1 | NGC6340 (Galaxy) | 1.80827° | near-field match | 8 | hold |
| watch | [AT2026ansu](https://www.wis-tns.org/object/2026ansu) | transient_candidate | 65 | 27.4 | NGC6340 (Galaxy) | 1.99642° | near-field match | 8 | hold |
| watch | [AT2026ansv](https://www.wis-tns.org/object/2026ansv) | transient_candidate | 50 | 26.3 | NGC6340 (Galaxy) | 1.95303° | near-field match | 8 | hold |
| watch | [AT2026answ](https://www.wis-tns.org/object/2026answ) | transient_candidate | 65 | 27.6 | NGC6340 (Galaxy) | 1.75226° | near-field match | 8 | hold |
| watch | [AT2026ansx](https://www.wis-tns.org/object/2026ansx) | transient_candidate | 42 | 25.8 | NGC6340 (Galaxy) | 1.86415° | near-field match | 8 | hold |
| watch | [AT2026antc](https://www.wis-tns.org/object/2026antc) | transient_candidate | 78 | 26 | NGC6340 (Galaxy) | 1.74116° | near-field match | 8 | hold |
| watch | [AT2026antd](https://www.wis-tns.org/object/2026antd) | transient_candidate | 69 | 26.3 | NGC6340 (Galaxy) | 1.81904° | near-field match | 8 | hold |
| watch | [AT2026ante](https://www.wis-tns.org/object/2026ante) | transient_candidate | 42 | 27.7 | NGC6340 (Galaxy) | 1.92592° | near-field match | 8 | hold |
| watch | [AT2026antf](https://www.wis-tns.org/object/2026antf) | transient_candidate | 65 | 27 | NGC6340 (Galaxy) | 1.88242° | near-field match | 8 | hold |
| watch | [AT2026antg](https://www.wis-tns.org/object/2026antg) | transient_candidate | 78 | 26.8 | NGC6340 (Galaxy) | 1.98820° | near-field match | 8 | hold |
| watch | [AT2026anvo](https://www.wis-tns.org/object/2026anvo) | transient_candidate | 62 | 21.75 | IC509 (Galaxy) | 1.02105° | near-field match | 8 | hold |
| watch | [AT2026anvv](https://www.wis-tns.org/object/2026anvv) | transient_candidate | 36 | 21.73 | NGC 2207 / IC 2163 (Galaxy) | 1.30009° | near-field match | 8 | hold |
| watch | [AT2026anvw](https://www.wis-tns.org/object/2026anvw) | transient_candidate | 34 | 22.23 | IC187 (Galaxy) | 1.29920° | near-field match | 8 | hold |
| watch | [AT2026anyc](https://www.wis-tns.org/object/2026anyc) | transient_candidate | 80 | 26.09 | IC2000 (Galaxy) | 1.22155° | near-field match | 8 | hold |
| watch | [AT2026anyi](https://www.wis-tns.org/object/2026anyi) | transient_candidate | 47 | 23.29 | IC 536 (Galaxy) | 1.83163° | near-field match | 8 | hold |
| watch | [AT2026anyk](https://www.wis-tns.org/object/2026anyk) | transient_candidate | 69 | 26.08 | NGC6340 (Galaxy) | 1.82215° | near-field match | 8 | hold |
| watch | [AT2026anym](https://www.wis-tns.org/object/2026anym) | transient_candidate | 47 | 25.53 | IC 536 (Galaxy) | 1.87908° | near-field match | 8 | hold |
| watch | [AT2026aobl](https://www.wis-tns.org/object/2026aobl) | transient_candidate | 50 | 25.36 | NGC6340 (Galaxy) | 1.66848° | near-field match | 8 | hold |
| watch | [AT2026aobp](https://www.wis-tns.org/object/2026aobp) | transient_candidate | 68 | 26.47 | IC2000 (Galaxy) | 1.10232° | near-field match | 8 | hold |
| watch | [AT2026aobr](https://www.wis-tns.org/object/2026aobr) | transient_candidate | 76 | 24.23 | NGC6340 (Galaxy) | 1.70393° | near-field match | 8 | hold |
| watch | [AT2026aobx](https://www.wis-tns.org/object/2026aobx) | transient_candidate | 80 | 25.33 | IC2000 (Galaxy) | 1.29670° | near-field match | 8 | hold |
| watch | [AT2026aiog](https://www.wis-tns.org/object/2026aiog) | transient_candidate | 45 | 20.42 | Cleopatra's eye (Planetary nebula) | 0.80689° | near-field match | 5 | hold |
| watch | [AT2026anjt](https://www.wis-tns.org/object/2026anjt) | transient_candidate | 49 | 23.25 | IC2055 (Nebula) | 0.61193° | near-field match | 5 | hold |
| watch | [AT2026anky](https://www.wis-tns.org/object/2026anky) | transient_candidate | 49 | 23.71 | IC2055 (Nebula) | 0.86958° | near-field match | 5 | hold |
| watch | [AT2026anrg](https://www.wis-tns.org/object/2026anrg) | transient_candidate | 39 | 23.07 | IC2055 (Nebula) | 0.76061° | near-field match | 5 | hold |
| watch | [AT2026anxz](https://www.wis-tns.org/object/2026anxz) | transient_candidate | 80 | 27.3 | Hole in a Cluster (Open cluster) | 0.26194° | near-field match | 5 | hold |
| watch | [AT2026anya](https://www.wis-tns.org/object/2026anya) | transient_candidate | 37 | 24.58 | Hole in a Cluster (Open cluster) | 0.27160° | near-field match | 5 | hold |
| watch | [AT2026anyb](https://www.wis-tns.org/object/2026anyb) | transient_candidate | 42 | 26.19 | Hole in a Cluster (Open cluster) | 0.33019° | near-field match | 5 | hold |
| watch | [AT2026aobs](https://www.wis-tns.org/object/2026aobs) | transient_candidate | 65 | 24.78 | Hole in a Cluster (Open cluster) | 0.31380° | near-field match | 5 | hold |
| watch | [AT2026ankq](https://www.wis-tns.org/object/2026ankq) | transient_candidate | 48 | 22.86 | IC2055 (Nebula) | 1.08521° | near-field match | 0 | hold |
| watch | [AT2026ankw](https://www.wis-tns.org/object/2026ankw) | transient_candidate | 39 | 22.75 | Robin's Egg Nebula (Planetary nebula) | 1.62890° | near-field match | 0 | hold |
| watch | [AT2026anvr](https://www.wis-tns.org/object/2026anvr) | transient_candidate | 51 | 20.59 | NGC2953 (Nebula) | 1.85856° | near-field match | 0 | hold |
| watch | [AT2026anzf](https://www.wis-tns.org/object/2026anzf) | transient_candidate | 47 | 25.03 | IC4677 (Nebula) | 1.83040° | near-field match | 0 | hold |
| watch | [AT2026anzh](https://www.wis-tns.org/object/2026anzh) | transient_candidate | 33 | 24.66 | IC4677 (Nebula) | 1.62302° | near-field match | 0 | hold |
| watch | [AT2026aobw](https://www.wis-tns.org/object/2026aobw) | transient_candidate | 34 | 23.46 | IC2069 (Nebula) | 1.05267° | near-field match | 0 | hold |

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
| Discovery | 2026-12-05T01:26:24Z · 13 days · 14.7 g |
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
| Discovery | 2026-12-13T12:47:34Z · 5 days · 18.27 Clear |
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

### 3. [SN2026amiz](https://www.wis-tns.org/object/2026amiz) near IC5332

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 90/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5332 as this object's host. The 1.66321° (99.79′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.037086 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T01:03:04Z · 14 days · 18.47 cyan |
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

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amiz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=353.5865035%20-37.7641635&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 4. [AT2026anfu](https://www.wis-tns.org/object/2026anfu) near IC1864

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1864 as this object's host. The 1.47874° (88.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-13T07:56:52Z · 5 days · 18.01 orange |
| Latest public photometry | Not available in the staged feed |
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

### 5. [AT2026anmz](https://www.wis-tns.org/object/2026anmz) near IC4180

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4180 as this object's host. The 1.89849° (113.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:47:14Z · 3 days · 18.49 cyan |
| Latest public photometry | Not available in the staged feed |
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

### 6. [AT2026annd](https://www.wis-tns.org/object/2026annd) near NGC5018

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5018 as this object's host. The 1.51517° (90.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T14:44:59Z · 7 days · 18.35 orange |
| Latest public photometry | Not available in the staged feed |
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

### 7. [AT2026anwx](https://www.wis-tns.org/object/2026anwx) near NGC4546

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4546 as this object's host. The 1.56484° (93.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T05:05:29Z · 2 days · 18.28 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.56484° · 93.89′ |
| Catalog description | NGC 4546 is a lenticular field galaxy located in the direction of the constellation Virgo, with a total population of globular clusters estimated at 390. It is a member of the Virgo II Groups, a series of galaxies and galaxy clusters strung out from the southern edge of the Virgo Supercluster. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anwx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=187.312952%20-3.61472&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 8. [AT2026anxf](https://www.wis-tns.org/object/2026anxf) near NGC 157

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 157 as this object's host. The 1.09026° (65.42′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T19:31:11Z · 3 days · 18.35 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.09026° · 65.42′ |
| Catalog description | Extended HIPASS source |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anxf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=8.11987%20-9.3270075&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 9. [AT2026anlr](https://www.wis-tns.org/object/2026anlr) near IC 855

**Recommendation:** `hold` · **Priority:** `urgent` · **Score:** 75/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 855 as this object's host. The 1.29807° (77.88′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T13:23:01Z · 8 days · 18.25 r |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anlr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=198.6469597%20-3.6457817&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 10. [AT2026anxl](https://www.wis-tns.org/object/2026anxl) near IC2977

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 75/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2977 as this object's host. The 1.53242° (91.95′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T15:05:57Z · 11 days · 18.13 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2977** · `IC2977` |
| Catalog display name | IC2977 |
| Type / constellation | Galaxy · Centaurus |
| Catalog magnitude / angular size | 12.2 · 2.14′ × 1.17′ |
| Distance | 43,900 kpc |
| Separation | 1.53242° · 91.95′ |
| Catalog description | extremely, excessively faint, very small in angular size, a star of 7th magnitude south preceding |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anxl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=180.716142%20-37.447454&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 11. [AT2026amjc](https://www.wis-tns.org/object/2026amjc) near NGC6892

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6892 as this object's host. The 0.72659° (43.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T06:46:10Z · 12 days · 18.27 cyan |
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

### 12. [SN2026amtm](https://www.wis-tns.org/object/2026amtm) near IC240

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 90/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC240 as this object's host. The 0.24612° (14.77′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.014 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T08:46:22Z · 9 days · 19.26 cyan |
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

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤0.25°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amtm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=39.8604367%2041.48988&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 13. [SN2026anie](https://www.wis-tns.org/object/2026anie) near NGC1350

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 88/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1350 as this object's host. The 1.77201° (106.32′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.041627 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T07:01:22Z · 4 days · 19.05 r |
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

**Why it ranked:** confirmed high-interest transient class; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anie) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=51.5802356%20-35.0962344&fov=0.5&survey=P%2FDSS2%2Fcolor)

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
| Discovery | 2026-12-04T13:35:21Z · 14 days · 19.44 orange |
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
| Discovery | 2026-12-06T05:28:07Z · 12 days · 18.98 wide |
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
| Discovery | 2026-12-02T00:26:29Z · 16 days · 19.48 wide |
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

### 17. [SN2026aktt](https://www.wis-tns.org/object/2026aktt) near NGC2986

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2986 as this object's host. The 1.04778° (62.87′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.027 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T12:05:33Z · 22 days · 18.86 r |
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
| Subject | **NGC2986** · `NGC2986` |
| Catalog display name | NGC2986 |
| Type / constellation | Galaxy · Hydra |
| Catalog magnitude / angular size | 10.6 · 4.81′ × 3.85′ |
| Distance | — |
| Separation | 1.04778° · 62.87′ |
| Catalog description | NGC 2986 is an elliptical galaxy in the constellation of Hydra. Its velocity with respect to the cosmic microwave background is 2,637±24 km/s, which corresponds to a Hubble distance of 126.8 ± 9.0 Mly (38.89 ± 2.75 Mpc). Additionally, 18 non-redshift measurements give a distance of 116.31 ± 8.30 Mly (35.661 ± 2.544 Mpc). It was discovered by German-British astronomer William Herschel on 10 March 1785. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aktt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=145.3248145%20-20.4922221&fov=0.5&survey=P%2FDSS2%2Fcolor)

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
| Discovery | 2026-12-12T14:38:42Z · 6 days · 19.29 cyan |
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
| Discovery | 2026-12-15T07:55:01Z · 3 days · 18.68 cyan |
| Latest public photometry | Not available in the staged feed |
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

> **Near-field only:** TNS does not identify IC 173 as this object's host. The 0.34179° (20.51′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:49:03Z · 3 days · 19.35 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5220....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR5220....1T/abstract) |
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
| Separation | 0.34179° · 20.51′ |
| Catalog description | IC 3418 is a galaxy in the constellation Virgo. It is most well noted for its tidal tail, which formed after the galaxy collided with the Virgo Cluster some 54 million light years from Earth. The galaxy is home to many starburst regions. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 173 has the different designation IC 3418 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026annb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=29.3024335%201.1507176&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 21. [AT2026anop](https://www.wis-tns.org/object/2026anop) near IC 4168

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 4168 as this object's host. The 0.54224° (32.53′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T06:26:58Z · 3 days · 18.89 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5221....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR5221....1O/abstract) |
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
| Separation | 0.54224° · 32.53′ |
| Catalog description | NGC 4930 is a barred spiral galaxy in the constellation Centaurus. The galaxy lies about 80 million light years away from Earth, which means, given its apparent dimensions, that NGC 4930 is approximately 80,000 light years across. It was discovered by John Herschel on June 8, 1834. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 4168 has the different designation NGC 4930 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anop) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=196.9949786%2040.1331336&fov=0.5&survey=P%2FDSS2%2Fcolor)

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
| Discovery | 2026-12-15T22:31:22Z · 3 days · 19.12 wide |
| Latest public photometry | Not available in the staged feed |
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
| Discovery | 2026-12-12T13:44:33Z · 6 days · 19.05 r |
| Latest public photometry | Not available in the staged feed |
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

### 24. [AT2026anru](https://www.wis-tns.org/object/2026anru) near IC 1417

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1417 as this object's host. The 0.37760° (22.66′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T02:12:32Z · 1 days · 18.56 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1417** · `IC 1417` |
| Catalog display name | IC 1459 |
| Type / constellation | Galaxy · Aqr |
| Catalog magnitude / angular size | — · 1.65′ × 0.54′ |
| Distance | 85 ly |
| Separation | 0.37760° · 22.66′ |
| Catalog description | IC 1459 is an elliptical galaxy located in the constellation Grus. It is located at a distance of circa 85 million light-years from Earth, which, given its apparent dimensions, means that IC 1459 is about 130,000 light-years across. It was discovered by Edward Emerson Barnard in 1892. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1417 has the different designation IC 1459 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anru) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=329.702292%20-13.144778&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 25. [SN2026akll](https://www.wis-tns.org/object/2026akll) near Skull Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 77/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Skull Nebula as this object's host. The 0.58796° (35.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ic |
| Redshift | 0.0805 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T05:02:52Z · 30 days · 19.48 g |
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

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akll) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=11.168959%20-11.9637328&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 26. [SN2026anlq](https://www.wis-tns.org/object/2026anlq) near IC 659

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 75/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 659 as this object's host. The 0.49285° (29.57′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T12:05:10Z · 6 days · 20 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5210....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR5210....1S/abstract) |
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

**Why it ranked:** confirmed high-interest transient class; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anlq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=164.7411265%20-6.6997319&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 27. [AT2026aneq](https://www.wis-tns.org/object/2026aneq) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.83520° (110.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T12:26:09Z · 6 days · 19.46 cyan |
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

### 28. [AT2026anfv](https://www.wis-tns.org/object/2026anfv) near Caldwell 17 (C17)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Caldwell 17 (C17) as this object's host. The 1.41876° (85.13′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-13T07:25:59Z · 5 days · 19.45 cyan |
| Latest public photometry | Not available in the staged feed |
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

### 29. [AT2026angb](https://www.wis-tns.org/object/2026angb) near Perseus Lenticular Galaxy

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Perseus Lenticular Galaxy as this object's host. The 1.70327° (102.20′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-13T08:23:11Z · 5 days · 19.47 cyan |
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

### 30. [AT2026anjg](https://www.wis-tns.org/object/2026anjg) near IC 173

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 173 as this object's host. The 1.45944° (87.57′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T21:18:00Z · 4 days · 19.48 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5168....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR5168....1O/abstract) |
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
| Separation | 1.45944° · 87.57′ |
| Catalog description | IC 3418 is a galaxy in the constellation Virgo. It is most well noted for its tidal tail, which formed after the galaxy collided with the Virgo Cluster some 54 million light years from Earth. The galaxy is home to many starburst regions. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 173 has the different designation IC 3418 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anjg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=27.9497967%200.2594617&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 31. [AT2026anmd](https://www.wis-tns.org/object/2026anmd) near IC4296

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4296 as this object's host. The 1.57354° (94.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:56:59Z · 3 days · 18.73 cyan |
| Latest public photometry | Not available in the staged feed |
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

### 32. [AT2026anos](https://www.wis-tns.org/object/2026anos) near IC4299

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4299 as this object's host. The 1.63187° (97.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:56:59Z · 3 days · 18.74 cyan |
| Latest public photometry | Not available in the staged feed |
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

### 33. [AT2026anwq](https://www.wis-tns.org/object/2026anwq) near IC2367

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2367 as this object's host. The 1.27181° (76.31′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T05:19:06Z · 3 days · 19.44 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2367** · `IC2367` |
| Catalog display name | IC2367 |
| Type / constellation | Galaxy · Puppis |
| Catalog magnitude / angular size | 12.1 · 2.45′ × 1.3′ |
| Distance | 25,800 kpc |
| Separation | 1.27181° · 76.31′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) bright, small in angular size |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anwq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=125.1907531%20-19.7616203&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 34. [AT2026anxg](https://www.wis-tns.org/object/2026anxg) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 1.06418° (63.85′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T08:38:12Z · 1 days · 18.68 orange |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.06418° · 63.85′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anxg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=50.955844%20-30.61837&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 35. [AT2026anyp](https://www.wis-tns.org/object/2026anyp) near IC522

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC522 as this object's host. The 1.76619° (105.97′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T12:48:42Z · 1 days · 19.36 orange |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.76619° · 105.97′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, brighter middle, or in the middle (2 extremely, excessively faint stars (pl.) inv?) |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anyp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=136.7276667%2056.6373533&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 36. [AT2026alzc](https://www.wis-tns.org/object/2026alzc) near IC2507

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2507 as this object's host. The 0.71997° (43.20′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T17:00:09Z · 13 days · 19.22 L |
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

### 37. [AT2026amgv](https://www.wis-tns.org/object/2026amgv) near NGC5746

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5746 as this object's host. The 0.75150° (45.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T13:27:58Z · 12 days · 18.72 r |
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

### 38. [AT2026amlf](https://www.wis-tns.org/object/2026amlf) near IC 943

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
| Discovery | 2026-11-27T13:20:27Z · 21 days · 18.8 r |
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

### 39. [AT2026anfp](https://www.wis-tns.org/object/2026anfp) near NGC2640

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2640 as this object's host. The 0.58706° (35.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T16:48:04Z · 13 days · 19.37 L |
| Latest public photometry | Not available in the staged feed |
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

### 40. [SN2026amkr](https://www.wis-tns.org/object/2026amkr) near Eskimo or Clown Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 70/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Eskimo or Clown Nebula as this object's host. The 1.95356° (117.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ic |
| Redshift | 0.027729 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T10:07:01Z · 13 days · 19.09 g |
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

### 41. [SN2026ampd](https://www.wis-tns.org/object/2026ampd) near IC2013

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 70/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2013 as this object's host. The 1.67138° (100.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia-91T-like |
| Redshift | 0.02513 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T15:22:16Z · 13 days · 18.65 L |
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

### 42. [SN2026amwc](https://www.wis-tns.org/object/2026amwc) near NGC4982

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 70/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4982 as this object's host. The 1.47424° (88.45′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.011 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T05:57:39Z · 8 days · 19.05 wide |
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

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amwc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=196.0029147%20-11.4898237&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 43. [AT2026anwr](https://www.wis-tns.org/object/2026anwr) near Collinder 153 (CR153)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 70/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 153 (CR153) as this object's host. The 0.77714° (46.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T12:19:22Z · 3 days · 19.12 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Collinder 153 (CR153)** · `CR153` |
| Catalog display name | Collinder 153 (CR153) |
| Type / constellation | Open cluster · Puppis |
| Catalog magnitude / angular size | 6.7 · 11.7′ × 11.7′ |
| Distance | 0.766 kpc |
| Separation | 0.77714° · 46.63′ |
| Catalog description | NGC 2423-3 is a red giant star approximately 3,040 light-years away in the constellation of Puppis. The star is part of the NGC 2423 open cluster. The star has an apparent magnitude of 10 and an absolute magnitude of zero, with a mass of 2.4 times the Sun. In 2007, it was proposed that an exoplanet orbits the star, but this is now doubtful. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anwr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=114.0712767%20-13.1200317&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 44. [SN2026alyc](https://www.wis-tns.org/object/2026alyc) near NGC2787

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 67/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2787 as this object's host. The 0.29550° (17.73′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.09 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T09:47:02Z · 20 days · 20.02 g |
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

### 45. [SN2026amom](https://www.wis-tns.org/object/2026amom) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 67/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.72662° (43.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia-91T-like |
| Redshift | 0.089 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:50:49Z · 17 days · 21.61 g |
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

### 46. [AT2026alis](https://www.wis-tns.org/object/2026alis) near Atoms For Peace Galaxy

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Atoms For Peace Galaxy as this object's host. The 1.84454° (110.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T05:36:10Z · 19 days · 18.82 orange |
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

### 47. [AT2026alzk](https://www.wis-tns.org/object/2026alzk) near NGC7184

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7184 as this object's host. The 1.80814° (108.49′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T19:20:07Z · 13 days · 19.39 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4969....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4969....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7184** · `NGC7184` |
| Catalog display name | NGC7184 |
| Type / constellation | Galaxy · Aquarius |
| Catalog magnitude / angular size | 11 · 5.98′ × 1.26′ |
| Distance | — |
| Separation | 1.80814° · 108.49′ |
| Catalog description | NGC 7184 is a barred spiral galaxy located in the constellation Aquarius. It is located at a distance of circa 100 million light years from Earth, which, given its apparent dimensions, means that NGC 7184 is about 236,000 light years across. It was discovered by William Herschel on October 28, 1783. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alzk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=328.9986543%20-21.7432382&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 48. [AT2026amhu](https://www.wis-tns.org/object/2026amhu) near NGC1399

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1399 as this object's host. The 0.07355° (4.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T00:55:35Z · 11 days · 22.25 g |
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

### 49. [AT2026amxx](https://www.wis-tns.org/object/2026amxx) near NGC3621

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3621 as this object's host. The 1.04981° (62.99′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T17:33:02Z · 8 days · 19.43 L |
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
| Separation | 1.04981° · 62.99′ |
| Catalog description | NGC 3621 is a disk spiral galaxy about 22 Mly (6.7 Mpc) away in the equatorial constellation of Hydra. It was discovered by German-British astronomer William Herschel on 17 February 1790. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amxx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=168.8985367%20-33.7028644&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 50. [AT2026amzr](https://www.wis-tns.org/object/2026amzr) near NGC1400

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1400 as this object's host. The 1.45362° (87.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:24:14Z · 9 days · 19.26 cyan |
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

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amzr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.4670238%20-18.1151949&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 51. [AT2026anok](https://www.wis-tns.org/object/2026anok) near IC971

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC971 as this object's host. The 1.40691° (84.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T13:27:23Z · 8 days · 18.83 r |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anok) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=209.383804%20-10.549347&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 52. [AT2026anxu](https://www.wis-tns.org/object/2026anxu) near van den Bergh 151 (VDB151)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify van den Bergh 151 (VDB151) as this object's host. The 1.46967° (88.18′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-13T02:49:38Z · 5 days · 17.55 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **van den Bergh 151 (VDB151)** · `VDB151` |
| Catalog display name | van den Bergh 151 (VDB151) |
| Type / constellation | Nebula · Lacerta |
| Catalog magnitude / angular size | 4.5 · — |
| Distance | — |
| Separation | 1.46967° · 88.18′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026anxu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=335.145938%2039.8952594&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 53. [AT2026ange](https://www.wis-tns.org/object/2026ange) near IC5366

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5366 as this object's host. The 1.06009° (63.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T06:59:15Z · 6 days · 18.62 orange |
| Latest public photometry | Not available in the staged feed |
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

### 54. [AT2026ankb](https://www.wis-tns.org/object/2026ankb) near NGC1927

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1927 as this object's host. The 1.36868° (82.12′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T09:03:46Z · 6 days · 19.33 i |
| Latest public photometry | Not available in the staged feed |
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

### 55. [AT2026anpd](https://www.wis-tns.org/object/2026anpd) near Collinder 79 (CR79)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 79 (CR79) as this object's host. The 1.80413° (108.25′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T18:41:23Z · 3 days · 18.92 Clear |
| Latest public photometry | Not available in the staged feed |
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

### 56. [AT2026anrq](https://www.wis-tns.org/object/2026anrq) near NGC2248

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2248 as this object's host. The 1.60729° (96.44′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T16:20:15Z · 2 days · 18.74 Clear |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2248** · `NGC2248` |
| Catalog display name | NGC2248 |
| Type / constellation | Nebula · Gemini |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.60729° · 96.44′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anrq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=96.998042%2025.680167&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 57. [AT2026anwn](https://www.wis-tns.org/object/2026anwn) near IC2997

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2997 as this object's host. The 0.24396° (14.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T13:12:36Z · 3 days · 19.83 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 0.24396° · 14.64′ |
| Catalog description | extremely, excessively faint, a star of 12th magnitude south following 2'; = 4090? |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤0.25°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anwn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=181.4629974%2020.5232362&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 58. [AT2026anwo](https://www.wis-tns.org/object/2026anwo) near NGC2901

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2901 as this object's host. The 1.01583° (60.95′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T02:23:32Z · 1 days · 19.11 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2901** · `NGC2901` |
| Catalog display name | NGC2901 |
| Type / constellation | Nebula · Leo |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.01583° · 60.95′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anwo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=144.0068367%2031.8097667&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 59. [AT2026anww](https://www.wis-tns.org/object/2026anww) near IC 3800

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 3800 as this object's host. The 1.04868° (62.92′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T04:55:42Z · 1 days · 19.1 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 3800** · `IC 3800` |
| Catalog display name | NGC 3800 |
| Type / constellation | CiG · CVn |
| Catalog magnitude / angular size | — · 0.6′ × 0.4′ |
| Distance | — |
| Separation | 1.04868° · 62.92′ |
| Catalog description | NGC 3800 is an intermediate spiral galaxy located in the constellation Leo. Its speed relative to the cosmic microwave background is 3,653 ± 24 km/s, which corresponds to a Hubble distance of 53.9 ± 3.8 Mpc. NGC 3800 was discovered by German-British astronomer William Herschel in 1784. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 3800 has the different designation NGC 3800 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anww) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=191.8626725%2035.5464375&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 60. [AT2026anxd](https://www.wis-tns.org/object/2026anxd) near IC884

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC884 as this object's host. The 1.45056° (87.03′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T13:24:13Z · 2 days · 19.14 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC884** · `IC884` |
| Catalog display name | IC884 |
| Type / constellation | Nebula · Virgo |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.45056° · 87.03′ |
| Catalog description | very faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anxd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=198.767249%20-12.8309477&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 61. [AT2026anzb](https://www.wis-tns.org/object/2026anzb) near NGC7134

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7134 as this object's host. The 1.29581° (77.75′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T01:53:28Z · 2 days · 18.84 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.29581° · 77.75′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anzb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=326.4467167%20-14.1455735&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 62. [AT2026anzp](https://www.wis-tns.org/object/2026anzp) near IC1538

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1538 as this object's host. The 1.71084° (102.65′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-18T07:15:52Z · 0 days · 19.06 orange |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.71084° · 102.65′ |
| Catalog description | extremely, excessively faint |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anzp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=2.72633%2029.294125&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 63. [SN2026akud](https://www.wis-tns.org/object/2026akud) near Lynds Bright Nebula 853 (LBN853)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 62/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 853 (LBN853) as this object's host. The 1.82500° (109.50′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.1 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T06:22:43Z · 26 days · 19.47 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4799....1P](https://ui.adsabs.harvard.edu/abs/2026TNSTR4799....1P/abstract) |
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

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026akud) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.3428695%20-1.1025962&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 64. [AT2026alzl](https://www.wis-tns.org/object/2026alzl) near NGC7134

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 62/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7134 as this object's host. The 0.84642° (50.79′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T19:53:12Z · 13 days · 18.54 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4969....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4969....1T/abstract) |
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
| Separation | 0.84642° · 50.79′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alzl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=327.865078%20-12.8922384&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 65. [AT2026angc](https://www.wis-tns.org/object/2026angc) near Lynds Dark Nebula 1274 (LDN1274)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 62/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Dark Nebula 1274 (LDN1274) as this object's host. The 0.80514° (48.31′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-13T07:20:08Z · 5 days · 19.29 cyan |
| Latest public photometry | Not available in the staged feed |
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

### 66. [AT2026anyr](https://www.wis-tns.org/object/2026anyr) near Lynds Bright Nebula 715 (LBN715)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 62/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 715 (LBN715) as this object's host. The 0.84386° (50.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T13:51:56Z · 1 days · 19.45 Clear |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 715 (LBN715)** · `LBN715` |
| Catalog display name | Lynds Bright Nebula 715 (LBN715) |
| Type / constellation | HII · Aries |
| Catalog magnitude / angular size | — · 60′ × 8′ |
| Distance | — |
| Separation | 0.84386° · 50.63′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026anyr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.599875%2012.275611&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 67. [SN2026ajcp](https://www.wis-tns.org/object/2026ajcp) near NGC 4517

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 4517 as this object's host. The 0.80621° (48.37′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.023 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-10T13:09:16Z · 38 days · 17.76 r |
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

### 68. [SN2026allr](https://www.wis-tns.org/object/2026allr) near NGC772

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC772 as this object's host. The 1.18481° (71.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.113 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T21:30:36Z · 19 days · 19.69 L |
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

### 69. [SN2026alwq](https://www.wis-tns.org/object/2026alwq) near IC 1738

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1738 as this object's host. The 1.06565° (63.94′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.058 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T03:11:40Z · 13 days · 19.62 r |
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
| Subject | **IC 1738** · `IC 1738` |
| Catalog display name | NGC 681 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 0.93′ × 0.69′ |
| Distance | 66,500,000 ly |
| Separation | 1.06565° · 63.94′ |
| Catalog description | NGC 681 is an intermediate spiral galaxy in the constellation of Cetus, located approximately 66.5 million light-years from Earth. NGC 681 is an intermediate spiral galaxy in the constellation of Cetus, located approximately 66.5 million light-years from Earth. NGC 681 is a member of the MCG -02-05-053 group (also known as LGG 33), which contains four galaxies, including NGC 701 and IC 1738. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1738 has the different designation NGC 681 as its display name.

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alwq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=27.0517002%20-10.5779444&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 70. [SN2026alxp](https://www.wis-tns.org/object/2026alxp) near NGC3193

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3193 as this object's host. The 1.67103° (100.26′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.13119 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T13:03:36Z · 26 days · 20.75 g |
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

### 71. [AT2026anit](https://www.wis-tns.org/object/2026anit) near IC 3994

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
| Discovery | 2026-12-14T14:48:02Z · 4 days · 19.64 cyan |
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

### 72. [AT2026anjm](https://www.wis-tns.org/object/2026anjm) near NGC2549

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2549 as this object's host. The 0.93344° (56.01′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T11:14:15Z · 6 days · 20.96 w |
| Latest public photometry | Not available in the staged feed |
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

### 73. [AT2026anlb](https://www.wis-tns.org/object/2026anlb) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.59375° (35.62′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T03:45:55Z · 3 days · 22.31 i |
| Latest public photometry | Not available in the staged feed |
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

### 74. [AT2026anly](https://www.wis-tns.org/object/2026anly) near IC343

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC343 as this object's host. The 0.53025° (31.82′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:00:26Z · 3 days · 20.18 Clear |
| Latest public photometry | Not available in the staged feed |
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

### 75. [AT2026anmq](https://www.wis-tns.org/object/2026anmq) near NGC1374

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1374 as this object's host. The 0.76393° (45.84′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:00:26Z · 3 days · 22.03 r |
| Latest public photometry | Not available in the staged feed |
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

### 76. [AT2026annt](https://www.wis-tns.org/object/2026annt) near IC1558

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1558 as this object's host. The 0.95657° (57.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T02:30:59Z · 3 days · 19.54 g |
| Latest public photometry | Not available in the staged feed |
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

### 77. [AT2026annw](https://www.wis-tns.org/object/2026annw) near Silver Sliver Galaxy

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Silver Sliver Galaxy as this object's host. The 0.56181° (33.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T03:22:34Z · 7 days · 20.78 r |
| Latest public photometry | Not available in the staged feed |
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

### 78. [AT2026anpb](https://www.wis-tns.org/object/2026anpb) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 0.50096° (30.06′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T14:06:02Z · 6 days · 20.71 w |
| Latest public photometry | Not available in the staged feed |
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

### 79. [AT2026anqa](https://www.wis-tns.org/object/2026anqa) near NGC4013

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4013 as this object's host. The 0.40218° (24.13′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T11:12:12Z · 6 days · 20.33 g |
| Latest public photometry | Not available in the staged feed |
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

### 80. [AT2026anqx](https://www.wis-tns.org/object/2026anqx) near IC724

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC724 as this object's host. The 0.31778° (19.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T12:10:37Z · 6 days · 20.34 r |
| Latest public photometry | Not available in the staged feed |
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

### 81. [AT2026anrc](https://www.wis-tns.org/object/2026anrc) near IC651

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC651 as this object's host. The 0.69093° (41.46′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T13:20:10Z · 6 days · 19.97 g |
| Latest public photometry | Not available in the staged feed |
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

### 82. [AT2026anrt](https://www.wis-tns.org/object/2026anrt) near NGC1574

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1574 as this object's host. The 0.67035° (40.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T07:14:22Z · 2 days · 21.62 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.67035° · 40.22′ |
| Catalog description | NGC 1574 is a lenticular galaxy in the constellation Reticulum. The galaxy lies about 55 million light years away from Earth, which means, given its apparent dimensions, that NGC 1574 is approximately 75,000 light years across. It was discovered by John Herschel on December 4, 1834. It is a member of the Dorado Group. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anrt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=65.96598%20-57.594156&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 83. [AT2026anrx](https://www.wis-tns.org/object/2026anrx) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 0.41160° (24.70′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T04:31:43Z · 7 days · 20.26 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.41160° · 24.70′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anrx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=32.8129282%20-6.8103203&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 84. [AT2026anti](https://www.wis-tns.org/object/2026anti) near NGC1672

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1672 as this object's host. The 0.69919° (41.95′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T07:14:22Z · 2 days · 23.04 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.69919° · 41.95′ |
| Catalog description | NGC 1672 is a barred spiral galaxy located in the constellation Dorado. It was discovered by Scottish astronomer James Dunlop on 5 November 1826. It was originally unclear whether it was a member of the Dorado Group, with some sources finding it to be a member and other sources rejecting its membership. However, recent tip of the red-giant branch (TRGB) measurements indicate that NGC 1672 is located at the same distance as other members, suggesting it is indeed a member of the Dorado Group. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anti) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=72.786086%20-59.321842&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 85. [AT2026ants](https://www.wis-tns.org/object/2026ants) near IC2006

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2006 as this object's host. The 0.51746° (31.05′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T07:03:37Z · 1 days · 22.83 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.51746° · 31.05′ |
| Catalog description | IC 2006 is an elliptical galaxy in the constellation Eridanus. The galaxy was discovered on 3 October 1897 by the American astronomer Lewis A. Swift. It is estimated to be around 60 to 70 million light years away, in the Fornax Cluster. The galaxy is one of the smaller in the Fornax cluster, with a diameter of only 35 000 light-years. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ants) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.046324%20-35.584708&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 86. [AT2026anwv](https://www.wis-tns.org/object/2026anwv) near IC 3263

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 3263 as this object's host. The 0.25463° (15.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T05:11:36Z · 1 days · 19.66 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 3263** · `IC 3263` |
| Catalog display name | NGC 3344 |
| Type / constellation | Galaxy · Com |
| Catalog magnitude / angular size | — · 0.6′ × 0.57′ |
| Distance | — |
| Separation | 0.25463° · 15.28′ |
| Catalog description | NGC 3344 is a relatively isolated barred spiral galaxy around half the size of the Milky Way located 22.5 million light years away in the constellation Leo Minor. It was discovered by German-British astronomer William Herschel on 6 April 1785. NGC 3344 is a relatively isolated barred spiral galaxy around half the size of the Milky Way located 22.5 million light years away in the constellation Leo Minor. It was discovered by German-British astronomer William Herschel on 6 April 1785. NGC 3344 belongs to the group known as the Leo spur, which is a branch of the Virgo Supercluster. NGC 3344 has the morphological classification (R)SAB(r)bc, which indicates it is a weakly barred spiral galaxy that exhibits rings and moderate to loosely wound spiral arms. There is both an inner and outer ring, with the prominent arms radiating outward from the inner ring and the slightly elliptical bar being situated inside. At the center of the bar is an HII nucleus with an angular diameter of about 3″. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 3263 has the different designation NGC 3344 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anwv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=185.8449875%2027.9662675&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 87. [AT2026aobj](https://www.wis-tns.org/object/2026aobj) near NGC4457

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4457 as this object's host. The 0.61991° (37.19′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T12:15:04Z · 2 days · 19.65 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4457** · `NGC4457` |
| Catalog display name | NGC4457 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 10.6 · 2.79′ × 2.37′ |
| Distance | — |
| Separation | 0.61991° · 37.19′ |
| Catalog description | NGC 4457 is an intermediate spiral galaxy located about 55 million light-years away in the constellation of Virgo. It is also classified as a LINER galaxy, a class of active galaxy defined by their spectral line emissions. NGC 4457 Is inclined by about 33°. It was discovered by astronomer William Herschel on February 23, 1784. Despite being listed in the Virgo Cluster Catalog as VCC 1145, NGC 4457 is a member of the Virgo II Groups which form an extension of the Virgo cluster. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aobj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=187.36467%203.06492&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 88. [AT2026aobv](https://www.wis-tns.org/object/2026aobv) near IC 1938

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1938 as this object's host. The 0.51381° (30.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T15:20:18Z · 2 days · 19.59 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 0.51381° · 30.83′ |
| Catalog description | IC 4182 is a Magellanic spiral galaxy in the constellation Canes Venatici. The galaxy lies about 14 million light years away from Earth, which means, given its apparent dimensions, that IC 4182 is approximately 28,000 light years across. It was discovered by German astronomer Max Wolf on 21 March 1903. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1938 has the different designation IC 4182 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aobv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.556977%20-53.242539&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 89. [AT2026aoby](https://www.wis-tns.org/object/2026aoby) near IC65

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC65 as this object's host. The 0.62994° (37.80′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T20:35:59Z · 7 days · 19.98 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC65** · `IC65` |
| Catalog display name | IC65 |
| Type / constellation | Galaxy · Andromeda |
| Catalog magnitude / angular size | 13.6 · 2.56′ × 0.73′ |
| Distance | — |
| Separation | 0.62994° · 37.80′ |
| Catalog description | extremely, excessively faint, preceding (westward) / pretty (adv., before F. B. L, S) large, much / magnitude extended, bright stars (pl.) following (eastward) & suddenly (abruptly) / south |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoby) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=15.832895%2047.202277&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 90. [AT2026amks](https://www.wis-tns.org/object/2026amks) near IC765

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC765 as this object's host. The 1.72648° (103.59′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T11:21:12Z · 21 days · 19.28 g |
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

### 91. [AT2026anoa](https://www.wis-tns.org/object/2026anoa) near Messier 30 (M30)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Messier 30 (M30) as this object's host. The 1.15981° (69.59′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T01:55:49Z · 12 days · 19.37 r |
| Latest public photometry | Not available in the staged feed |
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

### 92. [AT2026anrr](https://www.wis-tns.org/object/2026anrr) near Sharpless 285 (SH2-285)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Sharpless 285 (SH2-285) as this object's host. The 1.18726° (71.24′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T16:24:04Z · 2 days · 18.72 Clear |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Sharpless 285 (SH2-285)** · `SH2-285` |
| Catalog display name | Sharpless 285 (SH2-285) |
| Type / constellation | HII · Monoceros |
| Catalog magnitude / angular size | — · 1′ × 1′ |
| Distance | — |
| Separation | 1.18726° · 71.24′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026anrr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=104.648875%200.275639&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 93. [AT2026anws](https://www.wis-tns.org/object/2026anws) near Sharpless 313 (SH2-313)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Sharpless 313 (SH2-313) as this object's host. The 1.27849° (76.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T06:32:04Z · 2 days · 19.32 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Sharpless 313 (SH2-313)** · `SH2-313` |
| Catalog display name | Sharpless 313 (SH2-313) |
| Type / constellation | HII · Hydra |
| Catalog magnitude / angular size | — · 12′ × 12′ |
| Distance | — |
| Separation | 1.27849° · 76.71′ |
| Catalog description | Abell 35, also known as Sh 2-313, is a nebula located in the constellation of Hydra, at a distance of 400 light years. The nebula is characterised by its unusual appearance, which features a central bow shock surrounded by symmetric emission. In the centre of the nebula lies a binary star, composed of a G-type star and a white dwarf. Although it is commonly referred to as a planetary nebula, it has been suggested that the nebula wasn't created by a post-AGB star shedding its outer shells but it is interstellar medium photoionised by the passing binary system, leading also to the creation of the bow shock. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026anws) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=192.044832%20-22.712452&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 94. [AT2026anyw](https://www.wis-tns.org/object/2026anyw) near Caldwell 47 (C47)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Caldwell 47 (C47) as this object's host. The 1.98747° (119.25′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T01:53:46Z · 12 days · 18.66 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Caldwell 47 (C47)** · `C47` |
| Catalog display name | Caldwell 47 (C47) |
| Type / constellation | Globular cluster · Delphinus |
| Catalog magnitude / angular size | 8.9 · 5.9′ × 5.9′ |
| Distance | 15.7 kpc |
| Separation | 1.98747° · 119.25′ |
| Catalog description | NGC 6934 is a globular cluster of stars in the northern constellation of Delphinus, about 52 kilolight-years distant from the Sun. It was discovered by the German-born astronomer William Herschel on 24 September 1785. The cluster is following a highly eccentric orbit through the Milky Way along an orbital plane that is inclined by 73° to the galactic plane. It may share a common dynamic origin with NGC 5466. As of 2018, it has been poorly studied. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anyw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=308.9910884%205.4665141&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 95. [AT2026amft](https://www.wis-tns.org/object/2026amft) near Sharpless 130 (SH2-130)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 54/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Sharpless 130 (SH2-130) as this object's host. The 0.30871° (18.52′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T02:00:34Z · 12 days · 19.02 r |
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

### 96. [SN2026agvn](https://www.wis-tns.org/object/2026agvn) near NGC3486

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3486 as this object's host. The 1.16840° (70.10′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.03155 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-25T12:50:15Z · 54 days · 18.12 r |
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

### 97. [AT2026anfi](https://www.wis-tns.org/object/2026anfi) near IC 1880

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
| Discovery | 2026-12-11T04:34:27Z · 7 days · 20.59 g |
| Latest public photometry | Not available in the staged feed |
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

### 98. [AT2026angf](https://www.wis-tns.org/object/2026angf) near IC5152

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5152 as this object's host. The 1.63195° (97.92′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T10:36:23Z · 7 days · 20.06 L |
| Latest public photometry | Not available in the staged feed |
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

### 99. [AT2026anjw](https://www.wis-tns.org/object/2026anjw) near IC 1639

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
| Discovery | 2026-12-14T02:59:04Z · 4 days · 19.71 r |
| Latest public photometry | Not available in the staged feed |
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

### 100. [AT2026anjy](https://www.wis-tns.org/object/2026anjy) near IC48

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC48 as this object's host. The 1.48525° (89.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T03:36:28Z · 4 days · 19.59 g |
| Latest public photometry | Not available in the staged feed |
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

### 101. [AT2026ankh](https://www.wis-tns.org/object/2026ankh) near NGC1302

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1302 as this object's host. The 1.67808° (100.68′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T03:44:34Z · 3 days · 23.1 i |
| Latest public photometry | Not available in the staged feed |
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

### 102. [AT2026ankz](https://www.wis-tns.org/object/2026ankz) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.07241° (64.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T03:45:55Z · 3 days · 21.74 i |
| Latest public photometry | Not available in the staged feed |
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

### 103. [AT2026anlm](https://www.wis-tns.org/object/2026anlm) near NGC3198

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3198 as this object's host. The 1.56182° (93.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T11:15:12Z · 6 days · 19.88 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5210....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR5210....1S/abstract) |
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
| Separation | 1.56182° · 93.71′ |
| Catalog description | NGC 3198, also known as Herschel 146 is a barred spiral galaxy in the constellation Ursa Major. It was discovered by German-British astronomer William Herschel on 15 January 1788. NGC 3198 is located in the Leo Spur, which is part of the Virgo Supercluster, and is approximately 47 million light years away. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anlm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=155.7085908%2044.0770197&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 104. [AT2026anlw](https://www.wis-tns.org/object/2026anlw) near NGC4030

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4030 as this object's host. The 1.69835° (101.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T12:27:25Z · 3 days · 19.9 r |
| Latest public photometry | Not available in the staged feed |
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

### 105. [AT2026anma](https://www.wis-tns.org/object/2026anma) near SN 1994I

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify SN 1994I as this object's host. The 1.91785° (115.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T05:00:22Z · 3 days · 20.08 r |
| Latest public photometry | Not available in the staged feed |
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

### 106. [AT2026anmt](https://www.wis-tns.org/object/2026anmt) near NGC4179

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4179 as this object's host. The 1.14000° (68.40′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T12:26:45Z · 3 days · 19.88 r |
| Latest public photometry | Not available in the staged feed |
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

### 107. [AT2026anmx](https://www.wis-tns.org/object/2026anmx) near IC 3591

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
| Discovery | 2026-12-15T12:26:04Z · 3 days · 19.71 r |
| Latest public photometry | Not available in the staged feed |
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

### 108. [AT2026annc](https://www.wis-tns.org/object/2026annc) near IC 2947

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
| Discovery | 2026-12-15T03:46:09Z · 3 days · 19.75 wide |
| Latest public photometry | Not available in the staged feed |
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

### 109. [AT2026anns](https://www.wis-tns.org/object/2026anns) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.99088° (119.45′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T04:40:49Z · 4 days · 20.58 g |
| Latest public photometry | Not available in the staged feed |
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

### 110. [AT2026annu](https://www.wis-tns.org/object/2026annu) near IC 1568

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
| Discovery | 2026-12-11T03:48:27Z · 7 days · 20.06 i |
| Latest public photometry | Not available in the staged feed |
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

### 111. [AT2026anoe](https://www.wis-tns.org/object/2026anoe) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.96957° (118.17′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T04:29:32Z · 2 days · 22.29 z |
| Latest public photometry | Not available in the staged feed |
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

### 112. [AT2026anox](https://www.wis-tns.org/object/2026anox) near NGC3189

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3189 as this object's host. The 1.09603° (65.76′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T12:48:31Z · 6 days · 20.75 w |
| Latest public photometry | Not available in the staged feed |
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

### 113. [AT2026anqo](https://www.wis-tns.org/object/2026anqo) near IC 892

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
| Discovery | 2026-12-15T13:30:52Z · 3 days · 19.72 r |
| Latest public photometry | Not available in the staged feed |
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

### 114. [AT2026anse](https://www.wis-tns.org/object/2026anse) near IC 1880

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1880 as this object's host. The 1.18990° (71.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T03:58:31Z · 3 days · 20.15 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.18990° · 71.39′ |
| Catalog description | NGC 1198 is an elliptical galaxy in the constellation of Perseus. Its velocity with respect to the cosmic microwave background is 1419 ± 14 km/s, which corresponds to a Hubble distance of 20.92 ± 1.48 Mpc. It was discovered by French astronomer Édouard Stephan on 6 December 1880. This galaxy was also observed by the American astronomer Lewis Swift on 27 October 1888, and was later added to the Index Catalogue as IC 282. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1880 has the different designation NGC 1198 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anse) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=46.154583%20-10.830028&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 115. [AT2026antv](https://www.wis-tns.org/object/2026antv) near IC2006

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2006 as this object's host. The 1.51416° (90.85′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T07:03:37Z · 1 days · 23.18 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.51416° · 90.85′ |
| Catalog description | IC 2006 is an elliptical galaxy in the constellation Eridanus. The galaxy was discovered on 3 October 1897 by the American astronomer Lewis A. Swift. It is estimated to be around 60 to 70 million light years away, in the Fornax Cluster. The galaxy is one of the smaller in the Fornax cluster, with a diameter of only 35 000 light-years. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026antv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.697585%20-34.454424&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 116. [AT2026anue](https://www.wis-tns.org/object/2026anue) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.19452° (71.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T04:55:12Z · 1 days · 23.12 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.19452° · 71.67′ |
| Catalog description | NGC 1425, also known as IC 1988, is a spiral galaxy around 71 million light-years away in the constellation Fornax. It was discovered by William Herschel on Oct 9, 1790, and it belongs to the Fornax cluster. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anue) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.3411404%20-29.3190092&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 117. [AT2026anxe](https://www.wis-tns.org/object/2026anxe) near NGC797

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC797 as this object's host. The 1.58033° (94.82′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T10:29:38Z · 2 days · 20.32 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC797** · `IC 510 NED01` |
| Catalog display name | NGC797 |
| Type / constellation | Galaxy · Hya |
| Catalog magnitude / angular size | — · 0.33′ × 0.18′ |
| Distance | — |
| Separation | 1.58033° · 94.82′ |
| Catalog description | NGC 797 is a barred spiral galaxy in the constellation of Andromeda. Its velocity with respect to the cosmic microwave background is 5,414±17 km/s, which corresponds to a Hubble distance of 260.4 ± 18.3 Mly (79.85 ± 5.60 Mpc). However, three non-redshift measurements give a much farther mean distance of 369.64 ± 4.35 Mly (113.333 ± 1.333 Mpc). It was discovered by German-British astronomer William Herschel on 21 September 1786. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anxe) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=129.324625%20-3.087833&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 118. [AT2026anxm](https://www.wis-tns.org/object/2026anxm) near NGC3621

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3621 as this object's host. The 1.66620° (99.97′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:25:45Z · 3 days · 19.67 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.66620° · 99.97′ |
| Catalog description | NGC 3621 is a disk spiral galaxy about 22 Mly (6.7 Mpc) away in the equatorial constellation of Hydra. It was discovered by German-British astronomer William Herschel on 17 February 1790. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anxm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=170.553158%20-34.263266&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 119. [AT2026anxr](https://www.wis-tns.org/object/2026anxr) near IC651

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC651 as this object's host. The 1.86246° (111.75′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T12:08:53Z · 3 days · 20.17 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.86246° · 111.75′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) bright, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, gradually brighter middle, or in the middle, resolvable (mottled, not resolved) |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anxr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=161.3320368%20-3.6019421&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 120. [AT2026anxy](https://www.wis-tns.org/object/2026anxy) near IC2582

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2582 as this object's host. The 1.53900° (92.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T16:47:31Z · 1 days · 19.55 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2582** · `IC2582` |
| Catalog display name | IC2582 |
| Type / constellation | Galaxy · Antlia |
| Catalog magnitude / angular size | 12.9 · 1.29′ × 1.25′ |
| Distance | — |
| Separation | 1.53900° · 92.34′ |
| Catalog description | brighter middle, or in the middle, indistinct (corner of plate) |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anxy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=155.518038%20-30.233192&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 121. [AT2026anyq](https://www.wis-tns.org/object/2026anyq) near Caldwell 45 (C45)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Caldwell 45 (C45) as this object's host. The 1.27667° (76.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T13:25:35Z · 2 days · 20.08 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Caldwell 45 (C45)** · `C45` |
| Catalog display name | Caldwell 45 (C45) |
| Type / constellation | Galaxy · Bootes |
| Catalog magnitude / angular size | 10.2 · 6′ × 4′ |
| Distance | 22,300 kpc |
| Separation | 1.27667° · 76.60′ |
| Catalog description | NGC 5248 is a compact intermediate spiral galaxy in the constellation Boötes. Its velocity with respect to the cosmic microwave background is 1437 ± 20 km/s, which corresponds to a Hubble distance of 69.1 ± 4.9 Mly (21.19 ± 1.51 Mpc). However, 17 non redshift measurements give a much closer distance of 42.52 ± 3.16 Mly (13.038 ± 0.969 Mpc). It was discovered on 15 April 1784 by German-British astronomer William Herschel. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anyq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=205.092458%209.953111&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 122. [AT2026anyx](https://www.wis-tns.org/object/2026anyx) near IC 963

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 963 as this object's host. The 1.19206° (71.52′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T13:22:38Z · 2 days · 19.84 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 963** · `IC 963` |
| Catalog display name | IC 5332 |
| Type / constellation | Galaxy · Boo |
| Catalog magnitude / angular size | — · 0.64′ × 0.53′ |
| Distance | — |
| Separation | 1.19206° · 71.52′ |
| Catalog description | IC 5332, also known as PGC 71775, is an intermediate spiral galaxy about 30 million light-years away in the constellation Sculptor. It was discovered by American astronomer Lewis Swift on 19 November 1897. IC 5332 is too faint to be visible to the naked eye, with an apparent magnitude of 10.72. Viewed from earth, it is nearly face on. It has a very small central bulge and open spiral arms accounting for its SABc classification. The galaxy lies in the direction of the galactic south pole. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 963 has the different designation IC 5332 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anyx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=209.283867%2016.217592&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 123. [AT2026anyy](https://www.wis-tns.org/object/2026anyy) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 1.99434° (119.66′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T04:54:35Z · 1 days · 22.75 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.99434° · 119.66′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anyy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.308275%20-29.380072&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 124. [AT2026anzo](https://www.wis-tns.org/object/2026anzo) near NGC821

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC821 as this object's host. The 1.42677° (85.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T03:10:43Z · 4 days · 20.3 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC821** · `NGC821` |
| Catalog display name | NGC821 |
| Type / constellation | Galaxy · Aries |
| Catalog magnitude / angular size | 10.8 · 2.45′ × 2.1′ |
| Distance | — |
| Separation | 1.42677° · 85.61′ |
| Catalog description | NGC 821 is an elliptical galaxy in the constellation Aries. It is estimated to be about 80 million light-years from the Milky Way and has a diameter of approximately 55,000 light years. NGC 821 was discovered on September 4, 1786, by astronomer Wilhelm Herschel. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anzo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=33.2899685%2010.1957554&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 125. [AT2026anzu](https://www.wis-tns.org/object/2026anzu) near NGC3423

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3423 as this object's host. The 1.54777° (92.87′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T22:22:04Z · 7 days · 22.27 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3423** · `NGC3423` |
| Catalog display name | NGC3423 |
| Type / constellation | Galaxy · Sextans |
| Catalog magnitude / angular size | 11.2 · 3.56′ × 3.03′ |
| Distance | — |
| Separation | 1.54777° · 92.87′ |
| Catalog description | NGC 3423 is a spiral galaxy in the constellation Sextans. The galaxy lies about 45 million light years away from Earth, which means, given its apparent dimensions, that NGC 3423 is approximately 50,000 light years across. It was discovered by William Herschel on February 23, 1784. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anzu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=163.565042%204.488122&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 126. [AT2026aobe](https://www.wis-tns.org/object/2026aobe) near NGC1398

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1398 as this object's host. The 1.08882° (65.33′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-18T05:12:30Z · 0 days · 23.38 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.08882° · 65.33′ |
| Catalog description | NGC 1398 is an isolated barred spiral galaxy exhibiting a double ring structure. It is located 65 million light years from the Earth, in the constellation of Fornax. The galaxy, with a diameter of approximately 292,000 light years, is bigger than the Milky Way. Over 100 billion stars are in the galaxy. The discovery credit for NGC 1398 is often given to Friedrich Winnecke of Karlsruhe, Germany, who observed it on 17 December 1868, while he was searching for comets. German astronomer Wilhelm Tempel had first observed it on 9 October 1861, but he did not publish his observation until 1882. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aobe) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.2060054%20-27.3267198&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 127. [AT2026amxq](https://www.wis-tns.org/object/2026amxq) near NGC1433

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1433 as this object's host. The 0.98013° (58.81′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T12:32:20Z · 13 days · 20.52 L |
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

### 128. [AT2026amxw](https://www.wis-tns.org/object/2026amxw) near IC1898

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1898 as this object's host. The 0.87616° (52.57′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T12:04:25Z · 13 days · 20.44 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5106....1P](https://ui.adsabs.harvard.edu/abs/2026TNSTR5106....1P/abstract) |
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
| Separation | 0.87616° · 52.57′ |
| Catalog description | nebula little (adv.); long (adj.) irregular north extremely, excessively at 60deg , suspected |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amxw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=48.524992%20-22.352396&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 129. [AT2026amyj](https://www.wis-tns.org/object/2026amyj) near IC438

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC438 as this object's host. The 0.54929° (32.96′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T12:27:19Z · 9 days · 20.3 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5106....1P](https://ui.adsabs.harvard.edu/abs/2026TNSTR5106....1P/abstract) |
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
| Separation | 0.54929° · 32.96′ |
| Catalog description | IC 438 is a spiral galaxy in the constellation of Lepus. Its velocity with respect to the cosmic microwave background is 3,199±6 km/s, which corresponds to a Hubble distance of 153.9 ± 10.8 Mly (47.18 ± 3.30 Mpc). However, 17 non-redshift measurements give a much closer distance of 136.45 ± 4.29 Mly (41.835 ± 1.314 Mpc). It was discovered by American astronomer Lewis Swift on 7 January 1891. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amyj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=88.3382532%20-18.4189375&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 130. [AT2026anli](https://www.wis-tns.org/object/2026anli) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.77654° (46.59′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T03:42:40Z · 10 days · 24.09 r |
| Latest public photometry | Not available in the staged feed |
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

### 131. [AT2026anlt](https://www.wis-tns.org/object/2026anlt) near IC277

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC277 as this object's host. The 0.75315° (45.19′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:11:48Z · 12 days · 20.13 r |
| Latest public photometry | Not available in the staged feed |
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

### 132. [AT2026anlu](https://www.wis-tns.org/object/2026anlu) near NGC5363

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5363 as this object's host. The 0.71113° (42.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T13:24:23Z · 8 days · 20.05 r |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anlu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=208.3167273%205.3040949&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 133. [AT2026anmg](https://www.wis-tns.org/object/2026anmg) near NGC4414

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4414 as this object's host. The 0.93338° (56.00′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T06:28:15Z · 16 days · 19.71 L |
| Latest public photometry | Not available in the staged feed |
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

### 134. [AT2026annx](https://www.wis-tns.org/object/2026annx) near IC 1568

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
| Discovery | 2026-12-07T03:02:21Z · 11 days · 20.62 r |
| Latest public photometry | Not available in the staged feed |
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

### 135. [AT2026anup](https://www.wis-tns.org/object/2026anup) near NGC3521

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3521 as this object's host. The 0.67503° (40.50′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T22:42:14Z · 30 days · 21.38 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3521** · `NGC3521` |
| Catalog display name | NGC3521 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | 9.1 · 8.32′ × 4.47′ |
| Distance | — |
| Separation | 0.67503° · 40.50′ |
| Catalog description | NGC 3521, also known as the Bubble Galaxy, is a flocculent intermediate spiral galaxy located in the constellation Leo. Its velocity with respect to the cosmic microwave background is 1167 ± 26 km/s, which corresponds to a Hubble distance of 56.1 ± 4.1 Mly (17.21 ± 1.26 Mpc). However, 26 non-redshift measurements give a much closer distance of 37.17 ± 1.83 Mly (11.395 ± 0.56 Mpc). It was discovered by German-British astronomer William Herschel on 22 February 1784. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anup) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=166.780625%200.383925&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 136. [AT2026anuu](https://www.wis-tns.org/object/2026anuu) near IC 632

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 632 as this object's host. The 0.31995° (19.20′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T22:00:28Z · 11 days · 20.28 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 632** · `IC 632` |
| Catalog display name | NGC 5334 |
| Type / constellation | Galaxy · Sex |
| Catalog magnitude / angular size | — · 0.98′ × 0.57′ |
| Distance | — |
| Separation | 0.31995° · 19.20′ |
| Catalog description | NGC 5334 is a face-on barred spiral galaxy in the constellation Virgo. Its velocity with respect to the cosmic microwave background is 1668 ± 20 km/s, which corresponds to a Hubble distance of 80.2 ± 5.7 Mly (24.60 ± 1.75 Mpc). However, five non-redshift measurements give a distance of 108.68 ± 7.45 Mly (33.320 ± 2.283 Mpc). It was discovered by German-British astronomer William Herschel on 15 April 1787. It was also observed by American astronomer Lewis Swift on 20 April 1897 and listed in the Index Catalogue as IC 4338. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 632 has the different designation NGC 5334 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anuu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=159.5415%20-0.219742&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 137. [AT2026anuz](https://www.wis-tns.org/object/2026anuz) near IC 1749

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1749 as this object's host. The 0.64562° (38.74′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T16:53:45Z · 20 days · 21.95 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.64562° · 38.74′ |
| Catalog description | NGC 1701, also known as the Trekkie Galaxy, is a large unbarred spiral galaxy located in the constellation Caelum. Its speed relative to the cosmic microwave background is 5,836 ± 24 km/s, which corresponds to a Hubble distance of 86.1 ± 6.0 Mpc. It was discovered by the British astronomer John Herschel in 1834. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1749 has the different designation NGC 1701 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anuz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=29.435%206.227617&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 138. [AT2026anvh](https://www.wis-tns.org/object/2026anvh) near IC 1481

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1481 as this object's host. The 0.86143° (51.69′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T13:26:24Z · 9 days · 22.59 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.86143° · 51.69′ |
| Catalog description | IC 1481 is a spiral galaxy located in the Pisces constellation. It is located 289 million light years from Earth and was discovered by Austrian astronomer, Rudolf Spitaler on October 6, 1891. The galaxy has an approximate diameter of 65,000 light years with a surface brightness of 12.8 square arcmin. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anvh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=350.627708%205.518353&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 139. [AT2026anvj](https://www.wis-tns.org/object/2026anvj) near IC 70

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 70 as this object's host. The 0.33591° (20.15′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T14:54:14Z · 9 days · 22.37 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 70** · `IC 70` |
| Catalog display name | IC 1101 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 0.42′ × 0.24′ |
| Distance | — |
| Separation | 0.33591° · 20.15′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 70 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anvj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=15.435083%200.341272&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 140. [AT2026anwf](https://www.wis-tns.org/object/2026anwf) near NGC3953

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3953 as this object's host. The 0.89435° (53.66′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T20:47:02Z · 16 days · 21.69 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.89435° · 53.66′ |
| Catalog description | NGC 3953 is a barred spiral galaxy located in the constellation Ursa Major. Its velocity with respect to the cosmic microwave background is 1,236±13 km/s, which corresponds to a Hubble distance of 59.4 ± 4.2 Mly (18.22 ± 1.29 Mpc). However, 33 non-redshift measurements give a closer mean distance of 54.10 ± 1.93 Mly (16.588 ± 0.592 Mpc). It was discovered by Pierre Méchain on 12 March 1781. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anwf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=177.180458%2052.778481&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 141. [AT2026anwg](https://www.wis-tns.org/object/2026anwg) near NGC4026

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4026 as this object's host. The 0.83989° (50.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T20:47:02Z · 16 days · 21.31 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4026** · `NGC4026` |
| Catalog display name | NGC4026 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 10.8 · 4.41′ × 0.87′ |
| Distance | — |
| Separation | 0.83989° · 50.39′ |
| Catalog description | NGC 4026 is an edge-on lenticular galaxy in the constellation Ursa Major. It is located at a distance of circa 50 million light years from Earth, which, given its apparent dimensions, means that NGC 4026 is about 80,000 light years across. It was discovered by William Herschel on April 12, 1789. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anwg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=178.728042%2051.416978&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 142. [AT2026anwj](https://www.wis-tns.org/object/2026anwj) near NGC2841

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2841 as this object's host. The 0.90992° (54.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T18:24:28Z · 11 days · 20.94 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.90992° · 54.60′ |
| Catalog description | NGC 2841 is an unbarred spiral galaxy in the northern circumpolar constellation of Ursa Major. It was discovered on 9 March, 1788 by German-born astronomer William Herschel. J. L. E. Dreyer, the author of the New General Catalogue, described it as, "very bright, large, very much extended 151°, very suddenly much brighter middle equal to 10th magnitude star". Initially thought to be about 30 million light-years distant, a 2001 Hubble Space Telescope survey of the galaxy's Cepheid variables determined its distance to be approximately 14.1 megaparsecs, or 46 million light-years. The optical size of the galaxy is 8.1′ × 3.5′. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anwj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=141.69075%2050.459286&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 143. [AT2026aoap](https://www.wis-tns.org/object/2026aoap) near NGC2950

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2950 as this object's host. The 0.55095° (33.06′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T21:47:31Z · 16 days · 21.46 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2950** · `NGC2950` |
| Catalog display name | NGC2950 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 11 · 2.62′ × 1.65′ |
| Distance | 20,100 kpc |
| Separation | 0.55095° · 33.06′ |
| Catalog description | NGC 2950 is a lenticular galaxy in the northern constellation of Ursa Major, about 50 million light years from the Milky Way and receding with a heliocentric radial velocity of 1,329 km/s. It was discovered in 1790 by the Anglo-German astronomer William Herschel. NGC 2950 is a field galaxy, it is not part of a galaxy cluster or galaxy group, and thus is gravitationally isolated. Nine certain and four possible dwarf galaxies have been identified around NGC 2950. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoap) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=145.161792%2058.361411&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 144. [AT2026aobz](https://www.wis-tns.org/object/2026aobz) near NGC1398

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1398 as this object's host. The 0.89720° (53.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T05:24:04Z · 19 days · 23.46 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.89720° · 53.83′ |
| Catalog description | NGC 1398 is an isolated barred spiral galaxy exhibiting a double ring structure. It is located 65 million light years from the Earth, in the constellation of Fornax. The galaxy, with a diameter of approximately 292,000 light years, is bigger than the Milky Way. Over 100 billion stars are in the galaxy. The discovery credit for NGC 1398 is often given to Friedrich Winnecke of Karlsruhe, Germany, who observed it on 17 December 1868, while he was searching for comets. German astronomer Wilhelm Tempel had first observed it on 9 October 1861, but he did not publish his observation until 1882. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aobz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.416122%20-27.193961&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 145. [SN2026aijt](https://www.wis-tns.org/object/2026aijt) near IC 673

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
| Discovery | 2026-11-03T12:53:54Z · 45 days · 19.16 r |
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

### 146. [SN2026alyg](https://www.wis-tns.org/object/2026alyg) near NGC3229

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3229 as this object's host. The 1.83185° (109.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.092 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T10:40:37Z · 13 days · 19.54 g |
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

### 147. [SN2026amkm](https://www.wis-tns.org/object/2026amkm) near Witch Head nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Witch Head nebula as this object's host. The 1.91847° (115.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T03:47:37Z · 11 days · 19.75 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4991....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4991....1T/abstract) |
| Classification references | [2026TNSCR5241....1S](https://ui.adsabs.harvard.edu/abs/2026TNSCR5241....1S/abstract) |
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
| Separation | 1.91847° · 115.11′ |
| Catalog description | faint, extremely, excessively large, irregular figure, 1779 involved, involving suddenly (abruptly) / south |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amkm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=77.924424%20-7.0639912&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 148. [AT2026anlk](https://www.wis-tns.org/object/2026anlk) near IC656

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC656 as this object's host. The 0.83512° (50.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T04:29:40Z · 3 days · 20.32 L |
| Latest public photometry | Not available in the staged feed |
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

### 149. [AT2026anoo](https://www.wis-tns.org/object/2026anoo) near IC 2109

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
| Discovery | 2026-12-15T04:07:30Z · 3 days · 20.01 r |
| Latest public photometry | Not available in the staged feed |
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

### 150. [AT2026anpz](https://www.wis-tns.org/object/2026anpz) near IC3133

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC3133 as this object's host. The 0.79515° (47.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T12:26:45Z · 3 days · 19.89 r |
| Latest public photometry | Not available in the staged feed |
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

### 151. [AT2026anqn](https://www.wis-tns.org/object/2026anqn) near NGC5665

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5665 as this object's host. The 0.84557° (50.73′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T13:33:04Z · 3 days · 19.54 r |
| Latest public photometry | Not available in the staged feed |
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

### 152. [AT2026ansi](https://www.wis-tns.org/object/2026ansi) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 0.62490° (37.49′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T04:54:23Z · 1 days · 22.53 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.62490° · 37.49′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ansi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.3862087%20-4.885341&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 153. [AT2026ansl](https://www.wis-tns.org/object/2026ansl) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 0.99978° (59.99′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T04:54:23Z · 1 days · 22.75 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.99978° · 59.99′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ansl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=36.3892068%20-5.3942397&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 154. [AT2026alhu](https://www.wis-tns.org/object/2026alhu) near Caldwell 70 (C70)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Caldwell 70 (C70) as this object's host. The 1.18634° (71.18′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T10:08:48Z · 17 days · 19.72 L |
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
| Subject | **Caldwell 70 (C70)** · `C70` |
| Catalog display name | Caldwell 70 (C70) |
| Type / constellation | Galaxy · Sculptor |
| Catalog magnitude / angular size | 8.1 · 20′ × 13′ |
| Distance | 4,080 kpc |
| Separation | 1.18634° · 71.18′ |
| Catalog description | NGC 300 (also known as Caldwell 70 or the Sculptor Pinwheel Galaxy) is a spiral galaxy in the constellation Sculptor. It was discovered on 5 August 1826 by Scottish astronomer James Dunlop. It is one of the closest galaxies to the Local Group, and it most likely lies between the latter and the Sculptor Group. It is the brightest of the five main spirals in the direction of the Sculptor Group. It is inclined at an angle of 42° when viewed from Earth and shares many characteristics of the Triangulum Galaxy. It is about 94,000 light-years in diameter, somewhat smaller than the Milky Way, and has an estimated mass of (2.9 ± 0.2) × 1010 M☉. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alhu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=14.297073%20-36.5905935&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 155. [AT2026alvu](https://www.wis-tns.org/object/2026alvu) near IC2152

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2152 as this object's host. The 1.99872° (119.92′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T14:16:54Z · 14 days · 20.04 L |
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

### 156. [AT2026alwu](https://www.wis-tns.org/object/2026alwu) near IC676

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC676 as this object's host. The 1.86236° (111.74′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T05:16:31Z · 14 days · 19.53 L |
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

### 157. [AT2026alza](https://www.wis-tns.org/object/2026alza) near IC625

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC625 as this object's host. The 1.41563° (84.94′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T17:31:56Z · 13 days · 19.62 L |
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

### 158. [AT2026amfv](https://www.wis-tns.org/object/2026amfv) near IC983

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC983 as this object's host. The 1.62227° (97.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T13:25:51Z · 12 days · 19.73 r |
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

### 159. [AT2026amge](https://www.wis-tns.org/object/2026amge) near NGC779

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC779 as this object's host. The 1.86986° (112.19′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T22:21:26Z · 18 days · 20.23 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4972....1R](https://ui.adsabs.harvard.edu/abs/2026TNSTR4972....1R/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC779** · `NGC779` |
| Catalog display name | NGC779 |
| Type / constellation | Galaxy · Cetus |
| Catalog magnitude / angular size | 11.2 · 1.35′ × 0.58′ |
| Distance | — |
| Separation | 1.86986° · 112.19′ |
| Catalog description | NGC 779 is a spiral galaxy seen edge-on, located in the constellation Cetus. It is located at a distance of circa 60 million light years from Earth, which, given its apparent dimensions, means that NGC 779 is about 70,000 light years across. It was discovered by William Herschel on September 10, 1785. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amge) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=30.7356343%20-4.2766229&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 160. [AT2026amtr](https://www.wis-tns.org/object/2026amtr) near IC2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2163 as this object's host. The 1.20836° (72.50′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T16:58:27Z · 12 days · 20.31 L |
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
| Subject | **IC2163** · `IC2163` |
| Catalog display name | IC2163 |
| Type / constellation | Galaxy · Canis Major |
| Catalog magnitude / angular size | 11.1 · 3.37′ × 0.95′ |
| Distance | 21,100 kpc |
| Separation | 1.20836° · 72.50′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amtr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=94.6461289%20-20.27523&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 161. [AT2026amxf](https://www.wis-tns.org/object/2026amxf) near NGC3079

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3079 as this object's host. The 1.81488° (108.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T10:20:10Z · 13 days · 20.09 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5116....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR5116....1S/abstract) |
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
| Separation | 1.81488° · 108.89′ |
| Catalog description | NGC 3079 is a barred spiral galaxy about 50 million light-years away, and located in the constellation Ursa Major. The galaxy was discovered by German-British astronomer William Herschel on 1 April 1790. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amxf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=153.6937549%2055.5536388&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 162. [AT2026amyt](https://www.wis-tns.org/object/2026amyt) near NGC1964

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1964 as this object's host. The 1.64697° (98.82′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T11:59:15Z · 9 days · 19.99 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5106....1P](https://ui.adsabs.harvard.edu/abs/2026TNSTR5106....1P/abstract) |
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
| Separation | 1.64697° · 98.82′ |
| Catalog description | NGC 1964 is a barred spiral galaxy in the constellation Lepus. The galaxy lies 65 million light years away from Earth, which means, given its apparent dimensions, that NGC 1964 is approximately 150,000 light years across. At its center lies a supermassive black hole, with estimated mass 2.5 × 107 M☉. The galaxy features two tightly wound inner spiral arms within a disk with high surface brightness and two outer, more open spiral arms that originate near the inner ring. The outer arms feature few small HII regions. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amyt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=81.816665%20-21.102573&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 163. [AT2026anfr](https://www.wis-tns.org/object/2026anfr) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.26250° (75.75′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:22:42Z · 21 days · 22.8 i |
| Latest public photometry | Not available in the staged feed |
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

### 164. [AT2026anll](https://www.wis-tns.org/object/2026anll) near IC598

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC598 as this object's host. The 1.02821° (61.69′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T09:56:42Z · 8 days · 20.55 g |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anll) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=151.9579752%2043.6381427&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 165. [AT2026anmh](https://www.wis-tns.org/object/2026anmh) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.49964° (89.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:31:53Z · 9 days · 24.08 g |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anmh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=60.692926%20-49.0714436&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 166. [AT2026anmu](https://www.wis-tns.org/object/2026anmu) near NGC4802

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4802 as this object's host. The 1.61219° (96.73′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T13:22:19Z · 8 days · 19.75 r |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anmu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=192.316333%20-12.243722&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 167. [AT2026annf](https://www.wis-tns.org/object/2026annf) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.86000° (111.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:26:16Z · 17 days · 24.5 F106 |
| Latest public photometry | Not available in the staged feed |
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

### 168. [AT2026anni](https://www.wis-tns.org/object/2026anni) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.90595° (114.36′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:32:05Z · 17 days · 24.43 F106 |
| Latest public photometry | Not available in the staged feed |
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

### 169. [AT2026anpw](https://www.wis-tns.org/object/2026anpw) near IC3391

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC3391 as this object's host. The 1.17487° (70.49′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T12:50:55Z · 12 days · 20.08 r |
| Latest public photometry | Not available in the staged feed |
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

### 170. [AT2026anqi](https://www.wis-tns.org/object/2026anqi) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 1.86953° (112.17′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:22:59Z · 12 days · 23.77 r |
| Latest public photometry | Not available in the staged feed |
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

### 171. [AT2026anqr](https://www.wis-tns.org/object/2026anqr) near Superwind Galaxy

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Superwind Galaxy as this object's host. The 1.49967° (89.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T13:19:07Z · 8 days · 19.97 r |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anqr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=190.972699%20-1.9290536&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 172. [AT2026anqv](https://www.wis-tns.org/object/2026anqv) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.09878° (65.93′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:23:02Z · 21 days · 23.25 i |
| Latest public photometry | Not available in the staged feed |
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

### 173. [AT2026anqy](https://www.wis-tns.org/object/2026anqy) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.38469° (83.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:35:00Z · 17 days · 24 F106 |
| Latest public photometry | Not available in the staged feed |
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

### 174. [AT2026ansa](https://www.wis-tns.org/object/2026ansa) near NGC 1954

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 1954 as this object's host. The 1.58031° (94.82′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T02:05:39Z · 11 days · 20.64 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.58031° · 94.82′ |
| Catalog description | NGC 1954 is a large spiral galaxy in the constellation of Lepus. Its velocity with respect to the cosmic microwave background is 3,172 ± 4 km/s, which corresponds to a Hubble distance of 46.8 ± 3.3 Mpc Mpc. It was discovered by German-British astronomer William Herschel on 14 December 1786. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ansa) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=0.4572892%2018.2209958&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 175. [AT2026ansz](https://www.wis-tns.org/object/2026ansz) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.82790° (109.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:19:00Z · 17 days · 25.9 F106 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.82790° · 109.67′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ansz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.43525%2072.843464&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 176. [AT2026anta](https://www.wis-tns.org/object/2026anta) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.73649° (104.19′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:17:00Z · 17 days · 26.6 F106 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.73649° · 104.19′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anta) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.099867%2072.858914&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 177. [AT2026anto](https://www.wis-tns.org/object/2026anto) near Caldwell 7 (C7)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Caldwell 7 (C7) as this object's host. The 1.78056° (106.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T11:51:48Z · 11 days · 20.24 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Caldwell 7 (C7)** · `C7` |
| Catalog display name | Caldwell 7 (C7) |
| Type / constellation | Galaxy · Camelopardalis |
| Catalog magnitude / angular size | 8.9 · 18′ × 10′ |
| Distance | — |
| Separation | 1.78056° · 106.83′ |
| Catalog description | NGC 2403 is an intermediate spiral galaxy in the constellation Camelopardalis. It is an outlying member of the M81 Group, and is approximately 8 million light-years distant. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anto) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=110.7770013%2066.7177991&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 178. [AT2026anui](https://www.wis-tns.org/object/2026anui) near Local Group

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Local Group as this object's host. The 1.79018° (107.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T23:19:40Z · 8 days · 22.03 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.79018° · 107.41′ |
| Catalog description | The Local Group is the galaxy group that includes the Milky Way, where Earth is located. It consists of two collections of galaxies in a "dumbbell" shape; the Milky Way and its satellites form one lobe, and the Andromeda Galaxy and its satellites constitute the other. The two collections are separated by about 800 kiloparsecs (3×10^6 ly; 2×1019 km) and are moving toward one another with a velocity of 123 km/s. The center of the group is located at about 450 kpc (1.5 million ly) away from the Milky Way, placing it slightly closer to the Andromeda Galaxy by roughly 300 kpc (1 million ly), in which the latter may be more massive than the former in terms of mass. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anui) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=172.413833%204.915378&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 179. [AT2026anum](https://www.wis-tns.org/object/2026anum) near Local Group

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Local Group as this object's host. The 1.10054° (66.03′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T23:06:43Z · 26 days · 21.8 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.10054° · 66.03′ |
| Catalog description | The Local Group is the galaxy group that includes the Milky Way, where Earth is located. It consists of two collections of galaxies in a "dumbbell" shape; the Milky Way and its satellites form one lobe, and the Andromeda Galaxy and its satellites constitute the other. The two collections are separated by about 800 kiloparsecs (3×10^6 ly; 2×1019 km) and are moving toward one another with a velocity of 123 km/s. The center of the group is located at about 450 kpc (1.5 million ly) away from the Milky Way, placing it slightly closer to the Andromeda Galaxy by roughly 300 kpc (1 million ly), in which the latter may be more massive than the former in terms of mass. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anum) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=171.671875%205.005661&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 180. [AT2026anuy](https://www.wis-tns.org/object/2026anuy) near IC 1507

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1507 as this object's host. The 1.07665° (64.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T12:25:55Z · 16 days · 22.05 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.07665° · 64.60′ |
| Catalog description | IC 1613 is an irregular dwarf galaxy located on the outskirts of the Local group around 730 kiloparsecs from Earth in the constellation of Cetus near the star 26 Ceti. It has a low mass with its mass only being around 10^8 solar masses. It has played an important role in the calibration of the Cepheid variable period-luminosity relation for estimating distances. Other than the Magellanic Clouds, it is one of the few Local Group dwarf irregular galaxy where RR Lyrae-type variables have been observed; this factor, along with an unusually low abundance of interstellar dust both within IC 1613 and along the line of sight enable especially accurate distance estimates. IC 1613 was discovered in 1906 by Max Wolf, and is approaching Earth at 234 km/s. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1507 has the different designation IC 1613 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anuy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=356.587125%200.630628&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 181. [AT2026anvb](https://www.wis-tns.org/object/2026anvb) near IC 5374

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 5374 as this object's host. The 1.23432° (74.06′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T12:28:48Z · 16 days · 22.73 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 5374** · `IC 5374` |
| Catalog display name | NGC5374 |
| Type / constellation | Galaxy · Psc |
| Catalog magnitude / angular size | — · 0.67′ × 0.57′ |
| Distance | — |
| Separation | 1.23432° · 74.06′ |
| Catalog description | NGC 5374 is a barred spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 4,612±19 km/s, which corresponds to a Hubble distance of 221.9 ± 15.6 Mly (68.02 ± 4.77 Mpc). Additionally, seven non-redshift measurements give a similar mean distance of 224.16 ± 13.31 Mly (68.729 ± 4.081 Mpc). It was discovered by German-British astronomer William Herschel on 12 May 1793. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 5374 has the different designation NGC5374 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anvb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=359.557083%205.51055&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 182. [AT2026anvk](https://www.wis-tns.org/object/2026anvk) near IC 74

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 74 as this object's host. The 1.31219° (78.73′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T14:58:33Z · 9 days · 22.49 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.31219° · 78.73′ |
| Catalog description | IC 10 is an irregular galaxy in the constellation Cassiopeia. It was discovered by American astronomer Lewis Swift on 8 October 1887. In 1935 Nicholas Mayall became the first to suggest that the object is extragalactic. Edwin Hubble suspected it might belong to the Local Group of galaxies, but its status remained uncertain for decades. The radial velocity of IC 10 was measured in 1962, and it was found to be approaching the Milky Way at approximately 350 km/s, strengthening the evidence for its membership in the Local Group. Its membership in the group was finally confirmed in 1996 by direct measurements of its distance based on observations of Cepheids; most estimates place the galaxy 2–3 million light years from Earth, with some estimates ranging from 1.5–4.5 million light years. Despite its closeness, the galaxy is rather difficult to study because it lies near the plane of the Milky Way and is therefore  heavily obscured by interstellar matter. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 74 has the different designation IC 10 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anvk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=15.171208%204.188619&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 183. [AT2026anvm](https://www.wis-tns.org/object/2026anvm) near IC 5374

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 5374 as this object's host. The 1.84847° (110.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T14:00:57Z · 8 days · 22.22 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 5374** · `IC 5374` |
| Catalog display name | NGC5374 |
| Type / constellation | Galaxy · Psc |
| Catalog magnitude / angular size | — · 0.67′ × 0.57′ |
| Distance | — |
| Separation | 1.84847° · 110.91′ |
| Catalog description | NGC 5374 is a barred spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 4,612±19 km/s, which corresponds to a Hubble distance of 221.9 ± 15.6 Mly (68.02 ± 4.77 Mpc). Additionally, seven non-redshift measurements give a similar mean distance of 224.16 ± 13.31 Mly (68.729 ± 4.081 Mpc). It was discovered by German-British astronomer William Herschel on 12 May 1793. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 5374 has the different designation NGC5374 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anvm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=1.066792%206.169217&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 184. [AT2026anwc](https://www.wis-tns.org/object/2026anwc) near NGC3556

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3556 as this object's host. The 1.95686° (117.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T20:28:19Z · 19 days · 21.3 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.95686° · 117.41′ |
| Catalog description | Messier 108 is a barred spiral galaxy about 46 million light-years away from Earth in the northern constellation Ursa Major. It was discovered by Pierre Méchain in 1781 or 1782. From the Earth, this galaxy is seen almost edge-on. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anwc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=166.099708%2057.368483&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 185. [AT2026anwk](https://www.wis-tns.org/object/2026anwk) near NGC2549

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2549 as this object's host. The 1.93806° (116.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T18:53:16Z · 9 days · 21.55 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.93806° · 116.28′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anwk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=128.271542%2057.381067&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 186. [AT2026anwl](https://www.wis-tns.org/object/2026anwl) near NGC4689

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4689 as this object's host. The 1.57289° (94.37′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T12:23:26Z · 8 days · 20.34 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4689** · `NGC4689` |
| Catalog display name | NGC4689 |
| Type / constellation | Galaxy · Coma Berenices |
| Catalog magnitude / angular size | 10.9 · 3.82′ × 2.86′ |
| Distance | — |
| Separation | 1.57289° · 94.37′ |
| Catalog description | NGC 4689 is a spiral galaxy located about 54 million light-years away in the constellation of Coma Berenices. NGC 4689 is also classified as a LINER galaxy. NGC 4689 is inclined at an angle of about 36° which means that the galaxy is seen almost face-on to the Earth's line of sight. NGC 4689 was discovered by astronomer William Herschel on April 12, 1784. The galaxy is a member of the Virgo Cluster. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anwl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=190.6442213%2014.7128795&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 187. [AT2026anyn](https://www.wis-tns.org/object/2026anyn) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.75286° (105.17′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:31:40Z · 17 days · 26.31 F106 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.75286° · 105.17′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anyn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.022108%2072.981823&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 188. [AT2026anzk](https://www.wis-tns.org/object/2026anzk) near NGC 2782

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2782 as this object's host. The 1.65222° (99.13′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T09:57:50Z · 13 days · 20.34 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2782** · `NGC 2782` |
| Catalog display name | NGC 2782 |
| Type / constellation | Galaxy · Lyn |
| Catalog magnitude / angular size | 12.36 · 3.25′ × 2.41′ |
| Distance | — |
| Separation | 1.65222° · 99.13′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anzk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=136.3952587%2039.8386245&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 189. [AT2026anzy](https://www.wis-tns.org/object/2026anzy) near IC 673

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 673 as this object's host. The 1.29389° (77.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T23:15:21Z · 14 days · 20.91 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.29389° · 77.63′ |
| Catalog description | NGC 673 is an intermediate spiral galaxy in the constellation of Aries. Its velocity with respect to the cosmic microwave background is 4894 ± 20 km/s, which corresponds to a Hubble distance of 235.4 ± 16.5 Mly (72.18 ± 5.06 Mpc). In addition, 31 non redshift measurements give a closer distance of 206.09 ± 5.54 Mly (63.187 ± 1.699 Mpc). The galaxy was discovered by German-British astronomer William Herschel on 4 September 1786. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 673 has the different designation NGC673 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anzy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=168.209667%200.87415&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 190. [AT2026anzz](https://www.wis-tns.org/object/2026anzz) near IC 673

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 673 as this object's host. The 1.87263° (112.36′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T23:15:21Z · 14 days · 22.35 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.87263° · 112.36′ |
| Catalog description | NGC 673 is an intermediate spiral galaxy in the constellation of Aries. Its velocity with respect to the cosmic microwave background is 4894 ± 20 km/s, which corresponds to a Hubble distance of 235.4 ± 16.5 Mly (72.18 ± 5.06 Mpc). In addition, 31 non redshift measurements give a closer distance of 206.09 ± 5.54 Mly (63.187 ± 1.699 Mpc). The galaxy was discovered by German-British astronomer William Herschel on 4 September 1786. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 673 has the different designation NGC673 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anzz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=168.417417%201.444744&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 191. [AT2026aoaa](https://www.wis-tns.org/object/2026aoaa) near IC 673

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 673 as this object's host. The 1.23253° (73.95′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T23:16:48Z · 14 days · 21.16 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.23253° · 73.95′ |
| Catalog description | NGC 673 is an intermediate spiral galaxy in the constellation of Aries. Its velocity with respect to the cosmic microwave background is 4894 ± 20 km/s, which corresponds to a Hubble distance of 235.4 ± 16.5 Mly (72.18 ± 5.06 Mpc). In addition, 31 non redshift measurements give a closer distance of 206.09 ± 5.54 Mly (63.187 ± 1.699 Mpc). The galaxy was discovered by German-British astronomer William Herschel on 4 September 1786. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 673 has the different designation NGC673 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoaa) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=167.795875%20-1.248892&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 192. [AT2026aoae](https://www.wis-tns.org/object/2026aoae) near IC 632

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 632 as this object's host. The 1.91359° (114.82′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T22:49:26Z · 9 days · 21.96 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 632** · `IC 632` |
| Catalog display name | NGC 5334 |
| Type / constellation | Galaxy · Sex |
| Catalog magnitude / angular size | — · 0.98′ × 0.57′ |
| Distance | — |
| Separation | 1.91359° · 114.82′ |
| Catalog description | NGC 5334 is a face-on barred spiral galaxy in the constellation Virgo. Its velocity with respect to the cosmic microwave background is 1668 ± 20 km/s, which corresponds to a Hubble distance of 80.2 ± 5.7 Mly (24.60 ± 1.75 Mpc). However, five non-redshift measurements give a distance of 108.68 ± 7.45 Mly (33.320 ± 2.283 Mpc). It was discovered by German-British astronomer William Herschel on 15 April 1787. It was also observed by American astronomer Lewis Swift on 20 April 1897 and listed in the Index Catalogue as IC 4338. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 632 has the different designation NGC 5334 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoae) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=160.813625%201.213097&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 193. [AT2026aoaq](https://www.wis-tns.org/object/2026aoaq) near NGC 2903

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2903 as this object's host. The 1.84266° (110.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T22:00:28Z · 16 days · 21.93 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.84266° · 110.56′ |
| Catalog description | NGC 2903 is an isolated barred spiral galaxy in the equatorial constellation of Leo, positioned about 1.5° due south of Lambda Leonis. It was discovered by German-born astronomer William Herschel, who cataloged it on November 16, 1784. He mistook it as a double nebula, as did subsequent observers, and it wasn't until the nineteenth century that the Third Earl of Rosse resolved into a spiral form. J. L. E. Dreyer assigned it the identifiers 2903 and 2905 in his New General Catalogue; NGC 2905 now designates a luminous knot in the northeastern spiral arm. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoaq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=142.137167%2019.86395&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 194. [SN2026afkm](https://www.wis-tns.org/object/2026afkm) near IC 1827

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
| Discovery | 2026-10-14T07:54:38Z · 65 days · 19.82 g |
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

### 195. [SN2026ajyd](https://www.wis-tns.org/object/2026ajyd) near IC600

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC600 as this object's host. The 1.36880° (82.13′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.042 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-16T06:07:10Z · 32 days · 19.16 L |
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

**Why it ranked:** confirmed high-interest transient class; older than 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ajyd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=153.3198644%20-2.5324482&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 196. [AT2026anjo](https://www.wis-tns.org/object/2026anjo) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.82280° (109.37′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T07:37:33Z · 4 days · 23.01 u |
| Latest public photometry | Not available in the staged feed |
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

### 197. [AT2026anjx](https://www.wis-tns.org/object/2026anjx) near Melotte 3 (MEL3)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Melotte 3 (MEL3) as this object's host. The 1.45445° (87.27′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T03:32:51Z · 7 days · 19.65 i |
| Latest public photometry | Not available in the staged feed |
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

### 198. [AT2026ankf](https://www.wis-tns.org/object/2026ankf) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.08411° (65.05′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T03:28:23Z · 3 days · 22.49 i |
| Latest public photometry | Not available in the staged feed |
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

### 199. [AT2026ankj](https://www.wis-tns.org/object/2026ankj) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.24292° (74.58′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T03:28:23Z · 3 days · 22.83 i |
| Latest public photometry | Not available in the staged feed |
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

### 200. [AT2026ankk](https://www.wis-tns.org/object/2026ankk) near IC2069

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2069 as this object's host. The 1.88045° (112.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T03:46:33Z · 3 days · 22.52 i |
| Latest public photometry | Not available in the staged feed |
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

### 201. [AT2026anla](https://www.wis-tns.org/object/2026anla) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.07672° (64.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:13:33Z · 3 days · 22.61 i |
| Latest public photometry | Not available in the staged feed |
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

### 202. [AT2026anmb](https://www.wis-tns.org/object/2026anmb) near IC1538

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1538 as this object's host. The 1.61908° (97.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T05:01:00Z · 3 days · 19.81 r |
| Latest public photometry | Not available in the staged feed |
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

### 203. [AT2026anmc](https://www.wis-tns.org/object/2026anmc) near NGC7526

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7526 as this object's host. The 1.56065° (93.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T06:01:35Z · 7 days · 20.43 g |
| Latest public photometry | Not available in the staged feed |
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

### 204. [AT2026anmi](https://www.wis-tns.org/object/2026anmi) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.43547° (86.13′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T05:56:49Z · 3 days · 22.77 i |
| Latest public photometry | Not available in the staged feed |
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

### 205. [AT2026anmj](https://www.wis-tns.org/object/2026anmj) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.36506° (81.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:01:33Z · 3 days · 23.8 r |
| Latest public photometry | Not available in the staged feed |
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

### 206. [AT2026anod](https://www.wis-tns.org/object/2026anod) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.87564° (112.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T04:09:20Z · 2 days · 21.59 z |
| Latest public photometry | Not available in the staged feed |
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

### 207. [AT2026anol](https://www.wis-tns.org/object/2026anol) near NGC2433

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2433 as this object's host. The 1.40051° (84.03′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T02:14:15Z · 3 days · 19.63 L |
| Latest public photometry | Not available in the staged feed |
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

### 208. [AT2026anow](https://www.wis-tns.org/object/2026anow) near NGC4982

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4982 as this object's host. The 1.06446° (63.87′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T15:14:13Z · 6 days · 19.85 w |
| Latest public photometry | Not available in the staged feed |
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

### 209. [AT2026anqh](https://www.wis-tns.org/object/2026anqh) near NGC305

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC305 as this object's host. The 1.81060° (108.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T03:38:30Z · 4 days · 20.3 g |
| Latest public photometry | Not available in the staged feed |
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

### 210. [AT2026ansf](https://www.wis-tns.org/object/2026ansf) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.58943° (95.37′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T04:54:23Z · 1 days · 21.69 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.58943° · 95.37′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ansf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=36.1238535%20-4.0981402&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 211. [AT2026ansg](https://www.wis-tns.org/object/2026ansg) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.34329° (80.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T04:54:23Z · 1 days · 22.47 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.34329° · 80.60′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ansg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.8084957%20-4.2327511&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 212. [AT2026ansh](https://www.wis-tns.org/object/2026ansh) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.72465° (103.48′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T04:54:23Z · 1 days · 22.36 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.72465° · 103.48′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ansh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.3789905%20-4.111591&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 213. [AT2026antq](https://www.wis-tns.org/object/2026antq) near Collinder 116 (CR116)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 116 (CR116) as this object's host. The 1.15333° (69.20′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T10:58:41Z · 6 days · 20.48 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Collinder 116 (CR116)** · `CR116` |
| Catalog display name | Collinder 116 (CR116) |
| Type / constellation | Open cluster · Auriga |
| Catalog magnitude / angular size | 5.4 · 10.8′ × 10.8′ |
| Distance | 0.558 kpc |
| Separation | 1.15333° · 69.20′ |
| Catalog description | NGC 2281, also known as the Broken Heart Cluster, is an open cluster of stars in the northern constellation of Auriga. It was discovered by English astronomer William Herschel on March 4, 1788, and described as a, "cluster of coarsely scattered pretty [bright] stars, pretty rich". The Trumpler class for NGC 2281 is I3p, indicating a poor (p) but compact (I) grouping with a wide range of brightness (3). It is located at a distance of approximately 1,720 ly from the Sun and is 630–661 million years old. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026antq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=102.7647375%2042.1088519&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 214. [AT2026anub](https://www.wis-tns.org/object/2026anub) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.10402° (66.24′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T07:07:41Z · 1 days · 23.52 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.10402° · 66.24′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anub) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=150.7964961%200.6164736&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 215. [AT2026anwt](https://www.wis-tns.org/object/2026anwt) near IC 4287

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 4287 as this object's host. The 1.74115° (104.47′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T04:57:36Z · 1 days · 19.6 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 4287** · `IC 4287` |
| Catalog display name | NGC 1667 |
| Type / constellation | CiG · Com |
| Catalog magnitude / angular size | — · 1′ × 1.4′ |
| Distance | 148 ly |
| Separation | 1.74115° · 104.47′ |
| Catalog description | NGC 1667, also catalogued as NGC 1689, is a spiral galaxy located in the constellation Eridanus. It is located at a distance of about 150 million light years from Earth based on redshift-independent methods, which, given its apparent dimensions, means that NGC 1667 is about 80,000 light years across. Based on its redshift, the galaxy sits roughly 200 million light years away from the Sun. It was discovered by Édouard Stephan on December 13, 1884, and independently by Lewis Swift on October 22, 1886. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 4287 has the different designation NGC 1667 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anwt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=201.743158%2024.269322&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 216. [AT2026aoai](https://www.wis-tns.org/object/2026aoai) near NGC3387

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3387 as this object's host. The 1.80979° (108.59′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T23:26:52Z · 7 days · 22.99 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.80979° · 108.59′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoai) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=160.291167%205.351914&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 217. [AT2026aoaj](https://www.wis-tns.org/object/2026aoaj) near NGC3229

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3229 as this object's host. The 1.59348° (95.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T21:04:19Z · 2 days · 21.48 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.59348° · 95.61′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoaj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=156.192583%201.621039&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 218. [AT2026aobu](https://www.wis-tns.org/object/2026aobu) near NGC2886

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2886 as this object's host. The 1.34579° (80.75′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T16:51:31Z · 1 days · 19.7 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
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
| Separation | 1.34579° · 80.75′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aobu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=142.098705%20-23.020514&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 219. [AT2026amfz](https://www.wis-tns.org/object/2026amfz) near NGC2973

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2973 as this object's host. The 0.65712° (39.43′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T16:56:06Z · 12 days · 20.13 L |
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

### 220. [AT2026amia](https://www.wis-tns.org/object/2026amia) near IC5275

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5275 as this object's host. The 0.96100° (57.66′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T02:20:10Z · 21 days · 20.67 g |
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

### 221. [AT2026anil](https://www.wis-tns.org/object/2026anil) near IC2997

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2997 as this object's host. The 0.90889° (54.53′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T13:06:48Z · 13 days · 20.02 r |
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

### 222. [AT2026ankp](https://www.wis-tns.org/object/2026ankp) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 0.96498° (57.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:22:48Z · 21 days · 22.18 i |
| Latest public photometry | Not available in the staged feed |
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

### 223. [AT2026anoq](https://www.wis-tns.org/object/2026anoq) near IC 489

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 489 as this object's host. The 0.94241° (56.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T01:52:13Z · 8 days · 19.67 L |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anoq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=121.45046%2026.094752&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 224. [AT2026antm](https://www.wis-tns.org/object/2026antm) near IC2013

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2013 as this object's host. The 0.74670° (44.80′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T06:00:59Z · 11 days · 20.32 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.74670° · 44.80′ |
| Catalog description | considerably bright, considerably large, much / magnitude extended 170deg , considerably brighter middle, or in the middle, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026antm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.4885941%20-17.4522653&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 225. [AT2026anyz](https://www.wis-tns.org/object/2026anyz) near Lynds Dark Nebula 1561 (LDN1561)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Dark Nebula 1561 (LDN1561) as this object's host. The 0.36260° (21.76′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T04:56:50Z · 1 days · 20.48 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Dark Nebula 1561 (LDN1561)** · `LDN1561` |
| Catalog display name | Lynds Dark Nebula 1561 (LDN1561) |
| Type / constellation | Dark nebula · Orion |
| Catalog magnitude / angular size | — · 35.44′ × 35.44′ |
| Distance | — |
| Separation | 0.36260° · 21.76′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026anyz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=72.273559%2011.9961518&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 226. [AT2026aoal](https://www.wis-tns.org/object/2026aoal) near NGC3180

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3180 as this object's host. The 0.56171° (33.70′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T19:55:12Z · 20 days · 20.77 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3180** · `NGC3180` |
| Catalog display name | NGC3180 |
| Type / constellation | HII · Ursa Major |
| Catalog magnitude / angular size | — · 0.2′ × 0.2′ |
| Distance | — |
| Separation | 0.56171° · 33.70′ |
| Catalog description | NGC 3184, also known as The Little Pinwheel Galaxy, is an unbarred spiral galaxy approximately 40 million light-years away in the constellation Ursa Major. Its name comes from its resemblance to the Pinwheel Galaxy. It was discovered by German-British astronomer William Herschel on 18 March 1787. It has two HII regions named NGC 3180 and NGC 3181. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoal) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=154.553792%2042.006603&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 227. [AT2026aoax](https://www.wis-tns.org/object/2026aoax) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 0.89892° (53.94′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T19:24:57Z · 9 days · 21.29 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2207 / IC 2163** · `IC 2441` |
| Catalog display name | NGC 2207 / IC 2163 |
| Type / constellation | CiG · Cnc |
| Catalog magnitude / angular size | — · 0.9′ × 87.65′ |
| Distance | 81 ly |
| Separation | 0.89892° · 53.94′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoax) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=136.736042%2022.307508&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 228. [SN2026afre](https://www.wis-tns.org/object/2026afre) near IC1376

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 40/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1376 as this object's host. The 0.91086° (54.65′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.02499 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-17T04:19:12Z · 62 days · 19.18 r |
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

### 229. [AT2026amyc](https://www.wis-tns.org/object/2026amyc) near NGC7565

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7565 as this object's host. The 1.96816° (118.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T12:25:55Z · 11 days · 20.35 g |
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

### 230. [AT2026anfj](https://www.wis-tns.org/object/2026anfj) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.32850° (79.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T06:21:36Z · 12 days · 22.71 u |
| Latest public photometry | Not available in the staged feed |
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

### 231. [AT2026anfq](https://www.wis-tns.org/object/2026anfq) near Eight Burst Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Eight Burst Nebula as this object's host. The 1.92323° (115.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T17:12:01Z · 12 days · 20 L |
| Latest public photometry | Not available in the staged feed |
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

### 232. [AT2026ankc](https://www.wis-tns.org/object/2026ankc) near Spiral Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Spiral Cluster as this object's host. The 1.64734° (98.84′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:26:13Z · 12 days · 20.24 r |
| Latest public photometry | Not available in the staged feed |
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

### 233. [AT2026anlf](https://www.wis-tns.org/object/2026anlf) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.68574° (101.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:22:22Z · 12 days · 24.51 r |
| Latest public photometry | Not available in the staged feed |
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

### 234. [AT2026anlo](https://www.wis-tns.org/object/2026anlo) near Collinder 120 (CR120)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 120 (CR120) as this object's host. The 1.91812° (115.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T12:19:08Z · 12 days · 20.69 r |
| Latest public photometry | Not available in the staged feed |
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

### 235. [AT2026anoi](https://www.wis-tns.org/object/2026anoi) near Lynds Bright Nebula 870 (LBN870)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 870 (LBN870) as this object's host. The 1.21065° (72.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T04:36:30Z · 7 days · 20.29 g |
| Latest public photometry | Not available in the staged feed |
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

### 236. [AT2026anou](https://www.wis-tns.org/object/2026anou) near IC1992

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1992 as this object's host. The 1.38696° (83.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:44:54Z · 9 days · 22.98 i |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anou) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.415846%20-50.672692&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 237. [AT2026anpq](https://www.wis-tns.org/object/2026anpq) near Collinder 154 (CR154)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 154 (CR154) as this object's host. The 1.33787° (80.27′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T10:09:04Z · 13 days · 20.71 g |
| Latest public photometry | Not available in the staged feed |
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

### 238. [AT2026anqw](https://www.wis-tns.org/object/2026anqw) near NGC3709

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3709 as this object's host. The 1.61460° (96.88′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T12:54:52Z · 11 days · 20.52 g |
| Latest public photometry | Not available in the staged feed |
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

### 239. [AT2026anrd](https://www.wis-tns.org/object/2026anrd) near NGC1252

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1252 as this object's host. The 1.16298° (69.78′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T12:40:11Z · 9 days · 19.77 L |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anrd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=49.804371%20-58.045684&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 240. [AT2026antj](https://www.wis-tns.org/object/2026antj) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.23886° (74.33′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T06:34:12Z · 10 days · 23.31 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.23886° · 74.33′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026antj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=150.703658%200.723847&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 241. [AT2026antn](https://www.wis-tns.org/object/2026antn) near Lynds Bright Nebula 981 (LBN981)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 981 (LBN981) as this object's host. The 1.19717° (71.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T04:28:52Z · 3 days · 19.73 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 981 (LBN981)** · `LBN981` |
| Catalog display name | Lynds Bright Nebula 981 (LBN981) |
| Type / constellation | HII · Eridanus |
| Catalog magnitude / angular size | — · 120′ × 16′ |
| Distance | — |
| Separation | 1.19717° · 71.83′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026antn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=69.9676406%20-14.5915562&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 242. [AT2026anuq](https://www.wis-tns.org/object/2026anuq) near NGC3708

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3708 as this object's host. The 1.27569° (76.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-19T23:00:57Z · 29 days · 21.76 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.27569° · 76.54′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anuq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=173.291%20-2.112075&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 243. [AT2026anus](https://www.wis-tns.org/object/2026anus) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.95923° (117.55′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T21:50:24Z · 11 days · 21.51 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.95923° · 117.55′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anus) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=153.540708%200.871572&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 244. [AT2026anzw](https://www.wis-tns.org/object/2026anzw) near NGC3229

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3229 as this object's host. The 1.74621° (104.77′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T22:32:09Z · 16 days · 21.77 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.74621° · 104.77′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anzw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=154.109333%200.2039&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 245. [AT2026anzx](https://www.wis-tns.org/object/2026anzx) near NGC3229

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3229 as this object's host. The 1.09786° (65.87′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T22:33:36Z · 16 days · 21.41 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.09786° · 65.87′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anzx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=154.808458%200.411944&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 246. [AT2026aoam](https://www.wis-tns.org/object/2026aoam) near Owl Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Owl Nebula as this object's host. The 1.04818° (62.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T20:24:00Z · 19 days · 21.28 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Owl Nebula** · `NGC 3587` |
| Catalog display name | Owl Nebula |
| Type / constellation | Planetary nebula · UMa |
| Catalog magnitude / angular size | — · 3.58′ × 3.2′ |
| Distance | — |
| Separation | 1.04818° · 62.89′ |
| Catalog description | The Owl Nebula is a planetary nebula approximately 2,030 light years away in the constellation Ursa Major. Estimated to be about 8,000 years old, it is approximately circular in cross-section with a faint internal structure. It was formed from the outflow of material from the stellar wind of the central star as it evolved along the asymptotic giant branch. The nebula is arranged in three concentric shells, with the outermost shell being about 20–30% larger than the inner shell. The owl-like appearance of the nebula is the result of an inner shell that is not circularly symmetric, but instead forms a barrel-like structure aligned at an angle of 45° to the line of sight. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoam) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=169.776708%2055.870456&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 247. [AT2026aoca](https://www.wis-tns.org/object/2026aoca) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.08838° (65.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T05:24:04Z · 19 days · 23.82 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.08838° · 65.30′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoca) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.573838%20-26.926338&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 248. [AT2026aocb](https://www.wis-tns.org/object/2026aocb) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.09603° (65.76′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T05:23:17Z · 19 days · 23.68 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.09603° · 65.76′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aocb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.541443%20-26.730089&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 249. [AT2026aocd](https://www.wis-tns.org/object/2026aocd) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.73491° (104.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T05:23:17Z · 19 days · 23.09 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.73491° · 104.09′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aocd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.087588%20-27.591988&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 250. [AT2026anls](https://www.wis-tns.org/object/2026anls) near Goblet of Fire nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 34/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Goblet of Fire nebula as this object's host. The 0.86668° (52.00′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T03:06:58Z · 9 days · 20.26 r |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026anls) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=32.296875%2029.330111&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 251. [AT2026annv](https://www.wis-tns.org/object/2026annv) near Lynds Bright Nebula 612 (LBN612)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 34/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 612 (LBN612) as this object's host. The 0.55627° (33.38′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T03:51:39Z · 13 days · 20.11 g |
| Latest public photometry | Not available in the staged feed |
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

### 252. [AT2026anvf](https://www.wis-tns.org/object/2026anvf) near Lynds Bright Nebula 188 (LBN188)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 34/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 188 (LBN188) as this object's host. The 0.54279° (32.57′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T13:19:12Z · 9 days · 22.74 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.54279° · 32.57′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026anvf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=344.9705%200.370661&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 253. [AT2026ajig](https://www.wis-tns.org/object/2026ajig) near IC 38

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
| Discovery | 2026-11-12T10:08:29Z · 36 days · 19.78 L |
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

### 254. [AT2026anyj](https://www.wis-tns.org/object/2026anyj) near NGC1433

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 28/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1433 as this object's host. The 0.04227° (2.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-16T22:21:38Z · 32 days · 24.68 F158 |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 0.04227° · 2.54′ |
| Catalog description | NGC 1433 is a barred spiral galaxy with a double ring structure located in the constellation of Horologium. It was discovered by James Dunlop on 28 September 1826, and lies a distance of 46 million light-years from Earth. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anyj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=55.566163%20-47.218395&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 255. [AT2026aobf](https://www.wis-tns.org/object/2026aobf) near NGC1433

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 28/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1433 as this object's host. The 0.15261° (9.16′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-16T22:38:54Z · 32 days · 24.58 F158 |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 0.15261° · 9.16′ |
| Catalog description | NGC 1433 is a barred spiral galaxy with a double ring structure located in the constellation of Horologium. It was discovered by James Dunlop on 28 September 1826, and lies a distance of 46 million light-years from Earth. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aobf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=55.438338%20-47.368019&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 256. [AT2026amro](https://www.wis-tns.org/object/2026amro) near Lynds Bright Nebula 1069 (LBN1069)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 1069 (LBN1069) as this object's host. The 1.53289° (91.97′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T13:12:14Z · 13 days · 20.26 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5069....1P](https://ui.adsabs.harvard.edu/abs/2026TNSTR5069....1P/abstract) |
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
| Separation | 1.53289° · 91.97′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amro) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=146.1761959%20-6.1322644&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 257. [AT2026angd](https://www.wis-tns.org/object/2026angd) near Lynds Bright Nebula 397 (LBN397)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 397 (LBN397) as this object's host. The 1.84534° (110.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T07:22:37Z · 14 days · 19.64 cyan |
| Latest public photometry | Not available in the staged feed |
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

### 258. [AT2026anke](https://www.wis-tns.org/object/2026anke) near Lynds Bright Nebula 525 (LBN525)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 525 (LBN525) as this object's host. The 1.30927° (78.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T02:05:39Z · 11 days · 20.21 g |
| Latest public photometry | Not available in the staged feed |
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

### 259. [AT2026anqb](https://www.wis-tns.org/object/2026anqb) near Boomerang nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Boomerang nebula as this object's host. The 1.65845° (99.51′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T12:15:58Z · 8 days · 20.55 g |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026anqb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=189.1904465%2055.7002178&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 260. [AT2026anvg](https://www.wis-tns.org/object/2026anvg) near Lynds Bright Nebula 188 (LBN188)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 188 (LBN188) as this object's host. The 1.25092° (75.06′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T13:19:12Z · 9 days · 22.88 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.25092° · 75.06′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026anvg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=345.729667%200.329642&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 261. [AT2026anwh](https://www.wis-tns.org/object/2026anwh) near Lynds Bright Nebula 811 (LBN811)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 811 (LBN811) as this object's host. The 1.03332° (62.00′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T18:31:40Z · 12 days · 20.59 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 811 (LBN811)** · `LBN811` |
| Catalog display name | Lynds Bright Nebula 811 (LBN811) |
| Type / constellation | HII · Lynx |
| Catalog magnitude / angular size | — · 60′ × 10′ |
| Distance | — |
| Separation | 1.03332° · 62.00′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026anwh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=120.662417%2044.886644&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 262. [AT2026aoan](https://www.wis-tns.org/object/2026aoan) near Lynds Bright Nebula 891 (LBN891)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 891 (LBN891) as this object's host. The 1.73522° (104.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T19:23:31Z · 16 days · 21.78 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 891 (LBN891)** · `LBN891` |
| Catalog display name | Lynds Bright Nebula 891 (LBN891) |
| Type / constellation | HII · Gemini |
| Catalog magnitude / angular size | — · 120′ × 120′ |
| Distance | — |
| Separation | 1.73522° · 104.11′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026aoan) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=107.492917%2015.015817&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 263. [AT2026aoas](https://www.wis-tns.org/object/2026aoas) near Lynds Bright Nebula 733 (LBN733)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 733 (LBN733) as this object's host. The 1.06563° (63.94′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T22:24:57Z · 16 days · 22 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 733 (LBN733)** · `LBN733` |
| Catalog display name | Lynds Bright Nebula 733 (LBN733) |
| Type / constellation | HII · Camelopardalis |
| Catalog magnitude / angular size | — · 35′ × 7′ |
| Distance | — |
| Separation | 1.06563° · 63.94′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026aoas) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=122.982625%2058.823953&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 264. [AT2026aoba](https://www.wis-tns.org/object/2026aoba) near Collinder 285 (CR285)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 285 (CR285) as this object's host. The 1.89150° (113.49′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T21:37:26Z · 9 days · 20.47 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.89150° · 113.49′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026aoba) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=177.180917%2057.986883&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 265. [SN2026afve](https://www.wis-tns.org/object/2026afve) near IC 1931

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
| Discovery | 2026-10-18T09:53:06Z · 61 days · 20.21 r |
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

### 266. [SN2026afgc](https://www.wis-tns.org/object/2026afgc) near IC1465

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 20/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1465 as this object's host. The 0.88404° (53.04′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.1544 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-06T21:17:31Z · 73 days · 19.84 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4094....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4094....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1465** · `IC1465` |
| Catalog display name | IC1465 |
| Type / constellation | Nebula · Pegasus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.88404° · 53.04′ |
| Catalog description | very faint; very small in angular size Cl? |

**Why it ranked:** confirmed high-interest transient class; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026afgc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=344.6054625%2016.7839769&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 267. [SN2026agvw](https://www.wis-tns.org/object/2026agvw) near IC 489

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
| Discovery | 2026-10-16T12:03:45Z · 63 days · 20.25 r |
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

### 268. [AT2026ankr](https://www.wis-tns.org/object/2026ankr) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 18/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 0.10496° (6.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-08T07:50:04Z · 40 days · 24.05 r |
| Latest public photometry | Not available in the staged feed |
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

### 269. [AT2026aitm](https://www.wis-tns.org/object/2026aitm) near NGC3675

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3675 as this object's host. The 0.94771° (56.86′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-04T11:18:04Z · 44 days · 19.81 g |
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

### 270. [AT2026anks](https://www.wis-tns.org/object/2026anks) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.64912° (38.95′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T04:38:31Z · 43 days · 23.48 r |
| Latest public photometry | Not available in the staged feed |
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

### 271. [AT2026anvt](https://www.wis-tns.org/object/2026anvt) near NGC3631

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3631 as this object's host. The 0.79141° (47.48′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T22:19:12Z · 47 days · 21.03 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.79141° · 47.48′ |
| Catalog description | NGC 3631 is a spiral galaxy located in the constellation Ursa Major. It is located at a distance of about 35 million light years from Earth, which, given its apparent dimensions, means that NGC 3631 is about 60,000 light years across. It was discovered by William Herschel on April 14, 1789. It is a grand design spiral galaxy seen face on. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anvt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=169.612625%2052.481&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 272. [AT2026aobg](https://www.wis-tns.org/object/2026aobg) near NGC1433

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1433 as this object's host. The 0.29011° (17.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-16T22:48:03Z · 32 days · 24.91 F158 |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 0.29011° · 17.41′ |
| Catalog description | NGC 1433 is a barred spiral galaxy with a double ring structure located in the constellation of Horologium. It was discovered by James Dunlop on 28 September 1826, and lies a distance of 46 million light-years from Earth. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aobg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=55.683579%20-46.958944&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 273. [SN2026akhj](https://www.wis-tns.org/object/2026akhj) near IC2328

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 13/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2328 as this object's host. The 1.00650° (60.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.080270448207812 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T03:36:43Z · 31 days · 19.63 wide |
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

**Why it ranked:** confirmed high-interest transient class; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akhj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=124.8309665%2020.3441485&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 274. [SN2026aiop](https://www.wis-tns.org/object/2026aiop) near Lynds Bright Nebula 773 (LBN773)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 12/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 773 (LBN773) as this object's host. The 0.84763° (50.86′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.062 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T07:58:48Z · 43 days · 20.23 r |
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

### 275. [AT2026amtw](https://www.wis-tns.org/object/2026amtw) near NGC1617

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1617 as this object's host. The 1.77128° (106.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T14:45:59Z · 47 days · 20.02 L |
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

### 276. [AT2026anfs](https://www.wis-tns.org/object/2026anfs) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.23633° (74.18′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-31T04:26:35Z · 48 days · 23.15 r |
| Latest public photometry | Not available in the staged feed |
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

### 277. [AT2026anft](https://www.wis-tns.org/object/2026anft) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.47571° (88.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-08T07:50:03Z · 40 days · 23.37 r |
| Latest public photometry | Not available in the staged feed |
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

### 278. [AT2026anko](https://www.wis-tns.org/object/2026anko) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.91481° (114.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-14T06:24:54Z · 34 days · 22.72 r |
| Latest public photometry | Not available in the staged feed |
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

### 279. [AT2026ankt](https://www.wis-tns.org/object/2026ankt) near NGC1398

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1398 as this object's host. The 1.53317° (91.99′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T05:45:40Z · 39 days · 23.3 i |
| Latest public photometry | Not available in the staged feed |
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

### 280. [AT2026anku](https://www.wis-tns.org/object/2026anku) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.64067° (98.44′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-11T05:39:18Z · 37 days · 23.8 i |
| Latest public photometry | Not available in the staged feed |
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

### 281. [AT2026anms](https://www.wis-tns.org/object/2026anms) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.04671° (62.80′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-11T17:20:47Z · 68 days · 26.73 F062 |
| Latest public photometry | Not available in the staged feed |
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

### 282. [AT2026anpe](https://www.wis-tns.org/object/2026anpe) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.95940° (117.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T07:12:00Z · 42 days · 25.9 F158 |
| Latest public photometry | Not available in the staged feed |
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

### 283. [AT2026anpk](https://www.wis-tns.org/object/2026anpk) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.81320° (108.79′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-14T08:09:00Z · 65 days · 28.5 F158 |
| Latest public photometry | Not available in the staged feed |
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

### 284. [AT2026anpx](https://www.wis-tns.org/object/2026anpx) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.42337° (85.40′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-11T21:43:00Z · 68 days · 25.6 F087 |
| Latest public photometry | Not available in the staged feed |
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

### 285. [AT2026anqt](https://www.wis-tns.org/object/2026anqt) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.38678° (83.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:23:08Z · 49 days · 23.3 g |
| Latest public photometry | Not available in the staged feed |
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

### 286. [AT2026anrl](https://www.wis-tns.org/object/2026anrl) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.99008° (119.40′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-03T22:07:00Z · 76 days · 25.9 F129 |
| Latest public photometry | Not available in the staged feed |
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

### 287. [AT2026anso](https://www.wis-tns.org/object/2026anso) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.78136° (106.88′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-03T22:04:00Z · 76 days · 24.1 F129 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.78136° · 106.88′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anso) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=262.5798%2073.309181&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 288. [AT2026ansq](https://www.wis-tns.org/object/2026ansq) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.66419° (99.85′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T06:49:00Z · 42 days · 26.2 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.66419° · 99.85′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ansq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=262.410246%2073.160669&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 289. [AT2026ansr](https://www.wis-tns.org/object/2026ansr) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.95448° (117.27′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-01T11:44:00Z · 78 days · 25.4 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.95448° · 117.27′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ansr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.613837%2073.095692&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 290. [AT2026anst](https://www.wis-tns.org/object/2026anst) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.80827° (108.50′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-14T08:18:00Z · 65 days · 27.1 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.80827° · 108.50′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anst) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=262.917133%2073.191175&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 291. [AT2026ansu](https://www.wis-tns.org/object/2026ansu) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.99642° (119.79′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-14T08:17:00Z · 65 days · 27.4 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.99642° · 119.79′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ansu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.378987%2073.342697&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 292. [AT2026ansv](https://www.wis-tns.org/object/2026ansv) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.95303° (117.18′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-29T15:15:00Z · 50 days · 26.3 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.95303° · 117.18′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ansv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.7135%2073.009778&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 293. [AT2026answ](https://www.wis-tns.org/object/2026answ) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.75226° (105.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-14T08:22:00Z · 65 days · 27.6 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.75226° · 105.14′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026answ) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=262.899433%2073.070033&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 294. [AT2026ansx](https://www.wis-tns.org/object/2026ansx) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.86415° (111.85′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T06:25:00Z · 42 days · 25.8 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.86415° · 111.85′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ansx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.622275%2072.764089&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 295. [AT2026antc](https://www.wis-tns.org/object/2026antc) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.74116° (104.47′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-01T08:23:00Z · 78 days · 26 F184 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.74116° · 104.47′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026antc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=262.71695%2073.157064&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 296. [AT2026antd](https://www.wis-tns.org/object/2026antd) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.81904° (109.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-10T15:36:00Z · 69 days · 26.3 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.81904° · 109.14′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026antd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.37285%2072.877919&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 297. [AT2026ante](https://www.wis-tns.org/object/2026ante) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.92592° (115.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T03:20:00Z · 42 days · 27.7 F129 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.92592° · 115.56′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ante) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.326367%2073.217281&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 298. [AT2026antf](https://www.wis-tns.org/object/2026antf) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.88242° (112.95′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-14T08:16:00Z · 65 days · 27 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.88242° · 112.95′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026antf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.016887%2073.295122&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 299. [AT2026antg](https://www.wis-tns.org/object/2026antg) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.98820° (119.29′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-01T11:40:00Z · 78 days · 26.8 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.98820° · 119.29′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026antg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.306258%2073.363361&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 300. [AT2026anvo](https://www.wis-tns.org/object/2026anvo) near IC509

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC509 as this object's host. The 1.02105° (61.26′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-17T22:20:38Z · 62 days · 21.75 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC509** · `IC509` |
| Catalog display name | IC509 |
| Type / constellation | Galaxy · Cancer |
| Catalog magnitude / angular size | 13.2 · 1.02′ × 0.92′ |
| Distance | 12,600 kpc |
| Separation | 1.02105° · 61.26′ |
| Catalog description | very faint, preceding (westward) / pretty (adv., before F. B. L, S) large, diffused, little (adv.); long (adj.) brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anvo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=128.990542%2024.508383&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 301. [AT2026anvv](https://www.wis-tns.org/object/2026anvv) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.30009° (78.01′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T21:57:36Z · 36 days · 21.73 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2207 / IC 2163** · `IC 2443` |
| Catalog display name | NGC 2207 / IC 2163 |
| Type / constellation | Galaxy · Cnc |
| Catalog magnitude / angular size | — · 0.66′ × 0.57′ |
| Distance | 81 ly |
| Separation | 1.30009° · 78.01′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anvv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=136.437833%2029.145469&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 302. [AT2026anvw](https://www.wis-tns.org/object/2026anvw) near IC187

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC187 as this object's host. The 1.29920° (77.95′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-14T19:09:07Z · 34 days · 22.23 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC187** · `IC187` |
| Catalog display name | IC187 |
| Type / constellation | Galaxy · Triangulum |
| Catalog magnitude / angular size | 13.8 · 2.23′ × 0.73′ |
| Distance | 76,700 kpc |
| Separation | 1.29920° · 77.95′ |
| Catalog description | most extremely faint, round |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anvw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=29.005958%2026.919214&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 303. [AT2026anyc](https://www.wis-tns.org/object/2026anyc) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.22155° (73.29′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-29T02:42:58Z · 80 days · 26.09 F106 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.22155° · 73.29′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anyc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.9212937%20-49.440074&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 304. [AT2026anyi](https://www.wis-tns.org/object/2026anyi) near IC 536

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 536 as this object's host. The 1.83163° (109.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T10:52:36Z · 47 days · 23.29 F062 |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 536** · `IC 536` |
| Catalog display name | IC 10 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | — · 1.09′ × 0.22′ |
| Distance | 2.5 ly |
| Separation | 1.83163° · 109.90′ |
| Catalog description | IC 10 is an irregular galaxy in the constellation Cassiopeia. It was discovered by American astronomer Lewis Swift on 8 October 1887. In 1935 Nicholas Mayall became the first to suggest that the object is extragalactic. Edwin Hubble suspected it might belong to the Local Group of galaxies, but its status remained uncertain for decades. The radial velocity of IC 10 was measured in 1962, and it was found to be approaching the Milky Way at approximately 350 km/s, strengthening the evidence for its membership in the Local Group. Its membership in the group was finally confirmed in 1996 by direct measurements of its distance based on observations of Cepheids; most estimates place the galaxy 2–3 million light years from Earth, with some estimates ranging from 1.5–4.5 million light years. Despite its closeness, the galaxy is rather difficult to study because it lies near the plane of the Milky Way and is therefore  heavily obscured by interstellar matter. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 536 has the different designation IC 10 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anyi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=140.911679%2026.927392&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 305. [AT2026anyk](https://www.wis-tns.org/object/2026anyk) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.82215° (109.33′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-10T13:46:33Z · 69 days · 26.08 F184 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.82215° · 109.33′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anyk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.028278%2073.156938&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 306. [AT2026anym](https://www.wis-tns.org/object/2026anym) near IC 536

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 536 as this object's host. The 1.87908° (112.74′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T10:55:42Z · 47 days · 25.53 F062 |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 536** · `IC 536` |
| Catalog display name | IC 10 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | — · 1.09′ × 0.22′ |
| Distance | 2.5 ly |
| Separation | 1.87908° · 112.74′ |
| Catalog description | IC 10 is an irregular galaxy in the constellation Cassiopeia. It was discovered by American astronomer Lewis Swift on 8 October 1887. In 1935 Nicholas Mayall became the first to suggest that the object is extragalactic. Edwin Hubble suspected it might belong to the Local Group of galaxies, but its status remained uncertain for decades. The radial velocity of IC 10 was measured in 1962, and it was found to be approaching the Milky Way at approximately 350 km/s, strengthening the evidence for its membership in the Local Group. Its membership in the group was finally confirmed in 1996 by direct measurements of its distance based on observations of Cepheids; most estimates place the galaxy 2–3 million light years from Earth, with some estimates ranging from 1.5–4.5 million light years. Despite its closeness, the galaxy is rather difficult to study because it lies near the plane of the Milky Way and is therefore  heavily obscured by interstellar matter. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 536 has the different designation IC 10 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anym) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=140.951956%2026.979311&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 307. [AT2026aobl](https://www.wis-tns.org/object/2026aobl) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.66848° (100.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-29T13:13:29Z · 50 days · 25.36 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.66848° · 100.11′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aobl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=262.784575%2072.926046&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 308. [AT2026aobp](https://www.wis-tns.org/object/2026aobp) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.10232° (66.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-11T19:54:20Z · 68 days · 26.47 F129 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.10232° · 66.14′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aobp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.80825%20-49.319055&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 309. [AT2026aobr](https://www.wis-tns.org/object/2026aobr) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.70393° (102.24′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-03T22:09:50Z · 76 days · 24.23 F129 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.70393° · 102.24′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aobr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=262.436541%2073.227817&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 310. [AT2026aobx](https://www.wis-tns.org/object/2026aobx) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.29670° (77.80′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-29T03:28:22Z · 80 days · 25.33 F129 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.29670° · 77.80′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aobx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.115862%20-49.343406&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 311. [AT2026aiog](https://www.wis-tns.org/object/2026aiog) near Cleopatra's eye

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Cleopatra's eye as this object's host. The 0.80689° (48.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-03T07:14:48Z · 45 days · 20.42 g |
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

### 312. [AT2026anjt](https://www.wis-tns.org/object/2026anjt) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 0.61193° (36.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:23:14Z · 49 days · 23.25 g |
| Latest public photometry | Not available in the staged feed |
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

### 313. [AT2026anky](https://www.wis-tns.org/object/2026anky) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 0.86958° (52.17′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:23:14Z · 49 days · 23.71 g |
| Latest public photometry | Not available in the staged feed |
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

### 314. [AT2026anrg](https://www.wis-tns.org/object/2026anrg) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 0.76061° (45.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T05:11:33Z · 39 days · 23.07 g |
| Latest public photometry | Not available in the staged feed |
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

### 315. [AT2026anxz](https://www.wis-tns.org/object/2026anxz) near Hole in a Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Hole in a Cluster as this object's host. The 0.26194° (15.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-29T08:45:00Z · 80 days · 27.3 F158 |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Hole in a Cluster** · `CR402` |
| Catalog display name | Hole in a Cluster |
| Type / constellation | Open cluster · Cygnus |
| Catalog magnitude / angular size | 6.8 · 7.2′ × 7.2′ |
| Distance | 1.215 kpc |
| Separation | 0.26194° · 15.72′ |
| Catalog description | NGC 6811 is an open cluster in the constellation of Cygnus, near the constellation of Lyra. It has an angular size half that of the full Moon and includes about 1000 stars of roughly similar magnitude. It has also been called "The Hole in the Cluster" or "Hole in a Cluster" because of its dark center. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anxz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=294.666058%2046.49849&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 316. [AT2026anya](https://www.wis-tns.org/object/2026anya) near Hole in a Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Hole in a Cluster as this object's host. The 0.27160° (16.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-11T22:05:00Z · 37 days · 24.58 F158 |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Hole in a Cluster** · `CR402` |
| Catalog display name | Hole in a Cluster |
| Type / constellation | Open cluster · Cygnus |
| Catalog magnitude / angular size | 6.8 · 7.2′ × 7.2′ |
| Distance | 1.215 kpc |
| Separation | 0.27160° · 16.30′ |
| Catalog description | NGC 6811 is an open cluster in the constellation of Cygnus, near the constellation of Lyra. It has an angular size half that of the full Moon and includes about 1000 stars of roughly similar magnitude. It has also been called "The Hole in the Cluster" or "Hole in a Cluster" because of its dark center. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anya) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=294.188806%2046.644792&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 317. [AT2026anyb](https://www.wis-tns.org/object/2026anyb) near Hole in a Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Hole in a Cluster as this object's host. The 0.33019° (19.81′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T08:13:00Z · 42 days · 26.19 F158 |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Hole in a Cluster** · `CR402` |
| Catalog display name | Hole in a Cluster |
| Type / constellation | Open cluster · Cygnus |
| Catalog magnitude / angular size | 6.8 · 7.2′ × 7.2′ |
| Distance | 1.215 kpc |
| Separation | 0.33019° · 19.81′ |
| Catalog description | NGC 6811 is an open cluster in the constellation of Cygnus, near the constellation of Lyra. It has an angular size half that of the full Moon and includes about 1000 stars of roughly similar magnitude. It has also been called "The Hole in the Cluster" or "Hole in a Cluster" because of its dark center. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anyb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=294.685809%2046.603072&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 318. [AT2026aobs](https://www.wis-tns.org/object/2026aobs) near Hole in a Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Hole in a Cluster as this object's host. The 0.31380° (18.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-14T21:03:09Z · 65 days · 24.78 F106 |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Hole in a Cluster** · `CR402` |
| Catalog display name | Hole in a Cluster |
| Type / constellation | Open cluster · Cygnus |
| Catalog magnitude / angular size | 6.8 · 7.2′ × 7.2′ |
| Distance | 1.215 kpc |
| Separation | 0.31380° · 18.83′ |
| Catalog description | NGC 6811 is an open cluster in the constellation of Cygnus, near the constellation of Lyra. It has an angular size half that of the full Moon and includes about 1000 stars of roughly similar magnitude. It has also been called "The Hole in the Cluster" or "Hole in a Cluster" because of its dark center. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aobs) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=294.649593%2046.172401&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 319. [AT2026ankq](https://www.wis-tns.org/object/2026ankq) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 1.08521° (65.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-31T04:26:39Z · 48 days · 22.86 r |
| Latest public photometry | Not available in the staged feed |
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

### 320. [AT2026ankw](https://www.wis-tns.org/object/2026ankw) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.62890° (97.73′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T05:46:20Z · 39 days · 22.75 i |
| Latest public photometry | Not available in the staged feed |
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

### 321. [AT2026anvr](https://www.wis-tns.org/object/2026anvr) near NGC2953

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2953 as this object's host. The 1.85856° (111.51′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-28T22:40:48Z · 51 days · 20.59 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.85856° · 111.51′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anvr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=144.815792%2016.673886&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 322. [AT2026anzf](https://www.wis-tns.org/object/2026anzf) near IC4677

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4677 as this object's host. The 1.83040° (109.82′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T00:05:00Z · 47 days · 25.03 F062 |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC4677** · `IC4677` |
| Catalog display name | IC4677 |
| Type / constellation | Nebula · Draco |
| Catalog magnitude / angular size | — · 1′ × 1′ |
| Distance | — |
| Separation | 1.83040° · 109.82′ |
| Catalog description | The Cat's Eye Nebula is a planetary nebula in the northern constellation of Draco, discovered by William Herschel on February 15, 1786. It was the first planetary nebula whose spectrum was investigated by the English amateur astronomer William Huggins, demonstrating that planetary nebulae were gaseous and not stellar in nature. Structurally, the object has had high-resolution images by the Hubble Space Telescope revealing knots, jets, bubbles and complex arcs, being illuminated by the central hot planetary nebula nucleus (PNN). It is a well-studied object that has been observed from radio to X-ray wavelengths. At the centre of the Cat's Eye Nebula is a dying Wolf–Rayet star, the sort of which can be seen in the Webb Telescope's image of WR 124. The Cat's Eye Nebula's central star shines at magnitude +11.4. Hubble Space Telescope images show a sort of dart board pattern of concentric rings emanating outwards from the centre. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anzf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=268.072992%2064.907831&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 323. [AT2026anzh](https://www.wis-tns.org/object/2026anzh) near IC4677

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4677 as this object's host. The 1.62302° (97.38′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T10:48:00Z · 33 days · 24.66 F146 |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC4677** · `IC4677` |
| Catalog display name | IC4677 |
| Type / constellation | Nebula · Draco |
| Catalog magnitude / angular size | — · 1′ × 1′ |
| Distance | — |
| Separation | 1.62302° · 97.38′ |
| Catalog description | The Cat's Eye Nebula is a planetary nebula in the northern constellation of Draco, discovered by William Herschel on February 15, 1786. It was the first planetary nebula whose spectrum was investigated by the English amateur astronomer William Huggins, demonstrating that planetary nebulae were gaseous and not stellar in nature. Structurally, the object has had high-resolution images by the Hubble Space Telescope revealing knots, jets, bubbles and complex arcs, being illuminated by the central hot planetary nebula nucleus (PNN). It is a well-studied object that has been observed from radio to X-ray wavelengths. At the centre of the Cat's Eye Nebula is a dying Wolf–Rayet star, the sort of which can be seen in the Webb Telescope's image of WR 124. The Cat's Eye Nebula's central star shines at magnitude +11.4. Hubble Space Telescope images show a sort of dart board pattern of concentric rings emanating outwards from the centre. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anzh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=268.985721%2065.027508&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 324. [AT2026aobw](https://www.wis-tns.org/object/2026aobw) near IC2069

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2069 as this object's host. The 1.05267° (63.16′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-14T04:56:00Z · 34 days · 23.46 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.05267° · 63.16′ |
| Catalog description | most extremely faint, small in angular size, round, suspected |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aobw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=65.299671%20-47.517025&fov=0.5&survey=P%2FDSS2%2Fcolor)

## Policy notes

- Discovery magnitude is not a current magnitude; candidates may have faded.
- Confirmed high-interest classifications, age ≤30 days, discovery magnitude ≤18.5, separation ≤0.25°, nearby galaxies, and recognizable catalog subjects raise the score.
- The 18.5–19.5 magnitude band remains lower-priority watch material.
- Known CVs, variable stars, AGN/QSOs, asteroids/minor planets, and artifacts are rejected.
- Candidates outside AstroGuide's catalog fields are not necessarily uninteresting; they are outside this deliberately scoped queue.
