# TNS transient opportunity review — 2026-12-10

> Review queue only. Nothing in this report is published as app-facing metadata or a notification.

AstroGuide catalog proximity is a smart-scope relevance filter. A **near-field match** is angular proximity only; it is not a host or physical association unless TNS explicitly supplies matching host evidence.

**Review evidence hash:** `bc4a6b25bb67ee72`. This dated queue remains immutable evidence and keeps `reviewDecision` pending. Curated status lives in `transient-review-decisions-v1.json`; changed evidence resets an existing decision to pending. The generated runtime package includes only still-active approved decisions, so merging a synchronized review PR publishes that approved set through dynamic metadata.

## Summary

- 349 review opportunities: 13 urgent, 336 watch, 0 expired
- Recommendations: 11 approve, 338 hold, 0 reject
- 349 eligible opportunities retained; requested summary limit: all (no candidate truncation)
- 785 staged rows collapsed to 733 unique TNS objects (52 duplicate/change rows)
- 1 known contaminants rejected before cross-match

## Review queue

| Priority | Candidate | Type | Age | Disc. mag | AstroGuide subject | Separation | Relationship | Score | Action |
|---|---|---|---:|---:|---|---:|---|---:|---|
| urgent | [SN2026alzj](https://www.wis-tns.org/object/2026alzj) | SN Ia | 5 | 14.7 | IC3253 (Galaxy) | 1.95048° | near-field match | 100 | approve |
| urgent | [AT2026amvi](https://www.wis-tns.org/object/2026amvi) | transient_candidate | 2 | 14.7 | IC 1857 (Galaxy) | 1.23464° | near-field match | 93 | hold |
| urgent | [SN2026akoc](https://www.wis-tns.org/object/2026akoc) | SN Ia | 17 | 16.69 | NGC5377 (Galaxy) | 1.96450° | near-field match | 90 | approve |
| urgent | [SN2026akod](https://www.wis-tns.org/object/2026akod) | SN IIn | 18 | 18.26 | Collinder 166 (CR166) (Open cluster) | 0.68541° | near-field match | 87 | approve |
| urgent | [AT2026amfu](https://www.wis-tns.org/object/2026amfu) | transient_candidate | 5 | 17.94 | IC 1121 (Galaxy) | 1.85091° | near-field match | 83 | hold |
| urgent | [AT2026amgy](https://www.wis-tns.org/object/2026amgy) | transient_candidate | 4 | 18.3 | NGC5746 (Galaxy) | 1.07748° | near-field match | 83 | approve |
| urgent | [AT2026amiz](https://www.wis-tns.org/object/2026amiz) | transient_candidate | 6 | 18.47 | IC5332 (Galaxy) | 1.66321° | near-field match | 83 | approve |
| urgent | [AT2026amru](https://www.wis-tns.org/object/2026amru) | transient_candidate | 2 | 17.4 | NGC4709 (Galaxy) | 1.53872° | near-field match | 83 | approve |
| urgent | [SN2026alof](https://www.wis-tns.org/object/2026alof) | SN II | 8 | 18.08 | Spirograph Nebula (Planetary nebula) | 1.69374° | near-field match | 80 | approve |
| urgent | [AT2026alzm](https://www.wis-tns.org/object/2026alzm) | transient_candidate | 7 | 18.39 | IC5385 (Nebula) | 0.60511° | near-field match | 80 | approve |
| urgent | [AT2026amjc](https://www.wis-tns.org/object/2026amjc) | transient_candidate | 4 | 18.27 | NGC6892 (Nebula) | 0.72659° | near-field match | 80 | approve |
| urgent | [AT2026alzq](https://www.wis-tns.org/object/2026alzq) | transient_candidate | 5 | 15.79 | Collinder 91 (CR91) (Open cluster) | 1.01010° | near-field match | 75 | approve |
| urgent | [AT2026amtd](https://www.wis-tns.org/object/2026amtd) | transient_candidate | 2 | 16.62 | Collinder 113 (CR113) (Open cluster) | 1.88849° | near-field match | 73 | approve |
| watch | [AT2026amhs](https://www.wis-tns.org/object/2026amhs) | transient_candidate | 4 | 18.98 | IC2627 (Galaxy) | 0.02358° | near-field match | 93 | hold |
| watch | [SN2026akru](https://www.wis-tns.org/object/2026akru) | SN IIn | 15 | 18.8 | NGC3953 (Galaxy) | 0.41812° | near-field match | 87 | hold |
| watch | [AT2026alpy](https://www.wis-tns.org/object/2026alpy) | transient_candidate | 8 | 19.46 | Perseus A (Galaxy) | 0.20097° | near-field match | 85 | hold |
| watch | [AT2026amen](https://www.wis-tns.org/object/2026amen) | transient_candidate | 13 | 19.34 | IC 4207 (Galaxy) | 0.15085° | near-field match | 85 | hold |
| watch | [AT2026amfw](https://www.wis-tns.org/object/2026amfw) | transient_candidate | 19 | 19.11 | NGC4981 (Galaxy) | 0.17324° | near-field match | 85 | hold |
| watch | [AT2026amtm](https://www.wis-tns.org/object/2026amtm) | transient_candidate | 1 | 19.26 | IC240 (Nebula) | 0.24612° | near-field match | 83 | hold |
| watch | [SN2026akqi](https://www.wis-tns.org/object/2026akqi) | SN Ia | 18 | 19.49 | IC 1863 (Galaxy) | 1.79633° | near-field match | 80 | hold |
| watch | [SN2026akrw](https://www.wis-tns.org/object/2026akrw) | SN Ia | 15 | 18.92 | NGC 1954 (Galaxy) | 1.30231° | near-field match | 80 | hold |
| watch | [SN2026algc](https://www.wis-tns.org/object/2026algc) | SN Ia | 10 | 18.93 | SN 1994I (Galaxy) | 1.58027° | near-field match | 80 | hold |
| watch | [AT2026alsp](https://www.wis-tns.org/object/2026alsp) | transient_candidate | 6 | 19.49 | IC707 (Galaxy) | 0.56338° | near-field match | 80 | hold |
| watch | [AT2026alzt](https://www.wis-tns.org/object/2026alzt) | transient_candidate | 5 | 19.3 | NGC3091 (Galaxy) | 0.90901° | near-field match | 80 | hold |
| watch | [AT2026amgv](https://www.wis-tns.org/object/2026amgv) | transient_candidate | 4 | 18.72 | NGC5746 (Galaxy) | 0.75150° | near-field match | 80 | hold |
| watch | [AT2026amha](https://www.wis-tns.org/object/2026amha) | transient_candidate | 4 | 19.19 | IC 4417 (Galaxy) | 0.47554° | near-field match | 80 | hold |
| watch | [AT2026amiw](https://www.wis-tns.org/object/2026amiw) | transient_candidate | 4 | 19.04 | NGC1313 (Galaxy) | 0.60073° | near-field match | 80 | hold |
| watch | [SN2026alsr](https://www.wis-tns.org/object/2026alsr) | SN Ia | 7 | 19.38 | NGC1146 (Nebula) | 1.00479° | near-field match | 78 | hold |
| watch | [SN2026alst](https://www.wis-tns.org/object/2026alst) | SN Ia | 6 | 19.01 | Collinder 113 (CR113) (Open cluster) | 1.44635° | near-field match | 78 | hold |
| watch | [SN2026akit](https://www.wis-tns.org/object/2026akit) | SN Ia | 22 | 19.03 | IC1560 (Nebula) | 0.48583° | near-field match | 77 | hold |
| watch | [AT2026alvd](https://www.wis-tns.org/object/2026alvd) | transient_candidate | 8 | 18.66 | NGC737 (Nebula) | 0.21281° | near-field match | 75 | hold |
| watch | [AT2026alzk](https://www.wis-tns.org/object/2026alzk) | transient_candidate | 5 | 19.39 | NGC7184 (Galaxy) | 1.80807° | near-field match | 73 | hold |
| watch | [AT2026amew](https://www.wis-tns.org/object/2026amew) | transient_candidate | 4 | 19.07 | IC2073 (Galaxy) | 1.80548° | near-field match | 73 | hold |
| watch | [AT2026amhu](https://www.wis-tns.org/object/2026amhu) | transient_candidate | 3 | 22.25 | NGC1399 (Galaxy) | 0.07355° | near-field match | 73 | hold |
| watch | [AT2026amjt](https://www.wis-tns.org/object/2026amjt) | transient_candidate | 4 | 19.38 | IC1386 (Galaxy) | 1.06195° | near-field match | 73 | hold |
| watch | [AT2026amlj](https://www.wis-tns.org/object/2026amlj) | transient_candidate | 3 | 19.18 | NGC 5631 (Galaxy) | 1.92042° | near-field match | 73 | hold |
| watch | [AT2026amlk](https://www.wis-tns.org/object/2026amlk) | transient_candidate | 3 | 19.27 | IC 4297 (Galaxy) | 1.13162° | near-field match | 73 | hold |
| watch | [AT2026amok](https://www.wis-tns.org/object/2026amok) | transient_candidate | 3 | 19.04 | NGC3556 (Galaxy) | 1.43901° | near-field match | 73 | hold |
| watch | [AT2026amtj](https://www.wis-tns.org/object/2026amtj) | transient_candidate | 1 | 23.81 | NGC 2207 / IC 2163 (Galaxy) | 0.10256° | near-field match | 73 | hold |
| watch | [AT2026amvm](https://www.wis-tns.org/object/2026amvm) | transient_candidate | 4 | 19.42 | NGC3705 (Galaxy) | 1.97370° | near-field match | 73 | hold |
| watch | [AT2026amwa](https://www.wis-tns.org/object/2026amwa) | transient_candidate | 1 | 18.83 | IC5362 (Galaxy) | 1.03656° | near-field match | 73 | hold |
| watch | [AT2026amwr](https://www.wis-tns.org/object/2026amwr) | transient_candidate | 0 | 19.49 | IC 659 (Galaxy) | 1.77992° | near-field match | 73 | hold |
| watch | [AT2026alwf](https://www.wis-tns.org/object/2026alwf) | transient_candidate | 8 | 19.08 | IC5252 (Galaxy) | 0.58597° | near-field match | 72 | hold |
| watch | [AT2026amlf](https://www.wis-tns.org/object/2026amlf) | transient_candidate | 13 | 18.8 | IC 943 (Galaxy) | 0.89027° | near-field match | 72 | hold |
| watch | [AT2026alzl](https://www.wis-tns.org/object/2026alzl) | transient_candidate | 5 | 18.54 | NGC7134 (Nebula) | 0.84637° | near-field match | 70 | hold |
| watch | [AT2026amex](https://www.wis-tns.org/object/2026amex) | transient_candidate | 4 | 19.05 | NGC1557 (Open cluster) | 0.60080° | near-field match | 70 | hold |
| watch | [AT2026amwn](https://www.wis-tns.org/object/2026amwn) | transient_candidate | 3 | 19 | NGC5242 (Nebula) | 0.28812° | near-field match | 70 | hold |
| watch | [SN2026ajpf](https://www.wis-tns.org/object/2026ajpf) | SN Ia | 29 | 24.04 | NGC1527 (Galaxy) | 0.95803° | near-field match | 67 | hold |
| watch | [AT2026alfu](https://www.wis-tns.org/object/2026alfu) | transient_candidate | 10 | 19.41 | UGC 477 (Galaxy) | 1.76941° | near-field match | 65 | hold |
| watch | [AT2026alhc](https://www.wis-tns.org/object/2026alhc) | transient_candidate | 9 | 19.12 | NGC 2880 (Galaxy) | 1.08717° | near-field match | 65 | hold |
| watch | [AT2026alid](https://www.wis-tns.org/object/2026alid) | transient_candidate | 9 | 19.41 | IC5201 (Galaxy) | 1.78956° | near-field match | 65 | hold |
| watch | [AT2026alis](https://www.wis-tns.org/object/2026alis) | transient_candidate | 11 | 18.82 | Atoms For Peace Galaxy (Galaxy) | 1.84458° | near-field match | 65 | hold |
| watch | [AT2026alkz](https://www.wis-tns.org/object/2026alkz) | transient_candidate | 9 | 23.28 | NGC1574 (Galaxy) | 0.02819° | near-field match | 65 | hold |
| watch | [AT2026alvm](https://www.wis-tns.org/object/2026alvm) | transient_candidate | 11 | 18.92 | NGC2566 (Galaxy) | 1.03346° | near-field match | 65 | hold |
| watch | [AT2026alvp](https://www.wis-tns.org/object/2026alvp) | transient_candidate | 9 | 19.21 | NGC1232 (Galaxy) | 1.66674° | near-field match | 65 | hold |
| watch | [AT2026amel](https://www.wis-tns.org/object/2026amel) | transient_candidate | 19 | 19.25 | IC 932 (Galaxy) | 1.08045° | near-field match | 65 | hold |
| watch | [AT2026ammg](https://www.wis-tns.org/object/2026ammg) | transient_candidate | 5 | 17.6 | Lynds Bright Nebula 470 (LBN470) (HII) | 1.03451° | near-field match | 65 | hold |
| watch | [AT2026amsp](https://www.wis-tns.org/object/2026amsp) | transient_candidate | 4 | 18.4 | Lynds Bright Nebula 908 (LBN908) (HII) | 1.92926° | near-field match | 65 | hold |
| watch | [AT2026amfb](https://www.wis-tns.org/object/2026amfb) | transient_candidate | 7 | 19.44 | IC 71 (Star) | 1.46454° | near-field match | 63 | hold |
| watch | [AT2026amkr](https://www.wis-tns.org/object/2026amkr) | transient_candidate | 5 | 19.09 | Eskimo or Clown Nebula (Planetary nebula) | 1.95356° | near-field match | 63 | hold |
| watch | [AT2026amll](https://www.wis-tns.org/object/2026amll) | transient_candidate | 3 | 18.62 | IC4308 (Nebula) | 1.82212° | near-field match | 63 | hold |
| watch | [AT2026ampd](https://www.wis-tns.org/object/2026ampd) | transient_candidate | 5 | 18.65 | IC2013 (Nebula) | 1.67137° | near-field match | 63 | hold |
| watch | [AT2026amsy](https://www.wis-tns.org/object/2026amsy) | transient_candidate | 2 | 19.32 | IC2195 (Nebula) | 1.68077° | near-field match | 63 | hold |
| watch | [AT2026amty](https://www.wis-tns.org/object/2026amty) | transient_candidate | 3 | 19.02 | IC2988 (Nebula) | 1.88516° | near-field match | 63 | hold |
| watch | [AT2026amwc](https://www.wis-tns.org/object/2026amwc) | transient_candidate | 0 | 19.05 | NGC4982 (Nebula) | 1.47431° | near-field match | 63 | hold |
| watch | [AT2026alyo](https://www.wis-tns.org/object/2026alyo) | transient_candidate | 11 | 18.94 | NGC3317 (Nebula) | 0.68837° | near-field match | 62 | hold |
| watch | [AT2026amft](https://www.wis-tns.org/object/2026amft) | transient_candidate | 4 | 19.02 | Sharpless 130 (SH2-130) (HII) | 0.30871° | near-field match | 62 | hold |
| watch | [AT2026amvh](https://www.wis-tns.org/object/2026amvh) | transient_candidate | 1 | 19.25 | Barnard 2 (B2) (Dark nebula) | 0.28023° | near-field match | 62 | hold |
| watch | [SN2026akcy](https://www.wis-tns.org/object/2026akcy) | SN Ia | 22 | 19.55 | Caldwell 48 (C48) (Galaxy) | 1.31632° | near-field match | 60 | hold |
| watch | [SN2026alfe](https://www.wis-tns.org/object/2026alfe) | SN Ia | 11 | 19.92 | IC127 (Galaxy) | 1.54332° | near-field match | 60 | hold |
| watch | [AT2026alwy](https://www.wis-tns.org/object/2026alwy) | transient_candidate | 6 | 19.71 | IC 2250 (Galaxy) | 0.93034° | near-field match | 60 | hold |
| watch | [AT2026amdq](https://www.wis-tns.org/object/2026amdq) | transient_candidate | 4 | 23.23 | IC2000 (Galaxy) | 0.93463° | near-field match | 60 | hold |
| watch | [AT2026amdv](https://www.wis-tns.org/object/2026amdv) | transient_candidate | 4 | 23.69 | NGC1527 (Galaxy) | 0.65966° | near-field match | 60 | hold |
| watch | [AT2026amed](https://www.wis-tns.org/object/2026amed) | transient_candidate | 4 | 24.08 | NGC1527 (Galaxy) | 0.53096° | near-field match | 60 | hold |
| watch | [AT2026ameg](https://www.wis-tns.org/object/2026ameg) | transient_candidate | 4 | 22.85 | NGC1527 (Galaxy) | 0.37502° | near-field match | 60 | hold |
| watch | [AT2026ameu](https://www.wis-tns.org/object/2026ameu) | transient_candidate | 4 | 22.94 | IC2000 (Galaxy) | 0.79453° | near-field match | 60 | hold |
| watch | [AT2026amfr](https://www.wis-tns.org/object/2026amfr) | transient_candidate | 4 | 20.17 | NGC 2207 / IC 2163 (Galaxy) | 0.55155° | near-field match | 60 | hold |
| watch | [AT2026amik](https://www.wis-tns.org/object/2026amik) | transient_candidate | 3 | 22.1 | NGC1350 (Galaxy) | 0.56802° | near-field match | 60 | hold |
| watch | [AT2026amil](https://www.wis-tns.org/object/2026amil) | transient_candidate | 3 | 23.86 | NGC1340 (Galaxy) | 0.94057° | near-field match | 60 | hold |
| watch | [AT2026amin](https://www.wis-tns.org/object/2026amin) | transient_candidate | 3 | 23.49 | NGC1596 (Galaxy) | 0.61536° | near-field match | 60 | hold |
| watch | [AT2026amio](https://www.wis-tns.org/object/2026amio) | transient_candidate | 3 | 23.19 | NGC1543 (Galaxy) | 0.82755° | near-field match | 60 | hold |
| watch | [AT2026amip](https://www.wis-tns.org/object/2026amip) | transient_candidate | 3 | 22.4 | NGC1543 (Galaxy) | 0.82582° | near-field match | 60 | hold |
| watch | [AT2026amir](https://www.wis-tns.org/object/2026amir) | transient_candidate | 5 | 20.01 | IC1525 (Galaxy) | 0.52677° | near-field match | 60 | hold |
| watch | [AT2026amit](https://www.wis-tns.org/object/2026amit) | transient_candidate | 3 | 20.29 | UGC 477 (Galaxy) | 0.56520° | near-field match | 60 | hold |
| watch | [AT2026amkv](https://www.wis-tns.org/object/2026amkv) | transient_candidate | 4 | 19.7 | IC 2973 (Galaxy) | 0.44774° | near-field match | 60 | hold |
| watch | [AT2026amlc](https://www.wis-tns.org/object/2026amlc) | transient_candidate | 3 | 22.67 | Fornax B (Galaxy) | 0.25364° | near-field match | 60 | hold |
| watch | [AT2026amld](https://www.wis-tns.org/object/2026amld) | transient_candidate | 3 | 23.53 | NGC1533 (Galaxy) | 0.35907° | near-field match | 60 | hold |
| watch | [AT2026amlh](https://www.wis-tns.org/object/2026amlh) | transient_candidate | 4 | 19.56 | IC 4415 (Galaxy) | 0.89516° | near-field match | 60 | hold |
| watch | [AT2026ammj](https://www.wis-tns.org/object/2026ammj) | transient_candidate | 4 | 20.2 | NGC3593 (Galaxy) | 0.25773° | near-field match | 60 | hold |
| watch | [AT2026ammu](https://www.wis-tns.org/object/2026ammu) | transient_candidate | 3 | 22.87 | NGC1439 (Galaxy) | 0.46018° | near-field match | 60 | hold |
| watch | [AT2026ammv](https://www.wis-tns.org/object/2026ammv) | transient_candidate | 3 | 22.15 | IC346 (Galaxy) | 0.67125° | near-field match | 60 | hold |
| watch | [AT2026amrn](https://www.wis-tns.org/object/2026amrn) | transient_candidate | 5 | 19.92 | NGC2859 (Galaxy) | 0.79073° | near-field match | 60 | hold |
| watch | [AT2026amrt](https://www.wis-tns.org/object/2026amrt) | transient_candidate | 5 | 20.29 | IC 1749 (Galaxy) | 0.84007° | near-field match | 60 | hold |
| watch | [AT2026amry](https://www.wis-tns.org/object/2026amry) | transient_candidate | 1 | 22.55 | IC2000 (Galaxy) | 0.82619° | near-field match | 60 | hold |
| watch | [AT2026amsb](https://www.wis-tns.org/object/2026amsb) | transient_candidate | 1 | 22.22 | IC2000 (Galaxy) | 0.32513° | near-field match | 60 | hold |
| watch | [AT2026amsr](https://www.wis-tns.org/object/2026amsr) | transient_candidate | 1 | 19.52 | IC 2445 (Galaxy) | 0.31543° | near-field match | 60 | hold |
| watch | [AT2026amtk](https://www.wis-tns.org/object/2026amtk) | transient_candidate | 1 | 22.17 | NGC1532 (Galaxy) | 0.53941° | near-field match | 60 | hold |
| watch | [AT2026amwk](https://www.wis-tns.org/object/2026amwk) | transient_candidate | 1 | 19.73 | IC148 (Galaxy) | 0.63292° | near-field match | 60 | hold |
| watch | [AT2026amwm](https://www.wis-tns.org/object/2026amwm) | transient_candidate | 4 | 20.14 | IC 3021 (Galaxy) | 0.45821° | near-field match | 60 | hold |
| watch | [AT2026alel](https://www.wis-tns.org/object/2026alel) | transient_candidate | 11 | 19.2 | NGC7826 (Nebula) | 1.02693° | near-field match | 55 | hold |
| watch | [AT2026alfx](https://www.wis-tns.org/object/2026alfx) | transient_candidate | 9 | 19.15 | IC333 (Nebula) | 1.01369° | near-field match | 55 | hold |
| watch | [AT2026alwc](https://www.wis-tns.org/object/2026alwc) | transient_candidate | 9 | 19.23 | Collinder 86 (CR86) (Open cluster) | 1.37063° | near-field match | 55 | hold |
| watch | [AT2026alwl](https://www.wis-tns.org/object/2026alwl) | transient_candidate | 6 | 19.45 | Lynds Bright Nebula 556 (LBN556) (HII) | 1.92855° | near-field match | 55 | hold |
| watch | [AT2026amci](https://www.wis-tns.org/object/2026amci) | transient_candidate | 8 | 22.63 | NGC7613 (Nebula) | 0.07753° | near-field match | 55 | hold |
| watch | [AT2026amid](https://www.wis-tns.org/object/2026amid) | transient_candidate | 10 | 18.96 | Messier 15 (M15) (Globular cluster) | 1.66798° | near-field match | 55 | hold |
| watch | [AT2026amks](https://www.wis-tns.org/object/2026amks) | transient_candidate | 13 | 19.28 | IC765 (Nebula) | 1.72648° | near-field match | 55 | hold |
| watch | [AT2026amsw](https://www.wis-tns.org/object/2026amsw) | transient_candidate | 2 | 18.73 | Lynds Bright Nebula 254 (LBN254) (HII) | 1.04216° | near-field match | 55 | hold |
| watch | [AT2026alve](https://www.wis-tns.org/object/2026alve) | transient_candidate | 6 | 20.03 | NGC2841 (Galaxy) | 1.40223° | near-field match | 53 | hold |
| watch | [AT2026alvu](https://www.wis-tns.org/object/2026alvu) | transient_candidate | 6 | 20.04 | IC2152 (Galaxy) | 1.99878° | near-field match | 53 | hold |
| watch | [AT2026alyu](https://www.wis-tns.org/object/2026alyu) | transient_candidate | 5 | 19.81 | NGC 2207 / IC 2163 (Galaxy) | 1.44369° | near-field match | 53 | hold |
| watch | [AT2026alza](https://www.wis-tns.org/object/2026alza) | transient_candidate | 5 | 19.62 | IC625 (Galaxy) | 1.41563° | near-field match | 53 | hold |
| watch | [AT2026alzo](https://www.wis-tns.org/object/2026alzo) | transient_candidate | 6 | 19.64 | NGC3675 (Galaxy) | 1.71223° | near-field match | 53 | hold |
| watch | [AT2026amah](https://www.wis-tns.org/object/2026amah) | transient_candidate | 4 | 19.66 | IC 1414 (Galaxy) | 1.30960° | near-field match | 53 | hold |
| watch | [AT2026amaj](https://www.wis-tns.org/object/2026amaj) | transient_candidate | 5 | 19.93 | IC 739 (Galaxy) | 1.73599° | near-field match | 53 | hold |
| watch | [AT2026amak](https://www.wis-tns.org/object/2026amak) | transient_candidate | 7 | 19.66 | NGC3301 (Galaxy) | 1.54059° | near-field match | 53 | hold |
| watch | [AT2026amam](https://www.wis-tns.org/object/2026amam) | transient_candidate | 7 | 19.74 | NGC 3227 (Galaxy) | 1.17134° | near-field match | 53 | hold |
| watch | [AT2026amds](https://www.wis-tns.org/object/2026amds) | transient_candidate | 4 | 23.81 | NGC1398 (Galaxy) | 1.42446° | near-field match | 53 | hold |
| watch | [AT2026amdt](https://www.wis-tns.org/object/2026amdt) | transient_candidate | 4 | 23.95 | NGC1527 (Galaxy) | 1.43139° | near-field match | 53 | hold |
| watch | [AT2026amdw](https://www.wis-tns.org/object/2026amdw) | transient_candidate | 4 | 22.95 | NGC1527 (Galaxy) | 1.44333° | near-field match | 53 | hold |
| watch | [AT2026amdx](https://www.wis-tns.org/object/2026amdx) | transient_candidate | 4 | 22.48 | IC2035 (Galaxy) | 1.65371° | near-field match | 53 | hold |
| watch | [AT2026amdz](https://www.wis-tns.org/object/2026amdz) | transient_candidate | 4 | 23.51 | IC2000 (Galaxy) | 1.86788° | near-field match | 53 | hold |
| watch | [AT2026ameb](https://www.wis-tns.org/object/2026ameb) | transient_candidate | 4 | 23.22 | IC2000 (Galaxy) | 1.83025° | near-field match | 53 | hold |
| watch | [AT2026amec](https://www.wis-tns.org/object/2026amec) | transient_candidate | 4 | 24.2 | NGC1398 (Galaxy) | 1.23804° | near-field match | 53 | hold |
| watch | [AT2026amev](https://www.wis-tns.org/object/2026amev) | transient_candidate | 4 | 22.69 | NGC1527 (Galaxy) | 1.55799° | near-field match | 53 | hold |
| watch | [AT2026amfo](https://www.wis-tns.org/object/2026amfo) | transient_candidate | 4 | 19.8 | NGC3953 (Galaxy) | 1.40605° | near-field match | 53 | hold |
| watch | [AT2026amfv](https://www.wis-tns.org/object/2026amfv) | transient_candidate | 4 | 19.73 | IC983 (Galaxy) | 1.62227° | near-field match | 53 | hold |
| watch | [AT2026amgl](https://www.wis-tns.org/object/2026amgl) | transient_candidate | 6 | 20.05 | IC 1775 (Galaxy) | 1.67782° | near-field match | 53 | hold |
| watch | [AT2026amgz](https://www.wis-tns.org/object/2026amgz) | transient_candidate | 4 | 19.82 | IC 5374 (Galaxy) | 1.06145° | near-field match | 53 | hold |
| watch | [AT2026amhw](https://www.wis-tns.org/object/2026amhw) | transient_candidate | 5 | 19.84 | Andromeda Galaxy (Galaxy) | 1.37440° | near-field match | 53 | hold |
| watch | [AT2026amii](https://www.wis-tns.org/object/2026amii) | transient_candidate | 3 | 23.84 | NGC1340 (Galaxy) | 1.15532° | near-field match | 53 | hold |
| watch | [AT2026amij](https://www.wis-tns.org/object/2026amij) | transient_candidate | 3 | 23.09 | NGC1340 (Galaxy) | 1.07045° | near-field match | 53 | hold |
| watch | [AT2026amiq](https://www.wis-tns.org/object/2026amiq) | transient_candidate | 5 | 19.95 | IC 1568 (Galaxy) | 1.33957° | near-field match | 53 | hold |
| watch | [AT2026amiu](https://www.wis-tns.org/object/2026amiu) | transient_candidate | 5 | 19.94 | IC 38 (Galaxy) | 1.09408° | near-field match | 53 | hold |
| watch | [AT2026amje](https://www.wis-tns.org/object/2026amje) | transient_candidate | 4 | 19.52 | IC 478 (Galaxy) | 1.23116° | near-field match | 53 | hold |
| watch | [AT2026amkc](https://www.wis-tns.org/object/2026amkc) | transient_candidate | 5 | 20.08 | NGC 2207 / IC 2163 (Galaxy) | 1.98560° | near-field match | 53 | hold |
| watch | [AT2026amkw](https://www.wis-tns.org/object/2026amkw) | transient_candidate | 4 | 19.78 | NGC4062 (Galaxy) | 1.58006° | near-field match | 53 | hold |
| watch | [AT2026amla](https://www.wis-tns.org/object/2026amla) | transient_candidate | 3 | 22 | Fornax A (Galaxy) | 1.31881° | near-field match | 53 | hold |
| watch | [AT2026amlb](https://www.wis-tns.org/object/2026amlb) | transient_candidate | 3 | 23.25 | NGC1340 (Galaxy) | 1.11749° | near-field match | 53 | hold |
| watch | [AT2026amle](https://www.wis-tns.org/object/2026amle) | transient_candidate | 3 | 22.72 | NGC1400 (Galaxy) | 1.07615° | near-field match | 53 | hold |
| watch | [AT2026ammp](https://www.wis-tns.org/object/2026ammp) | transient_candidate | 5 | 20.07 | IC2226 (Galaxy) | 1.82174° | near-field match | 53 | hold |
| watch | [AT2026ammt](https://www.wis-tns.org/object/2026ammt) | transient_candidate | 3 | 22 | IC 1962 (Galaxy) | 1.28651° | near-field match | 53 | hold |
| watch | [AT2026amrz](https://www.wis-tns.org/object/2026amrz) | transient_candidate | 1 | 22.5 | NGC1425 (Galaxy) | 1.33753° | near-field match | 53 | hold |
| watch | [AT2026amsa](https://www.wis-tns.org/object/2026amsa) | transient_candidate | 1 | 22.73 | IC2000 (Galaxy) | 1.13980° | near-field match | 53 | hold |
| watch | [AT2026amsd](https://www.wis-tns.org/object/2026amsd) | transient_candidate | 1 | 22.92 | NGC3166 (Galaxy) | 1.86335° | near-field match | 53 | hold |
| watch | [AT2026amse](https://www.wis-tns.org/object/2026amse) | transient_candidate | 1 | 21.32 | NGC1527 (Galaxy) | 1.15285° | near-field match | 53 | hold |
| watch | [AT2026amsg](https://www.wis-tns.org/object/2026amsg) | transient_candidate | 1 | 23.19 | Fornax A (Galaxy) | 1.84500° | near-field match | 53 | hold |
| watch | [AT2026amst](https://www.wis-tns.org/object/2026amst) | transient_candidate | 1 | 19.89 | NGC3189 (Galaxy) | 1.17869° | near-field match | 53 | hold |
| watch | [AT2026amtb](https://www.wis-tns.org/object/2026amtb) | transient_candidate | 5 | 20.3 | NGC908 (Galaxy) | 1.33743° | near-field match | 53 | hold |
| watch | [AT2026amtr](https://www.wis-tns.org/object/2026amtr) | transient_candidate | 4 | 20.31 | IC2163 (Galaxy) | 1.20842° | near-field match | 53 | hold |
| watch | [AT2026amtt](https://www.wis-tns.org/object/2026amtt) | transient_candidate | 1 | 19.97 | NGC 2207 / IC 2163 (Galaxy) | 1.23742° | near-field match | 53 | hold |
| watch | [AT2026amtx](https://www.wis-tns.org/object/2026amtx) | transient_candidate | 1 | 20.21 | IC1875 (Galaxy) | 1.03841° | near-field match | 53 | hold |
| watch | [AT2026amwh](https://www.wis-tns.org/object/2026amwh) | transient_candidate | 0 | 22.42 | NGC1427 (Galaxy) | 1.16110° | near-field match | 53 | hold |
| watch | [AT2026alai](https://www.wis-tns.org/object/2026alai) | transient_candidate | 12 | 19.92 | IC 1749 (Galaxy) | 0.99437° | near-field match | 52 | hold |
| watch | [AT2026albb](https://www.wis-tns.org/object/2026albb) | transient_candidate | 23 | 19.73 | IC 1738 (Galaxy) | 0.29541° | near-field match | 52 | hold |
| watch | [AT2026albl](https://www.wis-tns.org/object/2026albl) | transient_candidate | 11 | 19.87 | NGC 157 (Galaxy) | 0.84104° | near-field match | 52 | hold |
| watch | [AT2026aldd](https://www.wis-tns.org/object/2026aldd) | transient_candidate | 11 | 19.7 | NGC7741 (Galaxy) | 0.51711° | near-field match | 52 | hold |
| watch | [AT2026alez](https://www.wis-tns.org/object/2026alez) | transient_candidate | 11 | 19.92 | NGC1512 (Galaxy) | 0.57989° | near-field match | 52 | hold |
| watch | [AT2026alfg](https://www.wis-tns.org/object/2026alfg) | transient_candidate | 11 | 19.78 | IC 186 A (Galaxy) | 0.86135° | near-field match | 52 | hold |
| watch | [AT2026alkq](https://www.wis-tns.org/object/2026alkq) | transient_candidate | 11 | 20.03 | NGC1187 (Galaxy) | 0.89452° | near-field match | 52 | hold |
| watch | [AT2026almo](https://www.wis-tns.org/object/2026almo) | transient_candidate | 10 | 21.24 | IC346 (Galaxy) | 0.75811° | near-field match | 52 | hold |
| watch | [AT2026altm](https://www.wis-tns.org/object/2026altm) | transient_candidate | 13 | 22.16 | IC 1776 (Galaxy) | 0.61377° | near-field match | 52 | hold |
| watch | [AT2026alto](https://www.wis-tns.org/object/2026alto) | transient_candidate | 12 | 22.25 | IC 1746 (Galaxy) | 0.34783° | near-field match | 52 | hold |
| watch | [AT2026altp](https://www.wis-tns.org/object/2026altp) | transient_candidate | 12 | 21.95 | IC 186 A (Galaxy) | 0.41831° | near-field match | 52 | hold |
| watch | [AT2026alud](https://www.wis-tns.org/object/2026alud) | transient_candidate | 26 | 21.47 | IC 180 (Galaxy) | 0.59640° | near-field match | 52 | hold |
| watch | [AT2026alut](https://www.wis-tns.org/object/2026alut) | transient_candidate | 12 | 20.84 | IC598 (Galaxy) | 0.65615° | near-field match | 52 | hold |
| watch | [AT2026alvn](https://www.wis-tns.org/object/2026alvn) | transient_candidate | 23 | 19.87 | NGC797 (Galaxy) | 0.82636° | near-field match | 52 | hold |
| watch | [AT2026amac](https://www.wis-tns.org/object/2026amac) | transient_candidate | 11 | 20.26 | IC 197 (Galaxy) | 0.73585° | near-field match | 52 | hold |
| watch | [AT2026amcb](https://www.wis-tns.org/object/2026amcb) | transient_candidate | 13 | 23.06 | IC 5374 (Galaxy) | 0.94957° | near-field match | 52 | hold |
| watch | [AT2026amcc](https://www.wis-tns.org/object/2026amcc) | transient_candidate | 13 | 22.62 | IC 3 (Spiral galaxy) | 0.84962° | near-field match | 52 | hold |
| watch | [AT2026amcj](https://www.wis-tns.org/object/2026amcj) | transient_candidate | 8 | 22.75 | IC 5374 (Galaxy) | 0.40353° | near-field match | 52 | hold |
| watch | [AT2026amcn](https://www.wis-tns.org/object/2026amcn) | transient_candidate | 8 | 22.36 | IC 1639 (Galaxy) | 0.74074° | near-field match | 52 | hold |
| watch | [AT2026amda](https://www.wis-tns.org/object/2026amda) | transient_candidate | 29 | 22.25 | IC200 (Galaxy) | 0.67648° | near-field match | 52 | hold |
| watch | [AT2026amdl](https://www.wis-tns.org/object/2026amdl) | transient_candidate | 9 | 21.38 | NGC 2207 / IC 2163 (Galaxy) | 0.95232° | near-field match | 52 | hold |
| watch | [AT2026amgf](https://www.wis-tns.org/object/2026amgf) | transient_candidate | 10 | 20.35 | IC 186 A (Galaxy) | 0.71193° | near-field match | 52 | hold |
| watch | [AT2026amgh](https://www.wis-tns.org/object/2026amgh) | transient_candidate | 22 | 19.8 | IC2586 (Galaxy) | 0.79524° | near-field match | 52 | hold |
| watch | [AT2026amhz](https://www.wis-tns.org/object/2026amhz) | transient_candidate | 17 | 19.88 | NGC7585 (Galaxy) | 0.59746° | near-field match | 52 | hold |
| watch | [AT2026amjj](https://www.wis-tns.org/object/2026amjj) | transient_candidate | 12 | 20.05 | IC 369 (Galaxy) | 0.88694° | near-field match | 52 | hold |
| watch | [AT2026ammk](https://www.wis-tns.org/object/2026ammk) | transient_candidate | 13 | 20.11 | IC3721 (Galaxy) | 0.28678° | near-field match | 52 | hold |
| watch | [AT2026alsq](https://www.wis-tns.org/object/2026alsq) | transient_candidate | 6 | 19.59 | IC2964 (Nebula) | 0.99621° | near-field match | 50 | hold |
| watch | [AT2026ames](https://www.wis-tns.org/object/2026ames) | transient_candidate | 5 | 19.98 | Owl Nebula (Planetary nebula) | 0.57651° | near-field match | 50 | hold |
| watch | [AT2026amfz](https://www.wis-tns.org/object/2026amfz) | transient_candidate | 4 | 20.13 | NGC2973 (Nebula) | 0.65713° | near-field match | 50 | hold |
| watch | [AT2026amga](https://www.wis-tns.org/object/2026amga) | transient_candidate | 5 | 20.02 | Ghost of Jupiter (Planetary nebula) | 0.72955° | near-field match | 50 | hold |
| watch | [AT2026amgb](https://www.wis-tns.org/object/2026amgb) | transient_candidate | 7 | 20.12 | IC543 (Nebula) | 0.88644° | near-field match | 50 | hold |
| watch | [AT2026amsu](https://www.wis-tns.org/object/2026amsu) | transient_candidate | 1 | 19.6 | Intergalactic Wanderer (Globular cluster) | 0.92040° | near-field match | 50 | hold |
| watch | [AT2026alko](https://www.wis-tns.org/object/2026alko) | transient_candidate | 11 | 19.97 | Lynds Bright Nebula 957 (LBN957) (HII) | 0.20719° | near-field match | 47 | hold |
| watch | [AT2026alxi](https://www.wis-tns.org/object/2026alxi) | transient_candidate | 9 | 19.33 | Lynds Bright Nebula 112 (LBN112) (HII) | 1.77262° | near-field match | 47 | hold |
| watch | [AT2026alki](https://www.wis-tns.org/object/2026alki) | transient_candidate | 11 | 20.87 | IC213 (Galaxy) | 1.63388° | near-field match | 45 | hold |
| watch | [AT2026allr](https://www.wis-tns.org/object/2026allr) | transient_candidate | 11 | 19.69 | NGC772 (Galaxy) | 1.18481° | near-field match | 45 | hold |
| watch | [AT2026alsl](https://www.wis-tns.org/object/2026alsl) | transient_candidate | 11 | 20.22 | NGC7741 (Galaxy) | 1.10874° | near-field match | 45 | hold |
| watch | [AT2026alsv](https://www.wis-tns.org/object/2026alsv) | transient_candidate | 13 | 22 | NGC 2207 / IC 2163 (Galaxy) | 1.61043° | near-field match | 45 | hold |
| watch | [AT2026alsw](https://www.wis-tns.org/object/2026alsw) | transient_candidate | 13 | 21.71 | Darth Vader's Galaxy (Galaxy) | 1.71087° | near-field match | 45 | hold |
| watch | [AT2026alta](https://www.wis-tns.org/object/2026alta) | transient_candidate | 17 | 20.83 | IC 632 (Galaxy) | 1.94092° | near-field match | 45 | hold |
| watch | [AT2026altb](https://www.wis-tns.org/object/2026altb) | transient_candidate | 13 | 22.13 | NGC 2207 / IC 2163 (Galaxy) | 1.63257° | near-field match | 45 | hold |
| watch | [AT2026altc](https://www.wis-tns.org/object/2026altc) | transient_candidate | 29 | 22.68 | IC 3 (Spiral galaxy) | 1.86404° | near-field match | 45 | hold |
| watch | [AT2026alte](https://www.wis-tns.org/object/2026alte) | transient_candidate | 23 | 21.56 | IC 1757 (Galaxy) | 1.54748° | near-field match | 45 | hold |
| watch | [AT2026altl](https://www.wis-tns.org/object/2026altl) | transient_candidate | 13 | 22.13 | IC 197 (Galaxy) | 1.43934° | near-field match | 45 | hold |
| watch | [AT2026altn](https://www.wis-tns.org/object/2026altn) | transient_candidate | 12 | 22.65 | IC 1507 (Galaxy) | 1.16056° | near-field match | 45 | hold |
| watch | [AT2026altq](https://www.wis-tns.org/object/2026altq) | transient_candidate | 11 | 22.56 | IC 1507 (Galaxy) | 1.21129° | near-field match | 45 | hold |
| watch | [AT2026altt](https://www.wis-tns.org/object/2026altt) | transient_candidate | 11 | 22.57 | IC 1757 (Galaxy) | 1.19504° | near-field match | 45 | hold |
| watch | [AT2026altw](https://www.wis-tns.org/object/2026altw) | transient_candidate | 8 | 21.63 | IC 70 (Galaxy) | 1.47723° | near-field match | 45 | hold |
| watch | [AT2026alty](https://www.wis-tns.org/object/2026alty) | transient_candidate | 21 | 21.8 | NGC3198 (Galaxy) | 1.81255° | near-field match | 45 | hold |
| watch | [AT2026aluf](https://www.wis-tns.org/object/2026aluf) | transient_candidate | 26 | 21.82 | NGC 2207 / IC 2163 (Galaxy) | 1.92700° | near-field match | 45 | hold |
| watch | [AT2026aluk](https://www.wis-tns.org/object/2026aluk) | transient_candidate | 21 | 22.07 | IC522 (Galaxy) | 1.30998° | near-field match | 45 | hold |
| watch | [AT2026alul](https://www.wis-tns.org/object/2026alul) | transient_candidate | 21 | 21.31 | NGC3949 (Galaxy) | 1.29444° | near-field match | 45 | hold |
| watch | [AT2026aluq](https://www.wis-tns.org/object/2026aluq) | transient_candidate | 17 | 20.91 | NGC2950 (Galaxy) | 1.88002° | near-field match | 45 | hold |
| watch | [AT2026alur](https://www.wis-tns.org/object/2026alur) | transient_candidate | 17 | 21.34 | NGC2950 (Galaxy) | 1.44557° | near-field match | 45 | hold |
| watch | [AT2026aluv](https://www.wis-tns.org/object/2026aluv) | transient_candidate | 11 | 21.32 | NGC2681 (Galaxy) | 1.55019° | near-field match | 45 | hold |
| watch | [AT2026alvt](https://www.wis-tns.org/object/2026alvt) | transient_candidate | 9 | 20.12 | NGC2090 (Galaxy) | 1.30955° | near-field match | 45 | hold |
| watch | [AT2026alwg](https://www.wis-tns.org/object/2026alwg) | transient_candidate | 11 | 20.15 | IC 2137 (Galaxy) | 1.87653° | near-field match | 45 | hold |
| watch | [AT2026alwp](https://www.wis-tns.org/object/2026alwp) | transient_candidate | 11 | 20.24 | IC49 (Galaxy) | 1.24924° | near-field match | 45 | hold |
| watch | [AT2026amaz](https://www.wis-tns.org/object/2026amaz) | transient_candidate | 28 | 24.02 | NGC1340 (Galaxy) | 1.43105° | near-field match | 45 | hold |
| watch | [AT2026ambf](https://www.wis-tns.org/object/2026ambf) | transient_candidate | 19 | 22.32 | IC 678 (Galaxy) | 1.92715° | near-field match | 45 | hold |
| watch | [AT2026ambh](https://www.wis-tns.org/object/2026ambh) | transient_candidate | 28 | 22.97 | IC 5374 (Galaxy) | 1.41479° | near-field match | 45 | hold |
| watch | [AT2026amce](https://www.wis-tns.org/object/2026amce) | transient_candidate | 13 | 21.85 | IC 234 (Galaxy) | 1.28497° | near-field match | 45 | hold |
| watch | [AT2026amcf](https://www.wis-tns.org/object/2026amcf) | transient_candidate | 13 | 21.61 | NGC3423 (Galaxy) | 1.58108° | near-field match | 45 | hold |
| watch | [AT2026amcl](https://www.wis-tns.org/object/2026amcl) | transient_candidate | 8 | 22.34 | IC 70 (Galaxy) | 1.02374° | near-field match | 45 | hold |
| watch | [AT2026amcm](https://www.wis-tns.org/object/2026amcm) | transient_candidate | 8 | 22.03 | IC 70 (Galaxy) | 1.47352° | near-field match | 45 | hold |
| watch | [AT2026amco](https://www.wis-tns.org/object/2026amco) | transient_candidate | 8 | 22.36 | NGC488 (Galaxy) | 1.33329° | near-field match | 45 | hold |
| watch | [AT2026amcx](https://www.wis-tns.org/object/2026amcx) | transient_candidate | 8 | 21.27 | NGC 2207 / IC 2163 (Galaxy) | 1.73769° | near-field match | 45 | hold |
| watch | [AT2026amdf](https://www.wis-tns.org/object/2026amdf) | transient_candidate | 21 | 21.49 | NGC3726 (Galaxy) | 1.08375° | near-field match | 45 | hold |
| watch | [AT2026amfl](https://www.wis-tns.org/object/2026amfl) | transient_candidate | 14 | 19.87 | NGC 4346 (Galaxy) | 1.94260° | near-field match | 45 | hold |
| watch | [AT2026amfn](https://www.wis-tns.org/object/2026amfn) | transient_candidate | 13 | 20.04 | NGC3953 (Galaxy) | 1.59600° | near-field match | 45 | hold |
| watch | [AT2026amge](https://www.wis-tns.org/object/2026amge) | transient_candidate | 10 | 20.23 | NGC779 (Galaxy) | 1.86987° | near-field match | 45 | hold |
| watch | [AT2026amjm](https://www.wis-tns.org/object/2026amjm) | transient_candidate | 11 | 20.43 | IC 1738 (Galaxy) | 1.80497° | near-field match | 45 | hold |
| watch | [AT2026amjn](https://www.wis-tns.org/object/2026amjn) | transient_candidate | 12 | 20.28 | IC213 (Galaxy) | 1.92036° | near-field match | 45 | hold |
| watch | [AT2026amjv](https://www.wis-tns.org/object/2026amjv) | transient_candidate | 13 | 23.07 | NGC1527 (Galaxy) | 1.84544° | near-field match | 45 | hold |
| watch | [AT2026amkp](https://www.wis-tns.org/object/2026amkp) | transient_candidate | 14 | 20.46 | IC 2405 (Galaxy) | 1.52331° | near-field match | 45 | hold |
| watch | [AT2026amvp](https://www.wis-tns.org/object/2026amvp) | transient_candidate | 9 | 23.98 | NGC6340 (Galaxy) | 1.78429° | near-field match | 45 | hold |
| watch | [AT2026amwf](https://www.wis-tns.org/object/2026amwf) | transient_candidate | 13 | 23.31 | NGC1425 (Galaxy) | 1.71043° | near-field match | 45 | hold |
| watch | [AT2026amwg](https://www.wis-tns.org/object/2026amwg) | transient_candidate | 11 | 23.61 | NGC1340 (Galaxy) | 1.87372° | near-field match | 45 | hold |
| watch | [AT2026alsd](https://www.wis-tns.org/object/2026alsd) | transient_candidate | 7 | 19.89 | Spirograph Nebula (Planetary nebula) | 1.11032° | near-field match | 43 | hold |
| watch | [AT2026alyg](https://www.wis-tns.org/object/2026alyg) | transient_candidate | 5 | 19.54 | NGC3229 (Nebula) | 1.83193° | near-field match | 43 | hold |
| watch | [AT2026amaq](https://www.wis-tns.org/object/2026amaq) | transient_candidate | 4 | 22.18 | Robin's Egg Nebula (Planetary nebula) | 1.07388° | near-field match | 43 | hold |
| watch | [AT2026amas](https://www.wis-tns.org/object/2026amas) | transient_candidate | 4 | 20.78 | NGC3123 (Nebula) | 1.13661° | near-field match | 43 | hold |
| watch | [AT2026amaw](https://www.wis-tns.org/object/2026amaw) | transient_candidate | 4 | 22.37 | NGC3123 (Nebula) | 1.46533° | near-field match | 43 | hold |
| watch | [AT2026amdr](https://www.wis-tns.org/object/2026amdr) | transient_candidate | 4 | 22.9 | NGC3123 (Nebula) | 1.87430° | near-field match | 43 | hold |
| watch | [AT2026amdu](https://www.wis-tns.org/object/2026amdu) | transient_candidate | 4 | 23.77 | Robin's Egg Nebula (Planetary nebula) | 1.70770° | near-field match | 43 | hold |
| watch | [AT2026ameh](https://www.wis-tns.org/object/2026ameh) | transient_candidate | 4 | 21.61 | NGC3123 (Nebula) | 1.47074° | near-field match | 43 | hold |
| watch | [AT2026amej](https://www.wis-tns.org/object/2026amej) | transient_candidate | 4 | 22.59 | Robin's Egg Nebula (Planetary nebula) | 1.76018° | near-field match | 43 | hold |
| watch | [AT2026amem](https://www.wis-tns.org/object/2026amem) | transient_candidate | 4 | 23.01 | NGC3123 (Nebula) | 1.55169° | near-field match | 43 | hold |
| watch | [AT2026amfp](https://www.wis-tns.org/object/2026amfp) | transient_candidate | 5 | 20.23 | IC656 (Nebula) | 1.28673° | near-field match | 43 | hold |
| watch | [AT2026amhv](https://www.wis-tns.org/object/2026amhv) | transient_candidate | 4 | 19.62 | NGC7453 (Nebula) | 1.94538° | near-field match | 43 | hold |
| watch | [AT2026amjd](https://www.wis-tns.org/object/2026amjd) | transient_candidate | 4 | 20.41 | IC541 (Nebula) | 1.24888° | near-field match | 43 | hold |
| watch | [AT2026amjr](https://www.wis-tns.org/object/2026amjr) | transient_candidate | 5 | 20.08 | NGC7668 (Nebula) | 1.54354° | near-field match | 43 | hold |
| watch | [AT2026amkm](https://www.wis-tns.org/object/2026amkm) | transient_candidate | 3 | 19.75 | Witch Head nebula (Duplicate) | 1.91842° | near-field match | 43 | hold |
| watch | [AT2026ammi](https://www.wis-tns.org/object/2026ammi) | transient_candidate | 4 | 20.28 | IC880 (Nebula) | 1.63874° | near-field match | 43 | hold |
| watch | [AT2026amts](https://www.wis-tns.org/object/2026amts) | transient_candidate | 2 | 20.21 | IC2084 (Nebula) | 1.61819° | near-field match | 43 | hold |
| watch | [AT2026amvs](https://www.wis-tns.org/object/2026amvs) | transient_candidate | 1 | 20.26 | NGC1498 (Open cluster) | 1.11651° | near-field match | 43 | hold |
| watch | [AT2026alkj](https://www.wis-tns.org/object/2026alkj) | transient_candidate | 12 | 21.57 | IC1604 (Nebula) | 0.59068° | near-field match | 42 | hold |
| watch | [AT2026alsf](https://www.wis-tns.org/object/2026alsf) | transient_candidate | 11 | 20.33 | IC1606 (Nebula) | 0.86860° | near-field match | 42 | hold |
| watch | [AT2026altg](https://www.wis-tns.org/object/2026altg) | transient_candidate | 13 | 22.51 | NGC7565 (Nebula) | 0.31370° | near-field match | 42 | hold |
| watch | [AT2026altj](https://www.wis-tns.org/object/2026altj) | transient_candidate | 13 | 22.37 | IC5385 (Nebula) | 0.66545° | near-field match | 42 | hold |
| watch | [AT2026altv](https://www.wis-tns.org/object/2026altv) | transient_candidate | 8 | 22.8 | IC5385 (Nebula) | 0.76342° | near-field match | 42 | hold |
| watch | [AT2026aluj](https://www.wis-tns.org/object/2026aluj) | transient_candidate | 21 | 21.43 | NGC737 (Nebula) | 0.34125° | near-field match | 42 | hold |
| watch | [AT2026alwn](https://www.wis-tns.org/object/2026alwn) | transient_candidate | 6 | 20.14 | Lynds Bright Nebula 442 (LBN442) (HII) | 0.63765° | near-field match | 42 | hold |
| watch | [AT2026amdm](https://www.wis-tns.org/object/2026amdm) | transient_candidate | 5 | 20.7 | Lynds Dark Nebula 1537 (LDN1537) (Dark nebula) | 0.60937° | near-field match | 42 | hold |
| watch | [AT2026amdp](https://www.wis-tns.org/object/2026amdp) | transient_candidate | 9 | 23.33 | IC2055 (Nebula) | 0.88363° | near-field match | 42 | hold |
| watch | [AT2026amei](https://www.wis-tns.org/object/2026amei) | transient_candidate | 8 | 22.7 | NGC894 (Nebula) | 0.53901° | near-field match | 42 | hold |
| watch | [AT2026amhx](https://www.wis-tns.org/object/2026amhx) | transient_candidate | 5 | 20.17 | Lynds Bright Nebula 420 (LBN420) (HII) | 0.83417° | near-field match | 42 | hold |
| watch | [AT2026amia](https://www.wis-tns.org/object/2026amia) | transient_candidate | 13 | 20.67 | IC5275 (Nebula) | 0.96100° | near-field match | 42 | hold |
| watch | [AT2026amif](https://www.wis-tns.org/object/2026amif) | transient_candidate | 4 | 19.63 | Lynds Bright Nebula 124 (LBN124) (HII) | 0.71554° | near-field match | 42 | hold |
| watch | [AT2026ammq](https://www.wis-tns.org/object/2026ammq) | transient_candidate | 10 | 19.56 | IC333 (Nebula) | 0.79126° | near-field match | 42 | hold |
| watch | [AT2026amua](https://www.wis-tns.org/object/2026amua) | transient_candidate | 11 | 24.08 | IC2055 (Nebula) | 0.86808° | near-field match | 42 | hold |
| watch | [AT2026ajou](https://www.wis-tns.org/object/2026ajou) | transient_candidate | 28 | 19.83 | IC5251 (Nebula) | 1.43460° | near-field match | 35 | hold |
| watch | [AT2026akty](https://www.wis-tns.org/object/2026akty) | transient_candidate | 22 | 19.79 | Collinder 144 (CR144) (Open cluster) | 1.33621° | near-field match | 35 | hold |
| watch | [AT2026alff](https://www.wis-tns.org/object/2026alff) | transient_candidate | 11 | 19.88 | NGC1480 (Nebula) | 1.00894° | near-field match | 35 | hold |
| watch | [AT2026almi](https://www.wis-tns.org/object/2026almi) | transient_candidate | 11 | 19.86 | NGC843 (Nebula) | 1.46518° | near-field match | 35 | hold |
| watch | [AT2026alrm](https://www.wis-tns.org/object/2026alrm) | transient_candidate | 9 | 19.67 | NGC3180 (HII) | 1.66395° | near-field match | 35 | hold |
| watch | [AT2026alsx](https://www.wis-tns.org/object/2026alsx) | transient_candidate | 22 | 22.22 | NGC3229 (Nebula) | 1.39112° | near-field match | 35 | hold |
| watch | [AT2026alti](https://www.wis-tns.org/object/2026alti) | transient_candidate | 13 | 22.56 | IC 1623 (CiG) | 1.81187° | near-field match | 35 | hold |
| watch | [AT2026aluc](https://www.wis-tns.org/object/2026aluc) | transient_candidate | 29 | 21.5 | Collinder 154 (CR154) (Open cluster) | 1.19472° | near-field match | 35 | hold |
| watch | [AT2026alui](https://www.wis-tns.org/object/2026alui) | transient_candidate | 22 | 21.57 | Collinder 154 (CR154) (Open cluster) | 1.82496° | near-field match | 35 | hold |
| watch | [AT2026alwm](https://www.wis-tns.org/object/2026alwm) | transient_candidate | 6 | 19.59 | van den Bergh 151 (VDB151) (Nebula) | 1.23406° | near-field match | 35 | hold |
| watch | [AT2026alzr](https://www.wis-tns.org/object/2026alzr) | transient_candidate | 31 | 19.37 | IC 21 (Galaxy) | 0.70847° | near-field match | 35 | hold |
| watch | [AT2026amag](https://www.wis-tns.org/object/2026amag) | transient_candidate | 10 | 20.2 | NGC7238 (Nebula) | 1.64836° | near-field match | 35 | hold |
| watch | [AT2026amai](https://www.wis-tns.org/object/2026amai) | transient_candidate | 4 | 20.14 | Lynds Dark Nebula 1261 (LDN1261) (Dark nebula) | 1.82917° | near-field match | 35 | hold |
| watch | [AT2026amax](https://www.wis-tns.org/object/2026amax) | transient_candidate | 30 | 20.83 | NGC1420 (Nebula) | 1.09470° | near-field match | 35 | hold |
| watch | [AT2026ambw](https://www.wis-tns.org/object/2026ambw) | transient_candidate | 13 | 22.4 | NGC7565 (Nebula) | 1.55140° | near-field match | 35 | hold |
| watch | [AT2026amby](https://www.wis-tns.org/object/2026amby) | transient_candidate | 13 | 22.18 | IC 1623 (CiG) | 1.20744° | near-field match | 35 | hold |
| watch | [AT2026ambz](https://www.wis-tns.org/object/2026ambz) | transient_candidate | 13 | 21.88 | IC 1623 (CiG) | 1.92314° | near-field match | 35 | hold |
| watch | [AT2026amcg](https://www.wis-tns.org/object/2026amcg) | transient_candidate | 12 | 22.62 | IC1651 (Nebula) | 1.08102° | near-field match | 35 | hold |
| watch | [AT2026amff](https://www.wis-tns.org/object/2026amff) | transient_candidate | 13 | 19.55 | IC3133 (Nebula) | 1.88165° | near-field match | 35 | hold |
| watch | [AT2026amgu](https://www.wis-tns.org/object/2026amgu) | transient_candidate | 5 | 20.49 | Lynds Bright Nebula 762 (LBN762) (HII) | 1.33691° | near-field match | 35 | hold |
| watch | [AT2026amjz](https://www.wis-tns.org/object/2026amjz) | transient_candidate | 28 | 20.99 | NGC2248 (Nebula) | 1.57317° | near-field match | 35 | hold |
| watch | [AT2026amkb](https://www.wis-tns.org/object/2026amkb) | transient_candidate | 5 | 19.96 | Sharpless 290 (SH2-290) (HII) | 1.38630° | near-field match | 35 | hold |
| watch | [AT2026amkn](https://www.wis-tns.org/object/2026amkn) | transient_candidate | 5 | 20.04 | Lynds Bright Nebula 420 (LBN420) (HII) | 1.36660° | near-field match | 35 | hold |
| watch | [AT2026amlt](https://www.wis-tns.org/object/2026amlt) | transient_candidate | 14 | 28.47 | IC4677 (Nebula) | 1.55939° | near-field match | 35 | hold |
| watch | [AT2026amlu](https://www.wis-tns.org/object/2026amlu) | transient_candidate | 14 | 27.72 | IC4677 (Nebula) | 1.50261° | near-field match | 35 | hold |
| watch | [AT2026amlv](https://www.wis-tns.org/object/2026amlv) | transient_candidate | 14 | 27.73 | IC4677 (Nebula) | 1.48154° | near-field match | 35 | hold |
| watch | [AT2026amlw](https://www.wis-tns.org/object/2026amlw) | transient_candidate | 14 | 28.68 | IC4677 (Nebula) | 1.49722° | near-field match | 35 | hold |
| watch | [AT2026amlx](https://www.wis-tns.org/object/2026amlx) | transient_candidate | 14 | 26.61 | IC4677 (Nebula) | 1.46596° | near-field match | 35 | hold |
| watch | [AT2026amly](https://www.wis-tns.org/object/2026amly) | transient_candidate | 14 | 26.49 | IC4677 (Nebula) | 1.49568° | near-field match | 35 | hold |
| watch | [AT2026amlz](https://www.wis-tns.org/object/2026amlz) | transient_candidate | 14 | 27.19 | IC4677 (Nebula) | 1.48160° | near-field match | 35 | hold |
| watch | [AT2026amma](https://www.wis-tns.org/object/2026amma) | transient_candidate | 14 | 26.04 | IC4677 (Nebula) | 1.48966° | near-field match | 35 | hold |
| watch | [AT2026ammb](https://www.wis-tns.org/object/2026ammb) | transient_candidate | 14 | 27.13 | IC4677 (Nebula) | 1.47905° | near-field match | 35 | hold |
| watch | [AT2026ammc](https://www.wis-tns.org/object/2026ammc) | transient_candidate | 14 | 27.08 | IC4677 (Nebula) | 1.48077° | near-field match | 35 | hold |
| watch | [AT2026ammd](https://www.wis-tns.org/object/2026ammd) | transient_candidate | 14 | 25.96 | IC4677 (Nebula) | 1.48793° | near-field match | 35 | hold |
| watch | [AT2026amme](https://www.wis-tns.org/object/2026amme) | transient_candidate | 14 | 24.18 | IC4677 (Nebula) | 1.47529° | near-field match | 35 | hold |
| watch | [AT2026ammf](https://www.wis-tns.org/object/2026ammf) | transient_candidate | 14 | 27.58 | IC4677 (Nebula) | 1.45243° | near-field match | 35 | hold |
| watch | [AT2026amro](https://www.wis-tns.org/object/2026amro) | transient_candidate | 5 | 20.26 | Lynds Bright Nebula 1069 (LBN1069) (HII) | 1.53288° | near-field match | 35 | hold |
| watch | [AT2026amrv](https://www.wis-tns.org/object/2026amrv) | transient_candidate | 2 | 20.1 | Lynds Bright Nebula 639 (LBN639) (HII) | 1.53703° | near-field match | 35 | hold |
| watch | [AT2026amtg](https://www.wis-tns.org/object/2026amtg) | transient_candidate | 4 | 19.69 | Lynds Bright Nebula 1087 (LBN1087) (HII) | 1.32112° | near-field match | 35 | hold |
| watch | [AT2026amtq](https://www.wis-tns.org/object/2026amtq) | transient_candidate | 2 | 20.06 | Sharpless 260 (SH2-260) (HII) | 1.65126° | near-field match | 35 | hold |
| watch | [AT2026amvn](https://www.wis-tns.org/object/2026amvn) | transient_candidate | 4 | 19.95 | Barnard 5 (B5) (Dark nebula) | 1.51897° | near-field match | 35 | hold |
| watch | [AT2026amjo](https://www.wis-tns.org/object/2026amjo) | transient_candidate | 11 | 20.32 | Collinder 21 (CR21) (Open cluster) | 0.50759° | near-field match | 34 | hold |
| watch | [AT2026aisl](https://www.wis-tns.org/object/2026aisl) | transient_candidate | 33 | 18.61 | IC575 (Galaxy) | 1.57125° | near-field match | 28 | hold |
| watch | [AT2026altu](https://www.wis-tns.org/object/2026altu) | transient_candidate | 8 | 22.73 | Lynds Bright Nebula 188 (LBN188) (HII) | 1.46761° | near-field match | 27 | hold |
| watch | [AT2026alup](https://www.wis-tns.org/object/2026alup) | transient_candidate | 20 | 21.6 | Lynds Bright Nebula 801 (LBN801) (HII) | 1.14027° | near-field match | 27 | hold |
| watch | [AT2026aluy](https://www.wis-tns.org/object/2026aluy) | transient_candidate | 11 | 21.04 | Lynds Bright Nebula 891 (LBN891) (HII) | 1.62692° | near-field match | 27 | hold |
| watch | [AT2026alvb](https://www.wis-tns.org/object/2026alvb) | transient_candidate | 9 | 21.67 | Lynds Bright Nebula 891 (LBN891) (HII) | 1.85299° | near-field match | 27 | hold |
| watch | [AT2026alwk](https://www.wis-tns.org/object/2026alwk) | transient_candidate | 8 | 19.74 | Lynds Bright Nebula 439 (LBN439) (HII) | 1.26321° | near-field match | 27 | hold |
| watch | [AT2026ambj](https://www.wis-tns.org/object/2026ambj) | transient_candidate | 8 | 21.7 | Lynds Bright Nebula 188 (LBN188) (HII) | 1.18962° | near-field match | 27 | hold |
| watch | [AT2026ambo](https://www.wis-tns.org/object/2026ambo) | transient_candidate | 14 | 22.32 | Lynds Bright Nebula 188 (LBN188) (HII) | 1.10832° | near-field match | 27 | hold |
| watch | [AT2026ambv](https://www.wis-tns.org/object/2026ambv) | transient_candidate | 13 | 21.91 | Lynds Bright Nebula 188 (LBN188) (HII) | 1.90232° | near-field match | 27 | hold |
| watch | [AT2026amie](https://www.wis-tns.org/object/2026amie) | transient_candidate | 13 | 19.53 | Lynds Bright Nebula 125 (LBN125) (HII) | 1.54223° | near-field match | 27 | hold |
| watch | [AT2026amjg](https://www.wis-tns.org/object/2026amjg) | transient_candidate | 12 | 20.52 | Lynds Bright Nebula 761 (LBN761) (HII) | 1.18701° | near-field match | 27 | hold |
| watch | [AT2026amjh](https://www.wis-tns.org/object/2026amjh) | transient_candidate | 11 | 20.35 | Lynds Dark Nebula 1579 (LDN1579) (Dark nebula) | 1.68401° | near-field match | 27 | hold |
| watch | [TDE2026ainl](https://www.wis-tns.org/object/2026ainl) | TDE-H-He | 37 | 19.67 | IC 2973 (Galaxy) | 1.85833° | near-field match | 23 | hold |
| watch | [AT2026aiyx](https://www.wis-tns.org/object/2026aiyx) | transient_candidate | 31 | 19.09 | IC5251 (Nebula) | 1.73265° | near-field match | 18 | hold |
| watch | [AT2026alua](https://www.wis-tns.org/object/2026alua) | transient_candidate | 39 | 21.11 | Helix galaxy (Galaxy) | 0.56882° | near-field match | 15 | hold |
| watch | [AT2026ambi](https://www.wis-tns.org/object/2026ambi) | transient_candidate | 42 | 22.07 | IC 3 (Spiral galaxy) | 0.54146° | near-field match | 15 | hold |
| watch | [AT2026amfc](https://www.wis-tns.org/object/2026amfc) | transient_candidate | 31 | 23.71 | NGC1398 (Galaxy) | 0.61320° | near-field match | 15 | hold |
| watch | [AT2026amhc](https://www.wis-tns.org/object/2026amhc) | transient_candidate | 80 | 22.81 | NGC1340 (Galaxy) | 0.61112° | near-field match | 15 | hold |
| watch | [AT2026amqv](https://www.wis-tns.org/object/2026amqv) | transient_candidate | 60 | 23.61 | IC2000 (Galaxy) | 0.96680° | near-field match | 15 | hold |
| watch | [AT2026amsh](https://www.wis-tns.org/object/2026amsh) | transient_candidate | 32 | 23.65 | IC2000 (Galaxy) | 0.28728° | near-field match | 15 | hold |
| watch | [AT2026amta](https://www.wis-tns.org/object/2026amta) | transient_candidate | 38 | 20.11 | NGC1187 (Galaxy) | 0.78362° | near-field match | 15 | hold |
| watch | [AT2026amtf](https://www.wis-tns.org/object/2026amtf) | transient_candidate | 45 | 22.69 | ESO 444-46 (Galaxy) | 0.53447° | near-field match | 15 | hold |
| watch | [AT2026amup](https://www.wis-tns.org/object/2026amup) | transient_candidate | 80 | 22.2 | NGC1340 (Galaxy) | 0.33405° | near-field match | 15 | hold |
| watch | [SN2026afdh](https://www.wis-tns.org/object/2026afdh) | SN IIn | 64 | 20.09 | NGC1147 (Nebula) | 1.51638° | near-field match | 13 | hold |
| watch | [AT2026alzx](https://www.wis-tns.org/object/2026alzx) | transient_candidate | 79 | 23.48 | NGC1425 (Galaxy) | 1.27236° | near-field match | 8 | hold |
| watch | [AT2026amct](https://www.wis-tns.org/object/2026amct) | transient_candidate | 39 | 21.08 | IC1733 (Galaxy) | 1.04650° | near-field match | 8 | hold |
| watch | [AT2026amhe](https://www.wis-tns.org/object/2026amhe) | transient_candidate | 34 | 22.45 | NGC1340 (Galaxy) | 1.47111° | near-field match | 8 | hold |
| watch | [AT2026amki](https://www.wis-tns.org/object/2026amki) | transient_candidate | 35 | 19.94 | IC 551 (Galaxy) | 1.53856° | near-field match | 8 | hold |
| watch | [AT2026amtw](https://www.wis-tns.org/object/2026amtw) | transient_candidate | 39 | 20.02 | NGC1617 (Galaxy) | 1.77128° | near-field match | 8 | hold |
| watch | [AT2026amuj](https://www.wis-tns.org/object/2026amuj) | transient_candidate | 80 | 21.42 | NGC1425 (Galaxy) | 1.63374° | near-field match | 8 | hold |
| watch | [AT2026amun](https://www.wis-tns.org/object/2026amun) | transient_candidate | 40 | 22.71 | NGC1340 (Galaxy) | 1.38405° | near-field match | 8 | hold |
| watch | [AT2026amvk](https://www.wis-tns.org/object/2026amvk) | transient_candidate | 41 | 22.65 | NGC1425 (Galaxy) | 1.53282° | near-field match | 8 | hold |
| watch | [AT2026amwe](https://www.wis-tns.org/object/2026amwe) | transient_candidate | 42 | 26.58 | NGC6340 (Galaxy) | 1.96172° | near-field match | 8 | hold |
| watch | [SN2026acjc](https://www.wis-tns.org/object/2026acjc) | SN Ib | 82 | 19.85 | Lynds Dark Nebula 1648 (LDN1648) (Dark nebula) | 1.97714° | near-field match | 5 | hold |
| watch | [AT2026allt](https://www.wis-tns.org/object/2026allt) | transient_candidate | 35 | 20.1 | Lynds Dark Nebula 1615 (LDN1615) (Dark nebula) | 0.42775° | near-field match | 0 | hold |
| watch | [AT2026alws](https://www.wis-tns.org/object/2026alws) | transient_candidate | 41 | 22.12 | NGC894 (Nebula) | 1.17016° | near-field match | 0 | hold |
| watch | [AT2026amib](https://www.wis-tns.org/object/2026amib) | transient_candidate | 43 | 20.55 | Blinking Planetary (Planetary nebula) | 1.04288° | near-field match | 0 | hold |
| watch | [AT2026amlo](https://www.wis-tns.org/object/2026amlo) | transient_candidate | 74 | 27.89 | IC4677 (Nebula) | 1.52781° | near-field match | 0 | hold |
| watch | [AT2026amlp](https://www.wis-tns.org/object/2026amlp) | transient_candidate | 74 | 27.25 | IC4677 (Nebula) | 1.51529° | near-field match | 0 | hold |
| watch | [AT2026amlq](https://www.wis-tns.org/object/2026amlq) | transient_candidate | 74 | 25.8 | IC4677 (Nebula) | 1.50728° | near-field match | 0 | hold |
| watch | [AT2026amlr](https://www.wis-tns.org/object/2026amlr) | transient_candidate | 74 | 27.17 | IC4677 (Nebula) | 1.49029° | near-field match | 0 | hold |
| watch | [AT2026amls](https://www.wis-tns.org/object/2026amls) | transient_candidate | 74 | 26.24 | IC4677 (Nebula) | 1.45983° | near-field match | 0 | hold |
| watch | [AT2026amsm](https://www.wis-tns.org/object/2026amsm) | transient_candidate | 41 | 22.2 | NGC894 (Nebula) | 1.53895° | near-field match | 0 | hold |
| watch | [AT2026amsn](https://www.wis-tns.org/object/2026amsn) | transient_candidate | 41 | 22.65 | NGC894 (Nebula) | 1.17103° | near-field match | 0 | hold |

## Candidate dossiers

### 1. [SN2026alzj](https://www.wis-tns.org/object/2026alzj) near IC3253

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 100/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC3253 as this object's host. The 1.95048° (117.03′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.00983 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T01:26:24Z · 5 days · 14.7 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4951....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4951....1S/abstract) |
| Classification references | — |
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
| Separation | 1.95048° · 117.03′ |
| Catalog description | extremely, excessively faint, very large, much / magnitude extended 20deg , little (adv.); long (adj.) brighter middle, or in the middle |

**Why it ranked:** confirmed high-interest transient class; discovered within 7 days; discovery magnitude ≤16.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alzj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=183.89546%20-35.62976&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 2. [AT2026amvi](https://www.wis-tns.org/object/2026amvi) near IC 1857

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
| Discovery | 2026-12-08T18:01:50Z · 2 days · 14.7 Other |
| Latest public photometry | Not available in the staged feed |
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

### 3. [SN2026akoc](https://www.wis-tns.org/object/2026akoc) near NGC5377

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 90/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5377 as this object's host. The 1.96450° (117.87′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.03 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-23T15:09:57Z · 17 days · 16.69 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4754....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4754....1T/abstract) |
| Classification references | [2026TNSCR4847....1B](https://ui.adsabs.harvard.edu/abs/2026TNSCR4847....1B/abstract) |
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

[TNS object](https://www.wis-tns.org/object/2026akoc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=206.3086696%2047.8638457&fov=0.5&survey=P%2FDSS2%2Fcolor)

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
| Discovery | 2026-11-22T03:30:25Z · 18 days · 18.26 wide |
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

### 5. [AT2026amfu](https://www.wis-tns.org/object/2026amfu) near IC 1121

**Recommendation:** `hold` · **Priority:** `urgent` · **Score:** 83/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1121 as this object's host. The 1.85091° (111.05′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T13:28:37Z · 5 days · 17.94 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1121** · `IC 1121` |
| Catalog display name | IC 1613 |
| Type / constellation | Galaxy · Se1 |
| Catalog magnitude / angular size | — · 1.05′ × 0.82′ |
| Distance | — |
| Separation | 1.85091° · 111.05′ |
| Catalog description | IC 1613 is an irregular dwarf galaxy located on the outskirts of the Local group around 730 kiloparsecs from Earth in the constellation of Cetus near the star 26 Ceti. It has a low mass with its mass only being around 10^8 solar masses. It has played an important role in the calibration of the Cepheid variable period-luminosity relation for estimating distances. Other than the Magellanic Clouds, it is one of the few Local Group dwarf irregular galaxy where RR Lyrae-type variables have been observed; this factor, along with an unusually low abundance of interstellar dust both within IC 1613 and along the line of sight enable especially accurate distance estimates. IC 1613 was discovered in 1906 by Max Wolf, and is approaching Earth at 234 km/s. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1121 has the different designation IC 1613 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amfu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=230.5434677%208.0391114&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 6. [AT2026amgy](https://www.wis-tns.org/object/2026amgy) near NGC5746

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5746 as this object's host. The 1.07748° (64.65′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T13:27:58Z · 4 days · 18.3 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.07748° · 64.65′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amgy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=220.5702691%202.9382501&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 7. [AT2026amiz](https://www.wis-tns.org/object/2026amiz) near IC5332

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5332 as this object's host. The 1.66321° (99.79′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T01:03:04Z · 6 days · 18.47 cyan |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.66321° · 99.79′ |
| Catalog description | IC 5332, also known as PGC 71775, is an intermediate spiral galaxy about 30 million light-years away in the constellation Sculptor. It was discovered by American astronomer Lewis Swift on 19 November 1897. IC 5332 is too faint to be visible to the naked eye, with an apparent magnitude of 10.72. Viewed from earth, it is nearly face on. It has a very small central bulge and open spiral arms accounting for its SABc classification. The galaxy lies in the direction of the galactic south pole. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amiz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=353.5865035%20-37.7641635&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 8. [AT2026amru](https://www.wis-tns.org/object/2026amru) near NGC4709

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4709 as this object's host. The 1.53872° (92.32′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T06:44:31Z · 2 days · 17.4 Other |
| Latest public photometry | Not available in the staged feed |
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

### 9. [SN2026alof](https://www.wis-tns.org/object/2026alof) near Spirograph Nebula

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Spirograph Nebula as this object's host. The 1.69374° (101.62′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.007672 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T01:01:55Z · 8 days · 18.08 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | [2026TNSCR4926....1d](https://ui.adsabs.harvard.edu/abs/2026TNSCR4926....1d/abstract), [2026TNSCR4927....1C](https://ui.adsabs.harvard.edu/abs/2026TNSCR4927....1C/abstract), [2026TNSCR4928....1W](https://ui.adsabs.harvard.edu/abs/2026TNSCR4928....1W/abstract) |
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
| Separation | 1.69374° · 101.62′ |
| Catalog description | IC 418, also known as the Spirograph Nebula, is a bright planetary nebula located in the constellation of Lepus about 3,600 ly away from Earth. It spans 0.3 light-years across. The central star of the planetary nebula, HD 35914, is an O-type star with a spectral type of O7fp. The nebula formed a few thousand years ago during the star's last stages of its red giant phase. Material from the star's outer layers was ejected from the star into the surrounding space. The nebula's glow is caused by the central star's ultraviolet radiation interacting with the gas. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude ≤18.5; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alof) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=80.6458549%20-11.5016062&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 10. [AT2026alzm](https://www.wis-tns.org/object/2026alzm) near IC5385

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5385 as this object's host. The 0.60511° (36.31′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-03T09:22:14Z · 7 days · 18.39 orange |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.60511° · 36.31′ |
| Catalog description | extremely, excessively faint (not verified) |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alzm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=1.5728839%20-0.6813422&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 11. [AT2026amjc](https://www.wis-tns.org/object/2026amjc) near NGC6892

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6892 as this object's host. The 0.72659° (43.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T06:46:10Z · 4 days · 18.27 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amjc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=304.7455443%2017.8591086&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 12. [AT2026alzq](https://www.wis-tns.org/object/2026alzq) near Collinder 91 (CR91)

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 75/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 91 (CR91) as this object's host. The 1.01010° (60.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T11:07:26Z · 5 days · 15.79 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Collinder 91 (CR91)** · `CR91` |
| Catalog display name | Collinder 91 (CR91) |
| Type / constellation | Open cluster · Monoceros |
| Catalog magnitude / angular size | 6.4 · — |
| Distance | — |
| Separation | 1.01010° · 60.61′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤16.5; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026alzq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=95.0330299%201.3806958&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 13. [AT2026amtd](https://www.wis-tns.org/object/2026amtd) near Collinder 113 (CR113)

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 113 (CR113) as this object's host. The 1.88849° (113.31′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T10:44:37Z · 2 days · 16.62 i |
| Latest public photometry | Not available in the staged feed |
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

### 14. [AT2026amhs](https://www.wis-tns.org/object/2026amhs) near IC2627

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 93/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2627 as this object's host. The 0.02358° (1.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:28:07Z · 4 days · 18.98 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amhs) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=167.2413133%20-23.6944633&fov=0.5&survey=P%2FDSS2%2Fcolor)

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
| Discovery | 2026-11-25T14:11:30Z · 15 days · 18.8 orange |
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

### 16. [AT2026alpy](https://www.wis-tns.org/object/2026alpy) near Perseus A

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 85/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Perseus A as this object's host. The 0.20097° (12.06′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T09:05:55Z · 8 days · 19.46 orange |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.20097° · 12.06′ |
| Catalog description | NGC 1275 is a type 1.5 Seyfert galaxy located around 225 million light-years away from Earth in the direction of the constellation of Perseus. NGC 1275 is a member of the large Perseus Cluster of galaxies. It was discovered by German-British astronomer William Herschel on 17 October 1786. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alpy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=50.1888048%2041.6036475&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 17. [AT2026amen](https://www.wis-tns.org/object/2026amen) near IC 4207

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 85/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 4207 as this object's host. The 0.15085° (9.05′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T11:17:48Z · 13 days · 19.34 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 4207** · `IC 4207` |
| Catalog display name | NGC 5555 |
| Type / constellation | Galaxy · CVn |
| Catalog magnitude / angular size | — · 0.49′ × 0.3′ |
| Distance | 538.83 ly |
| Separation | 0.15085° · 9.05′ |
| Catalog description | NGC 5555 is a spiral galaxy located in the constellation Virgo. Its velocity with respect to the cosmic microwave background is 11200 ± 20 km/s, which corresponds to a Hubble distance of 165.20 ± 11.57 Mpc. It was originally discovered in 1886 by the American astronomer, Ormond Stone. NGC 5555 is situated close to the celestial equator and given its visual magnitude of 15.53, NGC 5555 is visible only through long exposure photography. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 4207 has the different designation NGC 5555 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amen) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=197.4838032%2037.7072285&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 18. [AT2026amfw](https://www.wis-tns.org/object/2026amfw) near NGC4981

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 85/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4981 as this object's host. The 0.17324° (10.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-21T13:15:22Z · 19 days · 19.11 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4981** · `NGC4981` |
| Catalog display name | NGC4981 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 11.4 · 2.7′ × 1.97′ |
| Distance | 23,200 kpc |
| Separation | 0.17324° · 10.39′ |
| Catalog description | NGC 4981 is a barred spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 2,002±23 km/s, which corresponds to a Hubble distance of 96.3 ± 6.8 Mly (29.54 ± 2.09 Mpc). However, 20 non-redshift measurements give a closer distance of 72.99 ± 2.10 Mly (22.380 ± 0.645 Mpc). It was discovered by German-British astronomer William Herschel on 17 April 1784. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amfw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=197.18563%20-6.9501823&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 19. [AT2026amtm](https://www.wis-tns.org/object/2026amtm) near IC240

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC240 as this object's host. The 0.24612° (14.77′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T08:46:22Z · 1 days · 19.26 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤0.25°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amtm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=39.8604367%2041.48988&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 20. [SN2026akqi](https://www.wis-tns.org/object/2026akqi) near IC 1863

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1863 as this object's host. The 1.79633° (107.78′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.049 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T06:24:04Z · 18 days · 19.49 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4781....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4781....1S/abstract) |
| Classification references | [2026TNSCR4884....1Z](https://ui.adsabs.harvard.edu/abs/2026TNSCR4884....1Z/abstract) |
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
| Separation | 1.79633° · 107.78′ |
| Catalog description | NGC 1278 is an elliptical galaxy located about 230 million light-years away in the constellation Perseus. NGC 1278 was discovered by astronomer Heinrich d'Arrest on February 14, 1863. It was then rediscovered by astronomer Guillaume Bigourdan on October 22, 1884, and later listed as IC 1907. NGC 1278 is a member of the Perseus Cluster and is a low-luminosity AGN (LLAGN). |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1863 has the different designation NGC 1278 as its display name.

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akqi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=44.8241157%207.3655212&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 21. [SN2026akrw](https://www.wis-tns.org/object/2026akrw) near NGC 1954

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 1954 as this object's host. The 1.30231° (78.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.041 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-25T00:06:02Z · 15 days · 18.92 L |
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

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akrw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=359.2998045%2016.585116&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 22. [SN2026algc](https://www.wis-tns.org/object/2026algc) near SN 1994I

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify SN 1994I as this object's host. The 1.58027° (94.82′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.085 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T08:22:05Z · 10 days · 18.93 cyan |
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

### 23. [AT2026alsp](https://www.wis-tns.org/object/2026alsp) near IC707

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC707 as this object's host. The 0.56338° (33.80′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T06:10:56Z · 6 days · 19.49 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4936....1R](https://ui.adsabs.harvard.edu/abs/2026TNSTR4936....1R/abstract) |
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
| Separation | 0.56338° · 33.80′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alsp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=174.038344%2021.3779971&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 24. [AT2026alzt](https://www.wis-tns.org/object/2026alzt) near NGC3091

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3091 as this object's host. The 0.90901° (54.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T15:20:51Z · 5 days · 19.3 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3091** · `NGC3091` |
| Catalog display name | NGC3091 |
| Type / constellation | Galaxy · Hydra |
| Catalog magnitude / angular size | 11 · 3.69′ × 2.18′ |
| Distance | — |
| Separation | 0.90901° · 54.54′ |
| Catalog description | A Hickson Compact Group is a collection of galaxies designated as published by Paul Hickson in 1982. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alzt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=150.7778088%20-19.0324874&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 25. [AT2026amgv](https://www.wis-tns.org/object/2026amgv) near NGC5746

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5746 as this object's host. The 0.75150° (45.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T13:27:58Z · 4 days · 18.72 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amgv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=221.0368353%201.1994048&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 26. [AT2026amha](https://www.wis-tns.org/object/2026amha) near IC 4417

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 4417 as this object's host. The 0.47554° (28.53′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T13:25:51Z · 4 days · 19.19 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 4417** · `IC 4417` |
| Catalog display name | NGC 932 |
| Type / constellation | Galaxy · Boo |
| Catalog magnitude / angular size | — · 1.11′ × 0.78′ |
| Distance | — |
| Separation | 0.47554° · 28.53′ |
| Catalog description | NGC 932 is a spiral galaxy in the constellation of Aries. Its velocity with respect to the cosmic microwave background is 3,837±17 km/s, which corresponds to a Hubble distance of 184.6 ± 12.9 Mly (56.59 ± 3.97 Mpc). It was discovered by German-British astronomer William Herschel on 29 November 1785. There has been a longstanding confusion between this galaxy and NGC 930, which is a nonexistent object. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 4417 has the different designation NGC 932 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amha) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=216.0202764%2017.4719635&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 27. [AT2026amiw](https://www.wis-tns.org/object/2026amiw) near NGC1313

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1313 as this object's host. The 0.60073° (36.04′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T02:15:55Z · 4 days · 19.04 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1313** · `NGC1313` |
| Catalog display name | NGC1313 |
| Type / constellation | Galaxy · Reticulum |
| Catalog magnitude / angular size | 9.5 · 11.07′ × 9.14′ |
| Distance | — |
| Separation | 0.60073° · 36.04′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amiw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=48.675115%20-66.9993083&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 28. [SN2026alsr](https://www.wis-tns.org/object/2026alsr) near NGC1146

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 78/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1146 as this object's host. The 1.00479° (60.29′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.032232 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-03T21:36:38Z · 7 days · 19.38 L |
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

**Why it ranked:** confirmed high-interest transient class; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alsr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=43.8415139%2045.5013837&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 29. [SN2026alst](https://www.wis-tns.org/object/2026alst) near Collinder 113 (CR113)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 78/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 113 (CR113) as this object's host. The 1.44635° (86.78′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.032 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T03:10:28Z · 6 days · 19.01 L |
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

**Why it ranked:** confirmed high-interest transient class; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alst) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=99.5386985%2027.8525242&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 30. [SN2026akit](https://www.wis-tns.org/object/2026akit) near IC1560

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 77/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1560 as this object's host. The 0.48583° (29.15′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.06 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T05:18:14Z · 22 days · 19.03 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4717....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4717....1T/abstract) |
| Classification references | [2026TNSCR4848....1F](https://ui.adsabs.harvard.edu/abs/2026TNSCR4848....1F/abstract) |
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
| Separation | 0.48583° · 29.15′ |
| Catalog description | extremely, excessively faint; = 164? |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akit) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=9.5745373%203.1296381&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 31. [AT2026alvd](https://www.wis-tns.org/object/2026alvd) near NGC737

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 75/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC737 as this object's host. The 0.21281° (12.77′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T17:40:54Z · 8 days · 18.66 w |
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

### 32. [AT2026alzk](https://www.wis-tns.org/object/2026alzk) near NGC7184

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7184 as this object's host. The 1.80807° (108.48′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T19:20:07Z · 5 days · 19.39 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.80807° · 108.48′ |
| Catalog description | NGC 7184 is a barred spiral galaxy located in the constellation Aquarius. It is located at a distance of circa 100 million light years from Earth, which, given its apparent dimensions, means that NGC 7184 is about 236,000 light years across. It was discovered by William Herschel on October 28, 1783. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alzk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=328.9987067%20-21.7431833&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 33. [AT2026amew](https://www.wis-tns.org/object/2026amew) near IC2073

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2073 as this object's host. The 1.80548° (108.33′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T02:07:22Z · 4 days · 19.07 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2073** · `IC2073` |
| Catalog display name | IC2073 |
| Type / constellation | Galaxy · Dorado |
| Catalog magnitude / angular size | 13.7 · 1.43′ × 0.58′ |
| Distance | — |
| Separation | 1.80548° · 108.33′ |
| Catalog description | very faint, very small in angular size, extremely, excessively extended 60deg , stellar, pointlike nucleus, or to a nucleus |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amew) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=65.19601%20-51.6104683&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 34. [AT2026amhu](https://www.wis-tns.org/object/2026amhu) near NGC1399

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1399 as this object's host. The 0.07355° (4.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T00:55:35Z · 3 days · 22.25 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.07355° · 4.41′ |
| Catalog description | NGC 1399 is a large elliptical galaxy in the Southern constellation Fornax, the central galaxy in the Fornax Cluster.   The galaxy is 66 million light-years away from Earth. With a diameter of approximately 365,000 light-years, it is one of the largest galaxies in the Fornax Cluster and considerably larger than the Milky Way. William Herschel discovered this galaxy on October 22, 1835. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amhu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.531256%20-35.441489&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 35. [AT2026amjt](https://www.wis-tns.org/object/2026amjt) near IC1386

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1386 as this object's host. The 1.06195° (63.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T01:55:09Z · 4 days · 19.38 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1386** · `IC1386` |
| Catalog display name | IC1386 |
| Type / constellation | Galaxy · Capricornus |
| Catalog magnitude / angular size | 13.1 · 0.97′ × 0.77′ |
| Distance | 120,000 kpc |
| Separation | 1.06195° · 63.72′ |
| Catalog description | faint, binuclear, or nebula double a single star |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amjt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=322.2997258%20-20.1382449&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 36. [AT2026amlj](https://www.wis-tns.org/object/2026amlj) near NGC 5631

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 5631 as this object's host. The 1.92042° (115.23′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T12:23:14Z · 3 days · 19.18 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 5631** · `NGC 5631` |
| Catalog display name | NGC 5631 |
| Type / constellation | Galaxy · UMa |
| Catalog magnitude / angular size | 11.56 · 1.95′ × 1.95′ |
| Distance | — |
| Separation | 1.92042° · 115.23′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amlj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=217.8992213%2058.3796313&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 37. [AT2026amlk](https://www.wis-tns.org/object/2026amlk) near IC 4297

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 4297 as this object's host. The 1.13162° (67.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T12:17:07Z · 3 days · 19.27 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 4297** · `IC 4297` |
| Catalog display name | NGC4273 |
| Type / constellation | Galaxy · Com |
| Catalog magnitude / angular size | — · 0.88′ × 0.4′ |
| Distance | — |
| Separation | 1.13162° · 67.90′ |
| Catalog description | NGC 4273 is a barred spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 2727 ± 24 km/s, which corresponds to a Hubble distance of 131.2 ± 9.3 Mly (40.23 ± 2.84 Mpc). However, 20 non-redshift measurements give a much closer distance of 94.72 ± 4.68 Mly (29.040 ± 1.435 Mpc). It was discovered by German-British astronomer William Herschel on 17 April 1786. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 4297 has the different designation NGC4273 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amlk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=204.6727229%2025.5838261&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 38. [AT2026amok](https://www.wis-tns.org/object/2026amok) near NGC3556

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3556 as this object's host. The 1.43901° (86.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T15:23:12Z · 3 days · 19.04 cyan |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amok) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=165.8388382%2056.5586517&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 39. [AT2026amtj](https://www.wis-tns.org/object/2026amtj) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 0.10256° (6.15′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:04:20Z · 1 days · 23.81 r |
| Latest public photometry | Not available in the staged feed |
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

### 40. [AT2026amvm](https://www.wis-tns.org/object/2026amvm) near NGC3705

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3705 as this object's host. The 1.97370° (118.42′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T11:51:48Z · 4 days · 19.42 i |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amvm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=173.3590325%207.4817872&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 41. [AT2026amwa](https://www.wis-tns.org/object/2026amwa) near IC5362

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5362 as this object's host. The 1.03656° (62.19′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T19:33:04Z · 1 days · 18.83 wide |
| Latest public photometry | Not available in the staged feed |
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

### 42. [AT2026amwr](https://www.wis-tns.org/object/2026amwr) near IC 659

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
| Discovery | 2026-12-10T11:33:22Z · 0 days · 19.49 g |
| Latest public photometry | Not available in the staged feed |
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

### 43. [AT2026alwf](https://www.wis-tns.org/object/2026alwf) near IC5252

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5252 as this object's host. The 0.58597° (35.16′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T00:46:35Z · 8 days · 19.08 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5252** · `IC5252` |
| Catalog display name | IC5252 |
| Type / constellation | Galaxy · Indus |
| Catalog magnitude / angular size | 13.8 · 1.34′ × 0.77′ |
| Distance | — |
| Separation | 0.58597° · 35.16′ |
| Catalog description | faint, small in angular size, round, considerably brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alwf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=341.130135%20-69.3927675&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 44. [AT2026amlf](https://www.wis-tns.org/object/2026amlf) near IC 943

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
| Discovery | 2026-11-27T13:20:27Z · 13 days · 18.8 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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

### 45. [AT2026alzl](https://www.wis-tns.org/object/2026alzl) near NGC7134

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 70/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7134 as this object's host. The 0.84637° (50.78′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T19:53:12Z · 5 days · 18.54 wide |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.84637° · 50.78′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alzl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=327.865035%20-12.892325&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 46. [AT2026amex](https://www.wis-tns.org/object/2026amex) near NGC1557

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 70/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1557 as this object's host. The 0.60080° (36.05′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T02:16:34Z · 4 days · 19.05 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1557** · `NGC1557` |
| Catalog display name | NGC1557 |
| Type / constellation | Open cluster · Hydrus |
| Catalog magnitude / angular size | — · 7.2′ × 7.2′ |
| Distance | — |
| Separation | 0.60080° · 36.05′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amex) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=62.2800625%20-69.9326538&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 47. [AT2026amwn](https://www.wis-tns.org/object/2026amwn) near NGC5242

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 70/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5242 as this object's host. The 0.28812° (17.29′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T13:26:49Z · 3 days · 19 r |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amwn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=204.2311106%202.4864927&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 48. [SN2026ajpf](https://www.wis-tns.org/object/2026ajpf) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 67/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.95803° (57.48′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.11 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-11T05:47:42Z · 29 days · 24.04 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4637....1M](https://ui.adsabs.harvard.edu/abs/2026TNSTR4637....1M/abstract) |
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
| Separation | 0.95803° · 57.48′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ajpf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=60.671205%20-47.921664&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 49. [AT2026alfu](https://www.wis-tns.org/object/2026alfu) near UGC 477

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify UGC 477 as this object's host. The 1.76941° (106.16′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T14:14:20Z · 10 days · 19.41 Clear |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4897....1X](https://ui.adsabs.harvard.edu/abs/2026TNSTR4897....1X/abstract) |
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
| Separation | 1.76941° · 106.16′ |
| Catalog description | UGC 477 is a low surface brightness (LSB) galaxy, located in the Pisces constellation. It is located over 110 million light years away. At around 100,000 light years across, it is similar in size to the Milky Way galaxy. The earliest known reference to this galaxy comes from part 2 of the Morphological Catalogue of Galaxies, published in 1964, where it is listed as MCG +03-03-002. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alfu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=21.579315%2012.6041915&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 50. [AT2026alhc](https://www.wis-tns.org/object/2026alhc) near NGC 2880

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2880 as this object's host. The 1.08717° (65.23′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T05:44:12Z · 9 days · 19.12 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4888....1R](https://ui.adsabs.harvard.edu/abs/2026TNSTR4888....1R/abstract) |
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

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alhc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=143.81873%2063.363245&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 51. [AT2026alid](https://www.wis-tns.org/object/2026alid) near IC5201

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5201 as this object's host. The 1.78956° (107.37′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T10:35:39Z · 9 days · 19.41 L |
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
| Subject | **IC5201** · `IC5201` |
| Catalog display name | IC5201 |
| Type / constellation | Galaxy · Grus |
| Catalog magnitude / angular size | 11.4 · 6.7′ × 2.86′ |
| Distance | — |
| Separation | 1.78956° · 107.37′ |
| Catalog description | IC 5201 is a barred spiral galaxy located in the constellation Grus. It is located at a distance of about 35 million light years from Earth, which, given its apparent dimensions, means that IC 5201 is about 90,000 light years across. It was discovered by Joseph Lunt in 1900. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alid) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=337.5499457%20-46.8506171&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 52. [AT2026alis](https://www.wis-tns.org/object/2026alis) near Atoms For Peace Galaxy

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Atoms For Peace Galaxy as this object's host. The 1.84458° (110.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T05:36:10Z · 11 days · 18.82 orange |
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
| Separation | 1.84458° · 110.67′ |
| Catalog description | NGC 7252 is a peculiar galaxy resulting from an interaction between two galaxies that started a billion years ago. It is located 220 million light years away in the constellation Aquarius. It is also called Atoms for Peace Galaxy, a nickname which comes from its loop-like structure, made of stars, that resembles a classic diagram of an electron orbiting an atomic nucleus. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alis) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=333.1757164%20-24.9651664&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 53. [AT2026alkz](https://www.wis-tns.org/object/2026alkz) near NGC1574

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1574 as this object's host. The 0.02819° (1.69′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T07:01:44Z · 9 days · 23.28 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4892....1R](https://ui.adsabs.harvard.edu/abs/2026TNSTR4892....1R/abstract) |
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

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alkz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=65.479044%20-56.94741&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 54. [AT2026alvm](https://www.wis-tns.org/object/2026alvm) near NGC2566

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2566 as this object's host. The 1.03346° (62.01′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T16:02:46Z · 11 days · 18.92 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2566** · `NGC2566` |
| Catalog display name | NGC2566 |
| Type / constellation | Galaxy · Puppis |
| Catalog magnitude / angular size | 10.8 · 3.98′ × 2.75′ |
| Distance | 8,770 kpc |
| Separation | 1.03346° · 62.01′ |
| Catalog description | NGC 2566 is a barred spiral galaxy in the constellation of Puppis. Its velocity with respect to the cosmic microwave background is 1898 ± 19 km/s, which corresponds to a Hubble distance of 91.3 ± 6.5 Mly (28.00 ± 1.98 Mpc). However, five non-redshift measurements give a much closer distance of 35.39 ± 8.42 Mly (10.852 ± 2.583 Mpc). It was discovered by German-British astronomer William Herschel on 6 March 1785. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alvm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=123.67614%20-25.987561&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 55. [AT2026alvp](https://www.wis-tns.org/object/2026alvp) near NGC1232

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1232 as this object's host. The 1.66674° (100.00′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T09:53:05Z · 9 days · 19.21 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1232** · `NGC1232` |
| Catalog display name | NGC1232 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 10.1 · 6.79′ × 5.77′ |
| Distance | — |
| Separation | 1.66674° · 100.00′ |
| Catalog description | NGC 1232, also known as the Eye of God Galaxy is an intermediate spiral galaxy about 50 million light-years away in the constellation Eridanus. It was discovered by German-British astronomer William Herschel on 20 October 1784. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alvp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=45.6858388%20-20.88634&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 56. [AT2026amel](https://www.wis-tns.org/object/2026amel) near IC 932

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 932 as this object's host. The 1.08045° (64.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-21T12:22:12Z · 19 days · 19.25 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 932** · `IC 932` |
| Catalog display name | NGC 932 |
| Type / constellation | Galaxy · UMa |
| Catalog magnitude / angular size | — · 0.47′ × 0.23′ |
| Distance | — |
| Separation | 1.08045° · 64.83′ |
| Catalog description | NGC 932 is a spiral galaxy in the constellation of Aries. Its velocity with respect to the cosmic microwave background is 3,837±17 km/s, which corresponds to a Hubble distance of 184.6 ± 12.9 Mly (56.59 ± 3.97 Mpc). It was discovered by German-British astronomer William Herschel on 29 November 1785. There has been a longstanding confusion between this galaxy and NGC 930, which is a nonexistent object. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 932 has the different designation NGC 932 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amel) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=207.5229377%2056.2835325&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 57. [AT2026ammg](https://www.wis-tns.org/object/2026ammg) near Lynds Bright Nebula 470 (LBN470)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 470 (LBN470) as this object's host. The 1.03451° (62.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T15:35:18Z · 5 days · 17.6 Other |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 470 (LBN470)** · `LBN470` |
| Catalog display name | Lynds Bright Nebula 470 (LBN470) |
| Type / constellation | HII · Pegasus |
| Catalog magnitude / angular size | — · 240′ × 120′ |
| Distance | — |
| Separation | 1.03451° · 62.07′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026ammg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=350.650542%2031.524972&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 58. [AT2026amsp](https://www.wis-tns.org/object/2026amsp) near Lynds Bright Nebula 908 (LBN908)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 908 (LBN908) as this object's host. The 1.92926° (115.76′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T15:41:43Z · 4 days · 18.4 Clear |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amsp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=90.468292%206.872194&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 59. [AT2026amfb](https://www.wis-tns.org/object/2026amfb) near IC 71

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 71 as this object's host. The 1.46454° (87.87′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-03T22:12:21Z · 7 days · 19.44 wide |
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
| Subject | **IC 71** · `IC 71` |
| Catalog display name | IC 2944 |
| Type / constellation | Star · Cet |
| Catalog magnitude / angular size | — · 75′ × 75′ |
| Distance | — |
| Separation | 1.46454° · 87.87′ |
| Catalog description | IC 2944, also known as the Running Chicken Nebula, the Lambda Centauri Nebula or the λ Centauri Nebula, is an open cluster with an associated emission nebula found in the constellation Centaurus, near the star λ Centauri. It features Bok globules, which are frequently a site of active star formation. However, no evidence for star formation has been found in any of the globules in IC 2944. Other designations for IC 2944 include RCW 62, G40 and G42. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 71 has the different designation IC 2944 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amfb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=16.7055249%20-7.2980712&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 60. [AT2026amkr](https://www.wis-tns.org/object/2026amkr) near Eskimo or Clown Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Eskimo or Clown Nebula as this object's host. The 1.95356° (117.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T10:07:01Z · 5 days · 19.09 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amkr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=111.3358961%2019.176814&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 61. [AT2026amll](https://www.wis-tns.org/object/2026amll) near IC4308

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4308 as this object's host. The 1.82212° (109.33′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T12:19:10Z · 3 days · 18.62 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC4308** · `IC4308` |
| Catalog display name | IC4308 |
| Type / constellation | Nebula · Canes Venatici |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.82212° · 109.33′ |
| Catalog description | faint, small in angular size, diffused, very little (adv.); long (adj.) brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amll) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=204.8498213%2030.9923809&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 62. [AT2026ampd](https://www.wis-tns.org/object/2026ampd) near IC2013

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2013 as this object's host. The 1.67137° (100.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T15:22:16Z · 5 days · 18.65 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5020....1P](https://ui.adsabs.harvard.edu/abs/2026TNSTR5020....1P/abstract) |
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
| Separation | 1.67137° · 100.28′ |
| Catalog description | considerably bright, considerably large, much / magnitude extended 170deg , considerably brighter middle, or in the middle, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ampd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.29214%20-18.7776583&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 63. [AT2026amsy](https://www.wis-tns.org/object/2026amsy) near IC2195

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2195 as this object's host. The 1.68077° (100.85′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T05:49:39Z · 2 days · 19.32 cyan |
| Latest public photometry | Not available in the staged feed |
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

### 64. [AT2026amty](https://www.wis-tns.org/object/2026amty) near IC2988

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2988 as this object's host. The 1.88516° (113.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T12:12:17Z · 3 days · 19.02 r |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amty) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=179.04126%203.29666&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 65. [AT2026amwc](https://www.wis-tns.org/object/2026amwc) near NGC4982

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4982 as this object's host. The 1.47431° (88.46′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T05:57:39Z · 0 days · 19.05 wide |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.47431° · 88.46′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amwc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=196.002818%20-11.489824&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 66. [AT2026alyo](https://www.wis-tns.org/object/2026alyo) near NGC3317

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 62/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3317 as this object's host. The 0.68837° (41.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T16:10:36Z · 11 days · 18.94 L |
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

### 67. [AT2026amft](https://www.wis-tns.org/object/2026amft) near Sharpless 130 (SH2-130)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 62/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Sharpless 130 (SH2-130) as this object's host. The 0.30871° (18.52′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T02:00:34Z · 4 days · 19.02 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026amft) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=310.3016862%2063.5122953&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 68. [AT2026amvh](https://www.wis-tns.org/object/2026amvh) near Barnard 2 (B2)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 62/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Barnard 2 (B2) as this object's host. The 0.28023° (16.81′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T16:10:50Z · 1 days · 19.25 Clear |
| Latest public photometry | Not available in the staged feed |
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

### 69. [SN2026akcy](https://www.wis-tns.org/object/2026akcy) near Caldwell 48 (C48)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Caldwell 48 (C48) as this object's host. The 1.31632° (78.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.05729 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T11:33:08Z · 22 days · 19.55 g |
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
| Subject | **Caldwell 48 (C48)** · `C48` |
| Catalog display name | Caldwell 48 (C48) |
| Type / constellation | Galaxy · Cancer |
| Catalog magnitude / angular size | 10.3 · 4.5′ × 3′ |
| Distance | 26,400 kpc |
| Separation | 1.31632° · 78.98′ |
| Catalog description | NGC 2775, also known as Caldwell 48, is a spiral galaxy in the constellation Cancer. It is 67 million light-years away from the Milky Way. It was discovered by German-British astronomer William Herschel on 19 December 1783. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akcy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=138.5117799%206.0988&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 70. [SN2026alfe](https://www.wis-tns.org/object/2026alfe) near IC127

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC127 as this object's host. The 1.54332° (92.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.067 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T10:37:55Z · 11 days · 19.92 L |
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
| Separation | 1.54332° · 92.60′ |
| Catalog description | faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, diffused, a single star 11.5 close |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alfe) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=21.3916374%20-8.1157192&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 71. [AT2026alwy](https://www.wis-tns.org/object/2026alwy) near IC 2250

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 2250 as this object's host. The 0.93034° (55.82′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T03:53:34Z · 6 days · 19.71 L |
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
| Subject | **IC 2250** · `IC 2250` |
| Catalog display name | IC 5201 |
| Type / constellation | Galaxy · Cnc |
| Catalog magnitude / angular size | — · 0.41′ × 0.31′ |
| Distance | 36.4 ly |
| Separation | 0.93034° · 55.82′ |
| Catalog description | IC 5201 is a barred spiral galaxy located in the constellation Grus. It is located at a distance of about 35 million light years from Earth, which, given its apparent dimensions, means that IC 5201 is about 90,000 light years across. It was discovered by Joseph Lunt in 1900. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 2250 has the different designation IC 5201 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alwy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=123.4952864%2022.9109842&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 72. [AT2026amdq](https://www.wis-tns.org/object/2026amdq) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.93463° (56.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T03:53:46Z · 4 days · 23.23 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.93463° · 56.08′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amdq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.699304%20-48.841613&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 73. [AT2026amdv](https://www.wis-tns.org/object/2026amdv) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.65966° (39.58′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T03:54:26Z · 4 days · 23.69 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.65966° · 39.58′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amdv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=62.4986769%20-48.5007929&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 74. [AT2026amed](https://www.wis-tns.org/object/2026amed) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.53096° (31.86′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T03:54:26Z · 4 days · 24.08 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.53096° · 31.86′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amed) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=62.0432961%20-48.4266425&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 75. [AT2026ameg](https://www.wis-tns.org/object/2026ameg) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.37502° (22.50′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T03:57:49Z · 4 days · 22.85 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.37502° · 22.50′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ameg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.6050016%20-48.0727277&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 76. [AT2026ameu](https://www.wis-tns.org/object/2026ameu) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.79453° (47.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T03:57:10Z · 4 days · 22.94 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.79453° · 47.67′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ameu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.4566486%20-48.6876277&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 77. [AT2026amfr](https://www.wis-tns.org/object/2026amfr) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 0.55155° (33.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T10:53:52Z · 4 days · 20.17 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.55155° · 33.09′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amfr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=181.1164948%2030.3314993&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 78. [AT2026amik](https://www.wis-tns.org/object/2026amik) near NGC1350

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1350 as this object's host. The 0.56802° (34.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T00:55:35Z · 3 days · 22.1 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.56802° · 34.08′ |
| Catalog description | NGC 1350 is a spiral galaxy located 87 million light years away in the southern constellation Fornax. It was discovered by Scottish astronomer James Dunlop on 24 November 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amik) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.516215%20-34.151593&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 79. [AT2026amil](https://www.wis-tns.org/object/2026amil) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 0.94057° (56.43′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T00:55:35Z · 3 days · 23.86 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.94057° · 56.43′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amil) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=51.450565%20-31.840908&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 80. [AT2026amin](https://www.wis-tns.org/object/2026amin) near NGC1596

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1596 as this object's host. The 0.61536° (36.92′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T00:55:35Z · 3 days · 23.49 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.61536° · 36.92′ |
| Catalog description | NGC 1596 is a lenticular galaxy in the constellation Dorado. The galaxy lies about 55 million light years away from Earth, which means, given its apparent dimensions, that NGC 1596 is approximately 55,000 light years across. It was discovered by John Herschel on December 5, 1834. It is a member of the Dorado Group. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amin) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=66.018133%20-54.687046&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 81. [AT2026amio](https://www.wis-tns.org/object/2026amio) near NGC1543

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1543 as this object's host. The 0.82755° (49.65′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T00:55:35Z · 3 days · 23.19 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1543** · `NGC1543` |
| Catalog display name | NGC1543 |
| Type / constellation | Galaxy · Reticulum |
| Catalog magnitude / angular size | 10.2 · 3.66′ × 0.86′ |
| Distance | — |
| Separation | 0.82755° · 49.65′ |
| Catalog description | NGC 1543 is a barred lenticular galaxy in the constellation Reticulum. The galaxy lies about 55 million light years away from Earth, which means, given its apparent dimensions, that NGC 1543 is approximately 100,000 light years across. It was discovered by James Dunlop on November 5, 1826. It is a member of the Dorado Group. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amio) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.729577%20-58.03985&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 82. [AT2026amip](https://www.wis-tns.org/object/2026amip) near NGC1543

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1543 as this object's host. The 0.82582° (49.55′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T00:55:35Z · 3 days · 22.4 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1543** · `NGC1543` |
| Catalog display name | NGC1543 |
| Type / constellation | Galaxy · Reticulum |
| Catalog magnitude / angular size | 10.2 · 3.66′ × 0.86′ |
| Distance | — |
| Separation | 0.82582° · 49.55′ |
| Catalog description | NGC 1543 is a barred lenticular galaxy in the constellation Reticulum. The galaxy lies about 55 million light years away from Earth, which means, given its apparent dimensions, that NGC 1543 is approximately 100,000 light years across. It was discovered by James Dunlop on November 5, 1826. It is a member of the Dorado Group. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amip) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.631968%20-57.74465&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 83. [AT2026amir](https://www.wis-tns.org/object/2026amir) near IC1525

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1525 as this object's host. The 0.52677° (31.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T03:50:18Z · 5 days · 20.01 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1525** · `IC1525` |
| Catalog display name | IC1525 |
| Type / constellation | Galaxy · Andromeda |
| Catalog magnitude / angular size | 13.2 · 1.79′ × 1.24′ |
| Distance | — |
| Separation | 0.52677° · 31.61′ |
| Catalog description | extremely, excessively faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amir) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=359.1183803%2046.662709&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 84. [AT2026amit](https://www.wis-tns.org/object/2026amit) near UGC 477

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify UGC 477 as this object's host. The 0.56520° (33.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T03:06:27Z · 3 days · 20.29 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.56520° · 33.91′ |
| Catalog description | UGC 477 is a low surface brightness (LSB) galaxy, located in the Pisces constellation. It is located over 110 million light years away. At around 100,000 light years across, it is similar in size to the Milky Way galaxy. The earliest known reference to this galaxy comes from part 2 of the Morphological Catalogue of Galaxies, published in 1964, where it is listed as MCG +03-03-002. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amit) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=22.8239916%2012.47709&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 85. [AT2026amkv](https://www.wis-tns.org/object/2026amkv) near IC 2973

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 2973 as this object's host. The 0.44774° (26.86′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T10:53:52Z · 4 days · 19.7 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.44774° · 26.86′ |
| Catalog description | NGC 623 is a large elliptical galaxy located in the Sculptor constellation at a distance of about 400 million light-years away from the Milky Way. It was discovered by British astronomer John Herschel on 30 November 1837. NGC 623 is a large elliptical galaxy located in the Sculptor constellation at a distance of about 400 million light-years away from the Milky Way. It was discovered by British astronomer John Herschel on 30 November 1837. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 2973 has the different designation NGC 623 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amkv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=178.6552255%2033.7831374&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 86. [AT2026amlc](https://www.wis-tns.org/object/2026amlc) near Fornax B

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Fornax B as this object's host. The 0.25364° (15.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T07:17:01Z · 3 days · 22.67 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.25364° · 15.22′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amlc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=50.939393%20-37.254394&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 87. [AT2026amld](https://www.wis-tns.org/object/2026amld) near NGC1533

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1533 as this object's host. The 0.35907° (21.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T07:17:01Z · 3 days · 23.53 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.35907° · 21.54′ |
| Catalog description | NGC 1533 is a barred lenticular galaxy with faint spiral structure in the constellation Dorado. The seventh-brightest member of the Dorado Group and 1° off the group's center, it is surrounded by a vast arc or ring of H I which is connected to IC 2038 and IC 2039. The ring orbits around 32 kpc from the center.[b] As is typical of lenticular galaxies, star formation is weak in NGC 1533. Using both the surface brightness fluctuation (SBF) and globular cluster luminosity function (GCLF) methods, its distance was estimated in 2007 to be 19.4 ± 1.1 Mpc and 18.6 ± 2.0 Mpc respectively. Averaging these together gives a distance of around 19 million parsecs or 62 million light-years from earth.[a] In 1970, a supernova was detected in NGC 1533. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amld) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=63.069633%20-56.239841&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 88. [AT2026amlh](https://www.wis-tns.org/object/2026amlh) near IC 4415

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 4415 as this object's host. The 0.89516° (53.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T13:25:51Z · 4 days · 19.56 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 4415** · `IC 4415` |
| Catalog display name | NGC 5555 |
| Type / constellation | Galaxy · Boo |
| Catalog magnitude / angular size | — · 0.62′ × 0.3′ |
| Distance | 538.83 ly |
| Separation | 0.89516° · 53.71′ |
| Catalog description | NGC 5555 is a spiral galaxy located in the constellation Virgo. Its velocity with respect to the cosmic microwave background is 11200 ± 20 km/s, which corresponds to a Hubble distance of 165.20 ± 11.57 Mpc. It was originally discovered in 1886 by the American astronomer, Ormond Stone. NGC 5555 is situated close to the celestial equator and given its visual magnitude of 15.53, NGC 5555 is visible only through long exposure photography. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 4415 has the different designation NGC 5555 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amlh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=215.8230628%2015.7883265&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 89. [AT2026ammj](https://www.wis-tns.org/object/2026ammj) near NGC3593

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3593 as this object's host. The 0.25773° (15.46′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T12:54:18Z · 4 days · 20.2 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3593** · `NGC3593` |
| Catalog display name | NGC3593 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | 10.9 · 4.69′ × 1.85′ |
| Distance | 9,075 kpc |
| Separation | 0.25773° · 15.46′ |
| Catalog description | NGC 3593 is a lenticular galaxy located in the constellation Leo. It has a morphological classification of SA(s)0/a, which indicates it is a lenticular galaxy of the pure spiral type. Despite this, it has a large amount of hydrogen, both in its molecular and atomic (H) form. It is a starburst galaxy, which means it is forming new stars at a high rate. This is occurring in a band of gas surrounding the central nucleus. There is a single arm, which spirals outward from this ring. It is frequently but not consistently identified as a member of the Leo Triplet group. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ammj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=168.4174545%2012.9324534&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 90. [AT2026ammu](https://www.wis-tns.org/object/2026ammu) near NGC1439

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1439 as this object's host. The 0.46018° (27.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T23:08:36Z · 3 days · 22.87 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1439** · `NGC1439` |
| Catalog display name | NGC1439 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 11.4 · 2.96′ × 2.83′ |
| Distance | 25,700 kpc |
| Separation | 0.46018° · 27.61′ |
| Catalog description | NGC 1439 is an elliptical galaxy located in constellation of Eridanus. Situated about 77 million light years away, it is a member of the Eridanus Cluster of galaxies, a cluster of about 200 galaxies. It was discovered by William Herschel on 9 December 1784. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ammu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=55.768761%20-21.700658&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 91. [AT2026ammv](https://www.wis-tns.org/object/2026ammv) near IC346

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC346 as this object's host. The 0.67125° (40.27′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T23:08:36Z · 3 days · 22.15 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.67125° · 40.27′ |
| Catalog description | extremely, excessively faint, preceding (westward) / pretty (adv., before F. B. L, S) large, extended 80deg , diffused |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ammv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=55.729522%20-18.876684&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 92. [AT2026amrn](https://www.wis-tns.org/object/2026amrn) near NGC2859

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2859 as this object's host. The 0.79073° (47.44′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T10:17:23Z · 5 days · 19.92 g |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amrn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=140.1167158%2034.4750879&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 93. [AT2026amrt](https://www.wis-tns.org/object/2026amrt) near IC 1749

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1749 as this object's host. The 0.84007° (50.40′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T03:13:42Z · 5 days · 20.29 r |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amrt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=29.7045542%206.2178082&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 94. [AT2026amry](https://www.wis-tns.org/object/2026amry) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.82619° (49.57′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:45:29Z · 1 days · 22.55 i |
| Latest public photometry | Not available in the staged feed |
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

### 95. [AT2026amsb](https://www.wis-tns.org/object/2026amsb) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.32513° (19.51′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:45:29Z · 1 days · 22.22 i |
| Latest public photometry | Not available in the staged feed |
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

### 96. [AT2026amsr](https://www.wis-tns.org/object/2026amsr) near IC 2445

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
| Discovery | 2026-12-09T03:24:35Z · 1 days · 19.52 wide |
| Latest public photometry | Not available in the staged feed |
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

### 97. [AT2026amtk](https://www.wis-tns.org/object/2026amtk) near NGC1532

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1532 as this object's host. The 0.53941° (32.36′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:04:20Z · 1 days · 22.17 g |
| Latest public photometry | Not available in the staged feed |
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

### 98. [AT2026amwk](https://www.wis-tns.org/object/2026amwk) near IC148

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC148 as this object's host. The 0.63292° (37.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T00:00:53Z · 1 days · 19.73 wide |
| Latest public photometry | Not available in the staged feed |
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

### 99. [AT2026amwm](https://www.wis-tns.org/object/2026amwm) near IC 3021

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 3021 as this object's host. The 0.45821° (27.49′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T12:51:35Z · 4 days · 20.14 r |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amwm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=182.399953%2013.5019463&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 100. [AT2026alel](https://www.wis-tns.org/object/2026alel) near NGC7826

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7826 as this object's host. The 1.02693° (61.62′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T09:58:14Z · 11 days · 19.2 L |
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
| Subject | **NGC7826** · `NGC7826` |
| Catalog display name | NGC7826 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · 12′ × 12′ |
| Distance | — |
| Separation | 1.02693° · 61.62′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alel) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=0.4563864%20-20.0676206&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 101. [AT2026alfx](https://www.wis-tns.org/object/2026alfx) near IC333

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC333 as this object's host. The 1.01369° (60.82′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:28:26Z · 9 days · 19.15 cyan |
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
| Subject | **IC333** · `IC333` |
| Catalog display name | IC333 |
| Type / constellation | Nebula · Eridanus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.01369° · 60.82′ |
| Catalog description | extremely, excessively faint, a single star 8.8 north following 4' |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alfx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.0185783%20-5.4643375&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 102. [AT2026alwc](https://www.wis-tns.org/object/2026alwc) near Collinder 86 (CR86)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 86 (CR86) as this object's host. The 1.37063° (82.24′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T02:00:41Z · 9 days · 19.23 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Collinder 86 (CR86)** · `CR86` |
| Catalog display name | Collinder 86 (CR86) |
| Type / constellation | Open cluster · Auriga |
| Catalog magnitude / angular size | 10.9 · 5.4′ × 5.4′ |
| Distance | 3.467 kpc |
| Separation | 1.37063° · 82.24′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alwc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=95.3500483%2040.5728767&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 103. [AT2026alwl](https://www.wis-tns.org/object/2026alwl) near Lynds Bright Nebula 556 (LBN556)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 556 (LBN556) as this object's host. The 1.92855° (115.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T20:16:21Z · 6 days · 19.45 L |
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
| Subject | **Lynds Bright Nebula 556 (LBN556)** · `LBN556` |
| Catalog display name | Lynds Bright Nebula 556 (LBN556) |
| Type / constellation | HII · Pisces |
| Catalog magnitude / angular size | — · 60′ × 10′ |
| Distance | — |
| Separation | 1.92855° · 115.71′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026alwl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=4.5254118%2018.1305099&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 104. [AT2026amci](https://www.wis-tns.org/object/2026amci) near NGC7613

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7613 as this object's host. The 0.07753° (4.65′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T12:17:16Z · 8 days · 22.63 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.07753° · 4.65′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤0.25°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amci) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=349.675083%200.163367&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 105. [AT2026amid](https://www.wis-tns.org/object/2026amid) near Messier 15 (M15)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Messier 15 (M15) as this object's host. The 1.66798° (100.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T02:12:57Z · 10 days · 18.96 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Messier 15 (M15)** · `M15` |
| Catalog display name | Messier 15 (M15) |
| Type / constellation | Globular cluster · Pegasus |
| Catalog magnitude / angular size | 6.2 · 12.3′ × 12.3′ |
| Distance | 10.302 kpc |
| Separation | 1.66798° · 100.08′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amid) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=321.9481924%2013.8085148&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 106. [AT2026amks](https://www.wis-tns.org/object/2026amks) near IC765

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC765 as this object's host. The 1.72648° (103.59′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T11:21:12Z · 13 days · 19.28 g |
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

### 107. [AT2026amsw](https://www.wis-tns.org/object/2026amsw) near Lynds Bright Nebula 254 (LBN254)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 254 (LBN254) as this object's host. The 1.04216° (62.53′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T05:32:34Z · 2 days · 18.73 cyan |
| Latest public photometry | Not available in the staged feed |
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

### 108. [AT2026alve](https://www.wis-tns.org/object/2026alve) near NGC2841

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2841 as this object's host. The 1.40223° (84.13′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T05:04:23Z · 6 days · 20.03 L |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.40223° · 84.13′ |
| Catalog description | NGC 2841 is an unbarred spiral galaxy in the northern circumpolar constellation of Ursa Major. It was discovered on 9 March, 1788 by German-born astronomer William Herschel. J. L. E. Dreyer, the author of the New General Catalogue, described it as, "very bright, large, very much extended 151°, very suddenly much brighter middle equal to 10th magnitude star". Initially thought to be about 30 million light-years distant, a 2001 Hubble Space Telescope survey of the galaxy's Cepheid variables determined its distance to be approximately 14.1 megaparsecs, or 46 million light-years. The optical size of the galaxy is 8.1′ × 3.5′. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alve) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=142.112669%2051.96019&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 109. [AT2026alvu](https://www.wis-tns.org/object/2026alvu) near IC2152

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2152 as this object's host. The 1.99878° (119.93′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T14:16:54Z · 6 days · 20.04 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.99878° · 119.93′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) bright, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, several bright stars (pl.) following (eastward) |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alvu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=89.161162%20-25.163801&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 110. [AT2026alyu](https://www.wis-tns.org/object/2026alyu) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.44369° (86.62′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T04:02:27Z · 5 days · 19.81 L |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alyu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=131.533985%2028.1184475&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 111. [AT2026alza](https://www.wis-tns.org/object/2026alza) near IC625

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC625 as this object's host. The 1.41563° (84.94′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T17:31:56Z · 5 days · 19.62 L |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alza) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=161.32798%20-22.66056&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 112. [AT2026alzo](https://www.wis-tns.org/object/2026alzo) near NGC3675

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3675 as this object's host. The 1.71223° (102.73′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T05:51:20Z · 6 days · 19.64 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.71223° · 102.73′ |
| Catalog description | NGC 3675 is a spiral galaxy located in the constellation Ursa Major. It is located at a distance of about 50 million light years from Earth, which, given its apparent dimensions, means that NGC 3675 is about 100,000 light years across. It was discovered by German-British astronomer William Herschel on 14 January 1788. NGC 3675 belongs to the Ursa Major Cluster, part of the Virgo Supercluster. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alzo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=171.002033%2045.255581&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 113. [AT2026amah](https://www.wis-tns.org/object/2026amah) near IC 1414

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1414 as this object's host. The 1.30960° (78.58′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T02:10:55Z · 4 days · 19.66 r |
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
| Subject | **IC 1414** · `IC 1414` |
| Catalog display name | IC 1953 |
| Type / constellation | Galaxy · Peg |
| Catalog magnitude / angular size | — · 0.47′ × 0.4′ |
| Distance | — |
| Separation | 1.30960° · 78.58′ |
| Catalog description | IC 1953 is a barred spiral galaxy situated in the constellation of Eridanus. Located about 83.4 million light years away, it is a member of the Eridanus Cluster of galaxies, a cluster of about 200 galaxies. It was discovered by DeLisle Stewart in 1899. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1414 has the different designation IC 1953 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amah) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=328.8738117%207.3137047&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 114. [AT2026amaj](https://www.wis-tns.org/object/2026amaj) near IC 739

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 739 as this object's host. The 1.73599° (104.16′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T06:08:58Z · 5 days · 19.93 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 739** · `IC 739` |
| Catalog display name | NGC 3951 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | — · 1.09′ × 0.76′ |
| Distance | — |
| Separation | 1.73599° · 104.16′ |
| Catalog description | NGC 3951 is a spiral galaxy located 300 million light-years away in the constellation Leo. It was discovered on April 10, 1785, by astronomer William Herschel. NGC 3951 is a member of a group of 5 galaxies known as [T2015] nest 100412 or the UGC 6846 Group, which is part of the Coma Supercluster. Other members of the group are UGC 6846, UGC 6855, IC 739, and 2MASX J11543515+2352505. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 739 has the different designation NGC 3951 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amaj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=176.1433501%2024.5729351&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 115. [AT2026amak](https://www.wis-tns.org/object/2026amak) near NGC3301

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3301 as this object's host. The 1.54059° (92.44′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-03T05:59:09Z · 7 days · 19.66 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3301** · `NGC3301` |
| Catalog display name | NGC3301 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | 11.4 · 3.63′ × 1.06′ |
| Distance | — |
| Separation | 1.54059° · 92.44′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amak) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=157.5594972%2022.6386746&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 116. [AT2026amam](https://www.wis-tns.org/object/2026amam) near NGC 3227

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 3227 as this object's host. The 1.17134° (70.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-03T04:53:43Z · 7 days · 19.74 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 3227** · `NGC 3227` |
| Catalog display name | NGC 3227 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | 11.72 · 3.98′ × 1.86′ |
| Distance | — |
| Separation | 1.17134° · 70.28′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amam) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=155.7746601%2018.6977421&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 117. [AT2026amds](https://www.wis-tns.org/object/2026amds) near NGC1398

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1398 as this object's host. The 1.42446° (85.47′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:22:22Z · 4 days · 23.81 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.42446° · 85.47′ |
| Catalog description | NGC 1398 is an isolated barred spiral galaxy exhibiting a double ring structure. It is located 65 million light years from the Earth, in the constellation of Fornax. The galaxy, with a diameter of approximately 292,000 light years, is bigger than the Milky Way. Over 100 billion stars are in the galaxy. The discovery credit for NGC 1398 is often given to Friedrich Winnecke of Karlsruhe, Germany, who observed it on 17 December 1868, while he was searching for comets. German astronomer Wilhelm Tempel had first observed it on 9 October 1861, but he did not publish his observation until 1882. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amds) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.8853792%20-27.5543802&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 118. [AT2026amdt](https://www.wis-tns.org/object/2026amdt) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.43139° (85.88′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T03:53:46Z · 4 days · 23.95 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.43139° · 85.88′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amdt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.655128%20-49.2978624&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 119. [AT2026amdw](https://www.wis-tns.org/object/2026amdw) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.44333° (86.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T03:53:46Z · 4 days · 22.95 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.44333° · 86.60′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amdw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.9528568%20-48.0235525&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 120. [AT2026amdx](https://www.wis-tns.org/object/2026amdx) near IC2035

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2035 as this object's host. The 1.65371° (99.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T03:57:49Z · 4 days · 22.48 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.65371° · 99.22′ |
| Catalog description | faint, very small in angular size, round |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amdx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=64.1889184%20-46.4811949&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 121. [AT2026amdz](https://www.wis-tns.org/object/2026amdz) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.86788° (112.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T03:53:46Z · 4 days · 23.51 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.86788° · 112.07′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amdz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.7589313%20-49.7949323&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 122. [AT2026ameb](https://www.wis-tns.org/object/2026ameb) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.83025° (109.81′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T03:53:46Z · 4 days · 23.22 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.83025° · 109.81′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ameb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.7093129%20-49.7751185&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 123. [AT2026amec](https://www.wis-tns.org/object/2026amec) near NGC1398

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1398 as this object's host. The 1.23804° (74.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:22:22Z · 4 days · 24.2 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.23804° · 74.28′ |
| Catalog description | NGC 1398 is an isolated barred spiral galaxy exhibiting a double ring structure. It is located 65 million light years from the Earth, in the constellation of Fornax. The galaxy, with a diameter of approximately 292,000 light years, is bigger than the Milky Way. Over 100 billion stars are in the galaxy. The discovery credit for NGC 1398 is often given to Friedrich Winnecke of Karlsruhe, Germany, who observed it on 17 December 1868, while he was searching for comets. German astronomer Wilhelm Tempel had first observed it on 9 October 1861, but he did not publish his observation until 1882. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amec) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.6325115%20-27.1092458&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 124. [AT2026amev](https://www.wis-tns.org/object/2026amev) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.55799° (93.48′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T03:57:10Z · 4 days · 22.69 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.55799° · 93.48′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amev) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=60.4701589%20-49.0192196&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 125. [AT2026amfo](https://www.wis-tns.org/object/2026amfo) near NGC3953

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3953 as this object's host. The 1.40605° (84.36′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T10:51:10Z · 4 days · 19.8 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.40605° · 84.36′ |
| Catalog description | NGC 3953 is a barred spiral galaxy located in the constellation Ursa Major. Its velocity with respect to the cosmic microwave background is 1,236±13 km/s, which corresponds to a Hubble distance of 59.4 ± 4.2 Mly (18.22 ± 1.29 Mpc). However, 33 non-redshift measurements give a closer mean distance of 54.10 ± 1.93 Mly (16.588 ± 0.592 Mpc). It was discovered by Pierre Méchain on 12 March 1781. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amfo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=176.184348%2052.1028541&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 126. [AT2026amfv](https://www.wis-tns.org/object/2026amfv) near IC983

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC983 as this object's host. The 1.62227° (97.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T13:25:51Z · 4 days · 19.73 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amfv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=212.6002225%2016.1135388&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 127. [AT2026amgl](https://www.wis-tns.org/object/2026amgl) near IC 1775

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1775 as this object's host. The 1.67782° (100.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T01:07:36Z · 6 days · 20.05 L |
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
| Subject | **IC 1775** · `IC 1775` |
| Catalog display name | NGC 809 |
| Type / constellation | Galaxy · Ari |
| Catalog magnitude / angular size | — · 0.75′ × 0.67′ |
| Distance | — |
| Separation | 1.67782° · 100.67′ |
| Catalog description | NGC 809 is a lenticular galaxy located in the constellation Cetus about 249 million light-years away from the Milky Way. The redshift of the galaxy is (z) 0.017 and it was first discovered by the American astronomer named Lewis Swift in November 1886. NGC 809 is a lenticular galaxy located in the constellation Cetus about 249 million light-years away from the Milky Way. The redshift of the galaxy is (z) 0.017 and it was first discovered by the American astronomer named Lewis Swift in November 1886. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1775 has the different designation NGC 809 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amgl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=30.4724797%2012.0472995&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 128. [AT2026amgz](https://www.wis-tns.org/object/2026amgz) near IC 5374

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 5374 as this object's host. The 1.06145° (63.69′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T03:47:33Z · 4 days · 19.82 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.06145° · 63.69′ |
| Catalog description | NGC 5374 is a barred spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 4,612±19 km/s, which corresponds to a Hubble distance of 221.9 ± 15.6 Mly (68.02 ± 4.77 Mpc). Additionally, seven non-redshift measurements give a similar mean distance of 224.16 ± 13.31 Mly (68.729 ± 4.081 Mpc). It was discovered by German-British astronomer William Herschel on 12 May 1793. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 5374 has the different designation NGC5374 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amgz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=359.9146119%203.4992899&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 129. [AT2026amhw](https://www.wis-tns.org/object/2026amhw) near Andromeda Galaxy

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Andromeda Galaxy as this object's host. The 1.37440° (82.46′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T03:46:52Z · 5 days · 19.84 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.37440° · 82.46′ |
| Catalog description | The Andromeda Galaxy is a barred spiral galaxy and is the nearest major galaxy to the Milky Way. It was originally named the Andromeda Nebula and is cataloged as Messier 31, M31, and NGC 224. Andromeda has a D25 isophotal diameter of about 46.56 kiloparsecs (152,000 light-years) and is approximately 765 kpc (2.5 million light-years) from Earth. The galaxy's name stems from the area of Earth's sky in which it appears, the constellation of Andromeda, which itself is named after the princess who was the wife of Perseus in Greek mythology. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amhw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=355.6474121%2031.8250111&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 130. [AT2026amii](https://www.wis-tns.org/object/2026amii) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 1.15532° (69.32′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T00:55:35Z · 3 days · 23.84 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.15532° · 69.32′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amii) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=50.776352%20-31.373937&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 131. [AT2026amij](https://www.wis-tns.org/object/2026amij) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 1.07045° (64.23′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T00:55:35Z · 3 days · 23.09 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.07045° · 64.23′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amij) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.198039%20-31.549896&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 132. [AT2026amiq](https://www.wis-tns.org/object/2026amiq) near IC 1568

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1568 as this object's host. The 1.33957° (80.37′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T04:26:55Z · 5 days · 19.95 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.33957° · 80.37′ |
| Catalog description | NGC 4378 is a spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 2,903±24 km/s, which corresponds to a Hubble distance of 139.7 ± 9.8 Mly (42.82 ± 3.02 Mpc). Also, six non-redshift measurements give a similar distance of 136.50 ± 16.23 Mly (41.850 ± 4.975 Mpc). It was discovered by German-British astronomer William Herschel on 2 February 1786. It is a member of the Virgo Cluster, listed as VCC 785. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1568 has the different designation NGC4378 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amiq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=8.8755875%206.0848368&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 133. [AT2026amiu](https://www.wis-tns.org/object/2026amiu) near IC 38

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 38 as this object's host. The 1.09408° (65.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T03:37:57Z · 5 days · 19.94 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.09408° · 65.64′ |
| Catalog description | IC 10 is an irregular galaxy in the constellation Cassiopeia. It was discovered by American astronomer Lewis Swift on 8 October 1887. In 1935 Nicholas Mayall became the first to suggest that the object is extragalactic. Edwin Hubble suspected it might belong to the Local Group of galaxies, but its status remained uncertain for decades. The radial velocity of IC 10 was measured in 1962, and it was found to be approaching the Milky Way at approximately 350 km/s, strengthening the evidence for its membership in the Local Group. Its membership in the group was finally confirmed in 1996 by direct measurements of its distance based on observations of Cepheids; most estimates place the galaxy 2–3 million light years from Earth, with some estimates ranging from 1.5–4.5 million light years. Despite its closeness, the galaxy is rather difficult to study because it lies near the plane of the Milky Way and is therefore  heavily obscured by interstellar matter. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 38 has the different designation IC 10 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amiu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=8.6205469%20-15.8582059&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 134. [AT2026amje](https://www.wis-tns.org/object/2026amje) near IC 478

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 478 as this object's host. The 1.23116° (73.87′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T14:14:15Z · 4 days · 19.52 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 478** · `IC 478` |
| Catalog display name | IC 5332 |
| Type / constellation | Galaxy · Gem |
| Catalog magnitude / angular size | — · 0.66′ × 0.48′ |
| Distance | — |
| Separation | 1.23116° · 73.87′ |
| Catalog description | IC 5332, also known as PGC 71775, is an intermediate spiral galaxy about 30 million light-years away in the constellation Sculptor. It was discovered by American astronomer Lewis Swift on 19 November 1897. IC 5332 is too faint to be visible to the naked eye, with an apparent magnitude of 10.72. Viewed from earth, it is nearly face on. It has a very small central bulge and open spiral arms accounting for its SABc classification. The galaxy lies in the direction of the galactic south pole. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 478 has the different designation IC 5332 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amje) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=117.8424167%2027.6099267&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 135. [AT2026amkc](https://www.wis-tns.org/object/2026amkc) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.98560° (119.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T10:59:08Z · 5 days · 20.08 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2207 / IC 2163** · `IC 2452` |
| Catalog display name | NGC 2207 / IC 2163 |
| Type / constellation | Galaxy · Cnc |
| Catalog magnitude / angular size | — · 0.68′ × 0.31′ |
| Distance | 81 ly |
| Separation | 1.98560° · 119.14′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amkc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=139.7503334%2021.6149894&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 136. [AT2026amkw](https://www.wis-tns.org/object/2026amkw) near NGC4062

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4062 as this object's host. The 1.58006° (94.80′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T10:53:52Z · 4 days · 19.78 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4062** · `NGC4062` |
| Catalog display name | NGC4062 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 11.2 · 4.14′ × 1.61′ |
| Distance | 14,550 kpc |
| Separation | 1.58006° · 94.80′ |
| Catalog description | NGC 4062 is a spiral galaxy in the constellation Ursa Major. The galaxy lies about 50 million light years away from Earth, which means, given its apparent dimensions, that NGC 4062 is approximately 50,000 light years across. It was discovered by William Herschel on March 20, 1787. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amkw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=181.1960205%2033.4682955&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 137. [AT2026amla](https://www.wis-tns.org/object/2026amla) near Fornax A

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Fornax A as this object's host. The 1.31881° (79.13′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T07:17:01Z · 3 days · 22 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.31881° · 79.13′ |
| Catalog description | NGC 1316 is a lenticular galaxy about 60 million light-years away in the constellation Fornax. It is a radio galaxy and at 1400 MHz the fourth-brightest radio source in the sky. It was discovered by Scottish astronomer James Dunlop on 2 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amla) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=50.612302%20-35.718675&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 138. [AT2026amlb](https://www.wis-tns.org/object/2026amlb) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 1.11749° (67.05′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T07:17:01Z · 3 days · 23.25 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.11749° · 67.05′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amlb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=50.889194%20-31.531807&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 139. [AT2026amle](https://www.wis-tns.org/object/2026amle) near NGC1400

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1400 as this object's host. The 1.07615° (64.57′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T07:17:01Z · 3 days · 22.72 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.07615° · 64.57′ |
| Catalog description | NGC 1400 is an elliptical galaxy in the constellation Eridanus. At a distance of 65 million light-years from Earth, it was discovered by John Herschel in 1786. It is a member of the NGC 1407 group, whose brightest member is NGC 1407. The NGC 1407 group is part of the Eridanus Cluster, a cluster of 200 galaxies. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amle) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.06629%20-19.445646&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 140. [AT2026ammp](https://www.wis-tns.org/object/2026ammp) near IC2226

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2226 as this object's host. The 1.82174° (109.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T10:09:44Z · 5 days · 20.07 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2226** · `IC2226` |
| Catalog display name | IC2226 |
| Type / constellation | Galaxy · Cancer |
| Catalog magnitude / angular size | 13.4 · 1.05′ × 0.78′ |
| Distance | — |
| Separation | 1.82174° · 109.30′ |
| Catalog description | faint, small in angular size |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ammp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=121.7481435%2010.7325698&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 141. [AT2026ammt](https://www.wis-tns.org/object/2026ammt) near IC 1962

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1962 as this object's host. The 1.28651° (77.19′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T23:08:36Z · 3 days · 22 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1962** · `IC 1962` |
| Catalog display name | NGC 568 |
| Type / constellation | Galaxy · Eri |
| Catalog magnitude / angular size | — · 2.25′ × 0.5′ |
| Distance | 266,000,000 ly |
| Separation | 1.28651° · 77.19′ |
| Catalog description | NGC 568, also commonly referred as IC 1709 is an unbarred lenticular galaxy in the constellation of Sculptor. The galaxy is 266 million light-years from Earth and was discovered by John Herschel on November 29, 1837, and Lewis Swift, an American astronomer who listed it and gave it the name IC 1709 on September 4, 1897. NGC 568, also commonly referred as IC 1709 is an unbarred lenticular galaxy in the constellation of Sculptor. The galaxy is 266 million light-years from Earth and was discovered by John Herschel on November 29, 1837, and Lewis Swift, an American astronomer who listed it and gave it the name IC 1709 on September 4, 1897. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1962 has the different designation NGC 568 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ammt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.829118%20-20.00957&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 142. [AT2026amrz](https://www.wis-tns.org/object/2026amrz) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.33753° (80.25′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:20:47Z · 1 days · 22.5 i |
| Latest public photometry | Not available in the staged feed |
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

### 143. [AT2026amsa](https://www.wis-tns.org/object/2026amsa) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.13980° (68.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:45:29Z · 1 days · 22.73 i |
| Latest public photometry | Not available in the staged feed |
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

### 144. [AT2026amsd](https://www.wis-tns.org/object/2026amsd) near NGC3166

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3166 as this object's host. The 1.86335° (111.80′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:49:12Z · 1 days · 22.92 i |
| Latest public photometry | Not available in the staged feed |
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

### 145. [AT2026amse](https://www.wis-tns.org/object/2026amse) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.15285° (69.17′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:45:29Z · 1 days · 21.32 i |
| Latest public photometry | Not available in the staged feed |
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

### 146. [AT2026amsg](https://www.wis-tns.org/object/2026amsg) near Fornax A

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Fornax A as this object's host. The 1.84500° (110.70′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:04:20Z · 1 days · 23.19 r |
| Latest public photometry | Not available in the staged feed |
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

### 147. [AT2026amst](https://www.wis-tns.org/object/2026amst) near NGC3189

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3189 as this object's host. The 1.17869° (70.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T03:59:36Z · 1 days · 19.89 wide |
| Latest public photometry | Not available in the staged feed |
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

### 148. [AT2026amtb](https://www.wis-tns.org/object/2026amtb) near NGC908

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC908 as this object's host. The 1.33743° (80.25′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T11:18:29Z · 5 days · 20.3 L |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amtb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.654148%20-22.567209&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 149. [AT2026amtr](https://www.wis-tns.org/object/2026amtr) near IC2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2163 as this object's host. The 1.20842° (72.51′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T16:58:27Z · 4 days · 20.31 L |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amtr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=94.646271%20-20.275233&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 150. [AT2026amtt](https://www.wis-tns.org/object/2026amtt) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.23742° (74.25′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T11:43:34Z · 1 days · 19.97 L |
| Latest public photometry | Not available in the staged feed |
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

### 151. [AT2026amtx](https://www.wis-tns.org/object/2026amtx) near IC1875

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1875 as this object's host. The 1.03841° (62.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T11:03:48Z · 1 days · 20.21 L |
| Latest public photometry | Not available in the staged feed |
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

### 152. [AT2026amwh](https://www.wis-tns.org/object/2026amwh) near NGC1427

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1427 as this object's host. The 1.16110° (69.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T07:02:07Z · 0 days · 22.42 g |
| Latest public photometry | Not available in the staged feed |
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

### 153. [AT2026alai](https://www.wis-tns.org/object/2026alai) near IC 1749

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1749 as this object's host. The 0.99437° (59.66′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T05:47:36Z · 12 days · 19.92 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4844....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4844....1S/abstract) |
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
| Separation | 0.99437° · 59.66′ |
| Catalog description | NGC 1701, also known as the Trekkie Galaxy, is a large unbarred spiral galaxy located in the constellation Caelum. Its speed relative to the cosmic microwave background is 5,836 ± 24 km/s, which corresponds to a Hubble distance of 86.1 ± 6.0 Mpc. It was discovered by the British astronomer John Herschel in 1834. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1749 has the different designation NGC 1701 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alai) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=29.8939778%207.2748787&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 154. [AT2026albb](https://www.wis-tns.org/object/2026albb) near IC 1738

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1738 as this object's host. The 0.29541° (17.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T10:53:06Z · 23 days · 19.73 L |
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
| Subject | **IC 1738** · `IC 1738` |
| Catalog display name | NGC 681 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 0.93′ × 0.69′ |
| Distance | 66,500,000 ly |
| Separation | 0.29541° · 17.72′ |
| Catalog description | NGC 681 is an intermediate spiral galaxy in the constellation of Cetus, located approximately 66.5 million light-years from Earth. NGC 681 is an intermediate spiral galaxy in the constellation of Cetus, located approximately 66.5 million light-years from Earth. NGC 681 is a member of the MCG -02-05-053 group (also known as LGG 33), which contains four galaxies, including NGC 701 and IC 1738. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1738 has the different designation NGC 681 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026albb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=28.0520758%20-9.9221958&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 155. [AT2026albl](https://www.wis-tns.org/object/2026albl) near NGC 157

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 157 as this object's host. The 0.84104° (50.46′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T10:45:57Z · 11 days · 19.87 L |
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
| Separation | 0.84104° · 50.46′ |
| Catalog description | Extended HIPASS source |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026albl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=8.5579857%20-7.5663941&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 156. [AT2026aldd](https://www.wis-tns.org/object/2026aldd) near NGC7741

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7741 as this object's host. The 0.51711° (31.03′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T19:38:49Z · 11 days · 19.7 L |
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
| Subject | **NGC7741** · `NGC7741` |
| Catalog display name | NGC7741 |
| Type / constellation | Galaxy · Pegasus |
| Catalog magnitude / angular size | 11.3 · 3.63′ × 2.38′ |
| Distance | — |
| Separation | 0.51711° · 31.03′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aldd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=356.0312035%2025.615717&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 157. [AT2026alez](https://www.wis-tns.org/object/2026alez) near NGC1512

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1512 as this object's host. The 0.57989° (34.79′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T12:14:27Z · 11 days · 19.92 L |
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
| Subject | **NGC1512** · `NGC1512` |
| Catalog display name | NGC1512 |
| Type / constellation | Galaxy · Horologium |
| Catalog magnitude / angular size | 10.4 · 8.43′ × 4.02′ |
| Distance | — |
| Separation | 0.57989° · 34.79′ |
| Catalog description | NGC 1512 is a barred spiral galaxy approximately 38 million light-years away from Earth in the constellation Horologium. It was discovered by Scottish astronomer James Dunlop on 29 October 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alez) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.15771%20-42.78454&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 158. [AT2026alfg](https://www.wis-tns.org/object/2026alfg) near IC 186 A

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 186 A as this object's host. The 0.86135° (51.68′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T11:13:44Z · 11 days · 19.78 L |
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
| Subject | **IC 186 A** · `IC 186 A` |
| Catalog display name | NGC 5746 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 1.21′ × 0.76′ |
| Distance | 99 ly |
| Separation | 0.86135° · 51.68′ |
| Catalog description | NGC 5746 is a barred spiral galaxy located in the eastern part of the constellation of Virgo. It was discovered on 24 February 1786 by German-British astronomer William Herschel. It is the lead member of the NGC 5746 Group of galaxies, itself one of the Virgo III Groups strung out to the east of the Virgo Supercluster of galaxies. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 186 A has the different designation NGC 5746 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alfg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=30.5696033%20-0.83072&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 159. [AT2026alkq](https://www.wis-tns.org/object/2026alkq) near NGC1187

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1187 as this object's host. The 0.89452° (53.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T11:18:29Z · 11 days · 20.03 L |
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

### 160. [AT2026almo](https://www.wis-tns.org/object/2026almo) near IC346

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC346 as this object's host. The 0.75811° (45.49′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T08:45:49Z · 10 days · 21.24 w |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.75811° · 45.49′ |
| Catalog description | extremely, excessively faint, preceding (westward) / pretty (adv., before F. B. L, S) large, extended 80deg , diffused |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026almo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=55.5120472%20-17.5125677&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 161. [AT2026altm](https://www.wis-tns.org/object/2026altm) near IC 1776

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1776 as this object's host. The 0.61377° (36.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T17:25:26Z · 13 days · 22.16 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.61377° · 36.83′ |
| Catalog description | IC 2574, also known as Coddington's Nebula, is a dwarf spiral galaxy discovered by American astronomer Edwin Foster Coddington in 1898. Located in Ursa Major, a constellation in the northern sky, it is an outlying member of the M81 Group. It is believed that 90% of its mass is in the form of dark matter. IC 2574 does not show evidence of interaction with other galaxies. It is currently forming stars; a UV analysis showed clumps of star formation 85 to 500 light-years in size. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1776 has the different designation IC 2574 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026altm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=30.846125%205.706006&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 162. [AT2026alto](https://www.wis-tns.org/object/2026alto) near IC 1746

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1746 as this object's host. The 0.34783° (20.87′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T16:53:45Z · 12 days · 22.25 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.34783° · 20.87′ |
| Catalog description | NGC 502, also occasionally referred to as PGC 5034 or UGC 922, is a lenticular galaxy in the constellation Pisces. It is located approximately 113 million light-years from the Solar System and was discovered on 25 September 1862 by German astronomer Heinrich Louis d'Arrest. When the Morphological Catalogue of Galaxies was published between 1962 and 1974, the identifications of NGC 502 and NGC 505 were reversed. In reality, NGC 502 is equal to MGC +01-04-041 and not MCG +01-04-043 as noted in the catalogue. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1746 has the different designation NGC 502 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alto) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=28.917708%204.950819&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 163. [AT2026altp](https://www.wis-tns.org/object/2026altp) near IC 186 A

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 186 A as this object's host. The 0.41831° (25.10′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T16:59:31Z · 12 days · 21.95 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.41831° · 25.10′ |
| Catalog description | NGC 5746 is a barred spiral galaxy located in the eastern part of the constellation of Virgo. It was discovered on 24 February 1786 by German-British astronomer William Herschel. It is the lead member of the NGC 5746 Group of galaxies, itself one of the Virgo III Groups strung out to the east of the Virgo Supercluster of galaxies. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 186 A has the different designation NGC 5746 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026altp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=30.363417%20-1.227839&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 164. [AT2026alud](https://www.wis-tns.org/object/2026alud) near IC 180

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 180 as this object's host. The 0.59640° (35.78′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-14T19:09:07Z · 26 days · 21.47 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 180** · `IC 180` |
| Catalog display name | NGC664 |
| Type / constellation | Galaxy · Ari |
| Catalog magnitude / angular size | — · 0.83′ × 0.34′ |
| Distance | — |
| Separation | 0.59640° · 35.78′ |
| Catalog description | NGC 664 is a spiral galaxy in the constellation of Pisces. Its velocity with respect to the cosmic microwave background is 5137 ± 21 km/s, which corresponds to a Hubble distance of 247.1 ± 17.3 Mly (75.77 ± 5.31 Mpc). In addition, six non redshift measurements give a closer distance of 218.91 ± 3.66 Mly (67.117 ± 1.123 Mpc). It was discovered by British astronomer John Herschel on 24 September 1830. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 180 has the different designation NGC664 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alud) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=29.562333%2023.164956&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 165. [AT2026alut](https://www.wis-tns.org/object/2026alut) near IC598

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC598 as this object's host. The 0.65615° (39.37′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T19:14:52Z · 12 days · 20.84 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.65615° · 39.37′ |
| Catalog description | very faint, very small in angular size, round, brighter middle, or in the middle, almost stellar, pointlike |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alut) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=152.353333%2043.369872&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 166. [AT2026alvn](https://www.wis-tns.org/object/2026alvn) near NGC797

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC797 as this object's host. The 0.82636° (49.58′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T06:28:35Z · 23 days · 19.87 L |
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

### 167. [AT2026amac](https://www.wis-tns.org/object/2026amac) near IC 197

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 197 as this object's host. The 0.73585° (44.15′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T07:29:11Z · 11 days · 20.26 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.73585° · 44.15′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 197 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amac) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=31.0950639%202.0547562&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 168. [AT2026amcb](https://www.wis-tns.org/object/2026amcb) near IC 5374

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 5374 as this object's host. The 0.94957° (56.97′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T12:24:28Z · 13 days · 23.06 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.94957° · 56.97′ |
| Catalog description | NGC 5374 is a barred spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 4,612±19 km/s, which corresponds to a Hubble distance of 221.9 ± 15.6 Mly (68.02 ± 4.77 Mpc). Additionally, seven non-redshift measurements give a similar mean distance of 224.16 ± 13.31 Mly (68.729 ± 4.081 Mpc). It was discovered by German-British astronomer William Herschel on 12 May 1793. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 5374 has the different designation NGC5374 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amcb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=1.157%204.843819&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 169. [AT2026amcc](https://www.wis-tns.org/object/2026amcc) near IC 3

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 3 as this object's host. The 0.84962° (50.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T12:30:14Z · 13 days · 22.62 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.84962° · 50.98′ |
| Catalog description | IC 342 is an intermediate spiral galaxy in the constellation Camelopardalis, located relatively close to the Milky Way. Despite its size and actual brightness, its location behind dusty areas near the galactic equator makes it difficult to observe, leading to the nickname "The Hidden Galaxy", though it can readily be detected even with binoculars. If the galaxy were not obscured, it would be visible by naked eye. The dust makes it difficult to determine its precise distance; modern estimates range from about 7 million light-years (Mly) to about 11 Mly. The galaxy was discovered by William Frederick Denning in 1892. It is one of the brightest in the IC 342/Maffei Group, one of the closest galaxy groups to the Local Group. Edwin Hubble first thought it to be in the Local Group, but it was later determined not to be a member. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 3 has the different designation IC 342 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amcc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=3.830917%200.146967&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 170. [AT2026amcj](https://www.wis-tns.org/object/2026amcj) near IC 5374

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 5374 as this object's host. The 0.40353° (24.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T12:28:48Z · 8 days · 22.75 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.40353° · 24.21′ |
| Catalog description | NGC 5374 is a barred spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 4,612±19 km/s, which corresponds to a Hubble distance of 221.9 ± 15.6 Mly (68.02 ± 4.77 Mpc). Additionally, seven non-redshift measurements give a similar mean distance of 224.16 ± 13.31 Mly (68.729 ± 4.081 Mpc). It was discovered by German-British astronomer William Herschel on 12 May 1793. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 5374 has the different designation NGC5374 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amcj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=359.892958%204.350531&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 171. [AT2026amcn](https://www.wis-tns.org/object/2026amcn) near IC 1639

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1639 as this object's host. The 0.74074° (44.44′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T15:00:00Z · 8 days · 22.36 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.74074° · 44.44′ |
| Catalog description | NGC 5042 is an intermediate spiral galaxy in the constellation of Hydra. Its velocity with respect to the cosmic microwave background for is 1,697±22 km/s, which corresponds to a Hubble distance of 81.6 ± 5.8 Mly (25.03 ± 1.78 Mpc). However, 15 non redshift measurements give a much closer distance of 47.88 ± 2.37 Mly (14.680 ± 0.726 Mpc). It was discovered by British astronomer John Herschel on 25 March 1836. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1639 has the different designation NGC5042 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amcn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=17.373%20-0.192428&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 172. [AT2026amda](https://www.wis-tns.org/object/2026amda) near IC200

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC200 as this object's host. The 0.67648° (40.59′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-11T19:35:02Z · 29 days · 22.25 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC200** · `IC200` |
| Catalog display name | IC200 |
| Type / constellation | Galaxy · Triangulum |
| Catalog magnitude / angular size | 12.8 · 1.38′ × 1.06′ |
| Distance | 68,400 kpc |
| Separation | 0.67648° · 40.59′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) bright, preceding (westward) / pretty (adv., before F. B. L, S) large, round, brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amda) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=32.015958%2031.552569&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 173. [AT2026amdl](https://www.wis-tns.org/object/2026amdl) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 0.95232° (57.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T22:10:33Z · 9 days · 21.38 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2207 / IC 2163** · `IC 2239` |
| Catalog display name | NGC 2207 / IC 2163 |
| Type / constellation | Galaxy · Cnc |
| Catalog magnitude / angular size | — · 0.84′ × 0.71′ |
| Distance | 81 ly |
| Separation | 0.95232° · 57.14′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amdl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=122.928708%2023.088875&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 174. [AT2026amgf](https://www.wis-tns.org/object/2026amgf) near IC 186 A

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 186 A as this object's host. The 0.71193° (42.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T11:32:18Z · 10 days · 20.35 L |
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
| Subject | **IC 186 A** · `IC 186 A` |
| Catalog display name | NGC 5746 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 1.21′ × 0.76′ |
| Distance | 99 ly |
| Separation | 0.71193° · 42.72′ |
| Catalog description | NGC 5746 is a barred spiral galaxy located in the eastern part of the constellation of Virgo. It was discovered on 24 February 1786 by German-British astronomer William Herschel. It is the lead member of the NGC 5746 Group of galaxies, itself one of the Virgo III Groups strung out to the east of the Virgo Supercluster of galaxies. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 186 A has the different designation NGC 5746 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amgf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=30.7855201%20-1.3599768&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 175. [AT2026amgh](https://www.wis-tns.org/object/2026amgh) near IC2586

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2586 as this object's host. The 0.79524° (47.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T17:18:30Z · 22 days · 19.8 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2586** · `IC2586` |
| Catalog display name | IC2586 |
| Type / constellation | Galaxy · Hydra |
| Catalog magnitude / angular size | 12.5 · 1.53′ × 1.19′ |
| Distance | 85,100 kpc |
| Separation | 0.79524° · 47.71′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) faint, very small in angular size, round, 4 stars (pl.) near south preceding |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amgh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=157.51983%20-27.949606&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 176. [AT2026amhz](https://www.wis-tns.org/object/2026amhz) near NGC7585

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7585 as this object's host. The 0.59746° (35.85′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-23T03:36:12Z · 17 days · 19.88 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7585** · `NGC7585` |
| Catalog display name | NGC7585 |
| Type / constellation | Galaxy · Aquarius |
| Catalog magnitude / angular size | 11.4 · 2.55′ × 1.92′ |
| Distance | — |
| Separation | 0.59746° · 35.85′ |
| Catalog description | NGC 7585 is a lenticular galaxy with a peculiar shape resulting from an interaction between two galaxies. It is located 145 million light years away in the constellation Aquarius which, given its apparent dimensions, means that NGC 7585 is about 100,000 light years across. It was discovered by William Herschel on September 20, 1784. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amhz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=348.94824%20-4.8739931&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 177. [AT2026amjj](https://www.wis-tns.org/object/2026amjj) near IC 369

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 369 as this object's host. The 0.88694° (53.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T08:00:04Z · 12 days · 20.05 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 369** · `IC 369` |
| Catalog display name | IC 1101 |
| Type / constellation | Galaxy · Eri |
| Catalog magnitude / angular size | — · 0.76′ × 0.76′ |
| Distance | — |
| Separation | 0.88694° · 53.22′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 369 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amjj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=65.0220357%20-12.110034&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 178. [AT2026ammk](https://www.wis-tns.org/object/2026ammk) near IC3721

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC3721 as this object's host. The 0.28678° (17.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T13:12:31Z · 13 days · 20.11 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC3721** · `IC3721` |
| Catalog display name | IC3721 |
| Type / constellation | Galaxy · Coma Berenices |
| Catalog magnitude / angular size | 13.7 · 0.96′ × 0.37′ |
| Distance | — |
| Separation | 0.28678° · 17.21′ |
| Catalog description | brighter middle, or in the middle, mag 13.5 |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ammk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=190.9744164%2018.4642516&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 179. [AT2026alsq](https://www.wis-tns.org/object/2026alsq) near IC2964

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2964 as this object's host. The 0.99621° (59.77′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T05:56:41Z · 6 days · 19.59 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4936....1R](https://ui.adsabs.harvard.edu/abs/2026TNSTR4936....1R/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2964** · `IC2964` |
| Catalog display name | IC2964 |
| Type / constellation | Nebula · Leo |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.99621° · 59.77′ |
| Catalog description | most extremely faint, extremely, excessively faint a single star 3s following (eastward), 3'suddenly (abruptly) / south |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alsq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=176.5387018%2012.7640464&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 180. [AT2026ames](https://www.wis-tns.org/object/2026ames) near Owl Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Owl Nebula as this object's host. The 0.57651° (34.59′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T10:48:05Z · 5 days · 19.98 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Owl Nebula** · `M97` |
| Catalog display name | Owl Nebula |
| Type / constellation | Planetary nebula · Ursa Major |
| Catalog magnitude / angular size | 9.9 · 3.4′ × 3.3′ |
| Distance | 0.797 kpc |
| Separation | 0.57651° · 34.59′ |
| Catalog description | The Owl Nebula is a planetary nebula approximately 2,030 light years away in the constellation Ursa Major. Estimated to be about 8,000 years old, it is approximately circular in cross-section with a faint internal structure. It was formed from the outflow of material from the stellar wind of the central star as it evolved along the asymptotic giant branch. The nebula is arranged in three concentric shells, with the outermost shell being about 20–30% larger than the inner shell. The owl-like appearance of the nebula is the result of an inner shell that is not circularly symmetric, but instead forms a barrel-like structure aligned at an angle of 45° to the line of sight. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ames) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=169.1194777%2054.4934387&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 181. [AT2026amfz](https://www.wis-tns.org/object/2026amfz) near NGC2973

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2973 as this object's host. The 0.65713° (39.43′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T16:56:06Z · 4 days · 20.13 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 0.65713° · 39.43′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amfz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=145.593136%20-30.682106&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 182. [AT2026amga](https://www.wis-tns.org/object/2026amga) near Ghost of Jupiter

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Ghost of Jupiter as this object's host. The 0.72955° (43.77′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T16:30:44Z · 5 days · 20.02 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 0.72955° · 43.77′ |
| Catalog description | NGC 3242 is a planetary nebula located in the constellation Hydra. NGC 3242 (also known as the Ghost of Jupiter, Eye Nebula or Caldwell 59) is a planetary nebula located  in the constellation Hydra. William Herschel discovered the nebula on February 7, 1785, and catalogued it as H IV.27. John Herschel observed it from the Cape of Good Hope, South Africa, in the 1830s, and numbered it as h 3248, and included it in the 1864 General Catalogue as GC 2102; this became NGC 3242 in J. L. E. Dreyer's New General Catalogue of 1888. This planetary nebula is most frequently called the Ghost of Jupiter, or Jupiter's Ghost due to its similar shape to the planet, but it is also sometimes referred to as the Eye Nebula. The nebula measures around two light years long from end to end, and contains a central white dwarf with an apparent magnitude of 11. The inner layers of the nebula were formed some 1,500 years ago. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amga) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=156.008296%20-19.357868&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 183. [AT2026amgb](https://www.wis-tns.org/object/2026amgb) near IC543

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC543 as this object's host. The 0.88644° (53.19′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-03T06:02:26Z · 7 days · 20.12 L |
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
| Subject | **IC543** · `IC543` |
| Catalog display name | IC543 |
| Type / constellation | Nebula · Hydra |
| Catalog magnitude / angular size | — · 1.2′ × 1.2′ |
| Distance | — |
| Separation | 0.88644° · 53.19′ |
| Catalog description | very faint, preceding (westward) / pretty (adv., before F. B. L, S) large, extended, diffused |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amgb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=143.5668%20-14.30693&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 184. [AT2026amsu](https://www.wis-tns.org/object/2026amsu) near Intergalactic Wanderer

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Intergalactic Wanderer as this object's host. The 0.92040° (55.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T02:27:17Z · 1 days · 19.6 wide |
| Latest public photometry | Not available in the staged feed |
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

### 185. [AT2026alko](https://www.wis-tns.org/object/2026alko) near Lynds Bright Nebula 957 (LBN957)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 47/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 957 (LBN957) as this object's host. The 0.20719° (12.43′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T12:55:07Z · 11 days · 19.97 L |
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
| Subject | **Lynds Bright Nebula 957 (LBN957)** · `LBN957` |
| Catalog display name | Lynds Bright Nebula 957 (LBN957) |
| Type / constellation | HII · Orion |
| Catalog magnitude / angular size | — · 8′ × 8′ |
| Distance | — |
| Separation | 0.20719° · 12.43′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤0.25°.

[TNS object](https://www.wis-tns.org/object/2026alko) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=80.4580668%20-5.4448732&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 186. [AT2026alxi](https://www.wis-tns.org/object/2026alxi) near Lynds Bright Nebula 112 (LBN112)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 47/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 112 (LBN112) as this object's host. The 1.77262° (106.36′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T19:24:43Z · 9 days · 19.33 wide |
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
| Subject | **Lynds Bright Nebula 112 (LBN112)** · `LBN112` |
| Catalog display name | Lynds Bright Nebula 112 (LBN112) |
| Type / constellation | HII · Aquarius |
| Catalog magnitude / angular size | — · 30′ × 18′ |
| Distance | — |
| Separation | 1.77262° · 106.36′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026alxi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=310.9142046%20-3.959577&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 187. [AT2026alki](https://www.wis-tns.org/object/2026alki) near IC213

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC213 as this object's host. The 1.63388° (98.03′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T06:37:36Z · 11 days · 20.87 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4890....1C](https://ui.adsabs.harvard.edu/abs/2026TNSTR4890....1C/abstract) |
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

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alki) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.216459%2016.3523329&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 188. [AT2026allr](https://www.wis-tns.org/object/2026allr) near NGC772

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC772 as this object's host. The 1.18481° (71.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T21:30:36Z · 11 days · 19.69 L |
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

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026allr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=30.693468%2018.1516032&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 189. [AT2026alsl](https://www.wis-tns.org/object/2026alsl) near NGC7741

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7741 as this object's host. The 1.10874° (66.52′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T19:38:49Z · 11 days · 20.22 L |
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

### 190. [AT2026alsv](https://www.wis-tns.org/object/2026alsv) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.61043° (96.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T14:25:26Z · 13 days · 22 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2207 / IC 2163** · `IC 214` |
| Catalog display name | NGC 2207 / IC 2163 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 0.58′ × 0.45′ |
| Distance | 81 ly |
| Separation | 1.61043° · 96.63′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alsv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=33.226%203.590336&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 191. [AT2026alsw](https://www.wis-tns.org/object/2026alsw) near Darth Vader's Galaxy

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Darth Vader's Galaxy as this object's host. The 1.71087° (102.65′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T17:32:38Z · 13 days · 21.71 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.71087° · 102.65′ |
| Catalog description | NGC 936 is a barred lenticular galaxy in the constellation Cetus. It is at a distance of about 60 million light-years away from Earth. Its nucleus and prominent bar have high surface brightness. Because of the shape of the prominent bar, the nucleus and the ring of stars at the end of the barrel, the galaxy has been compared with the shape of a TIE fighter, from the Star Wars universe, and thus NGC 936 has been named Darth Vader's Galaxy or Darth Vader's Starfighter. By measuring the radial velocity of the disc, Kormendy found in 1986 that the disc is stable, which is the reason why it is so smooth. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alsw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.5285%20-0.138969&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 192. [AT2026alta](https://www.wis-tns.org/object/2026alta) near IC 632

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 632 as this object's host. The 1.94092° (116.46′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-23T22:16:19Z · 17 days · 20.83 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.94092° · 116.46′ |
| Catalog description | NGC 5334 is a face-on barred spiral galaxy in the constellation Virgo. Its velocity with respect to the cosmic microwave background is 1668 ± 20 km/s, which corresponds to a Hubble distance of 80.2 ± 5.7 Mly (24.60 ± 1.75 Mpc). However, five non-redshift measurements give a distance of 108.68 ± 7.45 Mly (33.320 ± 2.283 Mpc). It was discovered by German-British astronomer William Herschel on 15 April 1787. It was also observed by American astronomer Lewis Swift on 20 April 1897 and listed in the Index Catalogue as IC 4338. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 632 has the different designation NGC 5334 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alta) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=161.735042%20-0.269717&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 193. [AT2026altb](https://www.wis-tns.org/object/2026altb) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.63257° (97.95′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T17:28:19Z · 13 days · 22.13 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2207 / IC 2163** · `IC 214` |
| Catalog display name | NGC 2207 / IC 2163 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 0.58′ × 0.45′ |
| Distance | 81 ly |
| Separation | 1.63257° · 97.95′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026altb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=33.867583%203.577183&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 194. [AT2026altc](https://www.wis-tns.org/object/2026altc) near IC 3

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 3 as this object's host. The 1.86404° (111.84′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-11T15:11:31Z · 29 days · 22.68 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.86404° · 111.84′ |
| Catalog description | IC 342 is an intermediate spiral galaxy in the constellation Camelopardalis, located relatively close to the Milky Way. Despite its size and actual brightness, its location behind dusty areas near the galactic equator makes it difficult to observe, leading to the nickname "The Hidden Galaxy", though it can readily be detected even with binoculars. If the galaxy were not obscured, it would be visible by naked eye. The dust makes it difficult to determine its precise distance; modern estimates range from about 7 million light-years (Mly) to about 11 Mly. The galaxy was discovered by William Frederick Denning in 1892. It is one of the brightest in the IC 342/Maffei Group, one of the closest galaxy groups to the Local Group. Edwin Hubble first thought it to be in the Local Group, but it was later determined not to be a member. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 3 has the different designation IC 342 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026altc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=3.136708%202.275392&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 195. [AT2026alte](https://www.wis-tns.org/object/2026alte) near IC 1757

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1757 as this object's host. The 1.54748° (92.85′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-17T14:25:26Z · 23 days · 21.56 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1757** · `IC 1757` |
| Catalog display name | IC 5152 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 0.4′ × 0.24′ |
| Distance | 5.87 ly |
| Separation | 1.54748° · 92.85′ |
| Catalog description | IC 5152 is an irregular galaxy 5.8 million light-years from Earth in the constellation Indus. It was discovered by DeLisle Stewart in 1908. It is an open question as to whether it is an outlying member of the Local Group. It is one of the easiest galaxies to resolve into stars, but there is a bright foreground star right in front of it that makes deep observations difficult. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1757 has the different designation IC 5152 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alte) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=30.687417%200.206019&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 196. [AT2026altl](https://www.wis-tns.org/object/2026altl) near IC 197

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 197 as this object's host. The 1.43934° (86.36′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T17:24:00Z · 13 days · 22.13 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.43934° · 86.36′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 197 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026altl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=31.264875%201.368358&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 197. [AT2026altn](https://www.wis-tns.org/object/2026altn) near IC 1507

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1507 as this object's host. The 1.16056° (69.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T12:24:28Z · 12 days · 22.65 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.16056° · 69.63′ |
| Catalog description | IC 1613 is an irregular dwarf galaxy located on the outskirts of the Local group around 730 kiloparsecs from Earth in the constellation of Cetus near the star 26 Ceti. It has a low mass with its mass only being around 10^8 solar masses. It has played an important role in the calibration of the Cepheid variable period-luminosity relation for estimating distances. Other than the Magellanic Clouds, it is one of the few Local Group dwarf irregular galaxy where RR Lyrae-type variables have been observed; this factor, along with an unusually low abundance of interstellar dust both within IC 1613 and along the line of sight enable especially accurate distance estimates. IC 1613 was discovered in 1906 by Max Wolf, and is approaching Earth at 234 km/s. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1507 has the different designation IC 1613 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026altn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=356.414958%202.849006&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 198. [AT2026altq](https://www.wis-tns.org/object/2026altq) near IC 1507

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1507 as this object's host. The 1.21129° (72.68′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T15:10:04Z · 11 days · 22.56 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.21129° · 72.68′ |
| Catalog description | IC 1613 is an irregular dwarf galaxy located on the outskirts of the Local group around 730 kiloparsecs from Earth in the constellation of Cetus near the star 26 Ceti. It has a low mass with its mass only being around 10^8 solar masses. It has played an important role in the calibration of the Cepheid variable period-luminosity relation for estimating distances. Other than the Magellanic Clouds, it is one of the few Local Group dwarf irregular galaxy where RR Lyrae-type variables have been observed; this factor, along with an unusually low abundance of interstellar dust both within IC 1613 and along the line of sight enable especially accurate distance estimates. IC 1613 was discovered in 1906 by Max Wolf, and is approaching Earth at 234 km/s. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1507 has the different designation IC 1613 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026altq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=357.076875%202.685572&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 199. [AT2026altt](https://www.wis-tns.org/object/2026altt) near IC 1757

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1757 as this object's host. The 1.19504° (71.70′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T16:01:55Z · 11 days · 22.57 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1757** · `IC 1757` |
| Catalog display name | IC 5152 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 0.4′ × 0.24′ |
| Distance | 5.87 ly |
| Separation | 1.19504° · 71.70′ |
| Catalog description | IC 5152 is an irregular galaxy 5.8 million light-years from Earth in the constellation Indus. It was discovered by DeLisle Stewart in 1908. It is an open question as to whether it is an outlying member of the Local Group. It is one of the easiest galaxies to resolve into stars, but there is a bright foreground star right in front of it that makes deep observations difficult. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1757 has the different designation IC 5152 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026altt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=28.142292%20-0.167319&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 200. [AT2026altw](https://www.wis-tns.org/object/2026altw) near IC 70

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 70 as this object's host. The 1.47723° (88.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T14:52:48Z · 8 days · 21.63 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.47723° · 88.63′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 70 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026altw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=15.740375%20-1.348414&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 201. [AT2026alty](https://www.wis-tns.org/object/2026alty) near NGC3198

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3198 as this object's host. The 1.81255° (108.75′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-19T19:37:55Z · 21 days · 21.8 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.81255° · 108.75′ |
| Catalog description | NGC 3198, also known as Herschel 146 is a barred spiral galaxy in the constellation Ursa Major. It was discovered by German-British astronomer William Herschel on 15 January 1788. NGC 3198 is located in the Leo Spur, which is part of the Virgo Supercluster, and is approximately 47 million light years away. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alty) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=157.422833%2046.165567&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 202. [AT2026aluf](https://www.wis-tns.org/object/2026aluf) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.92700° (115.62′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-14T22:20:38Z · 26 days · 21.82 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2207 / IC 2163** · `IC 2452` |
| Catalog display name | NGC 2207 / IC 2163 |
| Type / constellation | Galaxy · Cnc |
| Catalog magnitude / angular size | — · 0.68′ × 0.31′ |
| Distance | 81 ly |
| Separation | 1.92700° · 115.62′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aluf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=139.082083%2021.547131&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 203. [AT2026aluk](https://www.wis-tns.org/object/2026aluk) near IC522

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC522 as this object's host. The 1.30998° (78.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-19T18:54:43Z · 21 days · 22.07 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.30998° · 78.60′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, brighter middle, or in the middle (2 extremely, excessively faint stars (pl.) inv?) |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aluk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=131.427542%2057.711022&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 204. [AT2026alul](https://www.wis-tns.org/object/2026alul) near NGC3949

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3949 as this object's host. The 1.29444° (77.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-19T20:19:40Z · 21 days · 21.31 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3949** · `NGC3949` |
| Catalog display name | NGC3949 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 10.9 · 2.26′ × 1.32′ |
| Distance | — |
| Separation | 1.29444° · 77.67′ |
| Catalog description | NGC 3949 is an unbarred spiral galaxy in the constellation Ursa Major, approximately 50 million light-years away from the Earth. It was discovered by German-British astronomer William Herschel on 5 February 1788. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alul) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=177.92075%2046.609572&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 205. [AT2026aluq](https://www.wis-tns.org/object/2026aluq) near NGC2950

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2950 as this object's host. The 1.88002° (112.80′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-23T19:09:07Z · 17 days · 20.91 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.88002° · 112.80′ |
| Catalog description | NGC 2950 is a lenticular galaxy in the northern constellation of Ursa Major, about 50 million light years from the Milky Way and receding with a heliocentric radial velocity of 1,329 km/s. It was discovered in 1790 by the Anglo-German astronomer William Herschel. NGC 2950 is a field galaxy, it is not part of a galaxy cluster or galaxy group, and thus is gravitationally isolated. Nine certain and four possible dwarf galaxies have been identified around NGC 2950. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aluq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=145.871833%2056.975094&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 206. [AT2026alur](https://www.wis-tns.org/object/2026alur) near NGC2950

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2950 as this object's host. The 1.44557° (86.73′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-23T19:09:07Z · 17 days · 21.34 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.44557° · 86.73′ |
| Catalog description | NGC 2950 is a lenticular galaxy in the northern constellation of Ursa Major, about 50 million light years from the Milky Way and receding with a heliocentric radial velocity of 1,329 km/s. It was discovered in 1790 by the Anglo-German astronomer William Herschel. NGC 2950 is a field galaxy, it is not part of a galaxy cluster or galaxy group, and thus is gravitationally isolated. Nine certain and four possible dwarf galaxies have been identified around NGC 2950. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alur) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=146.169417%2057.432356&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 207. [AT2026aluv](https://www.wis-tns.org/object/2026aluv) near NGC2681

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2681 as this object's host. The 1.55019° (93.01′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T19:48:00Z · 11 days · 21.32 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.55019° · 93.01′ |
| Catalog description | NGC 2681 is a lenticular galaxy in the constellation Ursa Major. The galaxy lies 50 million light years away from Earth, which means, given its apparent dimensions, that NGC 2681 is approximately 55,000 light years across. NGC 2681 has an active galactic nucleus and it is a type 3 Seyfert galaxy. Its nucleus is also a low-ionization nuclear emission-line region. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aluv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=134.051458%2052.808456&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 208. [AT2026alvt](https://www.wis-tns.org/object/2026alvt) near NGC2090

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2090 as this object's host. The 1.30955° (78.57′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T13:44:49Z · 9 days · 20.12 L |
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

### 209. [AT2026alwg](https://www.wis-tns.org/object/2026alwg) near IC 2137

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 2137 as this object's host. The 1.87653° (112.59′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T13:10:31Z · 11 days · 20.15 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 2137** · `IC 2137` |
| Catalog display name | NGC 172 |
| Type / constellation | Galaxy · Lep |
| Catalog magnitude / angular size | — · 1.29′ × 0.81′ |
| Distance | 136 ly |
| Separation | 1.87653° · 112.59′ |
| Catalog description | NGC 172 is a barred spiral galaxy located around 136 million light-years away in the constellation Cetus. It was discovered in 1886 by astronomer Frank Muller. The galaxy has an edge-on orientation when viewed from Earth. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 2137 has the different designation NGC 172 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alwg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=83.606545%20-25.409802&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 210. [AT2026alwp](https://www.wis-tns.org/object/2026alwp) near IC49

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC49 as this object's host. The 1.24924° (74.95′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T05:37:55Z · 11 days · 20.24 r |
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
| Subject | **IC49** · `IC49` |
| Catalog display name | IC49 |
| Type / constellation | Galaxy · Cetus |
| Catalog magnitude / angular size | 13.8 · 1.28′ × 1.04′ |
| Distance | 27,200 kpc |
| Separation | 1.24924° · 74.95′ |
| Catalog description | most extremely faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, extremely, excessively difficult |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alwp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=11.0834132%203.0540154&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 211. [AT2026amaz](https://www.wis-tns.org/object/2026amaz) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 1.43105° (85.86′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T06:49:37Z · 28 days · 24.02 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.43105° · 85.86′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amaz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.233046%20-29.643292&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 212. [AT2026ambf](https://www.wis-tns.org/object/2026ambf) near IC 678

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 678 as this object's host. The 1.92715° (115.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-21T22:48:00Z · 19 days · 22.32 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 678** · `IC 678` |
| Catalog display name | IC 1623 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | — · 0.78′ × 0.5′ |
| Distance | 254 ly |
| Separation | 1.92715° · 115.63′ |
| Catalog description | IC 1623 is a galaxy merger in the constellation Cetus. The galaxy lies about 250 million light years away from Earth, which means, given its apparent dimensions, that IC 1623 is approximately 115,000 light years across. It was discovered by Lewis Swift on November 19, 1897. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 678 has the different designation IC 1623 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ambf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=168.676333%204.655811&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 213. [AT2026ambh](https://www.wis-tns.org/object/2026ambh) near IC 5374

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 5374 as this object's host. The 1.41479° (84.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T12:28:48Z · 28 days · 22.97 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.41479° · 84.89′ |
| Catalog description | NGC 5374 is a barred spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 4,612±19 km/s, which corresponds to a Hubble distance of 221.9 ± 15.6 Mly (68.02 ± 4.77 Mpc). Additionally, seven non-redshift measurements give a similar mean distance of 224.16 ± 13.31 Mly (68.729 ± 4.081 Mpc). It was discovered by German-British astronomer William Herschel on 12 May 1793. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 5374 has the different designation NGC5374 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ambh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=359.4935%205.685628&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 214. [AT2026amce](https://www.wis-tns.org/object/2026amce) near IC 234

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 234 as this object's host. The 1.28497° (77.10′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T17:32:38Z · 13 days · 21.85 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 234** · `IC 234` |
| Catalog display name | IC 1101 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 0.69′ × 0.35′ |
| Distance | — |
| Separation | 1.28497° · 77.10′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 234 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amce) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=36.661917%200.176794&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 215. [AT2026amcf](https://www.wis-tns.org/object/2026amcf) near NGC3423

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3423 as this object's host. The 1.58108° (94.86′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T23:02:24Z · 13 days · 21.61 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.58108° · 94.86′ |
| Catalog description | NGC 3423 is a spiral galaxy in the constellation Sextans. The galaxy lies about 45 million light years away from Earth, which means, given its apparent dimensions, that NGC 3423 is approximately 50,000 light years across. It was discovered by William Herschel on February 23, 1784. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amcf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=164.064375%204.872572&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 216. [AT2026amcl](https://www.wis-tns.org/object/2026amcl) near IC 70

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 70 as this object's host. The 1.02374° (61.42′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T14:52:48Z · 8 days · 22.34 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.02374° · 61.42′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 70 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amcl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=14.640333%20-0.759203&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 217. [AT2026amcm](https://www.wis-tns.org/object/2026amcm) near IC 70

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 70 as this object's host. The 1.47352° (88.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T14:52:48Z · 8 days · 22.03 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.47352° · 88.41′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 70 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amcm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=14.173292%20-0.937347&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 218. [AT2026amco](https://www.wis-tns.org/object/2026amco) near NGC488

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC488 as this object's host. The 1.33329° (80.00′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T15:02:52Z · 8 days · 22.36 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC488** · `NGC488` |
| Catalog display name | NGC488 |
| Type / constellation | Galaxy · Pisces |
| Catalog magnitude / angular size | 10.3 · 5.05′ × 3.66′ |
| Distance | 28,100 kpc |
| Separation | 1.33329° · 80.00′ |
| Catalog description | NGC 488 is a face-on spiral galaxy in the constellation Pisces. It was discovered by German-British astronomer William Herschel on 13 December 1784. It is at a distance of about 90 million light-years away from Earth. Its diameter is estimated to be ~185,800 Light Years. The galaxy has a large central bulge, and is considered a prototype galaxy with multiple spiral arms. Its arms are tightly wound. Star forming activity has been traced within the arms. The nucleus of NGC 488 has been found to be chemically decoupled, being twice as metal rich as the central bulge of the galaxy. NGC 488, with the exception of its smaller companions, form the NGC 488 group; a relatively isolated galaxy group. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amco) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=21.501792%206.072058&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 219. [AT2026amcx](https://www.wis-tns.org/object/2026amcx) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.73769° (104.26′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T20:09:36Z · 8 days · 21.27 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 2207 / IC 2163** · `IC 2452` |
| Catalog display name | NGC 2207 / IC 2163 |
| Type / constellation | Galaxy · Cnc |
| Catalog magnitude / angular size | — · 0.68′ × 0.31′ |
| Distance | 81 ly |
| Separation | 1.73769° · 104.26′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amcx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=140.009708%2022.011058&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 220. [AT2026amdf](https://www.wis-tns.org/object/2026amdf) near NGC3726

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3726 as this object's host. The 1.08375° (65.03′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-19T19:49:26Z · 21 days · 21.49 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.08375° · 65.03′ |
| Catalog description | NGC 3726 is a barred spiral galaxy located in the constellation Ursa Major. It is located at a distance of circa 45 million light years from Earth, which, given its apparent dimensions, means that NGC 3726 is about 85,000 light years across. It was discovered by German-British astronomer William Herschel on February 5, 1788. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amdf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=171.837375%2046.679686&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 221. [AT2026amfl](https://www.wis-tns.org/object/2026amfl) near NGC 4346

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 4346 as this object's host. The 1.94260° (116.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T12:22:00Z · 14 days · 19.87 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 4346** · `NGC 4346` |
| Catalog display name | NGC 4346 |
| Type / constellation | Galaxy · CVn |
| Catalog magnitude / angular size | 12.14 · 3.13′ × 1.13′ |
| Distance | — |
| Separation | 1.94260° · 116.56′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amfl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=188.6667474%2047.3843977&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 222. [AT2026amfn](https://www.wis-tns.org/object/2026amfn) near NGC3953

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3953 as this object's host. The 1.59600° (95.76′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T11:46:55Z · 13 days · 20.04 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.59600° · 95.76′ |
| Catalog description | NGC 3953 is a barred spiral galaxy located in the constellation Ursa Major. Its velocity with respect to the cosmic microwave background is 1,236±13 km/s, which corresponds to a Hubble distance of 59.4 ± 4.2 Mly (18.22 ± 1.29 Mpc). However, 33 non-redshift measurements give a closer mean distance of 54.10 ± 1.93 Mly (16.588 ± 0.592 Mpc). It was discovered by Pierre Méchain on 12 March 1781. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amfn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=176.273004%2051.4649185&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 223. [AT2026amge](https://www.wis-tns.org/object/2026amge) near NGC779

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC779 as this object's host. The 1.86987° (112.19′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T22:21:26Z · 10 days · 20.23 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.86987° · 112.19′ |
| Catalog description | NGC 779 is a spiral galaxy seen edge-on, located in the constellation Cetus. It is located at a distance of circa 60 million light years from Earth, which, given its apparent dimensions, means that NGC 779 is about 70,000 light years across. It was discovered by William Herschel on September 10, 1785. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amge) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=30.735633%20-4.276606&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 224. [AT2026amjm](https://www.wis-tns.org/object/2026amjm) near IC 1738

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1738 as this object's host. The 1.80497° (108.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T05:34:31Z · 11 days · 20.43 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.80497° · 108.30′ |
| Catalog description | NGC 681 is an intermediate spiral galaxy in the constellation of Cetus, located approximately 66.5 million light-years from Earth. NGC 681 is an intermediate spiral galaxy in the constellation of Cetus, located approximately 66.5 million light-years from Earth. NGC 681 is a member of the MCG -02-05-053 group (also known as LGG 33), which contains four galaxies, including NGC 701 and IC 1738. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1738 has the different designation NGC 681 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amjm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=26.0184529%20-9.3120808&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 225. [AT2026amjn](https://www.wis-tns.org/object/2026amjn) near IC213

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC213 as this object's host. The 1.92036° (115.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T05:48:57Z · 12 days · 20.28 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.92036° · 115.22′ |
| Catalog description | faint, small in angular size, gradually brighter middle, or in the middle, a single star 13.5 close |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amjn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.2791443%2017.3748672&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 226. [AT2026amjv](https://www.wis-tns.org/object/2026amjv) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.84544° (110.73′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:22:42Z · 13 days · 23.07 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.84544° · 110.73′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amjv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=60.772092%20-49.521242&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 227. [AT2026amkp](https://www.wis-tns.org/object/2026amkp) near IC 2405

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 2405 as this object's host. The 1.52331° (91.40′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T19:35:02Z · 14 days · 20.46 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 2405** · `IC 2405` |
| Catalog display name | NGC 4329 |
| Type / constellation | Galaxy · Lyn |
| Catalog magnitude / angular size | — · 0.76′ × 0.57′ |
| Distance | — |
| Separation | 1.52331° · 91.40′ |
| Catalog description | NGC 4329 is an elliptical galaxy located 144 million light-years away in the constellation Corvus. The galaxy was discovered by astronomer John Herschel on March 9, 1828. NGC 4329 is host a supermassive black hole with an estimated mass of 3.1×108 solar masses. NGC 4329 is a member of a group of 5 galaxies known as [T2015] nest 100478. NGC 4329 is the brightest member of this group and the group includes the galaxies IC 785, IC 786, MCG-02-32-006, and LEDA 170189. The redshift of NGC 4329 places it in the within the bounds of the Hydra-Centaurus supercluster. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 2405 has the different designation NGC 4329 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amkp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=132.123958%2035.69595&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 228. [AT2026amvp](https://www.wis-tns.org/object/2026amvp) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.78429° (107.06′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:32:15Z · 9 days · 23.98 F106 |
| Latest public photometry | Not available in the staged feed |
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

### 229. [AT2026amwf](https://www.wis-tns.org/object/2026amwf) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.71043° (102.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:20:38Z · 13 days · 23.31 i |
| Latest public photometry | Not available in the staged feed |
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

### 230. [AT2026amwg](https://www.wis-tns.org/object/2026amwg) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 1.87372° (112.42′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T05:23:27Z · 11 days · 23.61 i |
| Latest public photometry | Not available in the staged feed |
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

### 231. [AT2026alsd](https://www.wis-tns.org/object/2026alsd) near Spirograph Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Spirograph Nebula as this object's host. The 1.11032° (66.62′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-03T16:36:15Z · 7 days · 19.89 L |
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
| Subject | **Spirograph Nebula** · `IC 418` |
| Catalog display name | Spirograph Nebula |
| Type / constellation | Planetary nebula · Lep |
| Catalog magnitude / angular size | — · 0.23′ × 0.18′ |
| Distance | 3.6 ly |
| Separation | 1.11032° · 66.62′ |
| Catalog description | IC 418, also known as the Spirograph Nebula, is a bright planetary nebula located in the constellation of Lepus about 3,600 ly away from Earth. It spans 0.3 light-years across. The central star of the planetary nebula, HD 35914, is an O-type star with a spectral type of O7fp. The nebula formed a few thousand years ago during the star's last stages of its red giant phase. Material from the star's outer layers was ejected from the star into the surrounding space. The nebula's glow is caused by the central star's ultraviolet radiation interacting with the gas. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alsd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=81.1255367%20-11.8611456&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 232. [AT2026alyg](https://www.wis-tns.org/object/2026alyg) near NGC3229

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3229 as this object's host. The 1.83193° (109.92′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T10:40:37Z · 5 days · 19.54 g |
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
| Subject | **NGC3229** · `NGC3229` |
| Catalog display name | NGC3229 |
| Type / constellation | Nebula · Sextans |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.83193° · 109.92′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alyg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=156.414365%201.807663&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 233. [AT2026amaq](https://www.wis-tns.org/object/2026amaq) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.07388° (64.43′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:22:22Z · 4 days · 22.18 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.07388° · 64.43′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amaq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.662807%20-26.7792271&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 234. [AT2026amas](https://www.wis-tns.org/object/2026amas) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.13661° (68.20′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T07:51:37Z · 4 days · 20.78 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.13661° · 68.20′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amas) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=151.1639025%201.0384788&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 235. [AT2026amaw](https://www.wis-tns.org/object/2026amaw) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.46533° (87.92′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T07:48:49Z · 4 days · 22.37 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.46533° · 87.92′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amaw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=151.6810511%201.530648&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 236. [AT2026amdr](https://www.wis-tns.org/object/2026amdr) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.87430° (112.46′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T06:30:47Z · 4 days · 22.9 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.87430° · 112.46′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amdr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=151.2960214%201.884606&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 237. [AT2026amdu](https://www.wis-tns.org/object/2026amdu) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.70770° (102.46′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:22:59Z · 4 days · 23.77 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.70770° · 102.46′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amdu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.2058027%20-27.2696058&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 238. [AT2026ameh](https://www.wis-tns.org/object/2026ameh) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.47074° (88.24′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T06:30:47Z · 4 days · 21.61 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.47074° · 88.24′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ameh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=151.6443972%201.5337777&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 239. [AT2026amej](https://www.wis-tns.org/object/2026amej) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.76018° (105.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:25:47Z · 4 days · 22.59 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.76018° · 105.61′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amej) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.6440662%20-27.5283567&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 240. [AT2026amem](https://www.wis-tns.org/object/2026amem) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.55169° (93.10′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T06:53:06Z · 4 days · 23.01 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.55169° · 93.10′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amem) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=151.6528479%201.6155227&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 241. [AT2026amfp](https://www.wis-tns.org/object/2026amfp) near IC656

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC656 as this object's host. The 1.28673° (77.20′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T10:57:05Z · 5 days · 20.23 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.28673° · 77.20′ |
| Catalog description | very small in angular size, cluster, neb? |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amfp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=162.5294693%2018.0938261&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 242. [AT2026amhv](https://www.wis-tns.org/object/2026amhv) near NGC7453

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7453 as this object's host. The 1.94538° (116.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T02:04:45Z · 4 days · 19.62 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.94538° · 116.72′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amhv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=345.5414199%20-4.4200722&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 243. [AT2026amjd](https://www.wis-tns.org/object/2026amjd) near IC541

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC541 as this object's host. The 1.24888° (74.93′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:46:35Z · 4 days · 20.41 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC541** · `IC541` |
| Catalog display name | IC541 |
| Type / constellation | Nebula · Hydra |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.24888° · 74.93′ |
| Catalog description | most extremely faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, a star of 10th magnitude suddenly (abruptly) / south |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amjd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=142.87908%20-3.0307933&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 244. [AT2026amjr](https://www.wis-tns.org/object/2026amjr) near NGC7668

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7668 as this object's host. The 1.54354° (92.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T03:40:00Z · 5 days · 20.08 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.54354° · 92.61′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amjr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=352.0179227%20-1.7242683&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 245. [AT2026amkm](https://www.wis-tns.org/object/2026amkm) near Witch Head nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Witch Head nebula as this object's host. The 1.91842° (115.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T03:47:37Z · 3 days · 19.75 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.91842° · 115.11′ |
| Catalog description | faint, extremely, excessively large, irregular figure, 1779 involved, involving suddenly (abruptly) / south |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amkm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=77.92438%20-7.0639833&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 246. [AT2026ammi](https://www.wis-tns.org/object/2026ammi) near IC880

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC880 as this object's host. The 1.63874° (98.32′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T13:22:53Z · 4 days · 20.28 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC880** · `IC880` |
| Catalog display name | IC880 |
| Type / constellation | Nebula · Virgo |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.63874° · 98.32′ |
| Catalog description | most extremely faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, extended north-south, preceding (westward) / pretty (adv., before F. B. L, S) bright a single star suddenly (abruptly) / south, 5th of 5 |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ammi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=201.165375%205.9179301&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 247. [AT2026amts](https://www.wis-tns.org/object/2026amts) near IC2084

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2084 as this object's host. The 1.61819° (97.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T12:08:25Z · 2 days · 20.21 L |
| Latest public photometry | Not available in the staged feed |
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

### 248. [AT2026amvs](https://www.wis-tns.org/object/2026amvs) near NGC1498

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1498 as this object's host. The 1.11651° (66.99′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T11:27:45Z · 1 days · 20.26 L |
| Latest public photometry | Not available in the staged feed |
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

### 249. [AT2026alkj](https://www.wis-tns.org/object/2026alkj) near IC1604

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1604 as this object's host. The 0.59068° (35.44′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T06:54:29Z · 12 days · 21.57 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4890....1C](https://ui.adsabs.harvard.edu/abs/2026TNSTR4890....1C/abstract) |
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

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alkj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=13.7114906%20-16.5028726&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 250. [AT2026alsf](https://www.wis-tns.org/object/2026alsf) near IC1606

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1606 as this object's host. The 0.86860° (52.12′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T10:14:06Z · 11 days · 20.33 L |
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

### 251. [AT2026altg](https://www.wis-tns.org/object/2026altg) near NGC7565

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7565 as this object's host. The 0.31370° (18.82′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T12:07:12Z · 13 days · 22.51 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 0.31370° · 18.82′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026altg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=349.382875%200.019928&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 252. [AT2026altj](https://www.wis-tns.org/object/2026altj) near IC5385

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5385 as this object's host. The 0.66545° (39.93′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T12:27:21Z · 13 days · 22.37 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.66545° · 39.93′ |
| Catalog description | extremely, excessively faint (not verified) |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026altj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=1.151042%200.418289&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 253. [AT2026altv](https://www.wis-tns.org/object/2026altv) near IC5385

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5385 as this object's host. The 0.76342° (45.81′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T12:33:07Z · 8 days · 22.8 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.76342° · 45.81′ |
| Catalog description | extremely, excessively faint (not verified) |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026altv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=2.249125%20-0.471678&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 254. [AT2026aluj](https://www.wis-tns.org/object/2026aluj) near NGC737

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC737 as this object's host. The 0.34125° (20.48′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-19T17:48:28Z · 21 days · 21.43 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.34125° · 20.48′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aluj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=29.238792%2032.713086&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 255. [AT2026alwn](https://www.wis-tns.org/object/2026alwn) near Lynds Bright Nebula 442 (LBN442)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 442 (LBN442) as this object's host. The 0.63765° (38.26′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T19:27:35Z · 6 days · 20.14 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 442 (LBN442)** · `LBN442` |
| Catalog display name | Lynds Bright Nebula 442 (LBN442) |
| Type / constellation | HII · Lacerta |
| Catalog magnitude / angular size | — · 110′ × 30′ |
| Distance | — |
| Separation | 0.63765° · 38.26′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026alwn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=338.673825%2041.223428&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 256. [AT2026amdm](https://www.wis-tns.org/object/2026amdm) near Lynds Dark Nebula 1537 (LDN1537)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Dark Nebula 1537 (LDN1537) as this object's host. The 0.60937° (36.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T00:24:38Z · 5 days · 20.7 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Dark Nebula 1537 (LDN1537)** · `LDN1537` |
| Catalog display name | Lynds Dark Nebula 1537 (LDN1537) |
| Type / constellation | Dark nebula · Taurus |
| Catalog magnitude / angular size | — · 41.84′ × 41.84′ |
| Distance | — |
| Separation | 0.60937° · 36.56′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026amdm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=73.063833%2026.957694&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 257. [AT2026amdp](https://www.wis-tns.org/object/2026amdp) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 0.88363° (53.02′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:52:07Z · 9 days · 23.33 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.88363° · 53.02′ |
| Catalog description | faint, small in angular size, considerably extended north-south, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amdp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=63.7805767%20-48.159665&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 258. [AT2026amei](https://www.wis-tns.org/object/2026amei) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 0.53901° (32.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T02:31:30Z · 8 days · 22.7 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.53901° · 32.34′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amei) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.9028397%20-5.3325675&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 259. [AT2026amhx](https://www.wis-tns.org/object/2026amhx) near Lynds Bright Nebula 420 (LBN420)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 420 (LBN420) as this object's host. The 0.83417° (50.05′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T03:59:50Z · 5 days · 20.17 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 420 (LBN420)** · `LBN420` |
| Catalog display name | Lynds Bright Nebula 420 (LBN420) |
| Type / constellation | HII · Lacerta |
| Catalog magnitude / angular size | — · 190′ × 90′ |
| Distance | — |
| Separation | 0.83417° · 50.05′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026amhx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=331.485832%2043.549565&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 260. [AT2026amia](https://www.wis-tns.org/object/2026amia) near IC5275

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5275 as this object's host. The 0.96100° (57.66′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T02:20:10Z · 13 days · 20.67 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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

### 261. [AT2026amif](https://www.wis-tns.org/object/2026amif) near Lynds Bright Nebula 124 (LBN124)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 124 (LBN124) as this object's host. The 0.71554° (42.93′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T01:48:40Z · 4 days · 19.63 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 124 (LBN124)** · `LBN124` |
| Catalog display name | Lynds Bright Nebula 124 (LBN124) |
| Type / constellation | HII · Aquila |
| Catalog magnitude / angular size | — · 20′ × 15′ |
| Distance | — |
| Separation | 0.71554° · 42.93′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026amif) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=307.6955898%200.4475555&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 262. [AT2026ammq](https://www.wis-tns.org/object/2026ammq) near IC333

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC333 as this object's host. The 0.79126° (47.48′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T09:09:24Z · 10 days · 19.56 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.79126° · 47.48′ |
| Catalog description | extremely, excessively faint, a single star 8.8 north following 4' |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ammq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.7337907%20-4.7388548&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 263. [AT2026amua](https://www.wis-tns.org/object/2026amua) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 0.86808° (52.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T03:36:45Z · 11 days · 24.08 g |
| Latest public photometry | Not available in the staged feed |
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

### 264. [AT2026ajou](https://www.wis-tns.org/object/2026ajou) near IC5251

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5251 as this object's host. The 1.43460° (86.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T20:16:00Z · 28 days · 19.83 L |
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
| Separation | 1.43460° · 86.08′ |
| Catalog description | extremely, excessively faint |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ajou) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=341.1661695%209.7291953&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 265. [AT2026akty](https://www.wis-tns.org/object/2026akty) near Collinder 144 (CR144)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 144 (CR144) as this object's host. The 1.33621° (80.17′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T10:19:40Z · 22 days · 19.79 i |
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
| Subject | **Collinder 144 (CR144)** · `CR144` |
| Catalog display name | Collinder 144 (CR144) |
| Type / constellation | Open cluster · Gemini |
| Catalog magnitude / angular size | 8 · 4.62′ × 4.62′ |
| Distance | 0.512 kpc |
| Separation | 1.33621° · 80.17′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akty) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=111.9317332%2014.9382889&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 266. [AT2026alff](https://www.wis-tns.org/object/2026alff) near NGC1480

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1480 as this object's host. The 1.00894° (60.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T11:57:07Z · 11 days · 19.88 L |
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
| Subject | **NGC1480** · `NGC1480` |
| Catalog display name | NGC1480 |
| Type / constellation | Nebula · Eridanus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.00894° · 60.54′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alff) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.656703%20-10.3228028&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 267. [AT2026almi](https://www.wis-tns.org/object/2026almi) near NGC843

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC843 as this object's host. The 1.46518° (87.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T21:57:48Z · 11 days · 19.86 L |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.46518° · 87.91′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026almi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=33.8587871%2030.9544257&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 268. [AT2026alrm](https://www.wis-tns.org/object/2026alrm) near NGC3180

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3180 as this object's host. The 1.66395° (99.84′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T05:16:03Z · 9 days · 19.67 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4920....1R](https://ui.adsabs.harvard.edu/abs/2026TNSTR4920....1R/abstract) |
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
| Separation | 1.66395° · 99.84′ |
| Catalog description | NGC 3184, also known as The Little Pinwheel Galaxy, is an unbarred spiral galaxy approximately 40 million light-years away in the constellation Ursa Major. Its name comes from its resemblance to the Pinwheel Galaxy. It was discovered by German-British astronomer William Herschel on 18 March 1787. It has two HII regions named NGC 3180 and NGC 3181. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alrm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=155.9542135%2042.7348365&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 269. [AT2026alsx](https://www.wis-tns.org/object/2026alsx) near NGC3229

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3229 as this object's host. The 1.39112° (83.47′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T21:24:28Z · 22 days · 22.22 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.39112° · 83.47′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alsx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=155.32025%201.351128&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 270. [AT2026alti](https://www.wis-tns.org/object/2026alti) near IC 1623

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1623 as this object's host. The 1.81187° (108.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T12:20:09Z · 13 days · 22.56 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.81187° · 108.71′ |
| Catalog description | IC 1623 is a galaxy merger in the constellation Cetus. The galaxy lies about 250 million light years away from Earth, which means, given its apparent dimensions, that IC 1623 is approximately 115,000 light years across. It was discovered by Lewis Swift on November 19, 1897. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alti) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=358.662208%201.222067&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 271. [AT2026aluc](https://www.wis-tns.org/object/2026aluc) near Collinder 154 (CR154)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 154 (CR154) as this object's host. The 1.19472° (71.68′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-11T18:41:45Z · 29 days · 21.5 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.19472° · 71.68′ |
| Catalog description | NGC 2420 is an open cluster in the constellation Gemini. It was discovered by German-British astronomer William Herschel on 19 November 1783. The cluster is about two billion years old and it is located 10,000 light years away. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aluc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=114.725042%2022.762792&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 272. [AT2026alui](https://www.wis-tns.org/object/2026alui) near Collinder 154 (CR154)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 154 (CR154) as this object's host. The 1.82496° (109.50′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-18T22:04:48Z · 22 days · 21.57 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.82496° · 109.50′ |
| Catalog description | NGC 2420 is an open cluster in the constellation Gemini. It was discovered by German-British astronomer William Herschel on 19 November 1783. The cluster is about two billion years old and it is located 10,000 light years away. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alui) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=116.449375%2022.184039&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 273. [AT2026alwm](https://www.wis-tns.org/object/2026alwm) near van den Bergh 151 (VDB151)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify van den Bergh 151 (VDB151) as this object's host. The 1.23406° (74.04′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-04T19:51:36Z · 6 days · 19.59 L |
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
| Subject | **van den Bergh 151 (VDB151)** · `VDB151` |
| Catalog display name | van den Bergh 151 (VDB151) |
| Type / constellation | Nebula · Lacerta |
| Catalog magnitude / angular size | 4.5 · — |
| Distance | — |
| Separation | 1.23406° · 74.04′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026alwm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=331.9683763%2040.4491088&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 274. [AT2026alzr](https://www.wis-tns.org/object/2026alzr) near IC 21

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 21 as this object's host. The 0.70847° (42.51′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T05:29:44Z · 31 days · 19.37 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.70847° · 42.51′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 21 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alzr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=7.573251%200.4871079&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 275. [AT2026amag](https://www.wis-tns.org/object/2026amag) near NGC7238

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7238 as this object's host. The 1.64836° (98.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T02:11:36Z · 10 days · 20.2 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.64836° · 98.90′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amag) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=335.5627166%2022.1220273&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 276. [AT2026amai](https://www.wis-tns.org/object/2026amai) near Lynds Dark Nebula 1261 (LDN1261)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Dark Nebula 1261 (LDN1261) as this object's host. The 1.82917° (109.75′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T03:16:29Z · 4 days · 20.14 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Dark Nebula 1261 (LDN1261)** · `LDN1261` |
| Catalog display name | Lynds Dark Nebula 1261 (LDN1261) |
| Type / constellation | Dark nebula · Cepheus |
| Catalog magnitude / angular size | — · 11.73′ × 11.73′ |
| Distance | — |
| Separation | 1.82917° · 109.75′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amai) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=358.042774%2074.8234726&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 277. [AT2026amax](https://www.wis-tns.org/object/2026amax) near NGC1420

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1420 as this object's host. The 1.09470° (65.68′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-10T09:28:46Z · 30 days · 20.83 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1420** · `NGC1420` |
| Catalog display name | NGC1420 |
| Type / constellation | Nebula · Eridanus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.09470° · 65.68′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amax) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.6889442%20-5.3430686&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 278. [AT2026ambw](https://www.wis-tns.org/object/2026ambw) near NGC7565

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7565 as this object's host. The 1.55140° (93.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T11:57:07Z · 13 days · 22.4 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.55140° · 93.08′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ambw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=347.806625%200.82885&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 279. [AT2026amby](https://www.wis-tns.org/object/2026amby) near IC 1623

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1623 as this object's host. The 1.20744° (72.45′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T12:18:43Z · 13 days · 22.18 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.20744° · 72.45′ |
| Catalog description | IC 1623 is a galaxy merger in the constellation Cetus. The galaxy lies about 250 million light years away from Earth, which means, given its apparent dimensions, that IC 1623 is approximately 115,000 light years across. It was discovered by Lewis Swift on November 19, 1897. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amby) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=358.945083%200.587453&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 280. [AT2026ambz](https://www.wis-tns.org/object/2026ambz) near IC 1623

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1623 as this object's host. The 1.92314° (115.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T12:18:43Z · 13 days · 21.88 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.92314° · 115.39′ |
| Catalog description | IC 1623 is a galaxy merger in the constellation Cetus. The galaxy lies about 250 million light years away from Earth, which means, given its apparent dimensions, that IC 1623 is approximately 115,000 light years across. It was discovered by Lewis Swift on November 19, 1897. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ambz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=358.411292%201.083878&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 281. [AT2026amcg](https://www.wis-tns.org/object/2026amcg) near IC1651

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1651 as this object's host. The 1.08102° (64.86′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T14:00:57Z · 12 days · 22.62 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.08102° · 64.86′ |
| Catalog description | a star of 13th magnitude with nebula, chiefly north north following |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amcg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=18.61075%203.121353&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 282. [AT2026amff](https://www.wis-tns.org/object/2026amff) near IC3133

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC3133 as this object's host. The 1.88165° (112.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T12:49:21Z · 13 days · 19.55 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.88165° · 112.90′ |
| Catalog description | extremely, excessively faint, small in angular size, diffused |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amff) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=183.0782861%208.8827783&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 283. [AT2026amgu](https://www.wis-tns.org/object/2026amgu) near Lynds Bright Nebula 762 (LBN762)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 762 (LBN762) as this object's host. The 1.33691° (80.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T04:13:19Z · 5 days · 20.49 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 762 (LBN762)** · `LBN762` |
| Catalog display name | Lynds Bright Nebula 762 (LBN762) |
| Type / constellation | HII · Aries |
| Catalog magnitude / angular size | — · 30′ × 30′ |
| Distance | — |
| Separation | 1.33691° · 80.21′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amgu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=45.0779427%2015.8839096&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 284. [AT2026amjz](https://www.wis-tns.org/object/2026amjz) near NGC2248

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2248 as this object's host. The 1.57317° (94.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T09:33:45Z · 28 days · 20.99 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.57317° · 94.39′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amjz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=97.3796112%2027.3993046&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 285. [AT2026amkb](https://www.wis-tns.org/object/2026amkb) near Sharpless 290 (SH2-290)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Sharpless 290 (SH2-290) as this object's host. The 1.38630° (83.18′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T10:59:48Z · 5 days · 19.96 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Sharpless 290 (SH2-290)** · `SH2-290` |
| Catalog display name | Sharpless 290 (SH2-290) |
| Type / constellation | HII · Cancer |
| Catalog magnitude / angular size | — · 17′ × 17′ |
| Distance | — |
| Separation | 1.38630° · 83.18′ |
| Catalog description | Abell 31 is an ancient planetary nebula in the constellation of Cancer. It is estimated to be about 2,000 light years away. The central white dwarf has a spectral type of DAO. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amkb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=134.7491248%209.5504806&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 286. [AT2026amkn](https://www.wis-tns.org/object/2026amkn) near Lynds Bright Nebula 420 (LBN420)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 420 (LBN420) as this object's host. The 1.36660° (82.00′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T03:59:50Z · 5 days · 20.04 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 420 (LBN420)** · `LBN420` |
| Catalog display name | Lynds Bright Nebula 420 (LBN420) |
| Type / constellation | HII · Lacerta |
| Catalog magnitude / angular size | — · 190′ × 90′ |
| Distance | — |
| Separation | 1.36660° · 82.00′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amkn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=330.5403337%2041.4722236&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 287. [AT2026amlt](https://www.wis-tns.org/object/2026amlt) near IC4677

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4677 as this object's host. The 1.55939° (93.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T00:00:00Z · 14 days · 28.47 F200W |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.55939° · 93.56′ |
| Catalog description | The Cat's Eye Nebula is a planetary nebula in the northern constellation of Draco, discovered by William Herschel on February 15, 1786. It was the first planetary nebula whose spectrum was investigated by the English amateur astronomer William Huggins, demonstrating that planetary nebulae were gaseous and not stellar in nature. Structurally, the object has had high-resolution images by the Hubble Space Telescope revealing knots, jets, bubbles and complex arcs, being illuminated by the central hot planetary nebula nucleus (PNN). It is a well-studied object that has been observed from radio to X-ray wavelengths. At the centre of the Cat's Eye Nebula is a dying Wolf–Rayet star, the sort of which can be seen in the Webb Telescope's image of WR 124. The Cat's Eye Nebula's central star shines at magnitude +11.4. Hubble Space Telescope images show a sort of dart board pattern of concentric rings emanating outwards from the centre. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amlt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=268.509783%2065.134322&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 288. [AT2026amlu](https://www.wis-tns.org/object/2026amlu) near IC4677

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4677 as this object's host. The 1.50261° (90.16′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T00:00:00Z · 14 days · 27.72 F200W |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.50261° · 90.16′ |
| Catalog description | The Cat's Eye Nebula is a planetary nebula in the northern constellation of Draco, discovered by William Herschel on February 15, 1786. It was the first planetary nebula whose spectrum was investigated by the English amateur astronomer William Huggins, demonstrating that planetary nebulae were gaseous and not stellar in nature. Structurally, the object has had high-resolution images by the Hubble Space Telescope revealing knots, jets, bubbles and complex arcs, being illuminated by the central hot planetary nebula nucleus (PNN). It is a well-studied object that has been observed from radio to X-ray wavelengths. At the centre of the Cat's Eye Nebula is a dying Wolf–Rayet star, the sort of which can be seen in the Webb Telescope's image of WR 124. The Cat's Eye Nebula's central star shines at magnitude +11.4. Hubble Space Telescope images show a sort of dart board pattern of concentric rings emanating outwards from the centre. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amlu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=268.606846%2065.182145&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 289. [AT2026amlv](https://www.wis-tns.org/object/2026amlv) near IC4677

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4677 as this object's host. The 1.48154° (88.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T00:00:00Z · 14 days · 27.73 F200W |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.48154° · 88.89′ |
| Catalog description | The Cat's Eye Nebula is a planetary nebula in the northern constellation of Draco, discovered by William Herschel on February 15, 1786. It was the first planetary nebula whose spectrum was investigated by the English amateur astronomer William Huggins, demonstrating that planetary nebulae were gaseous and not stellar in nature. Structurally, the object has had high-resolution images by the Hubble Space Telescope revealing knots, jets, bubbles and complex arcs, being illuminated by the central hot planetary nebula nucleus (PNN). It is a well-studied object that has been observed from radio to X-ray wavelengths. At the centre of the Cat's Eye Nebula is a dying Wolf–Rayet star, the sort of which can be seen in the Webb Telescope's image of WR 124. The Cat's Eye Nebula's central star shines at magnitude +11.4. Hubble Space Telescope images show a sort of dart board pattern of concentric rings emanating outwards from the centre. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amlv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=268.606824%2065.203929&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 290. [AT2026amlw](https://www.wis-tns.org/object/2026amlw) near IC4677

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4677 as this object's host. The 1.49722° (89.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T00:00:00Z · 14 days · 28.68 F200W |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.49722° · 89.83′ |
| Catalog description | The Cat's Eye Nebula is a planetary nebula in the northern constellation of Draco, discovered by William Herschel on February 15, 1786. It was the first planetary nebula whose spectrum was investigated by the English amateur astronomer William Huggins, demonstrating that planetary nebulae were gaseous and not stellar in nature. Structurally, the object has had high-resolution images by the Hubble Space Telescope revealing knots, jets, bubbles and complex arcs, being illuminated by the central hot planetary nebula nucleus (PNN). It is a well-studied object that has been observed from radio to X-ray wavelengths. At the centre of the Cat's Eye Nebula is a dying Wolf–Rayet star, the sort of which can be seen in the Webb Telescope's image of WR 124. The Cat's Eye Nebula's central star shines at magnitude +11.4. Hubble Space Telescope images show a sort of dart board pattern of concentric rings emanating outwards from the centre. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amlw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=268.434005%2065.208543&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 291. [AT2026amlx](https://www.wis-tns.org/object/2026amlx) near IC4677

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4677 as this object's host. The 1.46596° (87.96′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T00:00:00Z · 14 days · 26.61 F200W |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.46596° · 87.96′ |
| Catalog description | The Cat's Eye Nebula is a planetary nebula in the northern constellation of Draco, discovered by William Herschel on February 15, 1786. It was the first planetary nebula whose spectrum was investigated by the English amateur astronomer William Huggins, demonstrating that planetary nebulae were gaseous and not stellar in nature. Structurally, the object has had high-resolution images by the Hubble Space Telescope revealing knots, jets, bubbles and complex arcs, being illuminated by the central hot planetary nebula nucleus (PNN). It is a well-studied object that has been observed from radio to X-ray wavelengths. At the centre of the Cat's Eye Nebula is a dying Wolf–Rayet star, the sort of which can be seen in the Webb Telescope's image of WR 124. The Cat's Eye Nebula's central star shines at magnitude +11.4. Hubble Space Telescope images show a sort of dart board pattern of concentric rings emanating outwards from the centre. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amlx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=268.671574%2065.213055&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 292. [AT2026amly](https://www.wis-tns.org/object/2026amly) near IC4677

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4677 as this object's host. The 1.49568° (89.74′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T00:00:00Z · 14 days · 26.49 F200W |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.49568° · 89.74′ |
| Catalog description | The Cat's Eye Nebula is a planetary nebula in the northern constellation of Draco, discovered by William Herschel on February 15, 1786. It was the first planetary nebula whose spectrum was investigated by the English amateur astronomer William Huggins, demonstrating that planetary nebulae were gaseous and not stellar in nature. Structurally, the object has had high-resolution images by the Hubble Space Telescope revealing knots, jets, bubbles and complex arcs, being illuminated by the central hot planetary nebula nucleus (PNN). It is a well-studied object that has been observed from radio to X-ray wavelengths. At the centre of the Cat's Eye Nebula is a dying Wolf–Rayet star, the sort of which can be seen in the Webb Telescope's image of WR 124. The Cat's Eye Nebula's central star shines at magnitude +11.4. Hubble Space Telescope images show a sort of dart board pattern of concentric rings emanating outwards from the centre. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amly) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=268.377505%2065.217797&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 293. [AT2026amlz](https://www.wis-tns.org/object/2026amlz) near IC4677

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4677 as this object's host. The 1.48160° (88.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T00:00:00Z · 14 days · 27.19 F444W |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.48160° · 88.90′ |
| Catalog description | The Cat's Eye Nebula is a planetary nebula in the northern constellation of Draco, discovered by William Herschel on February 15, 1786. It was the first planetary nebula whose spectrum was investigated by the English amateur astronomer William Huggins, demonstrating that planetary nebulae were gaseous and not stellar in nature. Structurally, the object has had high-resolution images by the Hubble Space Telescope revealing knots, jets, bubbles and complex arcs, being illuminated by the central hot planetary nebula nucleus (PNN). It is a well-studied object that has been observed from radio to X-ray wavelengths. At the centre of the Cat's Eye Nebula is a dying Wolf–Rayet star, the sort of which can be seen in the Webb Telescope's image of WR 124. The Cat's Eye Nebula's central star shines at magnitude +11.4. Hubble Space Telescope images show a sort of dart board pattern of concentric rings emanating outwards from the centre. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amlz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=268.482976%2065.218569&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 294. [AT2026amma](https://www.wis-tns.org/object/2026amma) near IC4677

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4677 as this object's host. The 1.48966° (89.38′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T00:00:00Z · 14 days · 26.04 F200W |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.48966° · 89.38′ |
| Catalog description | The Cat's Eye Nebula is a planetary nebula in the northern constellation of Draco, discovered by William Herschel on February 15, 1786. It was the first planetary nebula whose spectrum was investigated by the English amateur astronomer William Huggins, demonstrating that planetary nebulae were gaseous and not stellar in nature. Structurally, the object has had high-resolution images by the Hubble Space Telescope revealing knots, jets, bubbles and complex arcs, being illuminated by the central hot planetary nebula nucleus (PNN). It is a well-studied object that has been observed from radio to X-ray wavelengths. At the centre of the Cat's Eye Nebula is a dying Wolf–Rayet star, the sort of which can be seen in the Webb Telescope's image of WR 124. The Cat's Eye Nebula's central star shines at magnitude +11.4. Hubble Space Telescope images show a sort of dart board pattern of concentric rings emanating outwards from the centre. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amma) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=268.40944%2065.219754&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 295. [AT2026ammb](https://www.wis-tns.org/object/2026ammb) near IC4677

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4677 as this object's host. The 1.47905° (88.74′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T00:00:00Z · 14 days · 27.13 F200W |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.47905° · 88.74′ |
| Catalog description | The Cat's Eye Nebula is a planetary nebula in the northern constellation of Draco, discovered by William Herschel on February 15, 1786. It was the first planetary nebula whose spectrum was investigated by the English amateur astronomer William Huggins, demonstrating that planetary nebulae were gaseous and not stellar in nature. Structurally, the object has had high-resolution images by the Hubble Space Telescope revealing knots, jets, bubbles and complex arcs, being illuminated by the central hot planetary nebula nucleus (PNN). It is a well-studied object that has been observed from radio to X-ray wavelengths. At the centre of the Cat's Eye Nebula is a dying Wolf–Rayet star, the sort of which can be seen in the Webb Telescope's image of WR 124. The Cat's Eye Nebula's central star shines at magnitude +11.4. Hubble Space Telescope images show a sort of dart board pattern of concentric rings emanating outwards from the centre. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ammb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=268.472682%2065.222553&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 296. [AT2026ammc](https://www.wis-tns.org/object/2026ammc) near IC4677

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4677 as this object's host. The 1.48077° (88.85′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T00:00:00Z · 14 days · 27.08 F444W |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.48077° · 88.85′ |
| Catalog description | The Cat's Eye Nebula is a planetary nebula in the northern constellation of Draco, discovered by William Herschel on February 15, 1786. It was the first planetary nebula whose spectrum was investigated by the English amateur astronomer William Huggins, demonstrating that planetary nebulae were gaseous and not stellar in nature. Structurally, the object has had high-resolution images by the Hubble Space Telescope revealing knots, jets, bubbles and complex arcs, being illuminated by the central hot planetary nebula nucleus (PNN). It is a well-studied object that has been observed from radio to X-ray wavelengths. At the centre of the Cat's Eye Nebula is a dying Wolf–Rayet star, the sort of which can be seen in the Webb Telescope's image of WR 124. The Cat's Eye Nebula's central star shines at magnitude +11.4. Hubble Space Telescope images show a sort of dart board pattern of concentric rings emanating outwards from the centre. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ammc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=268.38618%2065.232296&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 297. [AT2026ammd](https://www.wis-tns.org/object/2026ammd) near IC4677

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4677 as this object's host. The 1.48793° (89.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T00:00:00Z · 14 days · 25.96 F200W |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.48793° · 89.28′ |
| Catalog description | The Cat's Eye Nebula is a planetary nebula in the northern constellation of Draco, discovered by William Herschel on February 15, 1786. It was the first planetary nebula whose spectrum was investigated by the English amateur astronomer William Huggins, demonstrating that planetary nebulae were gaseous and not stellar in nature. Structurally, the object has had high-resolution images by the Hubble Space Telescope revealing knots, jets, bubbles and complex arcs, being illuminated by the central hot planetary nebula nucleus (PNN). It is a well-studied object that has been observed from radio to X-ray wavelengths. At the centre of the Cat's Eye Nebula is a dying Wolf–Rayet star, the sort of which can be seen in the Webb Telescope's image of WR 124. The Cat's Eye Nebula's central star shines at magnitude +11.4. Hubble Space Telescope images show a sort of dart board pattern of concentric rings emanating outwards from the centre. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ammd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=268.298301%2065.23742&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 298. [AT2026amme](https://www.wis-tns.org/object/2026amme) near IC4677

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4677 as this object's host. The 1.47529° (88.52′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T00:00:00Z · 14 days · 24.18 F200W |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.47529° · 88.52′ |
| Catalog description | The Cat's Eye Nebula is a planetary nebula in the northern constellation of Draco, discovered by William Herschel on February 15, 1786. It was the first planetary nebula whose spectrum was investigated by the English amateur astronomer William Huggins, demonstrating that planetary nebulae were gaseous and not stellar in nature. Structurally, the object has had high-resolution images by the Hubble Space Telescope revealing knots, jets, bubbles and complex arcs, being illuminated by the central hot planetary nebula nucleus (PNN). It is a well-studied object that has been observed from radio to X-ray wavelengths. At the centre of the Cat's Eye Nebula is a dying Wolf–Rayet star, the sort of which can be seen in the Webb Telescope's image of WR 124. The Cat's Eye Nebula's central star shines at magnitude +11.4. Hubble Space Telescope images show a sort of dart board pattern of concentric rings emanating outwards from the centre. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amme) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=268.358477%2065.241987&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 299. [AT2026ammf](https://www.wis-tns.org/object/2026ammf) near IC4677

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4677 as this object's host. The 1.45243° (87.15′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T00:00:00Z · 14 days · 27.58 F200W |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.45243° · 87.15′ |
| Catalog description | The Cat's Eye Nebula is a planetary nebula in the northern constellation of Draco, discovered by William Herschel on February 15, 1786. It was the first planetary nebula whose spectrum was investigated by the English amateur astronomer William Huggins, demonstrating that planetary nebulae were gaseous and not stellar in nature. Structurally, the object has had high-resolution images by the Hubble Space Telescope revealing knots, jets, bubbles and complex arcs, being illuminated by the central hot planetary nebula nucleus (PNN). It is a well-studied object that has been observed from radio to X-ray wavelengths. At the centre of the Cat's Eye Nebula is a dying Wolf–Rayet star, the sort of which can be seen in the Webb Telescope's image of WR 124. The Cat's Eye Nebula's central star shines at magnitude +11.4. Hubble Space Telescope images show a sort of dart board pattern of concentric rings emanating outwards from the centre. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ammf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=268.470075%2065.250754&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 300. [AT2026amro](https://www.wis-tns.org/object/2026amro) near Lynds Bright Nebula 1069 (LBN1069)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 1069 (LBN1069) as this object's host. The 1.53288° (91.97′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T13:12:14Z · 5 days · 20.26 r |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amro) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=146.1762453%20-6.1322344&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 301. [AT2026amrv](https://www.wis-tns.org/object/2026amrv) near Lynds Bright Nebula 639 (LBN639)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 639 (LBN639) as this object's host. The 1.53703° (92.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T13:23:39Z · 2 days · 20.1 Other |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.53703° · 92.22′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amrv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=18.062%2015.196028&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 302. [AT2026amtg](https://www.wis-tns.org/object/2026amtg) near Lynds Bright Nebula 1087 (LBN1087)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 1087 (LBN1087) as this object's host. The 1.32112° (79.27′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T16:32:07Z · 4 days · 19.69 L |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amtg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=139.734947%20-29.824962&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 303. [AT2026amtq](https://www.wis-tns.org/object/2026amtq) near Sharpless 260 (SH2-260)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Sharpless 260 (SH2-260) as this object's host. The 1.65126° (99.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T13:01:32Z · 2 days · 20.06 L |
| Latest public photometry | Not available in the staged feed |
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

### 304. [AT2026amvn](https://www.wis-tns.org/object/2026amvn) near Barnard 5 (B5)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Barnard 5 (B5) as this object's host. The 1.51897° (91.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T04:16:58Z · 4 days · 19.95 i |
| Latest public photometry | Not available in the staged feed |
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

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amvn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=55.7652362%2034.161362&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 305. [AT2026amjo](https://www.wis-tns.org/object/2026amjo) near Collinder 21 (CR21)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 34/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 21 (CR21) as this object's host. The 0.50759° (30.46′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T06:11:33Z · 11 days · 20.32 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Collinder 21 (CR21)** · `CR21` |
| Catalog display name | Collinder 21 (CR21) |
| Type / constellation | Open cluster · Triangulum |
| Catalog magnitude / angular size | 7.3 · — |
| Distance | — |
| Separation | 0.50759° · 30.46′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026amjo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=28.0273381%2026.8438712&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 306. [AT2026aisl](https://www.wis-tns.org/object/2026aisl) near IC575

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 28/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC575 as this object's host. The 1.57125° (94.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-07T08:07:46Z · 33 days · 18.61 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4505....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4505....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC575** · `IC575` |
| Catalog display name | IC575 |
| Type / constellation | Galaxy · Sextans |
| Catalog magnitude / angular size | 13.2 · 1.52′ × 1.17′ |
| Distance | — |
| Separation | 1.57125° · 94.28′ |
| Catalog description | faint, small in angular size, round, gradually brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aisl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=149.0785819%20-5.3499661&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 307. [AT2026altu](https://www.wis-tns.org/object/2026altu) near Lynds Bright Nebula 188 (LBN188)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 188 (LBN188) as this object's host. The 1.46761° (88.06′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T12:04:19Z · 8 days · 22.73 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.46761° · 88.06′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026altu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=343.157833%200.693769&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 308. [AT2026alup](https://www.wis-tns.org/object/2026alup) near Lynds Bright Nebula 801 (LBN801)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 801 (LBN801) as this object's host. The 1.14027° (68.42′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-20T19:14:52Z · 20 days · 21.6 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 801 (LBN801)** · `LBN801` |
| Catalog display name | Lynds Bright Nebula 801 (LBN801) |
| Type / constellation | HII · Lynx |
| Catalog magnitude / angular size | — · 90′ × 20′ |
| Distance | — |
| Separation | 1.14027° · 68.42′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026alup) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=121.289458%2045.210061&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 309. [AT2026aluy](https://www.wis-tns.org/object/2026aluy) near Lynds Bright Nebula 891 (LBN891)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 891 (LBN891) as this object's host. The 1.62692° (97.62′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T20:06:43Z · 11 days · 21.04 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.62692° · 97.62′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026aluy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=106.09325%2017.100033&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 310. [AT2026alvb](https://www.wis-tns.org/object/2026alvb) near Lynds Bright Nebula 891 (LBN891)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 891 (LBN891) as this object's host. The 1.85299° (111.18′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T21:18:43Z · 9 days · 21.67 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.85299° · 111.18′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026alvb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=109.571042%2017.367794&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 311. [AT2026alwk](https://www.wis-tns.org/object/2026alwk) near Lynds Bright Nebula 439 (LBN439)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 439 (LBN439) as this object's host. The 1.26321° (75.79′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T20:07:05Z · 8 days · 19.74 L |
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
| Subject | **Lynds Bright Nebula 439 (LBN439)** · `LBN439` |
| Catalog display name | Lynds Bright Nebula 439 (LBN439) |
| Type / constellation | HII · Pegasus |
| Catalog magnitude / angular size | — · 28′ × 6′ |
| Distance | — |
| Separation | 1.26321° · 75.79′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026alwk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=346.673667%2029.807864&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 312. [AT2026ambj](https://www.wis-tns.org/object/2026ambj) near Lynds Bright Nebula 188 (LBN188)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 188 (LBN188) as this object's host. The 1.18962° (71.38′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T12:10:04Z · 8 days · 21.7 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.18962° · 71.38′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026ambj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=345.526333%20-0.501553&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 313. [AT2026ambo](https://www.wis-tns.org/object/2026ambo) near Lynds Bright Nebula 188 (LBN188)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 188 (LBN188) as this object's host. The 1.10832° (66.50′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T11:44:09Z · 14 days · 22.32 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.10832° · 66.50′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026ambo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=343.517333%20-0.412586&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 314. [AT2026ambv](https://www.wis-tns.org/object/2026ambv) near Lynds Bright Nebula 188 (LBN188)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 188 (LBN188) as this object's host. The 1.90232° (114.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T11:55:40Z · 13 days · 21.91 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.90232° · 114.14′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026ambv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=346.337917%200.590931&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 315. [AT2026amie](https://www.wis-tns.org/object/2026amie) near Lynds Bright Nebula 125 (LBN125)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 125 (LBN125) as this object's host. The 1.54223° (92.53′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T01:58:34Z · 13 days · 19.53 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 125 (LBN125)** · `LBN125` |
| Catalog display name | Lynds Bright Nebula 125 (LBN125) |
| Type / constellation | HII · Aquila |
| Catalog magnitude / angular size | — · 30′ × 5′ |
| Distance | — |
| Separation | 1.54223° · 92.53′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amie) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=309.1657907%201.9462489&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 316. [AT2026amjg](https://www.wis-tns.org/object/2026amjg) near Lynds Bright Nebula 761 (LBN761)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 761 (LBN761) as this object's host. The 1.18701° (71.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T07:41:51Z · 12 days · 20.52 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 761 (LBN761)** · `LBN761` |
| Catalog display name | Lynds Bright Nebula 761 (LBN761) |
| Type / constellation | HII · Taurus |
| Catalog magnitude / angular size | — · 140′ × 30′ |
| Distance | — |
| Separation | 1.18701° · 71.22′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amjg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=55.923191%2029.7544857&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 317. [AT2026amjh](https://www.wis-tns.org/object/2026amjh) near Lynds Dark Nebula 1579 (LDN1579)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Dark Nebula 1579 (LDN1579) as this object's host. The 1.68401° (101.04′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T08:07:11Z · 11 days · 20.35 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Dark Nebula 1579 (LDN1579)** · `LDN1579` |
| Catalog display name | Lynds Dark Nebula 1579 (LDN1579) |
| Type / constellation | Dark nebula · Orion |
| Catalog magnitude / angular size | — · 38.12′ × 38.12′ |
| Distance | — |
| Separation | 1.68401° · 101.04′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026amjh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=86.323404%2013.0641108&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 318. [TDE2026ainl](https://www.wis-tns.org/object/2026ainl) near IC 2973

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
| Discovery | 2026-11-03T11:46:04Z · 37 days · 19.67 g |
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

### 319. [AT2026aiyx](https://www.wis-tns.org/object/2026aiyx) near IC5251

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 18/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5251 as this object's host. The 1.73265° (103.96′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T19:58:05Z · 31 days · 19.09 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4526....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4526....1O/abstract) |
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
| Separation | 1.73265° · 103.96′ |
| Catalog description | extremely, excessively faint |

**Why it ranked:** unclassified transient candidate; older than 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aiyx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=340.5477704%2012.730873&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 320. [AT2026alua](https://www.wis-tns.org/object/2026alua) near Helix galaxy

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Helix galaxy as this object's host. The 0.56882° (34.13′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T22:48:00Z · 39 days · 21.11 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Helix galaxy** · `NGC2685` |
| Catalog display name | Helix galaxy |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 11.2 · 4.33′ × 2.31′ |
| Distance | 11,600 kpc |
| Separation | 0.56882° · 34.13′ |
| Catalog description | NGC 2685 is a lenticular and polar ring Seyfert Type 2 galaxy in the constellation Ursa Major. Its velocity with respect to the cosmic microwave background is 1003 ± 9 km/s, which corresponds to a Hubble distance of 48.2 ± 3.4 Mly (14.79 ± 1.05 Mpc). Additionally, eight non-redshift measurements give a distance of 42.56 ± 3.01 Mly (13.050 ± 0.924 Mpc). It was discovered by German astronomer Wilhelm Tempel on 18 August 1882. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alua) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=132.803917%2058.669189&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 321. [AT2026ambi](https://www.wis-tns.org/object/2026ambi) near IC 3

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 3 as this object's host. The 0.54146° (32.49′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-29T15:15:50Z · 42 days · 22.07 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.54146° · 32.49′ |
| Catalog description | IC 342 is an intermediate spiral galaxy in the constellation Camelopardalis, located relatively close to the Milky Way. Despite its size and actual brightness, its location behind dusty areas near the galactic equator makes it difficult to observe, leading to the nickname "The Hidden Galaxy", though it can readily be detected even with binoculars. If the galaxy were not obscured, it would be visible by naked eye. The dust makes it difficult to determine its precise distance; modern estimates range from about 7 million light-years (Mly) to about 11 Mly. The galaxy was discovered by William Frederick Denning in 1892. It is one of the brightest in the IC 342/Maffei Group, one of the closest galaxy groups to the Local Group. Edwin Hubble first thought it to be in the Local Group, but it was later determined not to be a member. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 3 has the different designation IC 342 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ambi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=3.19675%20-0.098636&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 322. [AT2026amfc](https://www.wis-tns.org/object/2026amfc) near NGC1398

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1398 as this object's host. The 0.61320° (36.79′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T07:48:12Z · 31 days · 23.71 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.61320° · 36.79′ |
| Catalog description | NGC 1398 is an isolated barred spiral galaxy exhibiting a double ring structure. It is located 65 million light years from the Earth, in the constellation of Fornax. The galaxy, with a diameter of approximately 292,000 light years, is bigger than the Milky Way. Over 100 billion stars are in the galaxy. The discovery credit for NGC 1398 is often given to Friedrich Winnecke of Karlsruhe, Germany, who observed it on 17 December 1868, while he was searching for comets. German astronomer Wilhelm Tempel had first observed it on 9 October 1861, but he did not publish his observation until 1882. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amfc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.192515%20-26.732946&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 323. [AT2026amhc](https://www.wis-tns.org/object/2026amhc) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 0.61112° (36.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-21T08:52:04Z · 80 days · 22.81 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.61112° · 36.67′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amhc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=51.9899375%20-30.4618795&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 324. [AT2026amqv](https://www.wis-tns.org/object/2026amqv) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.96680° (58.01′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-11T17:20:46Z · 60 days · 23.61 F062 |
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

### 325. [AT2026amsh](https://www.wis-tns.org/object/2026amsh) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.28728° (17.24′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-08T08:16:57Z · 32 days · 23.65 r |
| Latest public photometry | Not available in the staged feed |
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

### 326. [AT2026amta](https://www.wis-tns.org/object/2026amta) near NGC1187

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1187 as this object's host. The 0.78362° (47.02′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-02T13:50:58Z · 38 days · 20.11 L |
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

### 327. [AT2026amtf](https://www.wis-tns.org/object/2026amtf) near ESO 444-46

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify ESO 444-46 as this object's host. The 0.53447° (32.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-26T22:10:15Z · 45 days · 22.69 F062 |
| Latest public photometry | Not available in the staged feed |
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

### 328. [AT2026amup](https://www.wis-tns.org/object/2026amup) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 0.33405° (20.04′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-21T08:39:23Z · 80 days · 22.2 r |
| Latest public photometry | Not available in the staged feed |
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

### 329. [SN2026afdh](https://www.wis-tns.org/object/2026afdh) near NGC1147

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 13/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1147 as this object's host. The 1.51638° (90.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN IIn |
| Redshift | 0.187 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-07T02:37:54Z · 64 days · 20.09 L |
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
| Subject | **NGC1147** · `NGC1147` |
| Catalog display name | NGC1147 |
| Type / constellation | Nebula · Eridanus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.51638° · 90.98′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026afdh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=42.2746883%20-8.8613703&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 330. [AT2026alzx](https://www.wis-tns.org/object/2026alzx) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.27236° (76.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-22T08:26:52Z · 79 days · 23.48 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.27236° · 76.34′ |
| Catalog description | NGC 1425, also known as IC 1988, is a spiral galaxy around 71 million light-years away in the constellation Fornax. It was discovered by William Herschel on Oct 9, 1790, and it belongs to the Fornax cluster. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alzx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.0968449%20-29.6989334&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 331. [AT2026amct](https://www.wis-tns.org/object/2026amct) near IC1733

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1733 as this object's host. The 1.04650° (62.79′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T19:32:09Z · 39 days · 21.08 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1733** · `IC1733` |
| Catalog display name | IC1733 |
| Type / constellation | Galaxy · Triangulum |
| Catalog magnitude / angular size | 13 · 1.54′ × 1.43′ |
| Distance | 139,000 kpc |
| Separation | 1.04650° · 62.79′ |
| Catalog description | faint, very small in angular size, preceding (westward) / pretty (adv., before F. B. L, S) round, resolvable (mottled, not resolved) |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amct) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=27.101542%2034.013025&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 332. [AT2026amhe](https://www.wis-tns.org/object/2026amhe) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 1.47111° (88.27′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T08:16:41Z · 34 days · 22.45 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.47111° · 88.27′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amhe) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=50.5767984%20-30.3638837&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 333. [AT2026amki](https://www.wis-tns.org/object/2026amki) near IC 551

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 551 as this object's host. The 1.53856° (92.31′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T11:29:06Z · 35 days · 19.94 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 551** · `IC 551` |
| Catalog display name | IC 239 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | — · 0.81′ × 0.53′ |
| Distance | 36.8 ly |
| Separation | 1.53856° · 92.31′ |
| Catalog description | IC 239 is a spiral galaxy in the constellation Andromeda. The galaxy lies about 35 million light years away from Earth, which means, given its apparent dimensions, that IC 239 is approximately 50,000 light years across. It was discovered by Isaac Roberts in 1893. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 551 has the different designation IC 239 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amki) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=144.7276969%208.3847939&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 334. [AT2026amtw](https://www.wis-tns.org/object/2026amtw) near NGC1617

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1617 as this object's host. The 1.77128° (106.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T14:45:59Z · 39 days · 20.02 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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

### 335. [AT2026amuj](https://www.wis-tns.org/object/2026amuj) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.63374° (98.02′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-21T08:37:37Z · 80 days · 21.42 r |
| Latest public photometry | Not available in the staged feed |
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

### 336. [AT2026amun](https://www.wis-tns.org/object/2026amun) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 1.38405° (83.04′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-31T04:09:25Z · 40 days · 22.71 i |
| Latest public photometry | Not available in the staged feed |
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

### 337. [AT2026amvk](https://www.wis-tns.org/object/2026amvk) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.53282° (91.97′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:15:38Z · 41 days · 22.65 i |
| Latest public photometry | Not available in the staged feed |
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

### 338. [AT2026amwe](https://www.wis-tns.org/object/2026amwe) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.96172° (117.70′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-29T13:16:00Z · 42 days · 26.58 F158 |
| Latest public photometry | Not available in the staged feed |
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

### 339. [SN2026acjc](https://www.wis-tns.org/object/2026acjc) near Lynds Dark Nebula 1648 (LDN1648)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Dark Nebula 1648 (LDN1648) as this object's host. The 1.97714° (118.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ib |
| Redshift | 0.023 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-19T18:54:31Z · 82 days · 19.85 L |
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

### 340. [AT2026allt](https://www.wis-tns.org/object/2026allt) near Lynds Dark Nebula 1615 (LDN1615)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Dark Nebula 1615 (LDN1615) as this object's host. The 0.42775° (25.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T14:03:20Z · 35 days · 20.1 L |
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
| Subject | **Lynds Dark Nebula 1615 (LDN1615)** · `LDN1615` |
| Catalog display name | Lynds Dark Nebula 1615 (LDN1615) |
| Type / constellation | Dark nebula · Orion |
| Catalog magnitude / angular size | — · 19.62′ × 19.62′ |
| Distance | — |
| Separation | 0.42775° · 25.67′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026allt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=75.9534437%20-3.1079392&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 341. [AT2026alws](https://www.wis-tns.org/object/2026alws) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.17016° (70.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:13:02Z · 41 days · 22.12 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4958....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR4958....1S/abstract) |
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
| Separation | 1.17016° · 70.21′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alws) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.3395114%20-4.9891464&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 342. [AT2026amib](https://www.wis-tns.org/object/2026amib) near Blinking Planetary

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Blinking Planetary as this object's host. The 1.04288° (62.57′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-28T03:16:20Z · 43 days · 20.55 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Blinking Planetary** · `C15` |
| Catalog display name | Blinking Planetary |
| Type / constellation | Planetary nebula · Cygnus |
| Catalog magnitude / angular size | 9.8 · 2.3′ × 0.5′ |
| Distance | 1.09 kpc |
| Separation | 1.04288° · 62.57′ |
| Catalog description | NGC 6826 is a planetary nebula located in the constellation Cygnus. It is commonly referred to as the "Blinking Planetary", although many other nebulae exhibit such "blinking". When viewed through a small telescope, the brightness of the central star overwhelms the eye when viewed directly, obscuring the surrounding nebula. However, it can be viewed well using averted vision, which causes it to "blink" in and out of view as the observer's eye wanders. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amib) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=296.1770303%2049.4822512&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 343. [AT2026amlo](https://www.wis-tns.org/object/2026amlo) near IC4677

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4677 as this object's host. The 1.52781° (91.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-27T00:00:00Z · 74 days · 27.89 F200W |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.52781° · 91.67′ |
| Catalog description | The Cat's Eye Nebula is a planetary nebula in the northern constellation of Draco, discovered by William Herschel on February 15, 1786. It was the first planetary nebula whose spectrum was investigated by the English amateur astronomer William Huggins, demonstrating that planetary nebulae were gaseous and not stellar in nature. Structurally, the object has had high-resolution images by the Hubble Space Telescope revealing knots, jets, bubbles and complex arcs, being illuminated by the central hot planetary nebula nucleus (PNN). It is a well-studied object that has been observed from radio to X-ray wavelengths. At the centre of the Cat's Eye Nebula is a dying Wolf–Rayet star, the sort of which can be seen in the Webb Telescope's image of WR 124. The Cat's Eye Nebula's central star shines at magnitude +11.4. Hubble Space Telescope images show a sort of dart board pattern of concentric rings emanating outwards from the centre. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amlo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=268.483816%2065.170272&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 344. [AT2026amlp](https://www.wis-tns.org/object/2026amlp) near IC4677

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4677 as this object's host. The 1.51529° (90.92′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-27T00:00:00Z · 74 days · 27.25 F200W |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.51529° · 90.92′ |
| Catalog description | The Cat's Eye Nebula is a planetary nebula in the northern constellation of Draco, discovered by William Herschel on February 15, 1786. It was the first planetary nebula whose spectrum was investigated by the English amateur astronomer William Huggins, demonstrating that planetary nebulae were gaseous and not stellar in nature. Structurally, the object has had high-resolution images by the Hubble Space Telescope revealing knots, jets, bubbles and complex arcs, being illuminated by the central hot planetary nebula nucleus (PNN). It is a well-studied object that has been observed from radio to X-ray wavelengths. At the centre of the Cat's Eye Nebula is a dying Wolf–Rayet star, the sort of which can be seen in the Webb Telescope's image of WR 124. The Cat's Eye Nebula's central star shines at magnitude +11.4. Hubble Space Telescope images show a sort of dart board pattern of concentric rings emanating outwards from the centre. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amlp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=268.353791%2065.200435&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 345. [AT2026amlq](https://www.wis-tns.org/object/2026amlq) near IC4677

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4677 as this object's host. The 1.50728° (90.44′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-27T00:00:00Z · 74 days · 25.8 F200W |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.50728° · 90.44′ |
| Catalog description | The Cat's Eye Nebula is a planetary nebula in the northern constellation of Draco, discovered by William Herschel on February 15, 1786. It was the first planetary nebula whose spectrum was investigated by the English amateur astronomer William Huggins, demonstrating that planetary nebulae were gaseous and not stellar in nature. Structurally, the object has had high-resolution images by the Hubble Space Telescope revealing knots, jets, bubbles and complex arcs, being illuminated by the central hot planetary nebula nucleus (PNN). It is a well-studied object that has been observed from radio to X-ray wavelengths. At the centre of the Cat's Eye Nebula is a dying Wolf–Rayet star, the sort of which can be seen in the Webb Telescope's image of WR 124. The Cat's Eye Nebula's central star shines at magnitude +11.4. Hubble Space Telescope images show a sort of dart board pattern of concentric rings emanating outwards from the centre. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amlq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=268.360024%2065.208011&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 346. [AT2026amlr](https://www.wis-tns.org/object/2026amlr) near IC4677

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4677 as this object's host. The 1.49029° (89.42′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-27T00:00:00Z · 74 days · 27.17 F200W |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.49029° · 89.42′ |
| Catalog description | The Cat's Eye Nebula is a planetary nebula in the northern constellation of Draco, discovered by William Herschel on February 15, 1786. It was the first planetary nebula whose spectrum was investigated by the English amateur astronomer William Huggins, demonstrating that planetary nebulae were gaseous and not stellar in nature. Structurally, the object has had high-resolution images by the Hubble Space Telescope revealing knots, jets, bubbles and complex arcs, being illuminated by the central hot planetary nebula nucleus (PNN). It is a well-studied object that has been observed from radio to X-ray wavelengths. At the centre of the Cat's Eye Nebula is a dying Wolf–Rayet star, the sort of which can be seen in the Webb Telescope's image of WR 124. The Cat's Eye Nebula's central star shines at magnitude +11.4. Hubble Space Telescope images show a sort of dart board pattern of concentric rings emanating outwards from the centre. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amlr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=268.443755%2065.214532&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 347. [AT2026amls](https://www.wis-tns.org/object/2026amls) near IC4677

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4677 as this object's host. The 1.45983° (87.59′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-27T00:00:00Z · 74 days · 26.24 F200W |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.45983° · 87.59′ |
| Catalog description | The Cat's Eye Nebula is a planetary nebula in the northern constellation of Draco, discovered by William Herschel on February 15, 1786. It was the first planetary nebula whose spectrum was investigated by the English amateur astronomer William Huggins, demonstrating that planetary nebulae were gaseous and not stellar in nature. Structurally, the object has had high-resolution images by the Hubble Space Telescope revealing knots, jets, bubbles and complex arcs, being illuminated by the central hot planetary nebula nucleus (PNN). It is a well-studied object that has been observed from radio to X-ray wavelengths. At the centre of the Cat's Eye Nebula is a dying Wolf–Rayet star, the sort of which can be seen in the Webb Telescope's image of WR 124. The Cat's Eye Nebula's central star shines at magnitude +11.4. Hubble Space Telescope images show a sort of dart board pattern of concentric rings emanating outwards from the centre. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amls) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=268.339066%2065.261176&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 348. [AT2026amsm](https://www.wis-tns.org/object/2026amsm) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.53895° (92.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:13:02Z · 41 days · 22.2 i |
| Latest public photometry | Not available in the staged feed |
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

### 349. [AT2026amsn](https://www.wis-tns.org/object/2026amsn) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.17103° (70.26′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:13:02Z · 41 days · 22.65 i |
| Latest public photometry | Not available in the staged feed |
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

## Policy notes

- Discovery magnitude is not a current magnitude; candidates may have faded.
- Confirmed high-interest classifications, age ≤30 days, discovery magnitude ≤18.5, separation ≤0.25°, nearby galaxies, and recognizable catalog subjects raise the score.
- The 18.5–19.5 magnitude band remains lower-priority watch material.
- Known CVs, variable stars, AGN/QSOs, asteroids/minor planets, and artifacts are rejected.
- Candidates outside AstroGuide's catalog fields are not necessarily uninteresting; they are outside this deliberately scoped queue.
