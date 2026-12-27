# TNS transient opportunity review — 2026-12-26

> Review queue only. Nothing in this report is published as app-facing metadata or a notification.

AstroGuide catalog proximity is a smart-scope relevance filter. A **near-field match** is angular proximity only; it is not a host or physical association unless TNS explicitly supplies matching host evidence.

**Review evidence hash:** `7c2b0c014f1b2bd5`. This dated queue remains immutable evidence and keeps `reviewDecision` pending. Curated status lives in `transient-review-decisions-v1.json`; changed evidence resets an existing decision to pending. The generated runtime package includes only still-active approved decisions, so merging a synchronized review PR publishes that approved set through dynamic metadata.

## Summary

- 427 review opportunities: 12 urgent, 415 watch, 0 expired
- Recommendations: 10 approve, 417 hold, 0 reject
- 427 eligible opportunities retained; requested summary limit: all (no candidate truncation)
- 1402 staged rows collapsed to 1378 unique TNS objects (24 duplicate/change rows)
- 0 known contaminants rejected before cross-match

## Review queue

| Priority | Candidate | Type | Age | Disc. mag | AstroGuide subject | Separation | Relationship | Score | Action |
|---|---|---|---:|---:|---|---:|---|---:|---|
| urgent | [SN2026apeu](https://www.wis-tns.org/object/2026apeu) | SN II | 5 | 18.36 | IC4567 (Galaxy) | 0.00680° | near-field match | 100 | approve |
| urgent | [AT2026apxg](https://www.wis-tns.org/object/2026apxg) | transient_candidate | 2 | 15.73 | IC 772 (Galaxy) | 0.45510° | near-field match | 100 | hold |
| urgent | [SN2026aprn](https://www.wis-tns.org/object/2026aprn) | SN Ia | 3 | 17.93 | NGC 2207 / IC 2163 (Galaxy) | 1.60127° | near-field match | 98 | approve |
| urgent | [SN2026anwx](https://www.wis-tns.org/object/2026anwx) | SN Ia | 10 | 18.28 | NGC4546 (Galaxy) | 1.56486° | near-field match | 90 | approve |
| urgent | [AT2026aopp](https://www.wis-tns.org/object/2026aopp) | transient_candidate | 6 | 17.95 | SN 1994I (Galaxy) | 1.64632° | near-field match | 83 | approve |
| urgent | [AT2026aoxe](https://www.wis-tns.org/object/2026aoxe) | transient_candidate | 5 | 17.68 | IC 914 (Galaxy) | 1.44825° | near-field match | 83 | hold |
| urgent | [AT2026aqhp](https://www.wis-tns.org/object/2026aqhp) | transient_candidate | 1 | 18.28 | NGC 3561 (Galaxy) | 1.70771° | near-field match | 83 | approve |
| urgent | [SN2026alrt](https://www.wis-tns.org/object/2026alrt) | SN Ic | 28 | 17.79 | NGC2241 (Open cluster) | 1.80884° | near-field match | 80 | approve |
| urgent | [AT2026anxf](https://www.wis-tns.org/object/2026anxf) | transient_candidate | 11 | 18.35 | NGC 157 (Galaxy) | 1.09032° | near-field match | 75 | approve |
| urgent | [AT2026aoti](https://www.wis-tns.org/object/2026aoti) | transient_candidate | 6 | 18.45 | IC1140 (Nebula) | 1.78717° | near-field match | 73 | approve |
| urgent | [AT2026aoua](https://www.wis-tns.org/object/2026aoua) | transient_candidate | 6 | 17.67 | Melotte 124 (MEL124) (Globular cluster) | 1.52709° | near-field match | 73 | approve |
| urgent | [AT2026aqgs](https://www.wis-tns.org/object/2026aqgs) | transient_candidate | 3 | 17.84 | Lynds Bright Nebula 1064 (LBN1064) (HII) | 0.46750° | near-field match | 72 | approve |
| watch | [AT2026apax](https://www.wis-tns.org/object/2026apax) | transient_candidate | 5 | 18.68 | Caldwell 51 (C51) (Galaxy) | 0.14792° | near-field match | 93 | hold |
| watch | [SN2026amgv](https://www.wis-tns.org/object/2026amgv) | SN II | 20 | 18.72 | NGC5746 (Galaxy) | 0.75150° | near-field match | 87 | hold |
| watch | [SN2026anep](https://www.wis-tns.org/object/2026anep) | SN Ia | 14 | 19.29 | IC 3075 (Galaxy) | 0.52714° | near-field match | 87 | hold |
| watch | [SN2026annb](https://www.wis-tns.org/object/2026annb) | SN Ia | 11 | 19.35 | IC 173 (Galaxy) | 0.34181° | near-field match | 87 | hold |
| watch | [AT2026aowq](https://www.wis-tns.org/object/2026aowq) | transient_candidate | 6 | 19.03 | IC5268 (Nebula) | 0.22814° | near-field match | 83 | hold |
| watch | [SN2026alrz](https://www.wis-tns.org/object/2026alrz) | SN Ia | 24 | 19.25 | NGC 2782 (Galaxy) | 1.99500° | near-field match | 80 | hold |
| watch | [SN2026alvp](https://www.wis-tns.org/object/2026alvp) | SN Ia | 25 | 19.21 | NGC1232 (Galaxy) | 1.66673° | near-field match | 80 | hold |
| watch | [SN2026amvm](https://www.wis-tns.org/object/2026amvm) | SN Ia | 20 | 19.42 | NGC3705 (Galaxy) | 1.97370° | near-field match | 80 | hold |
| watch | [AT2026aosm](https://www.wis-tns.org/object/2026aosm) | transient_candidate | 6 | 19.26 | NGC3892 (Galaxy) | 0.60451° | near-field match | 80 | hold |
| watch | [AT2026aosp](https://www.wis-tns.org/object/2026aosp) | transient_candidate | 6 | 19.4 | NGC4981 (Galaxy) | 0.48007° | near-field match | 80 | hold |
| watch | [AT2026aote](https://www.wis-tns.org/object/2026aote) | transient_candidate | 6 | 19.19 | NGC3981 (Galaxy) | 0.38915° | near-field match | 80 | hold |
| watch | [AT2026apad](https://www.wis-tns.org/object/2026apad) | transient_candidate | 6 | 19.22 | IC2106 (Galaxy) | 0.72021° | near-field match | 80 | hold |
| watch | [AT2026apea](https://www.wis-tns.org/object/2026apea) | transient_candidate | 5 | 18.88 | NGC 5473 (Galaxy) | 0.89980° | near-field match | 80 | hold |
| watch | [AT2026aopo](https://www.wis-tns.org/object/2026aopo) | transient_candidate | 7 | 18.58 | Lynds Bright Nebula 450 (LBN450) (HII) | 0.13083° | near-field match | 75 | hold |
| watch | [AT2026aosd](https://www.wis-tns.org/object/2026aosd) | transient_candidate | 6 | 18.98 | IC2623 (Galaxy) | 1.55489° | near-field match | 73 | hold |
| watch | [AT2026aosl](https://www.wis-tns.org/object/2026aosl) | transient_candidate | 7 | 19.29 | NGC4214 (Galaxy) | 1.36323° | near-field match | 73 | hold |
| watch | [AT2026aotj](https://www.wis-tns.org/object/2026aotj) | transient_candidate | 6 | 19.28 | Local Group (Galaxy) | 1.94557° | near-field match | 73 | hold |
| watch | [AT2026aotx](https://www.wis-tns.org/object/2026aotx) | transient_candidate | 6 | 19.48 | IC1158 (Galaxy) | 1.89023° | near-field match | 73 | hold |
| watch | [AT2026aowe](https://www.wis-tns.org/object/2026aowe) | transient_candidate | 5 | 18.5 | NGC1087 (Galaxy) | 1.06782° | near-field match | 73 | hold |
| watch | [AT2026apbc](https://www.wis-tns.org/object/2026apbc) | transient_candidate | 5 | 19.32 | Caldwell 44 (C44) (Galaxy) | 1.17659° | near-field match | 73 | hold |
| watch | [AT2026apbw](https://www.wis-tns.org/object/2026apbw) | transient_candidate | 5 | 19.2 | NGC3672 (Galaxy) | 1.75278° | near-field match | 73 | hold |
| watch | [AT2026apbx](https://www.wis-tns.org/object/2026apbx) | transient_candidate | 5 | 19.25 | IC630 (Galaxy) | 1.41199° | near-field match | 73 | hold |
| watch | [AT2026aprw](https://www.wis-tns.org/object/2026aprw) | transient_candidate | 5 | 19.72 | IC 1776 (Galaxy) | 0.14575° | near-field match | 73 | hold |
| watch | [AT2026aqeh](https://www.wis-tns.org/object/2026aqeh) | transient_candidate | 1 | 22.91 | NGC2442 (Galaxy) | 0.10461° | near-field match | 73 | hold |
| watch | [AT2026aqhi](https://www.wis-tns.org/object/2026aqhi) | transient_candidate | 1 | 18.57 | IC 921 (Galaxy) | 1.84194° | near-field match | 73 | hold |
| watch | [AT2026anop](https://www.wis-tns.org/object/2026anop) | transient_candidate | 11 | 18.89 | IC 4168 (Galaxy) | 0.54225° | near-field match | 72 | hold |
| watch | [AT2026aosc](https://www.wis-tns.org/object/2026aosc) | transient_candidate | 21 | 19.5 | IC4216 (Galaxy) | 0.88305° | near-field match | 72 | hold |
| watch | [AT2026aotw](https://www.wis-tns.org/object/2026aotw) | transient_candidate | 29 | 18.52 | NGC5493 (Galaxy) | 0.90669° | near-field match | 72 | hold |
| watch | [SN2026anzp](https://www.wis-tns.org/object/2026anzp) | SN Ia | 8 | 19.06 | IC1538 (Nebula) | 1.71081° | near-field match | 70 | hold |
| watch | [AT2026amwa](https://www.wis-tns.org/object/2026amwa) | transient_candidate | 17 | 18.83 | IC5362 (Galaxy) | 1.03665° | near-field match | 65 | hold |
| watch | [AT2026ango](https://www.wis-tns.org/object/2026ango) | transient_candidate | 13 | 18.8 | IC 739 (Galaxy) | 1.85301° | near-field match | 65 | hold |
| watch | [AT2026aoyr](https://www.wis-tns.org/object/2026aoyr) | transient_candidate | 25 | 23.73 | NGC1527 (Galaxy) | 0.07171° | near-field match | 65 | hold |
| watch | [AT2026aprt](https://www.wis-tns.org/object/2026aprt) | transient_candidate | 21 | 17.34 | IC4392 (Nebula) | 1.68967° | near-field match | 65 | hold |
| watch | [AT2026apzj](https://www.wis-tns.org/object/2026apzj) | transient_candidate | 11 | 20.66 | NGC864 (Galaxy) | 0.06694° | near-field match | 65 | hold |
| watch | [AT2026aqhq](https://www.wis-tns.org/object/2026aqhq) | transient_candidate | 1 | 17.99 | Lynds Bright Nebula 751 (LBN751) (HII) | 1.31481° | near-field match | 65 | hold |
| watch | [AT2026aqeg](https://www.wis-tns.org/object/2026aqeg) | transient_candidate | 1 | 22.54 | Butterfly nebula (reflection nebula) | 0.14649° | near-field match | 63 | hold |
| watch | [AT2026aqhj](https://www.wis-tns.org/object/2026aqhj) | transient_candidate | 1 | 18.96 | IC1538 (Nebula) | 1.66138° | near-field match | 63 | hold |
| watch | [SN2026amak](https://www.wis-tns.org/object/2026amak) | SN Ia | 23 | 19.66 | NGC3301 (Galaxy) | 1.54059° | near-field match | 60 | hold |
| watch | [SN2026amfo](https://www.wis-tns.org/object/2026amfo) | SN Ia | 20 | 19.8 | NGC3953 (Galaxy) | 1.40605° | near-field match | 60 | hold |
| watch | [AT2026aodv](https://www.wis-tns.org/object/2026aodv) | transient_candidate | 7 | 19.56 | NGC3198 (Galaxy) | 0.74125° | near-field match | 60 | hold |
| watch | [AT2026aotz](https://www.wis-tns.org/object/2026aotz) | transient_candidate | 7 | 19.78 | NGC5713 (Galaxy) | 0.52056° | near-field match | 60 | hold |
| watch | [AT2026aowj](https://www.wis-tns.org/object/2026aowj) | transient_candidate | 6 | 20.03 | IC93 (Galaxy) | 0.89432° | near-field match | 60 | hold |
| watch | [AT2026aoxh](https://www.wis-tns.org/object/2026aoxh) | transient_candidate | 7 | 19.65 | NGC5033 (Galaxy) | 0.63494° | near-field match | 60 | hold |
| watch | [AT2026aoxp](https://www.wis-tns.org/object/2026aoxp) | transient_candidate | 7 | 19.75 | IC 1011 (Galaxy) | 0.89754° | near-field match | 60 | hold |
| watch | [AT2026aozj](https://www.wis-tns.org/object/2026aozj) | transient_candidate | 5 | 22.27 | NGC1395 (Galaxy) | 0.45974° | near-field match | 60 | hold |
| watch | [AT2026aozn](https://www.wis-tns.org/object/2026aozn) | transient_candidate | 5 | 23.09 | NGC1332 (Galaxy) | 0.84781° | near-field match | 60 | hold |
| watch | [AT2026apal](https://www.wis-tns.org/object/2026apal) | transient_candidate | 5 | 21.3 | NGC2822 (Galaxy) | 0.99587° | near-field match | 60 | hold |
| watch | [AT2026apan](https://www.wis-tns.org/object/2026apan) | transient_candidate | 5 | 20.85 | NGC2822 (Galaxy) | 0.66393° | near-field match | 60 | hold |
| watch | [AT2026apby](https://www.wis-tns.org/object/2026apby) | transient_candidate | 5 | 19.9 | NGC3511 (Galaxy) | 0.39406° | near-field match | 60 | hold |
| watch | [AT2026appa](https://www.wis-tns.org/object/2026appa) | transient_candidate | 7 | 23.03 | NGC1433 (Galaxy) | 0.87378° | near-field match | 60 | hold |
| watch | [AT2026apqf](https://www.wis-tns.org/object/2026apqf) | transient_candidate | 7 | 22.85 | IC1914 (Galaxy) | 0.63248° | near-field match | 60 | hold |
| watch | [AT2026apru](https://www.wis-tns.org/object/2026apru) | transient_candidate | 5 | 20.18 | IC 40 (Galaxy) | 0.38039° | near-field match | 60 | hold |
| watch | [AT2026aqcx](https://www.wis-tns.org/object/2026aqcx) | transient_candidate | 1 | 21.7 | IC2200 (Galaxy) | 0.92584° | near-field match | 60 | hold |
| watch | [AT2026aqdi](https://www.wis-tns.org/object/2026aqdi) | transient_candidate | 1 | 21.73 | IC2200 (Galaxy) | 0.40902° | near-field match | 60 | hold |
| watch | [AT2026aqdl](https://www.wis-tns.org/object/2026aqdl) | transient_candidate | 1 | 21.32 | IC2202 (Galaxy) | 0.47239° | near-field match | 60 | hold |
| watch | [AT2026aqfy](https://www.wis-tns.org/object/2026aqfy) | transient_candidate | 1 | 21.8 | IC2200 (Galaxy) | 0.96336° | near-field match | 60 | hold |
| watch | [SN2026anoo](https://www.wis-tns.org/object/2026anoo) | SN Ia | 11 | 20.01 | IC 2109 (Star) | 0.49280° | near-field match | 57 | hold |
| watch | [AT2026aowb](https://www.wis-tns.org/object/2026aowb) | transient_candidate | 6 | 19.25 | Lynds Bright Nebula 1043 (LBN1043) (HII) | 1.43396° | near-field match | 55 | hold |
| watch | [AT2026aowp](https://www.wis-tns.org/object/2026aowp) | transient_candidate | 6 | 18.52 | Lynds Bright Nebula 891 (LBN891) (HII) | 1.74379° | near-field match | 55 | hold |
| watch | [AT2026aptr](https://www.wis-tns.org/object/2026aptr) | transient_candidate | 26 | 25.29 | Hole in a Cluster (Open cluster) | 0.16535° | near-field match | 55 | hold |
| watch | [AT2026aptv](https://www.wis-tns.org/object/2026aptv) | transient_candidate | 19 | 19.38 | NGC3176 (Nebula) | 1.16918° | near-field match | 55 | hold |
| watch | [AT2026apsk](https://www.wis-tns.org/object/2026apsk) | transient_candidate | 8 | 19.33 | Lynds Bright Nebula 906 (LBN906) (HII) | 0.99218° | near-field match | 54 | hold |
| watch | [AT2026aopw](https://www.wis-tns.org/object/2026aopw) | transient_candidate | 6 | 19.53 | NGC4026 (Galaxy) | 1.05260° | near-field match | 53 | hold |
| watch | [AT2026apam](https://www.wis-tns.org/object/2026apam) | transient_candidate | 5 | 20.32 | NGC2822 (Galaxy) | 1.15106° | near-field match | 53 | hold |
| watch | [AT2026apff](https://www.wis-tns.org/object/2026apff) | transient_candidate | 5 | 19.88 | NGC3887 (Galaxy) | 1.83858° | near-field match | 53 | hold |
| watch | [AT2026apfg](https://www.wis-tns.org/object/2026apfg) | transient_candidate | 5 | 20.1 | NGC3672 (Galaxy) | 1.15204° | near-field match | 53 | hold |
| watch | [AT2026apov](https://www.wis-tns.org/object/2026apov) | transient_candidate | 7 | 22.15 | NGC1511 (Galaxy) | 1.18305° | near-field match | 53 | hold |
| watch | [AT2026apow](https://www.wis-tns.org/object/2026apow) | transient_candidate | 7 | 21.95 | IC 2103 (Galaxy) | 1.68437° | near-field match | 53 | hold |
| watch | [AT2026appg](https://www.wis-tns.org/object/2026appg) | transient_candidate | 7 | 22.61 | IC1914 (Galaxy) | 1.34071° | near-field match | 53 | hold |
| watch | [AT2026appk](https://www.wis-tns.org/object/2026appk) | transient_candidate | 7 | 21.67 | IC1914 (Galaxy) | 1.62310° | near-field match | 53 | hold |
| watch | [AT2026appv](https://www.wis-tns.org/object/2026appv) | transient_candidate | 7 | 20.63 | Triangulum Galaxy (Galaxy) | 1.86453° | near-field match | 53 | hold |
| watch | [AT2026apuh](https://www.wis-tns.org/object/2026apuh) | transient_candidate | 4 | 25.59 | NGC6340 (Galaxy) | 1.99794° | near-field match | 53 | hold |
| watch | [AT2026apuj](https://www.wis-tns.org/object/2026apuj) | transient_candidate | 4 | 26.35 | NGC6340 (Galaxy) | 1.88090° | near-field match | 53 | hold |
| watch | [AT2026aqas](https://www.wis-tns.org/object/2026aqas) | transient_candidate | 1 | 21.89 | IC2200 (Galaxy) | 1.92501° | near-field match | 53 | hold |
| watch | [AT2026aqbj](https://www.wis-tns.org/object/2026aqbj) | transient_candidate | 1 | 21.52 | NGC2442 (Galaxy) | 1.75928° | near-field match | 53 | hold |
| watch | [AT2026aqbk](https://www.wis-tns.org/object/2026aqbk) | transient_candidate | 1 | 22.07 | NGC2640 (Galaxy) | 1.02545° | near-field match | 53 | hold |
| watch | [AT2026aqcb](https://www.wis-tns.org/object/2026aqcb) | transient_candidate | 1 | 21.65 | IC2200 (Galaxy) | 1.34171° | near-field match | 53 | hold |
| watch | [AT2026aqdd](https://www.wis-tns.org/object/2026aqdd) | transient_candidate | 1 | 22.2 | IC2202 (Galaxy) | 1.43356° | near-field match | 53 | hold |
| watch | [AT2026aqew](https://www.wis-tns.org/object/2026aqew) | transient_candidate | 1 | 21.97 | IC2200 (Galaxy) | 1.76789° | near-field match | 53 | hold |
| watch | [AT2026aqfh](https://www.wis-tns.org/object/2026aqfh) | transient_candidate | 1 | 22.1 | IC2202 (Galaxy) | 1.95159° | near-field match | 53 | hold |
| watch | [AT2026aqfq](https://www.wis-tns.org/object/2026aqfq) | transient_candidate | 1 | 21.11 | IC2200 (Galaxy) | 1.14649° | near-field match | 53 | hold |
| watch | [AT2026aqfw](https://www.wis-tns.org/object/2026aqfw) | transient_candidate | 1 | 22.18 | NGC2442 (Galaxy) | 1.15922° | near-field match | 53 | hold |
| watch | [AT2026aqga](https://www.wis-tns.org/object/2026aqga) | transient_candidate | 1 | 21.89 | NGC2434 (Galaxy) | 1.32682° | near-field match | 53 | hold |
| watch | [AT2026alce](https://www.wis-tns.org/object/2026alce) | transient_candidate | 30 | 19.6 | NGC3319 (Galaxy) | 0.88341° | near-field match | 52 | hold |
| watch | [AT2026alkq](https://www.wis-tns.org/object/2026alkq) | transient_candidate | 27 | 20.03 | NGC1187 (Galaxy) | 0.89462° | near-field match | 52 | hold |
| watch | [AT2026amwk](https://www.wis-tns.org/object/2026amwk) | transient_candidate | 17 | 19.73 | IC148 (Galaxy) | 0.63300° | near-field match | 52 | hold |
| watch | [AT2026aops](https://www.wis-tns.org/object/2026aops) | transient_candidate | 16 | 20.34 | IC467 (Galaxy) | 0.97141° | near-field match | 52 | hold |
| watch | [AT2026aoqm](https://www.wis-tns.org/object/2026aoqm) | transient_candidate | 16 | 22.16 | NGC3521 (Galaxy) | 0.93148° | near-field match | 52 | hold |
| watch | [AT2026aotd](https://www.wis-tns.org/object/2026aotd) | transient_candidate | 21 | 20.22 | IC 1827 (Galaxy) | 0.89534° | near-field match | 52 | hold |
| watch | [AT2026aoup](https://www.wis-tns.org/object/2026aoup) | transient_candidate | 25 | 23.55 | IC2000 (Galaxy) | 0.30640° | near-field match | 52 | hold |
| watch | [AT2026aovy](https://www.wis-tns.org/object/2026aovy) | transient_candidate | 9 | 22.64 | IC2000 (Galaxy) | 0.73952° | near-field match | 52 | hold |
| watch | [AT2026aowg](https://www.wis-tns.org/object/2026aowg) | transient_candidate | 11 | 20.22 | IC5338 (Galaxy) | 0.53239° | near-field match | 52 | hold |
| watch | [AT2026aows](https://www.wis-tns.org/object/2026aows) | transient_candidate | 27 | 19.84 | IC3521 (Galaxy) | 0.52765° | near-field match | 52 | hold |
| watch | [AT2026aoxm](https://www.wis-tns.org/object/2026aoxm) | transient_candidate | 20 | 24.4 | IC2000 (Galaxy) | 0.56066° | near-field match | 52 | hold |
| watch | [AT2026aoyq](https://www.wis-tns.org/object/2026aoyq) | transient_candidate | 20 | 23.36 | NGC1527 (Galaxy) | 0.90908° | near-field match | 52 | hold |
| watch | [AT2026aoys](https://www.wis-tns.org/object/2026aoys) | transient_candidate | 20 | 24.35 | NGC1398 (Galaxy) | 0.73654° | near-field match | 52 | hold |
| watch | [AT2026aozf](https://www.wis-tns.org/object/2026aozf) | transient_candidate | 9 | 23.05 | IC2000 (Galaxy) | 0.69875° | near-field match | 52 | hold |
| watch | [AT2026aozg](https://www.wis-tns.org/object/2026aozg) | transient_candidate | 9 | 22.83 | IC2000 (Galaxy) | 0.56659° | near-field match | 52 | hold |
| watch | [AT2026aozw](https://www.wis-tns.org/object/2026aozw) | transient_candidate | 27 | 23.69 | NGC1527 (Galaxy) | 0.86828° | near-field match | 52 | hold |
| watch | [AT2026apbb](https://www.wis-tns.org/object/2026apbb) | transient_candidate | 12 | 20.11 | IC 19 (Galaxy) | 0.84486° | near-field match | 52 | hold |
| watch | [AT2026apsw](https://www.wis-tns.org/object/2026apsw) | transient_candidate | 14 | 22.97 | IC 70 (Galaxy) | 0.80177° | near-field match | 52 | hold |
| watch | [AT2026apsz](https://www.wis-tns.org/object/2026apsz) | transient_candidate | 14 | 22.95 | IC 74 (Galaxy) | 0.96301° | near-field match | 52 | hold |
| watch | [AT2026apuq](https://www.wis-tns.org/object/2026apuq) | transient_candidate | 11 | 20.75 | IC 876 (Galaxy) | 0.71792° | near-field match | 52 | hold |
| watch | [SN2026akpx](https://www.wis-tns.org/object/2026akpx) | SN II | 34 | 19.36 | NGC4208 (Galaxy) | 0.33686° | near-field match | 50 | hold |
| watch | [SN2026amff](https://www.wis-tns.org/object/2026amff) | SN Ia | 29 | 19.55 | IC3133 (Nebula) | 1.88165° | near-field match | 50 | hold |
| watch | [SN2026amhv](https://www.wis-tns.org/object/2026amhv) | SN Ia | 20 | 19.62 | NGC7453 (Nebula) | 1.94538° | near-field match | 50 | hold |
| watch | [SN2026anol](https://www.wis-tns.org/object/2026anol) | SN Ia | 11 | 19.63 | NGC2433 (Nebula) | 1.40051° | near-field match | 50 | hold |
| watch | [AT2026apfd](https://www.wis-tns.org/object/2026apfd) | transient_candidate | 5 | 19.85 | IC2962 (Nebula) | 0.65556° | near-field match | 50 | hold |
| watch | [AT2026apoz](https://www.wis-tns.org/object/2026apoz) | transient_candidate | 7 | 21.57 | NGC1557 (Open cluster) | 0.80468° | near-field match | 50 | hold |
| watch | [AT2026appc](https://www.wis-tns.org/object/2026appc) | transient_candidate | 7 | 22.19 | IC1988 (Nebula) | 0.92286° | near-field match | 50 | hold |
| watch | [AT2026appn](https://www.wis-tns.org/object/2026appn) | transient_candidate | 7 | 22.1 | NGC1557 (Open cluster) | 0.89554° | near-field match | 50 | hold |
| watch | [AT2026appo](https://www.wis-tns.org/object/2026appo) | transient_candidate | 7 | 23.04 | NGC1252 (Open cluster) | 0.94068° | near-field match | 50 | hold |
| watch | [AT2026apyp](https://www.wis-tns.org/object/2026apyp) | transient_candidate | 5 | 20.45 | IC2195 (Nebula) | 0.79510° | near-field match | 50 | hold |
| watch | [AT2026aqan](https://www.wis-tns.org/object/2026aqan) | transient_candidate | 1 | 22.95 | Butterfly nebula (reflection nebula) | 0.50086° | near-field match | 50 | hold |
| watch | [AT2026aqao](https://www.wis-tns.org/object/2026aqao) | transient_candidate | 1 | 21.82 | Caldwell 96 (C96) (Open cluster) | 0.76982° | near-field match | 50 | hold |
| watch | [AT2026aqbf](https://www.wis-tns.org/object/2026aqbf) | transient_candidate | 1 | 22.42 | Butterfly nebula (reflection nebula) | 0.82343° | near-field match | 50 | hold |
| watch | [AT2026aqbt](https://www.wis-tns.org/object/2026aqbt) | transient_candidate | 1 | 21.86 | IC2195 (Nebula) | 0.56175° | near-field match | 50 | hold |
| watch | [AT2026aqbz](https://www.wis-tns.org/object/2026aqbz) | transient_candidate | 1 | 22.05 | IC2195 (Nebula) | 0.59756° | near-field match | 50 | hold |
| watch | [AT2026aqce](https://www.wis-tns.org/object/2026aqce) | transient_candidate | 1 | 22.47 | NGC894 (Nebula) | 0.61045° | near-field match | 50 | hold |
| watch | [AT2026aqcg](https://www.wis-tns.org/object/2026aqcg) | transient_candidate | 1 | 20.58 | Caldwell 96 (C96) (Open cluster) | 0.61517° | near-field match | 50 | hold |
| watch | [AT2026aqco](https://www.wis-tns.org/object/2026aqco) | transient_candidate | 1 | 20.5 | Caldwell 96 (C96) (Open cluster) | 0.58379° | near-field match | 50 | hold |
| watch | [AT2026aqdg](https://www.wis-tns.org/object/2026aqdg) | transient_candidate | 1 | 22.2 | Butterfly nebula (reflection nebula) | 0.39865° | near-field match | 50 | hold |
| watch | [AT2026aqdx](https://www.wis-tns.org/object/2026aqdx) | transient_candidate | 1 | 23.08 | IC2195 (Nebula) | 0.72208° | near-field match | 50 | hold |
| watch | [AT2026aqdy](https://www.wis-tns.org/object/2026aqdy) | transient_candidate | 1 | 23.05 | NGC894 (Nebula) | 0.46450° | near-field match | 50 | hold |
| watch | [AT2026aqeo](https://www.wis-tns.org/object/2026aqeo) | transient_candidate | 1 | 23.12 | NGC894 (Nebula) | 0.73813° | near-field match | 50 | hold |
| watch | [AT2026aqfr](https://www.wis-tns.org/object/2026aqfr) | transient_candidate | 1 | 22.19 | NGC894 (Nebula) | 0.53281° | near-field match | 50 | hold |
| watch | [AT2026aqhu](https://www.wis-tns.org/object/2026aqhu) | transient_candidate | 7 | 22.2 | IC2195 (Nebula) | 0.91078° | near-field match | 50 | hold |
| watch | [AT2026alza](https://www.wis-tns.org/object/2026alza) | transient_candidate | 21 | 19.62 | IC625 (Galaxy) | 1.41558° | near-field match | 45 | hold |
| watch | [AT2026aopy](https://www.wis-tns.org/object/2026aopy) | transient_candidate | 10 | 20.83 | IC 478 (Galaxy) | 1.99293° | near-field match | 45 | hold |
| watch | [AT2026aoqh](https://www.wis-tns.org/object/2026aoqh) | transient_candidate | 16 | 22.17 | NGC3169 (Galaxy) | 1.29515° | near-field match | 45 | hold |
| watch | [AT2026aoqk](https://www.wis-tns.org/object/2026aoqk) | transient_candidate | 16 | 22.28 | IC 632 (Galaxy) | 1.38628° | near-field match | 45 | hold |
| watch | [AT2026aoql](https://www.wis-tns.org/object/2026aoql) | transient_candidate | 16 | 22.73 | IC 632 (Galaxy) | 1.22750° | near-field match | 45 | hold |
| watch | [AT2026aoqo](https://www.wis-tns.org/object/2026aoqo) | transient_candidate | 16 | 22.06 | IC 673 (Galaxy) | 1.11426° | near-field match | 45 | hold |
| watch | [AT2026aoqp](https://www.wis-tns.org/object/2026aoqp) | transient_candidate | 16 | 22.35 | NGC3640 (Galaxy) | 1.40386° | near-field match | 45 | hold |
| watch | [AT2026aoqq](https://www.wis-tns.org/object/2026aoqq) | transient_candidate | 16 | 22.39 | NGC3640 (Galaxy) | 1.80117° | near-field match | 45 | hold |
| watch | [AT2026aorl](https://www.wis-tns.org/object/2026aorl) | transient_candidate | 10 | 20.19 | IC 2569 (Galaxy) | 1.06858° | near-field match | 45 | hold |
| watch | [AT2026aorn](https://www.wis-tns.org/object/2026aorn) | transient_candidate | 21 | 20.33 | NGC3245 (Galaxy) | 1.88161° | near-field match | 45 | hold |
| watch | [AT2026aose](https://www.wis-tns.org/object/2026aose) | transient_candidate | 26 | 23.39 | NGC1527 (Galaxy) | 1.44274° | near-field match | 45 | hold |
| watch | [AT2026aosk](https://www.wis-tns.org/object/2026aosk) | transient_candidate | 20 | 24.01 | NGC1425 (Galaxy) | 1.86010° | near-field match | 45 | hold |
| watch | [AT2026aosy](https://www.wis-tns.org/object/2026aosy) | transient_candidate | 10 | 19.85 | IC 943 (Galaxy) | 1.44155° | near-field match | 45 | hold |
| watch | [AT2026aotu](https://www.wis-tns.org/object/2026aotu) | transient_candidate | 25 | 27.49 | NGC6340 (Galaxy) | 1.84304° | near-field match | 45 | hold |
| watch | [AT2026aouu](https://www.wis-tns.org/object/2026aouu) | transient_candidate | 20 | 23 | NGC1398 (Galaxy) | 1.00990° | near-field match | 45 | hold |
| watch | [AT2026aovf](https://www.wis-tns.org/object/2026aovf) | transient_candidate | 16 | 20.53 | IC1875 (Galaxy) | 1.25390° | near-field match | 45 | hold |
| watch | [AT2026aovm](https://www.wis-tns.org/object/2026aovm) | transient_candidate | 29 | 22.52 | NGC1398 (Galaxy) | 1.22043° | near-field match | 45 | hold |
| watch | [AT2026aowx](https://www.wis-tns.org/object/2026aowx) | transient_candidate | 29 | 23.01 | NGC1527 (Galaxy) | 1.03751° | near-field match | 45 | hold |
| watch | [AT2026aowy](https://www.wis-tns.org/object/2026aowy) | transient_candidate | 19 | 19.9 | IC724 (Galaxy) | 1.80208° | near-field match | 45 | hold |
| watch | [AT2026aoxa](https://www.wis-tns.org/object/2026aoxa) | transient_candidate | 11 | 20.39 | IC 536 (Galaxy) | 1.45964° | near-field match | 45 | hold |
| watch | [AT2026aoxc](https://www.wis-tns.org/object/2026aoxc) | transient_candidate | 10 | 20.28 | NGC 3377 (Galaxy) | 1.91820° | near-field match | 45 | hold |
| watch | [AT2026aoyy](https://www.wis-tns.org/object/2026aoyy) | transient_candidate | 20 | 23.65 | NGC3166 (Galaxy) | 1.87377° | near-field match | 45 | hold |
| watch | [AT2026aoze](https://www.wis-tns.org/object/2026aoze) | transient_candidate | 12 | 23.34 | NGC1425 (Galaxy) | 1.81414° | near-field match | 45 | hold |
| watch | [AT2026aozk](https://www.wis-tns.org/object/2026aozk) | transient_candidate | 17 | 22.93 | IC 5374 (Galaxy) | 1.87000° | near-field match | 45 | hold |
| watch | [AT2026aozl](https://www.wis-tns.org/object/2026aozl) | transient_candidate | 17 | 22.25 | NGC3169 (Galaxy) | 1.68277° | near-field match | 45 | hold |
| watch | [AT2026aozr](https://www.wis-tns.org/object/2026aozr) | transient_candidate | 29 | 23.12 | NGC1527 (Galaxy) | 1.12364° | near-field match | 45 | hold |
| watch | [AT2026aozz](https://www.wis-tns.org/object/2026aozz) | transient_candidate | 17 | 24.3 | NGC1527 (Galaxy) | 1.33833° | near-field match | 45 | hold |
| watch | [AT2026apbj](https://www.wis-tns.org/object/2026apbj) | transient_candidate | 25 | 24.75 | NGC1527 (Galaxy) | 1.56852° | near-field match | 45 | hold |
| watch | [AT2026apqa](https://www.wis-tns.org/object/2026apqa) | transient_candidate | 27 | 20.04 | IC2951 (Galaxy) | 1.22905° | near-field match | 45 | hold |
| watch | [AT2026apqp](https://www.wis-tns.org/object/2026apqp) | transient_candidate | 20 | 27 | NGC6340 (Galaxy) | 1.97250° | near-field match | 45 | hold |
| watch | [AT2026apqr](https://www.wis-tns.org/object/2026apqr) | transient_candidate | 25 | 27.21 | NGC6340 (Galaxy) | 1.90561° | near-field match | 45 | hold |
| watch | [AT2026aprc](https://www.wis-tns.org/object/2026aprc) | transient_candidate | 21 | 20.01 | NGC 4517 (Galaxy) | 1.91603° | near-field match | 45 | hold |
| watch | [AT2026apre](https://www.wis-tns.org/object/2026apre) | transient_candidate | 20 | 20.05 | NGC4900 (Galaxy) | 1.35629° | near-field match | 45 | hold |
| watch | [AT2026aprf](https://www.wis-tns.org/object/2026aprf) | transient_candidate | 14 | 21.01 | Caldwell 48 (C48) (Galaxy) | 1.80764° | near-field match | 45 | hold |
| watch | [AT2026apri](https://www.wis-tns.org/object/2026apri) | transient_candidate | 9 | 20.47 | NGC4457 (Galaxy) | 1.01192° | near-field match | 45 | hold |
| watch | [AT2026aprp](https://www.wis-tns.org/object/2026aprp) | transient_candidate | 9 | 20.57 | NGC 2207 / IC 2163 (Galaxy) | 1.94865° | near-field match | 45 | hold |
| watch | [AT2026apsi](https://www.wis-tns.org/object/2026apsi) | transient_candidate | 14 | 20.59 | NGC 2207 / IC 2163 (Galaxy) | 1.75554° | near-field match | 45 | hold |
| watch | [AT2026apso](https://www.wis-tns.org/object/2026apso) | transient_candidate | 8 | 20.04 | IC529 (Galaxy) | 1.24269° | near-field match | 45 | hold |
| watch | [AT2026apss](https://www.wis-tns.org/object/2026apss) | transient_candidate | 19 | 22.91 | IC1696 (Galaxy) | 1.58555° | near-field match | 45 | hold |
| watch | [AT2026apsv](https://www.wis-tns.org/object/2026apsv) | transient_candidate | 14 | 22.18 | IC 5374 (Galaxy) | 1.97888° | near-field match | 45 | hold |
| watch | [AT2026apsx](https://www.wis-tns.org/object/2026apsx) | transient_candidate | 14 | 22.6 | Caldwell 51 (C51) (Galaxy) | 1.11974° | near-field match | 45 | hold |
| watch | [AT2026apsy](https://www.wis-tns.org/object/2026apsy) | transient_candidate | 14 | 22.79 | IC 1592 (Galaxy) | 1.77847° | near-field match | 45 | hold |
| watch | [AT2026aptc](https://www.wis-tns.org/object/2026aptc) | transient_candidate | 14 | 22.86 | IC 173 (Galaxy) | 1.16761° | near-field match | 45 | hold |
| watch | [AT2026aptd](https://www.wis-tns.org/object/2026aptd) | transient_candidate | 14 | 21.96 | NGC864 (Galaxy) | 1.09490° | near-field match | 45 | hold |
| watch | [AT2026aptg](https://www.wis-tns.org/object/2026aptg) | transient_candidate | 13 | 23.1 | NGC3169 (Galaxy) | 1.30958° | near-field match | 45 | hold |
| watch | [AT2026apts](https://www.wis-tns.org/object/2026apts) | transient_candidate | 10 | 20.51 | IC2951 (Galaxy) | 1.06441° | near-field match | 45 | hold |
| watch | [AT2026aptu](https://www.wis-tns.org/object/2026aptu) | transient_candidate | 10 | 20.47 | NGC4125 (Galaxy) | 1.15062° | near-field match | 45 | hold |
| watch | [AT2026apuf](https://www.wis-tns.org/object/2026apuf) | transient_candidate | 19 | 25.89 | NGC6340 (Galaxy) | 1.97932° | near-field match | 45 | hold |
| watch | [AT2026apui](https://www.wis-tns.org/object/2026apui) | transient_candidate | 19 | 26.97 | NGC6340 (Galaxy) | 1.99619° | near-field match | 45 | hold |
| watch | [AT2026apum](https://www.wis-tns.org/object/2026apum) | transient_candidate | 25 | 27.27 | NGC6340 (Galaxy) | 1.82436° | near-field match | 45 | hold |
| watch | [AT2026apun](https://www.wis-tns.org/object/2026apun) | transient_candidate | 25 | 27.74 | NGC6340 (Galaxy) | 1.84965° | near-field match | 45 | hold |
| watch | [AT2026apup](https://www.wis-tns.org/object/2026apup) | transient_candidate | 10 | 20.44 | IC900 (Galaxy) | 1.98676° | near-field match | 45 | hold |
| watch | [AT2026apur](https://www.wis-tns.org/object/2026apur) | transient_candidate | 25 | 25.22 | NGC6340 (Galaxy) | 1.64465° | near-field match | 45 | hold |
| watch | [AT2026apxx](https://www.wis-tns.org/object/2026apxx) | transient_candidate | 25 | 26.92 | NGC6340 (Galaxy) | 1.78036° | near-field match | 45 | hold |
| watch | [AT2026apyf](https://www.wis-tns.org/object/2026apyf) | transient_candidate | 11 | 23.22 | NGC1398 (Galaxy) | 1.22769° | near-field match | 45 | hold |
| watch | [AT2026aqhd](https://www.wis-tns.org/object/2026aqhd) | transient_candidate | 25 | 26.22 | NGC6340 (Galaxy) | 1.66030° | near-field match | 45 | hold |
| watch | [AT2026aqhe](https://www.wis-tns.org/object/2026aqhe) | transient_candidate | 25 | 25.57 | NGC6340 (Galaxy) | 1.85598° | near-field match | 45 | hold |
| watch | [AT2026apbm](https://www.wis-tns.org/object/2026apbm) | transient_candidate | 7 | 19.68 | Melotte 126 (MEL126) (Globular cluster) | 1.57862° | near-field match | 43 | hold |
| watch | [AT2026apor](https://www.wis-tns.org/object/2026apor) | transient_candidate | 7 | 22.79 | IC1988 (Nebula) | 1.95597° | near-field match | 43 | hold |
| watch | [AT2026apox](https://www.wis-tns.org/object/2026apox) | transient_candidate | 7 | 21.87 | NGC1557 (Open cluster) | 1.38974° | near-field match | 43 | hold |
| watch | [AT2026appj](https://www.wis-tns.org/object/2026appj) | transient_candidate | 7 | 21.86 | NGC1252 (Open cluster) | 1.23148° | near-field match | 43 | hold |
| watch | [AT2026appm](https://www.wis-tns.org/object/2026appm) | transient_candidate | 7 | 21.48 | IC1988 (Nebula) | 1.57875° | near-field match | 43 | hold |
| watch | [AT2026apys](https://www.wis-tns.org/object/2026apys) | transient_candidate | 7 | 22.65 | IC2195 (Nebula) | 1.57655° | near-field match | 43 | hold |
| watch | [AT2026apyv](https://www.wis-tns.org/object/2026apyv) | transient_candidate | 7 | 22.42 | IC2195 (Nebula) | 1.98416° | near-field match | 43 | hold |
| watch | [AT2026apyx](https://www.wis-tns.org/object/2026apyx) | transient_candidate | 7 | 23.11 | IC2195 (Nebula) | 1.36057° | near-field match | 43 | hold |
| watch | [AT2026apze](https://www.wis-tns.org/object/2026apze) | transient_candidate | 5 | 21.22 | IC2195 (Nebula) | 1.36434° | near-field match | 43 | hold |
| watch | [AT2026aqaw](https://www.wis-tns.org/object/2026aqaw) | transient_candidate | 1 | 21.51 | Butterfly nebula (reflection nebula) | 1.49689° | near-field match | 43 | hold |
| watch | [AT2026aqbd](https://www.wis-tns.org/object/2026aqbd) | transient_candidate | 1 | 21.99 | Robin's Egg Nebula (Planetary nebula) | 1.95939° | near-field match | 43 | hold |
| watch | [AT2026aqbo](https://www.wis-tns.org/object/2026aqbo) | transient_candidate | 1 | 21.91 | NGC2241 (Open cluster) | 1.28773° | near-field match | 43 | hold |
| watch | [AT2026aqcz](https://www.wis-tns.org/object/2026aqcz) | transient_candidate | 1 | 21.93 | Butterfly nebula (reflection nebula) | 1.20777° | near-field match | 43 | hold |
| watch | [AT2026aqdo](https://www.wis-tns.org/object/2026aqdo) | transient_candidate | 1 | 22.65 | Butterfly nebula (reflection nebula) | 1.66795° | near-field match | 43 | hold |
| watch | [AT2026aqee](https://www.wis-tns.org/object/2026aqee) | transient_candidate | 1 | 22.17 | IC2195 (Nebula) | 1.60489° | near-field match | 43 | hold |
| watch | [AT2026aqey](https://www.wis-tns.org/object/2026aqey) | transient_candidate | 1 | 22.16 | Butterfly nebula (reflection nebula) | 1.06139° | near-field match | 43 | hold |
| watch | [AT2026aqfc](https://www.wis-tns.org/object/2026aqfc) | transient_candidate | 1 | 23.11 | NGC894 (Nebula) | 1.88305° | near-field match | 43 | hold |
| watch | [AT2026aqfd](https://www.wis-tns.org/object/2026aqfd) | transient_candidate | 1 | 22.39 | Caldwell 96 (C96) (Open cluster) | 1.33359° | near-field match | 43 | hold |
| watch | [AT2026aqfg](https://www.wis-tns.org/object/2026aqfg) | transient_candidate | 1 | 22.52 | NGC894 (Nebula) | 1.84512° | near-field match | 43 | hold |
| watch | [AT2026aqfi](https://www.wis-tns.org/object/2026aqfi) | transient_candidate | 1 | 22.39 | NGC894 (Nebula) | 1.52150° | near-field match | 43 | hold |
| watch | [AT2026aqfo](https://www.wis-tns.org/object/2026aqfo) | transient_candidate | 1 | 22.53 | NGC894 (Nebula) | 1.89798° | near-field match | 43 | hold |
| watch | [AT2026aqfp](https://www.wis-tns.org/object/2026aqfp) | transient_candidate | 1 | 21.63 | IC2195 (Nebula) | 1.34700° | near-field match | 43 | hold |
| watch | [AT2026aqfv](https://www.wis-tns.org/object/2026aqfv) | transient_candidate | 1 | 22.47 | NGC894 (Nebula) | 1.45234° | near-field match | 43 | hold |
| watch | [AT2026aqgh](https://www.wis-tns.org/object/2026aqgh) | transient_candidate | 1 | 20.9 | IC2195 (Nebula) | 1.87819° | near-field match | 43 | hold |
| watch | [AT2026aqhs](https://www.wis-tns.org/object/2026aqhs) | transient_candidate | 7 | 22.3 | IC2195 (Nebula) | 1.45520° | near-field match | 43 | hold |
| watch | [AT2026aopr](https://www.wis-tns.org/object/2026aopr) | transient_candidate | 10 | 20.34 | NGC1908 (Nebula) | 0.70946° | near-field match | 42 | hold |
| watch | [AT2026aovj](https://www.wis-tns.org/object/2026aovj) | transient_candidate | 8 | 20.94 | NGC 2207 / IC 2163 (CiG) | 0.37180° | near-field match | 42 | hold |
| watch | [AT2026aovk](https://www.wis-tns.org/object/2026aovk) | transient_candidate | 6 | 20.96 | Collinder 173 (CR173) (Open cluster) | 0.77760° | near-field match | 42 | hold |
| watch | [AT2026aoxo](https://www.wis-tns.org/object/2026aoxo) | transient_candidate | 9 | 20.43 | Beehive cluster (Open cluster) | 0.59365° | near-field match | 42 | hold |
| watch | [AT2026aoyp](https://www.wis-tns.org/object/2026aoyp) | transient_candidate | 27 | 23.33 | IC2055 (Nebula) | 0.78398° | near-field match | 42 | hold |
| watch | [AT2026aprb](https://www.wis-tns.org/object/2026aprb) | transient_candidate | 14 | 20.28 | Gemini nebula (Planetary nebula) | 0.43294° | near-field match | 42 | hold |
| watch | [AT2026apry](https://www.wis-tns.org/object/2026apry) | transient_candidate | 26 | 25.01 | Hole in a Cluster (Open cluster) | 0.27161° | near-field match | 42 | hold |
| watch | [AT2026apsl](https://www.wis-tns.org/object/2026apsl) | transient_candidate | 26 | 24.08 | Hole in a Cluster (Open cluster) | 0.34069° | near-field match | 42 | hold |
| watch | [AT2026apsm](https://www.wis-tns.org/object/2026apsm) | transient_candidate | 26 | 25.06 | Hole in a Cluster (Open cluster) | 0.37512° | near-field match | 42 | hold |
| watch | [AT2026apst](https://www.wis-tns.org/object/2026apst) | transient_candidate | 17 | 22.28 | NGC3229 (Nebula) | 0.78657° | near-field match | 42 | hold |
| watch | [AT2026apxr](https://www.wis-tns.org/object/2026apxr) | transient_candidate | 19 | 23.58 | NGC894 (Nebula) | 0.86832° | near-field match | 42 | hold |
| watch | [AT2026apxu](https://www.wis-tns.org/object/2026apxu) | transient_candidate | 9 | 22.69 | NGC894 (Nebula) | 0.52082° | near-field match | 42 | hold |
| watch | [AT2026aqfe](https://www.wis-tns.org/object/2026aqfe) | transient_candidate | 1 | 22.63 | Collinder 173 (CR173) (Open cluster) | 0.88050° | near-field match | 42 | hold |
| watch | [AT2026aqgd](https://www.wis-tns.org/object/2026aqgd) | transient_candidate | 1 | 22.25 | Collinder 173 (CR173) (Open cluster) | 0.29861° | near-field match | 42 | hold |
| watch | [AT2026aqgt](https://www.wis-tns.org/object/2026aqgt) | transient_candidate | 6 | 22.24 | Collinder 173 (CR173) (Open cluster) | 0.88305° | near-field match | 42 | hold |
| watch | [AT2026aqhr](https://www.wis-tns.org/object/2026aqhr) | transient_candidate | 20 | 26.38 | Hole in a Cluster (Open cluster) | 0.28342° | near-field match | 42 | hold |
| watch | [AT2026amjd](https://www.wis-tns.org/object/2026amjd) | transient_candidate | 20 | 20.41 | IC541 (Nebula) | 1.24889° | near-field match | 35 | hold |
| watch | [AT2026aoqd](https://www.wis-tns.org/object/2026aoqd) | transient_candidate | 6 | 19.97 | Lynds Bright Nebula 702 (LBN702) (HII) | 1.68677° | near-field match | 35 | hold |
| watch | [AT2026aoqg](https://www.wis-tns.org/object/2026aoqg) | transient_candidate | 16 | 22.71 | NGC3229 (Nebula) | 1.89632° | near-field match | 35 | hold |
| watch | [AT2026aorc](https://www.wis-tns.org/object/2026aorc) | transient_candidate | 16 | 21.03 | IC656 (Nebula) | 1.86058° | near-field match | 35 | hold |
| watch | [AT2026aore](https://www.wis-tns.org/object/2026aore) | transient_candidate | 6 | 21.53 | Collinder 173 (CR173) (Open cluster) | 1.44730° | near-field match | 35 | hold |
| watch | [AT2026aorw](https://www.wis-tns.org/object/2026aorw) | transient_candidate | 20 | 23.5 | NGC3123 (Nebula) | 1.55829° | near-field match | 35 | hold |
| watch | [AT2026aosx](https://www.wis-tns.org/object/2026aosx) | transient_candidate | 11 | 23.4 | NGC3123 (Nebula) | 1.07170° | near-field match | 35 | hold |
| watch | [AT2026aotb](https://www.wis-tns.org/object/2026aotb) | transient_candidate | 9 | 23.71 | NGC3123 (Nebula) | 1.53643° | near-field match | 35 | hold |
| watch | [AT2026aoum](https://www.wis-tns.org/object/2026aoum) | transient_candidate | 20 | 23.92 | NGC3123 (Nebula) | 1.78244° | near-field match | 35 | hold |
| watch | [AT2026aovs](https://www.wis-tns.org/object/2026aovs) | transient_candidate | 20 | 23.43 | NGC3123 (Nebula) | 1.16555° | near-field match | 35 | hold |
| watch | [AT2026aovv](https://www.wis-tns.org/object/2026aovv) | transient_candidate | 20 | 23.32 | NGC3123 (Nebula) | 1.95010° | near-field match | 35 | hold |
| watch | [AT2026aovx](https://www.wis-tns.org/object/2026aovx) | transient_candidate | 20 | 23.43 | Robin's Egg Nebula (Planetary nebula) | 1.48174° | near-field match | 35 | hold |
| watch | [AT2026aowl](https://www.wis-tns.org/object/2026aowl) | transient_candidate | 7 | 20.02 | Lynds Bright Nebula 617 (LBN617) (HII) | 1.25151° | near-field match | 35 | hold |
| watch | [AT2026aoww](https://www.wis-tns.org/object/2026aoww) | transient_candidate | 20 | 23.69 | NGC3123 (Nebula) | 1.30394° | near-field match | 35 | hold |
| watch | [AT2026aoxn](https://www.wis-tns.org/object/2026aoxn) | transient_candidate | 20 | 23.77 | NGC3123 (Nebula) | 1.31499° | near-field match | 35 | hold |
| watch | [AT2026aoyv](https://www.wis-tns.org/object/2026aoyv) | transient_candidate | 20 | 23.6 | NGC3123 (Nebula) | 1.77102° | near-field match | 35 | hold |
| watch | [AT2026aoyx](https://www.wis-tns.org/object/2026aoyx) | transient_candidate | 20 | 23.68 | NGC3123 (Nebula) | 1.35920° | near-field match | 35 | hold |
| watch | [AT2026aozo](https://www.wis-tns.org/object/2026aozo) | transient_candidate | 20 | 23.43 | Robin's Egg Nebula (Planetary nebula) | 1.02143° | near-field match | 35 | hold |
| watch | [AT2026apaz](https://www.wis-tns.org/object/2026apaz) | transient_candidate | 12 | 19.95 | Skull Nebula (Planetary nebula) | 1.55913° | near-field match | 35 | hold |
| watch | [AT2026apba](https://www.wis-tns.org/object/2026apba) | transient_candidate | 12 | 20.2 | NGC56 (Nebula) | 1.34182° | near-field match | 35 | hold |
| watch | [AT2026apbg](https://www.wis-tns.org/object/2026apbg) | transient_candidate | 25 | 22.85 | NGC894 (Nebula) | 1.49686° | near-field match | 35 | hold |
| watch | [AT2026apbi](https://www.wis-tns.org/object/2026apbi) | transient_candidate | 20 | 23.6 | NGC3123 (Nebula) | 1.06457° | near-field match | 35 | hold |
| watch | [AT2026apfi](https://www.wis-tns.org/object/2026apfi) | transient_candidate | 12 | 20.17 | NGC2875 (Nebula) | 1.72444° | near-field match | 35 | hold |
| watch | [AT2026apsd](https://www.wis-tns.org/object/2026apsd) | transient_candidate | 20 | 23.74 | NGC3123 (Nebula) | 1.91532° | near-field match | 35 | hold |
| watch | [AT2026apse](https://www.wis-tns.org/object/2026apse) | transient_candidate | 29 | 20.25 | IC656 (Nebula) | 1.90568° | near-field match | 35 | hold |
| watch | [AT2026apsg](https://www.wis-tns.org/object/2026apsg) | transient_candidate | 19 | 23.37 | NGC3123 (Nebula) | 1.13920° | near-field match | 35 | hold |
| watch | [AT2026apta](https://www.wis-tns.org/object/2026apta) | transient_candidate | 14 | 22.82 | IC1651 (Nebula) | 1.27503° | near-field match | 35 | hold |
| watch | [AT2026apth](https://www.wis-tns.org/object/2026apth) | transient_candidate | 10 | 22.42 | NGC3229 (Nebula) | 1.39700° | near-field match | 35 | hold |
| watch | [AT2026apvf](https://www.wis-tns.org/object/2026apvf) | transient_candidate | 61 | 19.43 | IC 2973 (Galaxy) | 0.82186° | near-field match | 35 | hold |
| watch | [AT2026apwm](https://www.wis-tns.org/object/2026apwm) | transient_candidate | 18 | 24.19 | NGC3123 (Nebula) | 1.86372° | near-field match | 35 | hold |
| watch | [AT2026apwn](https://www.wis-tns.org/object/2026apwn) | transient_candidate | 11 | 23.54 | NGC3123 (Nebula) | 1.48664° | near-field match | 35 | hold |
| watch | [AT2026apwp](https://www.wis-tns.org/object/2026apwp) | transient_candidate | 11 | 23.62 | NGC3123 (Nebula) | 1.60209° | near-field match | 35 | hold |
| watch | [AT2026apza](https://www.wis-tns.org/object/2026apza) | transient_candidate | 7 | 22.24 | Melotte 66 (MEL66) (Open cluster) | 1.66789° | near-field match | 35 | hold |
| watch | [AT2026apzg](https://www.wis-tns.org/object/2026apzg) | transient_candidate | 27 | 23.65 | Robin's Egg Nebula (Planetary nebula) | 1.56637° | near-field match | 35 | hold |
| watch | [AT2026apzw](https://www.wis-tns.org/object/2026apzw) | transient_candidate | 25 | 23.18 | NGC894 (Nebula) | 1.00164° | near-field match | 35 | hold |
| watch | [AT2026aqcs](https://www.wis-tns.org/object/2026aqcs) | transient_candidate | 1 | 21.16 | Collinder 147 (CR147) (Open cluster) | 1.70616° | near-field match | 35 | hold |
| watch | [AT2026aqev](https://www.wis-tns.org/object/2026aqev) | transient_candidate | 1 | 22.66 | Melotte 66 (MEL66) (Open cluster) | 1.01166° | near-field match | 35 | hold |
| watch | [AT2026aqhb](https://www.wis-tns.org/object/2026aqhb) | transient_candidate | 6 | 22.14 | Collinder 173 (CR173) (Open cluster) | 1.16509° | near-field match | 35 | hold |
| watch | [AT2026aozm](https://www.wis-tns.org/object/2026aozm) | transient_candidate | 15 | 21.12 | Collinder 285 (CR285) (Open cluster) | 0.97371° | near-field match | 34 | hold |
| watch | [AT2026akws](https://www.wis-tns.org/object/2026akws) | transient_candidate | 50 | 18.45 | NGC4280 (Nebula) | 1.06062° | near-field match | 28 | hold |
| watch | [AT2026aprj](https://www.wis-tns.org/object/2026aprj) | transient_candidate | 34 | 19.29 | IC 943 (Galaxy) | 1.31247° | near-field match | 28 | hold |
| watch | [AT2026aprv](https://www.wis-tns.org/object/2026aprv) | transient_candidate | 31 | 19.36 | IC 1568 (Galaxy) | 1.22630° | near-field match | 28 | hold |
| watch | [AT2026apvi](https://www.wis-tns.org/object/2026apvi) | transient_candidate | 49 | 20.53 | IC162 (Galaxy) | 0.20909° | near-field match | 28 | hold |
| watch | [AT2026aopq](https://www.wis-tns.org/object/2026aopq) | transient_candidate | 10 | 20.24 | Lynds Dark Nebula 1434 (LDN1434) (Dark nebula) | 1.29256° | near-field match | 27 | hold |
| watch | [AT2026aovh](https://www.wis-tns.org/object/2026aovh) | transient_candidate | 20 | 20.02 | Lynds Bright Nebula 762 (LBN762) (HII) | 1.88747° | near-field match | 27 | hold |
| watch | [AT2026apqb](https://www.wis-tns.org/object/2026apqb) | transient_candidate | 26 | 20.74 | Lynds Bright Nebula 688 (LBN688) (HII) | 1.13705° | near-field match | 27 | hold |
| watch | [AT2026apqy](https://www.wis-tns.org/object/2026apqy) | transient_candidate | 19 | 20.65 | Lynds Bright Nebula 870 (LBN870) (HII) | 1.72040° | near-field match | 27 | hold |
| watch | [AT2026apzk](https://www.wis-tns.org/object/2026apzk) | transient_candidate | 24 | 21.04 | Lynds Bright Nebula 975 (LBN975) (HII) | 1.19843° | near-field match | 27 | hold |
| watch | [SN2026aijo](https://www.wis-tns.org/object/2026aijo) | SN Ic | 51 | 20.25 | NGC1055 (Galaxy) | 1.04255° | near-field match | 23 | hold |
| watch | [SN2026aika](https://www.wis-tns.org/object/2026aika) | SN Ia | 53 | 20.36 | IC 1776 (Galaxy) | 1.83590° | near-field match | 23 | hold |
| watch | [AT2026aihv](https://www.wis-tns.org/object/2026aihv) | transient_candidate | 53 | 20.16 | IC1560 (Nebula) | 0.24051° | near-field match | 18 | hold |
| watch | [AT2026aopu](https://www.wis-tns.org/object/2026aopu) | transient_candidate | 89 | 24.95 | Hole in a Cluster (Open cluster) | 0.14644° | near-field match | 18 | hold |
| watch | [AT2026apcj](https://www.wis-tns.org/object/2026apcj) | transient_candidate | 57 | 22.7 | IC2055 (Nebula) | 0.14675° | near-field match | 18 | hold |
| watch | [AT2026apqv](https://www.wis-tns.org/object/2026apqv) | transient_candidate | 89 | 22.89 | Hole in a Cluster (Open cluster) | 0.24740° | near-field match | 18 | hold |
| watch | [AT2026apqw](https://www.wis-tns.org/object/2026apqw) | transient_candidate | 89 | 24.71 | Hole in a Cluster (Open cluster) | 0.09346° | near-field match | 18 | hold |
| watch | [AT2026aprq](https://www.wis-tns.org/object/2026aprq) | transient_candidate | 69 | 25.35 | Hole in a Cluster (Open cluster) | 0.07824° | near-field match | 18 | hold |
| watch | [AT2026apzu](https://www.wis-tns.org/object/2026apzu) | transient_candidate | 50 | 19.17 | NGC56 (Nebula) | 1.89817° | near-field match | 18 | hold |
| watch | [AT2026aihd](https://www.wis-tns.org/object/2026aihd) | transient_candidate | 55 | 19.99 | NGC 157 (Galaxy) | 0.28769° | near-field match | 15 | hold |
| watch | [AT2026aorp](https://www.wis-tns.org/object/2026aorp) | transient_candidate | 48 | 23.68 | NGC1527 (Galaxy) | 0.51973° | near-field match | 15 | hold |
| watch | [AT2026aovt](https://www.wis-tns.org/object/2026aovt) | transient_candidate | 34 | 20.01 | NGC4754 (Galaxy) | 0.73529° | near-field match | 15 | hold |
| watch | [AT2026aoyh](https://www.wis-tns.org/object/2026aoyh) | transient_candidate | 50 | 24.01 | IC2000 (Galaxy) | 0.72328° | near-field match | 15 | hold |
| watch | [AT2026aozp](https://www.wis-tns.org/object/2026aozp) | transient_candidate | 51 | 24.16 | NGC1527 (Galaxy) | 0.32172° | near-field match | 15 | hold |
| watch | [AT2026aozu](https://www.wis-tns.org/object/2026aozu) | transient_candidate | 48 | 23.73 | IC2000 (Galaxy) | 0.69444° | near-field match | 15 | hold |
| watch | [AT2026apar](https://www.wis-tns.org/object/2026apar) | transient_candidate | 48 | 23.1 | IC2000 (Galaxy) | 0.88625° | near-field match | 15 | hold |
| watch | [AT2026apcf](https://www.wis-tns.org/object/2026apcf) | transient_candidate | 57 | 23.72 | NGC1527 (Galaxy) | 0.53217° | near-field match | 15 | hold |
| watch | [AT2026apcy](https://www.wis-tns.org/object/2026apcy) | transient_candidate | 56 | 22.54 | NGC1527 (Galaxy) | 0.84462° | near-field match | 15 | hold |
| watch | [AT2026apde](https://www.wis-tns.org/object/2026apde) | transient_candidate | 51 | 23.1 | NGC1527 (Galaxy) | 0.72847° | near-field match | 15 | hold |
| watch | [AT2026apdp](https://www.wis-tns.org/object/2026apdp) | transient_candidate | 45 | 23.77 | NGC1398 (Galaxy) | 0.97493° | near-field match | 15 | hold |
| watch | [AT2026apdu](https://www.wis-tns.org/object/2026apdu) | transient_candidate | 50 | 23.45 | NGC1527 (Galaxy) | 0.48696° | near-field match | 15 | hold |
| watch | [AT2026apuy](https://www.wis-tns.org/object/2026apuy) | transient_candidate | 53 | 19.69 | IC677 (Galaxy) | 0.52101° | near-field match | 15 | hold |
| watch | [AT2026apvb](https://www.wis-tns.org/object/2026apvb) | transient_candidate | 61 | 19.99 | IC 536 (Galaxy) | 0.49555° | near-field match | 15 | hold |
| watch | [AT2026apve](https://www.wis-tns.org/object/2026apve) | transient_candidate | 59 | 20 | IC 5374 (Galaxy) | 0.84639° | near-field match | 15 | hold |
| watch | [AT2026apvk](https://www.wis-tns.org/object/2026apvk) | transient_candidate | 60 | 19.84 | NGC3412 (Galaxy) | 0.63171° | near-field match | 15 | hold |
| watch | [AT2026apwh](https://www.wis-tns.org/object/2026apwh) | transient_candidate | 57 | 23.43 | IC2000 (Galaxy) | 0.87676° | near-field match | 15 | hold |
| watch | [AT2026apzn](https://www.wis-tns.org/object/2026apzn) | transient_candidate | 41 | 21.3 | IC607 (Galaxy) | 0.59323° | near-field match | 15 | hold |
| watch | [AT2026aqae](https://www.wis-tns.org/object/2026aqae) | transient_candidate | 55 | 20.82 | IC 234 (Galaxy) | 0.94865° | near-field match | 15 | hold |
| watch | [AT2026aqaf](https://www.wis-tns.org/object/2026aqaf) | transient_candidate | 55 | 21.07 | Arp 147 (Galaxy) | 0.98118° | near-field match | 15 | hold |
| watch | [AT2026aqgq](https://www.wis-tns.org/object/2026aqgq) | transient_candidate | 54 | 21.22 | IC1696 (Galaxy) | 0.64433° | near-field match | 15 | hold |
| watch | [AT2026ahnp](https://www.wis-tns.org/object/2026ahnp) | transient_candidate | 58 | 18.54 | Sharpless 122 (SH2-122) (HII) | 1.14206° | near-field match | 10 | hold |
| watch | [AT2026ahum](https://www.wis-tns.org/object/2026ahum) | transient_candidate | 59 | 21.42 | NGC 2207 / IC 2163 (Galaxy) | 1.36723° | near-field match | 8 | hold |
| watch | [AT2026ainu](https://www.wis-tns.org/object/2026ainu) | transient_candidate | 54 | 19.94 | NGC1637 (Galaxy) | 1.60137° | near-field match | 8 | hold |
| watch | [AT2026ajbe](https://www.wis-tns.org/object/2026ajbe) | transient_candidate | 56 | 21.27 | IC 180 (Galaxy) | 1.55682° | near-field match | 8 | hold |
| watch | [AT2026aooz](https://www.wis-tns.org/object/2026aooz) | transient_candidate | 44 | 23.53 | IC2000 (Galaxy) | 1.29069° | near-field match | 8 | hold |
| watch | [AT2026aopd](https://www.wis-tns.org/object/2026aopd) | transient_candidate | 57 | 22.77 | IC2000 (Galaxy) | 1.53989° | near-field match | 8 | hold |
| watch | [AT2026aopl](https://www.wis-tns.org/object/2026aopl) | transient_candidate | 57 | 22.63 | IC 1419 (Galaxy) | 1.63184° | near-field match | 8 | hold |
| watch | [AT2026aopn](https://www.wis-tns.org/object/2026aopn) | transient_candidate | 57 | 21.89 | NGC7585 (Galaxy) | 1.31006° | near-field match | 8 | hold |
| watch | [AT2026aoqe](https://www.wis-tns.org/object/2026aoqe) | transient_candidate | 37 | 21.65 | NGC3640 (Galaxy) | 1.64538° | near-field match | 8 | hold |
| watch | [AT2026aoso](https://www.wis-tns.org/object/2026aoso) | transient_candidate | 58 | 27.65 | NGC6340 (Galaxy) | 1.81072° | near-field match | 8 | hold |
| watch | [AT2026aotm](https://www.wis-tns.org/object/2026aotm) | transient_candidate | 50 | 26.32 | NGC6340 (Galaxy) | 1.82690° | near-field match | 8 | hold |
| watch | [AT2026aoto](https://www.wis-tns.org/object/2026aoto) | transient_candidate | 50 | 27.27 | NGC6340 (Galaxy) | 1.85120° | near-field match | 8 | hold |
| watch | [AT2026aotr](https://www.wis-tns.org/object/2026aotr) | transient_candidate | 50 | 27.14 | NGC6340 (Galaxy) | 1.80614° | near-field match | 8 | hold |
| watch | [AT2026aous](https://www.wis-tns.org/object/2026aous) | transient_candidate | 50 | 23.24 | NGC1527 (Galaxy) | 1.25874° | near-field match | 8 | hold |
| watch | [AT2026aovd](https://www.wis-tns.org/object/2026aovd) | transient_candidate | 58 | 20.34 | NGC578 (Galaxy) | 1.59802° | near-field match | 8 | hold |
| watch | [AT2026aovo](https://www.wis-tns.org/object/2026aovo) | transient_candidate | 48 | 23.66 | IC2035 (Galaxy) | 1.01940° | near-field match | 8 | hold |
| watch | [AT2026aoxl](https://www.wis-tns.org/object/2026aoxl) | transient_candidate | 57 | 22.1 | NGC1527 (Galaxy) | 1.38151° | near-field match | 8 | hold |
| watch | [AT2026aoye](https://www.wis-tns.org/object/2026aoye) | transient_candidate | 57 | 22.04 | NGC1340 (Galaxy) | 1.74905° | near-field match | 8 | hold |
| watch | [AT2026aoyi](https://www.wis-tns.org/object/2026aoyi) | transient_candidate | 48 | 24.13 | IC2035 (Galaxy) | 1.12898° | near-field match | 8 | hold |
| watch | [AT2026aoyj](https://www.wis-tns.org/object/2026aoyj) | transient_candidate | 47 | 23.18 | NGC1425 (Galaxy) | 1.76123° | near-field match | 8 | hold |
| watch | [AT2026aoym](https://www.wis-tns.org/object/2026aoym) | transient_candidate | 44 | 23.54 | NGC1340 (Galaxy) | 1.81287° | near-field match | 8 | hold |
| watch | [AT2026aoyn](https://www.wis-tns.org/object/2026aoyn) | transient_candidate | 42 | 22.95 | NGC1340 (Galaxy) | 1.46050° | near-field match | 8 | hold |
| watch | [AT2026aozs](https://www.wis-tns.org/object/2026aozs) | transient_candidate | 48 | 23.63 | IC2000 (Galaxy) | 1.20606° | near-field match | 8 | hold |
| watch | [AT2026apas](https://www.wis-tns.org/object/2026apas) | transient_candidate | 47 | 23.41 | NGC1340 (Galaxy) | 1.45907° | near-field match | 8 | hold |
| watch | [AT2026apat](https://www.wis-tns.org/object/2026apat) | transient_candidate | 50 | 23.96 | NGC1527 (Galaxy) | 1.93685° | near-field match | 8 | hold |
| watch | [AT2026apau](https://www.wis-tns.org/object/2026apau) | transient_candidate | 51 | 23.08 | NGC1425 (Galaxy) | 1.32940° | near-field match | 8 | hold |
| watch | [AT2026apbd](https://www.wis-tns.org/object/2026apbd) | transient_candidate | 45 | 23.94 | IC2000 (Galaxy) | 1.15152° | near-field match | 8 | hold |
| watch | [AT2026apbq](https://www.wis-tns.org/object/2026apbq) | transient_candidate | 57 | 23.06 | NGC1398 (Galaxy) | 1.55091° | near-field match | 8 | hold |
| watch | [AT2026apbr](https://www.wis-tns.org/object/2026apbr) | transient_candidate | 57 | 22.75 | NGC1398 (Galaxy) | 1.35867° | near-field match | 8 | hold |
| watch | [AT2026apbs](https://www.wis-tns.org/object/2026apbs) | transient_candidate | 57 | 22.6 | NGC1425 (Galaxy) | 1.61786° | near-field match | 8 | hold |
| watch | [AT2026apca](https://www.wis-tns.org/object/2026apca) | transient_candidate | 56 | 22.58 | NGC1527 (Galaxy) | 1.81948° | near-field match | 8 | hold |
| watch | [AT2026apce](https://www.wis-tns.org/object/2026apce) | transient_candidate | 51 | 23.32 | NGC1340 (Galaxy) | 1.80738° | near-field match | 8 | hold |
| watch | [AT2026apcg](https://www.wis-tns.org/object/2026apcg) | transient_candidate | 57 | 22.16 | NGC7606 (Galaxy) | 1.83886° | near-field match | 8 | hold |
| watch | [AT2026apch](https://www.wis-tns.org/object/2026apch) | transient_candidate | 57 | 22.24 | NGC1527 (Galaxy) | 1.98715° | near-field match | 8 | hold |
| watch | [AT2026apci](https://www.wis-tns.org/object/2026apci) | transient_candidate | 57 | 23.12 | IC2035 (Galaxy) | 1.02180° | near-field match | 8 | hold |
| watch | [AT2026apcl](https://www.wis-tns.org/object/2026apcl) | transient_candidate | 57 | 22.9 | NGC1425 (Galaxy) | 1.73977° | near-field match | 8 | hold |
| watch | [AT2026apcu](https://www.wis-tns.org/object/2026apcu) | transient_candidate | 57 | 23.24 | NGC1527 (Galaxy) | 1.11774° | near-field match | 8 | hold |
| watch | [AT2026apcx](https://www.wis-tns.org/object/2026apcx) | transient_candidate | 57 | 22.32 | IC2000 (Galaxy) | 1.18756° | near-field match | 8 | hold |
| watch | [AT2026apdb](https://www.wis-tns.org/object/2026apdb) | transient_candidate | 50 | 23.49 | IC2000 (Galaxy) | 1.73045° | near-field match | 8 | hold |
| watch | [AT2026apdi](https://www.wis-tns.org/object/2026apdi) | transient_candidate | 57 | 22.94 | NGC1425 (Galaxy) | 1.63618° | near-field match | 8 | hold |
| watch | [AT2026apdn](https://www.wis-tns.org/object/2026apdn) | transient_candidate | 57 | 23.37 | IC2000 (Galaxy) | 1.45493° | near-field match | 8 | hold |
| watch | [AT2026apdo](https://www.wis-tns.org/object/2026apdo) | transient_candidate | 56 | 23.37 | NGC1527 (Galaxy) | 1.64232° | near-field match | 8 | hold |
| watch | [AT2026apdq](https://www.wis-tns.org/object/2026apdq) | transient_candidate | 57 | 23.16 | NGC1527 (Galaxy) | 1.46525° | near-field match | 8 | hold |
| watch | [AT2026apdt](https://www.wis-tns.org/object/2026apdt) | transient_candidate | 57 | 22.52 | NGC1398 (Galaxy) | 1.18002° | near-field match | 8 | hold |
| watch | [AT2026apdw](https://www.wis-tns.org/object/2026apdw) | transient_candidate | 57 | 22.12 | NGC7606 (Galaxy) | 1.37215° | near-field match | 8 | hold |
| watch | [AT2026apfa](https://www.wis-tns.org/object/2026apfa) | transient_candidate | 57 | 22.5 | IC 1507 (Galaxy) | 1.72588° | near-field match | 8 | hold |
| watch | [AT2026apga](https://www.wis-tns.org/object/2026apga) | transient_candidate | 51 | 24.2 | NGC1527 (Galaxy) | 1.77940° | near-field match | 8 | hold |
| watch | [AT2026appp](https://www.wis-tns.org/object/2026appp) | transient_candidate | 87 | 20.24 | IC5152 (Galaxy) | 1.81556° | near-field match | 8 | hold |
| watch | [AT2026apqk](https://www.wis-tns.org/object/2026apqk) | transient_candidate | 58 | 27.34 | NGC6340 (Galaxy) | 1.72177° | near-field match | 8 | hold |
| watch | [AT2026apqo](https://www.wis-tns.org/object/2026apqo) | transient_candidate | 49 | 27.32 | NGC6340 (Galaxy) | 1.81410° | near-field match | 8 | hold |
| watch | [AT2026apqq](https://www.wis-tns.org/object/2026apqq) | transient_candidate | 50 | 27.03 | NGC6340 (Galaxy) | 1.80049° | near-field match | 8 | hold |
| watch | [AT2026apty](https://www.wis-tns.org/object/2026apty) | transient_candidate | 88 | 24.95 | IC2000 (Galaxy) | 1.02616° | near-field match | 8 | hold |
| watch | [AT2026apvh](https://www.wis-tns.org/object/2026apvh) | transient_candidate | 51 | 20.61 | IC 189 (Galaxy) | 1.89416° | near-field match | 8 | hold |
| watch | [AT2026apvs](https://www.wis-tns.org/object/2026apvs) | transient_candidate | 88 | 20.34 | IC 5126 (Galaxy) | 1.93913° | near-field match | 8 | hold |
| watch | [AT2026apwq](https://www.wis-tns.org/object/2026apwq) | transient_candidate | 47 | 23.68 | NGC1425 (Galaxy) | 1.87747° | near-field match | 8 | hold |
| watch | [AT2026apyd](https://www.wis-tns.org/object/2026apyd) | transient_candidate | 86 | 20.01 | NGC7727 (Galaxy) | 1.00173° | near-field match | 8 | hold |
| watch | [AT2026apzv](https://www.wis-tns.org/object/2026apzv) | transient_candidate | 55 | 21.47 | Caldwell 44 (C44) (Galaxy) | 1.55013° | near-field match | 8 | hold |
| watch | [AT2026aqaa](https://www.wis-tns.org/object/2026aqaa) | transient_candidate | 55 | 21.35 | IC1508 (Galaxy) | 1.27239° | near-field match | 8 | hold |
| watch | [AT2026aqgk](https://www.wis-tns.org/object/2026aqgk) | transient_candidate | 54 | 21.75 | IC 1568 (Galaxy) | 1.54965° | near-field match | 8 | hold |
| watch | [AT2026aqgn](https://www.wis-tns.org/object/2026aqgn) | transient_candidate | 54 | 21.44 | NGC 615 (Galaxy) | 1.39983° | near-field match | 8 | hold |
| watch | [AT2026aqgo](https://www.wis-tns.org/object/2026aqgo) | transient_candidate | 54 | 21.37 | IC 1568 (Galaxy) | 1.50928° | near-field match | 8 | hold |
| watch | [AT2026aqhl](https://www.wis-tns.org/object/2026aqhl) | transient_candidate | 84 | 25.16 | NGC6340 (Galaxy) | 1.93974° | near-field match | 8 | hold |
| watch | [AT2026aqho](https://www.wis-tns.org/object/2026aqho) | transient_candidate | 86 | 26.67 | NGC6340 (Galaxy) | 1.98491° | near-field match | 8 | hold |
| watch | [AT2026ahro](https://www.wis-tns.org/object/2026ahro) | transient_candidate | 58 | 20.12 | IC1800 (Nebula) | 0.47928° | near-field match | 5 | hold |
| watch | [AT2026aixd](https://www.wis-tns.org/object/2026aixd) | transient_candidate | 51 | 20 | NGC7826 (Nebula) | 0.88565° | near-field match | 5 | hold |
| watch | [AT2026aoox](https://www.wis-tns.org/object/2026aoox) | transient_candidate | 56 | 25.03 | Hole in a Cluster (Open cluster) | 0.30140° | near-field match | 5 | hold |
| watch | [AT2026aooy](https://www.wis-tns.org/object/2026aooy) | transient_candidate | 60 | 26.27 | Hole in a Cluster (Open cluster) | 0.35281° | near-field match | 5 | hold |
| watch | [AT2026aour](https://www.wis-tns.org/object/2026aour) | transient_candidate | 51 | 23.62 | IC2055 (Nebula) | 0.96169° | near-field match | 5 | hold |
| watch | [AT2026apaq](https://www.wis-tns.org/object/2026apaq) | transient_candidate | 50 | 23.03 | NGC894 (Nebula) | 0.65843° | near-field match | 5 | hold |
| watch | [AT2026apcb](https://www.wis-tns.org/object/2026apcb) | transient_candidate | 57 | 23.16 | Robin's Egg Nebula (Planetary nebula) | 0.83310° | near-field match | 5 | hold |
| watch | [AT2026apcp](https://www.wis-tns.org/object/2026apcp) | transient_candidate | 50 | 23.75 | NGC894 (Nebula) | 0.92321° | near-field match | 5 | hold |
| watch | [AT2026apcw](https://www.wis-tns.org/object/2026apcw) | transient_candidate | 51 | 23.42 | IC2055 (Nebula) | 0.90384° | near-field match | 5 | hold |
| watch | [AT2026apdd](https://www.wis-tns.org/object/2026apdd) | transient_candidate | 51 | 23.6 | IC2069 (Nebula) | 0.64454° | near-field match | 5 | hold |
| watch | [AT2026apey](https://www.wis-tns.org/object/2026apey) | transient_candidate | 57 | 21.51 | NGC894 (Nebula) | 0.92568° | near-field match | 5 | hold |
| watch | [AT2026aprz](https://www.wis-tns.org/object/2026aprz) | transient_candidate | 64 | 25.63 | Hole in a Cluster (Open cluster) | 0.26009° | near-field match | 5 | hold |
| watch | [AT2026apsa](https://www.wis-tns.org/object/2026apsa) | transient_candidate | 45 | 26.05 | Hole in a Cluster (Open cluster) | 0.31489° | near-field match | 5 | hold |
| watch | [AT2026apsh](https://www.wis-tns.org/object/2026apsh) | transient_candidate | 69 | 26.11 | Hole in a Cluster (Open cluster) | 0.34803° | near-field match | 5 | hold |
| watch | [AT2026aptq](https://www.wis-tns.org/object/2026aptq) | transient_candidate | 50 | 26.6 | Hole in a Cluster (Open cluster) | 0.39661° | near-field match | 5 | hold |
| watch | [AT2026aptw](https://www.wis-tns.org/object/2026aptw) | transient_candidate | 45 | 25.19 | Hole in a Cluster (Open cluster) | 0.31476° | near-field match | 5 | hold |
| watch | [AT2026apvn](https://www.wis-tns.org/object/2026apvn) | transient_candidate | 67 | 20.55 | Hind's variable nebula (reflection nebula) | 0.68414° | near-field match | 5 | hold |
| watch | [AT2026apzo](https://www.wis-tns.org/object/2026apzo) | transient_candidate | 50 | 21.32 | IC5248 (Nebula) | 0.48211° | near-field match | 5 | hold |
| watch | [AT2026apzs](https://www.wis-tns.org/object/2026apzs) | transient_candidate | 50 | 20.57 | NGC7471 (Nebula) | 0.56498° | near-field match | 5 | hold |
| watch | [AT2026aqgl](https://www.wis-tns.org/object/2026aqgl) | transient_candidate | 54 | 21.03 | IC353 (Nebula) | 0.27085° | near-field match | 5 | hold |
| watch | [AT2026aqgr](https://www.wis-tns.org/object/2026aqgr) | transient_candidate | 54 | 21.4 | IC 71 (Star) | 0.95667° | near-field match | 5 | hold |
| watch | [AT2026ahdf](https://www.wis-tns.org/object/2026ahdf) | transient_candidate | 61 | 20.8 | IC5385 (Nebula) | 1.10352° | near-field match | 0 | hold |
| watch | [AT2026aopf](https://www.wis-tns.org/object/2026aopf) | transient_candidate | 57 | 22.44 | NGC7453 (Nebula) | 1.40017° | near-field match | 0 | hold |
| watch | [AT2026aoph](https://www.wis-tns.org/object/2026aoph) | transient_candidate | 57 | 22.96 | Robin's Egg Nebula (Planetary nebula) | 1.45214° | near-field match | 0 | hold |
| watch | [AT2026aovp](https://www.wis-tns.org/object/2026aovp) | transient_candidate | 45 | 23.36 | NGC894 (Nebula) | 1.69432° | near-field match | 0 | hold |
| watch | [AT2026aoyc](https://www.wis-tns.org/object/2026aoyc) | transient_candidate | 57 | 22.32 | NGC894 (Nebula) | 1.08443° | near-field match | 0 | hold |
| watch | [AT2026aoyd](https://www.wis-tns.org/object/2026aoyd) | transient_candidate | 57 | 22.82 | Robin's Egg Nebula (Planetary nebula) | 1.23899° | near-field match | 0 | hold |
| watch | [AT2026aoyk](https://www.wis-tns.org/object/2026aoyk) | transient_candidate | 47 | 23.67 | Robin's Egg Nebula (Planetary nebula) | 1.69065° | near-field match | 0 | hold |
| watch | [AT2026aozq](https://www.wis-tns.org/object/2026aozq) | transient_candidate | 49 | 22.83 | NGC894 (Nebula) | 1.46060° | near-field match | 0 | hold |
| watch | [AT2026aozv](https://www.wis-tns.org/object/2026aozv) | transient_candidate | 51 | 23.93 | IC2069 (Nebula) | 1.38260° | near-field match | 0 | hold |
| watch | [AT2026apbe](https://www.wis-tns.org/object/2026apbe) | transient_candidate | 44 | 24.19 | Robin's Egg Nebula (Planetary nebula) | 1.93990° | near-field match | 0 | hold |
| watch | [AT2026apbf](https://www.wis-tns.org/object/2026apbf) | transient_candidate | 45 | 23.17 | NGC894 (Nebula) | 1.91870° | near-field match | 0 | hold |
| watch | [AT2026apbp](https://www.wis-tns.org/object/2026apbp) | transient_candidate | 47 | 23.17 | Robin's Egg Nebula (Planetary nebula) | 1.65763° | near-field match | 0 | hold |
| watch | [AT2026apcn](https://www.wis-tns.org/object/2026apcn) | transient_candidate | 56 | 23.44 | NGC894 (Nebula) | 1.99798° | near-field match | 0 | hold |
| watch | [AT2026apda](https://www.wis-tns.org/object/2026apda) | transient_candidate | 57 | 20.44 | IC1992 (Nebula) | 1.30189° | near-field match | 0 | hold |
| watch | [AT2026apdf](https://www.wis-tns.org/object/2026apdf) | transient_candidate | 57 | 23.27 | IC2055 (Nebula) | 1.37729° | near-field match | 0 | hold |
| watch | [AT2026apdh](https://www.wis-tns.org/object/2026apdh) | transient_candidate | 57 | 23.18 | IC 1623 (CiG) | 1.91568° | near-field match | 0 | hold |
| watch | [AT2026apdj](https://www.wis-tns.org/object/2026apdj) | transient_candidate | 56 | 22.69 | IC2069 (Nebula) | 1.62390° | near-field match | 0 | hold |
| watch | [AT2026apdl](https://www.wis-tns.org/object/2026apdl) | transient_candidate | 57 | 22.52 | Robin's Egg Nebula (Planetary nebula) | 1.69202° | near-field match | 0 | hold |
| watch | [AT2026apfb](https://www.wis-tns.org/object/2026apfb) | transient_candidate | 57 | 21.79 | IC5344 (Nebula) | 1.78529° | near-field match | 0 | hold |
| watch | [AT2026apvg](https://www.wis-tns.org/object/2026apvg) | transient_candidate | 52 | 20.08 | NGC2279 (Nebula) | 1.57183° | near-field match | 0 | hold |
| watch | [AT2026apvo](https://www.wis-tns.org/object/2026apvo) | transient_candidate | 71 | 19.95 | Collinder 154 (CR154) (Open cluster) | 1.28707° | near-field match | 0 | hold |
| watch | [AT2026apvw](https://www.wis-tns.org/object/2026apvw) | transient_candidate | 86 | 20.58 | Lynds Bright Nebula 574 (LBN574) (HII) | 0.73073° | near-field match | 0 | hold |
| watch | [AT2026apyn](https://www.wis-tns.org/object/2026apyn) | transient_candidate | 57 | 22.37 | NGC894 (Nebula) | 1.92236° | near-field match | 0 | hold |
| watch | [AT2026apzq](https://www.wis-tns.org/object/2026apzq) | transient_candidate | 50 | 21.03 | IC1604 (Nebula) | 1.47126° | near-field match | 0 | hold |
| watch | [AT2026apzx](https://www.wis-tns.org/object/2026apzx) | transient_candidate | 55 | 21.25 | Wolf-Lundmark-Melotte (Galaxy) | 1.01007° | near-field match | 0 | hold |
| watch | [AT2026aqad](https://www.wis-tns.org/object/2026aqad) | transient_candidate | 55 | 20.72 | Lynds Bright Nebula 434 (LBN434) (HII) | 0.80570° | near-field match | 0 | hold |
| watch | [AT2026aqah](https://www.wis-tns.org/object/2026aqah) | transient_candidate | 55 | 20.89 | Lynds Bright Nebula 853 (LBN853) (HII) | 1.56632° | near-field match | 0 | hold |
| watch | [AT2026aqai](https://www.wis-tns.org/object/2026aqai) | transient_candidate | 55 | 21.36 | Melotte 242 (MEL242) (Globular cluster) | 1.82719° | near-field match | 0 | hold |

## Candidate dossiers

### 1. [SN2026apeu](https://www.wis-tns.org/object/2026apeu) near IC4567

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 100/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4567 as this object's host. The 0.00680° (0.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.0196 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-21T15:29:26Z · 5 days · 18.36 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5369....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR5369....1T/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC4567** · `IC4567` |
| Catalog display name | IC4567 |
| Type / constellation | Galaxy · Bootes |
| Catalog magnitude / angular size | 13.6 · 1.34′ × 0.96′ |
| Distance | 73,050 kpc |
| Separation | 0.00680° · 0.41′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) faint, round, gradually brighter middle, or in the middle |

**Why it ranked:** confirmed high-interest transient class; discovered within 7 days; discovery magnitude ≤18.5; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apeu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=234.298705%2043.3038267&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 2. [AT2026apxg](https://www.wis-tns.org/object/2026apxg) near IC 772

**Recommendation:** `hold` · **Priority:** `urgent` · **Score:** 100/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 772 as this object's host. The 0.45510° (27.31′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-24T23:02:15Z · 2 days · 15.73 Clear |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 772** · `IC 772` |
| Catalog display name | NGC 4213 |
| Type / constellation | Galaxy · Com |
| Catalog magnitude / angular size | — · 0.78′ × 0.36′ |
| Distance | — |
| Separation | 0.45510° · 27.31′ |
| Catalog description | NGC 4213 is a elliptical galaxy located 344 million light-years away in the constellation Coma Berenices. It was discovered on April 10, 1785, by astronomer William Herschel. NGC 4213 is a member of the NGC 4213 Group, which is part of the Coma Supercluster. Other members of the group are IC 772, IC 3075, IC 3089, 2MASX J12140497+2404021, and 2MFGC 9641. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 772 has the different designation NGC 4213 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤16.5; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apxg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=183.450292%2024.267306&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 3. [SN2026aprn](https://www.wis-tns.org/object/2026aprn) near NGC 2207 / IC 2163

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 98/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.60127° (96.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.0426 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-23T10:25:18Z · 3 days · 17.93 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5432....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR5432....1T/abstract) |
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
| Separation | 1.60127° · 96.08′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** confirmed high-interest transient class; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aprn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=76.5986887%20-21.9429513&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 4. [SN2026anwx](https://www.wis-tns.org/object/2026anwx) near NGC4546

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 90/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4546 as this object's host. The 1.56486° (93.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.066 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T05:05:29Z · 10 days · 18.28 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5253....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR5253....1T/abstract) |
| Classification references | [2026TNSCR5363....1W](https://ui.adsabs.harvard.edu/abs/2026TNSCR5363....1W/abstract) |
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
| Separation | 1.56486° · 93.89′ |
| Catalog description | NGC 4546 is a lenticular field galaxy located in the direction of the constellation Virgo, with a total population of globular clusters estimated at 390. It is a member of the Virgo II Groups, a series of galaxies and galaxy clusters strung out from the southern edge of the Virgo Supercluster. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anwx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=187.3129413%20-3.6146274&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 5. [AT2026aopp](https://www.wis-tns.org/object/2026aopp) near SN 1994I

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify SN 1994I as this object's host. The 1.64632° (98.78′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-20T02:52:40Z · 6 days · 17.95 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5354....1K](https://ui.adsabs.harvard.edu/abs/2026TNSTR5354....1K/abstract) |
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
| Separation | 1.64632° · 98.78′ |
| Catalog description | SN 1994I is a Type Ic supernova discovered on April 2, 1994 in the Whirlpool Galaxy by amateur astronomers Tim Puckett and Jerry Armstrong of the Atlanta Astronomy Club. Type Ic supernova are a rare type of supernova that result from the explosion of a very massive star that has shed its outer layers of hydrogen and helium. The explosion results in a highly luminous burst of radiation that then dims over the course of weeks or months. SN 1994I was a relatively nearby supernova, and provided an important addition to the then small collection of known Type Ic supernova. Very early images were captured of SN 1994I, as two high school students in Oil City, Pennsylvania serendipitously took images of the Whirlpool Galaxy using the 30-inch telescope at Leuschner Observatory on March 31, 1994, which included SN 1994I just after it began to brighten. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aopp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=2.01935%2032.914371&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 6. [AT2026aoxe](https://www.wis-tns.org/object/2026aoxe) near IC 914

**Recommendation:** `hold` · **Priority:** `urgent` · **Score:** 83/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 914 as this object's host. The 1.44825° (86.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-21T06:56:45Z · 5 days · 17.68 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5371....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR5371....1O/abstract) |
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
| Separation | 1.44825° · 86.89′ |
| Catalog description | NGC 4213 is a elliptical galaxy located 344 million light-years away in the constellation Coma Berenices. It was discovered on April 10, 1785, by astronomer William Herschel. NGC 4213 is a member of the NGC 4213 Group, which is part of the Coma Supercluster. Other members of the group are IC 772, IC 3075, IC 3089, 2MASX J12140497+2404021, and 2MFGC 9641. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 914 has the different designation NGC 4213 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoxe) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=206.4391894%2022.0884638&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 7. [AT2026aqhp](https://www.wis-tns.org/object/2026aqhp) near NGC 3561

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 3561 as this object's host. The 1.70771° (102.46′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T19:27:04Z · 1 days · 18.28 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 3561** · `IC 5349 NED02` |
| Catalog display name | NGC 3561 |
| Type / constellation | Galaxy · Scl |
| Catalog magnitude / angular size | — · 1.03′ × 1.03′ |
| Distance | — |
| Separation | 1.70771° · 102.46′ |
| Catalog description | NGC 3561, also known as Arp 105, is a pair of interacting galaxies NGC 3561A and NGC 3561B within the galaxy cluster Abell 1185 in Ursa Major. It was discovered by British astronomer John Herschel on 30 March 1827. Its common name is "the Guitar" and contains a small tidal dwarf galaxy known as Ambartsumian's Knot that is believed to be the remnant of the extensive tidal tail pulled out of one of the galaxies. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqhp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=356.0305763%20-26.3713375&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 8. [SN2026alrt](https://www.wis-tns.org/object/2026alrt) near NGC2241

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2241 as this object's host. The 1.80884° (108.53′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ic |
| Redshift | 0.026 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-28T23:30:42Z · 28 days · 17.79 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4918....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4918....1T/abstract) |
| Classification references | [2026TNSCR5039....1S](https://ui.adsabs.harvard.edu/abs/2026TNSCR5039....1S/abstract) |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2241** · `NGC2241` |
| Catalog display name | NGC2241 |
| Type / constellation | Open cluster · Dorado |
| Catalog magnitude / angular size | 13.2 · 1.6′ × 1.6′ |
| Distance | — |
| Separation | 1.80884° · 108.53′ |
| Catalog description | NGC 2241 is an open cluster in the constellation Dorado. Located in the Large Magellanic Cloud, it was discovered by John Herschel on January 31, 1835. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude ≤18.5; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alrt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=99.7729595%20-67.9043436&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 9. [AT2026anxf](https://www.wis-tns.org/object/2026anxf) near NGC 157

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 75/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 157 as this object's host. The 1.09032° (65.42′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T19:31:11Z · 11 days · 18.35 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5253....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR5253....1T/abstract) |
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
| Separation | 1.09032° · 65.42′ |
| Catalog description | Extended HIPASS source |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude ≤18.5; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anxf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=8.1198506%20-9.3270613&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 10. [AT2026aoti](https://www.wis-tns.org/object/2026aoti) near IC1140

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1140 as this object's host. The 1.78717° (107.23′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-20T15:18:55Z · 6 days · 18.45 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1140** · `IC1140` |
| Catalog display name | IC1140 |
| Type / constellation | Nebula · Serpens Caput |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.78717° · 107.23′ |
| Catalog description | very faint (S Cl?), a single star 9.5 close |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoti) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=235.8118086%2018.0852471&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 11. [AT2026aoua](https://www.wis-tns.org/object/2026aoua) near Melotte 124 (MEL124)

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Melotte 124 (MEL124) as this object's host. The 1.52709° (91.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-20T06:47:42Z · 6 days · 17.67 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Melotte 124 (MEL124)** · `MEL124` |
| Catalog display name | Melotte 124 (MEL124) |
| Type / constellation | Globular cluster · Bootes |
| Catalog magnitude / angular size | 9.2 · 6.6′ × 6.6′ |
| Distance | 15.9 kpc |
| Separation | 1.52709° · 91.63′ |
| Catalog description | NGC 5466 is a globular cluster of stars in the constellation Boötes. It was discovered by German-British astronomer William Herschel on May 17, 1784, and catalogued as H VI.9. This large, dim cluster has an apparent visual magnitude of 9.2 and spans an angular size of 9.0′. It is relatively distant from the Sun, about 52 thousand light-years (16.0 kpc) away, and 53 thousand light-years (16.3 kpc) from the Galactic Center. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoua) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=209.677273%2028.919392&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 12. [AT2026aqgs](https://www.wis-tns.org/object/2026aqgs) near Lynds Bright Nebula 1064 (LBN1064)

**Recommendation:** `approve` · **Priority:** `urgent` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 1064 (LBN1064) as this object's host. The 0.46750° (28.05′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-23T12:24:57Z · 3 days · 17.84 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 1064 (LBN1064)** · `LBN1064` |
| Catalog display name | Lynds Bright Nebula 1064 (LBN1064) |
| Type / constellation | HII · Canis Major |
| Catalog magnitude / angular size | — · 180′ × 40′ |
| Distance | — |
| Separation | 0.46750° · 28.05′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026aqgs) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=110.6324311%20-29.4235&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 13. [AT2026apax](https://www.wis-tns.org/object/2026apax) near Caldwell 51 (C51)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 93/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Caldwell 51 (C51) as this object's host. The 0.14792° (8.88′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-21T13:01:38Z · 5 days · 18.68 Clear |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5385....1M](https://ui.adsabs.harvard.edu/abs/2026TNSTR5385....1M/abstract) |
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
| Separation | 0.14792° · 8.88′ |
| Catalog description | IC 1613 is an irregular dwarf galaxy located on the outskirts of the Local group around 730 kiloparsecs from Earth in the constellation of Cetus near the star 26 Ceti. It has a low mass with its mass only being around 10^8 solar masses. It has played an important role in the calibration of the Cepheid variable period-luminosity relation for estimating distances. Other than the Magellanic Clouds, it is one of the few Local Group dwarf irregular galaxy where RR Lyrae-type variables have been observed; this factor, along with an unusually low abundance of interstellar dust both within IC 1613 and along the line of sight enable especially accurate distance estimates. IC 1613 was discovered in 1906 by Max Wolf, and is approaching Earth at 234 km/s. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apax) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=16.289828%202.2320448&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 14. [SN2026amgv](https://www.wis-tns.org/object/2026amgv) near NGC5746

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 87/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5746 as this object's host. The 0.75150° (45.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.027984 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T13:27:58Z · 20 days · 18.72 r |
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

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amgv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=221.0368353%201.1994048&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 15. [SN2026anep](https://www.wis-tns.org/object/2026anep) near IC 3075

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 87/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 3075 as this object's host. The 0.52714° (31.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.073013 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T14:38:42Z · 14 days · 19.29 cyan |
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

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anep) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=183.5940486%2023.204776&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 16. [SN2026annb](https://www.wis-tns.org/object/2026annb) near IC 173

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 87/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 173 as this object's host. The 0.34181° (20.51′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.081 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:49:03Z · 11 days · 19.35 orange |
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
| Separation | 0.34181° · 20.51′ |
| Catalog description | IC 3418 is a galaxy in the constellation Virgo. It is most well noted for its tidal tail, which formed after the galaxy collided with the Virgo Cluster some 54 million light years from Earth. The galaxy is home to many starburst regions. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 173 has the different designation IC 3418 as its display name.

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026annb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=29.3024949%201.1508076&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 17. [AT2026aowq](https://www.wis-tns.org/object/2026aowq) near IC5268

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 83/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5268 as this object's host. The 0.22814° (13.69′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-20T16:11:11Z · 6 days · 19.03 Clear |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5268** · `IC5268` |
| Catalog display name | IC5268 |
| Type / constellation | Nebula · Lacerta |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.22814° · 13.69′ |
| Catalog description | bright, small in angular size |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤0.25°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aowq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=343.766571%2036.5811386&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 18. [SN2026alrz](https://www.wis-tns.org/object/2026alrz) near NGC 2782

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2782 as this object's host. The 1.99500° (119.70′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.095 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T12:25:58Z · 24 days · 19.25 orange |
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
| Subject | **NGC 2782** · `NGC 2782` |
| Catalog display name | NGC 2782 |
| Type / constellation | Galaxy · Lyn |
| Catalog magnitude / angular size | 12.36 · 3.25′ × 2.41′ |
| Distance | — |
| Separation | 1.99500° · 119.70′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alrz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=139.7887475%2041.8644004&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 19. [SN2026alvp](https://www.wis-tns.org/object/2026alvp) near NGC1232

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1232 as this object's host. The 1.66673° (100.00′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.1 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T09:53:05Z · 25 days · 19.21 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4933....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR4933....1T/abstract) |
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
| Separation | 1.66673° · 100.00′ |
| Catalog description | NGC 1232, also known as the Eye of God Galaxy is an intermediate spiral galaxy about 50 million light-years away in the constellation Eridanus. It was discovered by German-British astronomer William Herschel on 20 October 1784. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alvp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=45.6858571%20-20.8863771&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 20. [SN2026amvm](https://www.wis-tns.org/object/2026amvm) near NGC3705

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3705 as this object's host. The 1.97370° (118.42′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.06957 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T11:51:48Z · 20 days · 19.42 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5093....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR5093....1S/abstract) |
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

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amvm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=173.3590325%207.4817872&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 21. [AT2026aosm](https://www.wis-tns.org/object/2026aosm) near NGC3892

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3892 as this object's host. The 0.60451° (36.27′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-20T04:44:54Z · 6 days · 19.26 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3892** · `NGC3892` |
| Catalog display name | NGC3892 |
| Type / constellation | Galaxy · Crater |
| Catalog magnitude / angular size | 11.2 · 3.08′ × 2.7′ |
| Distance | — |
| Separation | 0.60451° · 36.27′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aosm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=177.394462%20-10.498134&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 22. [AT2026aosp](https://www.wis-tns.org/object/2026aosp) near NGC4981

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4981 as this object's host. The 0.48007° (28.80′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-20T05:18:03Z · 6 days · 19.4 wide |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.48007° · 28.80′ |
| Catalog description | NGC 4981 is a barred spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 2,002±23 km/s, which corresponds to a Hubble distance of 96.3 ± 6.8 Mly (29.54 ± 2.09 Mpc). However, 20 non-redshift measurements give a closer distance of 72.99 ± 2.10 Mly (22.380 ± 0.645 Mpc). It was discovered by German-British astronomer William Herschel on 17 April 1784. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aosp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=197.0850917%20-6.3112333&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 23. [AT2026aote](https://www.wis-tns.org/object/2026aote) near NGC3981

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3981 as this object's host. The 0.38915° (23.35′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-20T05:02:04Z · 6 days · 19.19 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3981** · `NGC3981` |
| Catalog display name | NGC3981 |
| Type / constellation | Galaxy · Crater |
| Catalog magnitude / angular size | 11 · 3.32′ × 2.11′ |
| Distance | 22,500 kpc |
| Separation | 0.38915° · 23.35′ |
| Catalog description | NGC 3981 is an unbarred spiral galaxy located 65 million light-years away in the constellation of Crater. It was discovered on February 7, 1785, by William Herschel. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aote) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=178.6823033%20-19.6842267&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 24. [AT2026apad](https://www.wis-tns.org/object/2026apad) near IC2106

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2106 as this object's host. The 0.72021° (43.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-20T11:35:25Z · 6 days · 19.22 L |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.72021° · 43.21′ |
| Catalog description | most extremely faint, preceding (westward) / pretty (adv., before F. B. L, S) large, double a single star 24s following (eastward) |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apad) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=74.549368%20-29.127198&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 25. [AT2026apea](https://www.wis-tns.org/object/2026apea) near NGC 5473

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 80/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 5473 as this object's host. The 0.89980° (53.99′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-21T14:31:39Z · 5 days · 18.88 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 5473** · `NGC 5473` |
| Catalog display name | NGC 5473 |
| Type / constellation | Galaxy · UMa |
| Catalog magnitude / angular size | 11.47 · 1.99′ × 1.54′ |
| Distance | — |
| Separation | 0.89980° · 53.99′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apea) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=209.9642271%2055.4650286&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 26. [AT2026aopo](https://www.wis-tns.org/object/2026aopo) near Lynds Bright Nebula 450 (LBN450)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 75/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 450 (LBN450) as this object's host. The 0.13083° (7.85′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T13:25:47Z · 7 days · 18.58 Clear |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5353....1C](https://ui.adsabs.harvard.edu/abs/2026TNSTR5353....1C/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 450 (LBN450)** · `LBN450` |
| Catalog display name | Lynds Bright Nebula 450 (LBN450) |
| Type / constellation | HII · Lacerta |
| Catalog magnitude / angular size | — · 290′ × 90′ |
| Distance | — |
| Separation | 0.13083° · 7.85′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤0.25°.

[TNS object](https://www.wis-tns.org/object/2026aopo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=340.617542%2042.152361&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 27. [AT2026aosd](https://www.wis-tns.org/object/2026aosd) near IC2623

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2623 as this object's host. The 1.55489° (93.29′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-20T04:10:31Z · 6 days · 18.98 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2623** · `IC2623` |
| Catalog display name | IC2623 |
| Type / constellation | Galaxy · Crater |
| Catalog magnitude / angular size | 13.5 · 1.06′ × 0.73′ |
| Distance | 59,500 kpc |
| Separation | 1.55489° · 93.29′ |
| Catalog description | very faint, very small in angular size |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aosd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=165.12961%20-21.44112&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 28. [AT2026aosl](https://www.wis-tns.org/object/2026aosl) near NGC4214

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4214 as this object's host. The 1.36323° (81.79′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T05:13:43Z · 7 days · 19.29 wide |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4214** · `NGC4214` |
| Catalog display name | NGC4214 |
| Type / constellation | Galaxy · Canes Venatici |
| Catalog magnitude / angular size | 9.8 · 6.79′ × 5.28′ |
| Distance | — |
| Separation | 1.36323° · 81.79′ |
| Catalog description | NGC 4214 is a dwarf barred irregular galaxy located around 10 million light-years away in the constellation Canes Venatici. It was discovered on 28 April 1785 by German-British astronomer William Herschel. NGC 4214 is a member of the M94 Group. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aosl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=185.0053483%2035.291035&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 29. [AT2026aotj](https://www.wis-tns.org/object/2026aotj) near Local Group

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Local Group as this object's host. The 1.94557° (116.73′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-20T14:53:28Z · 6 days · 19.28 cyan |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Local Group** · `IC 916` |
| Catalog display name | Local Group |
| Type / constellation | Galaxy · Boo |
| Catalog magnitude / angular size | — · 0.86′ × 0.83′ |
| Distance | — |
| Separation | 1.94557° · 116.73′ |
| Catalog description | The Local Group is the galaxy group that includes the Milky Way, where Earth is located. It consists of two collections of galaxies in a "dumbbell" shape; the Milky Way and its satellites form one lobe, and the Andromeda Galaxy and its satellites constitute the other. The two collections are separated by about 800 kiloparsecs (3×10^6 ly; 2×1019 km) and are moving toward one another with a velocity of 123 km/s. The center of the group is located at about 450 kpc (1.5 million ly) away from the Milky Way, placing it slightly closer to the Andromeda Galaxy by roughly 300 kpc (1 million ly), in which the latter may be more massive than the former in terms of mass. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aotj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=206.636415%2026.1984983&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 30. [AT2026aotx](https://www.wis-tns.org/object/2026aotx) near IC1158

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1158 as this object's host. The 1.89023° (113.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-20T13:41:43Z · 6 days · 19.48 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1158** · `IC1158` |
| Catalog display name | IC1158 |
| Type / constellation | Galaxy · Serpens Caput |
| Catalog magnitude / angular size | 13.1 · 1.89′ × 0.94′ |
| Distance | — |
| Separation | 1.89023° · 113.41′ |
| Catalog description | most extremely faint, preceding (westward) / pretty (adv., before F. B. L, S) large, irregular round |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aotx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=238.5386972%201.3311187&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 31. [AT2026aowe](https://www.wis-tns.org/object/2026aowe) near NGC1087

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1087 as this object's host. The 1.06782° (64.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-21T03:24:19Z · 5 days · 18.5 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1087** · `NGC1087` |
| Catalog display name | NGC1087 |
| Type / constellation | Galaxy · Cetus |
| Catalog magnitude / angular size | 11 · 2.97′ × 1.8′ |
| Distance | — |
| Separation | 1.06782° · 64.07′ |
| Catalog description | NGC 1087 is an intermediate spiral galaxy in Cetus. The central bar/core is very small with many irregular features in the surrounding disk of material. With the many strange features of NGC 1087, its true nature is still uncertain. It has an extremely small nucleus and a very short stellar bar. Unlike most barred galaxies, the bar apparently has some new star-formation taking place. There is a multiple spiral structure defined more by the dust lanes than by luminous matter. Overall, the disc has a very low surface brightness. Even though it appears close to another galaxy, these two galaxies are not interacting and should be considered isolated from one another. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aowe) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=42.547625%20-0.998917&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 32. [AT2026apbc](https://www.wis-tns.org/object/2026apbc) near Caldwell 44 (C44)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Caldwell 44 (C44) as this object's host. The 1.17659° (70.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-21T06:54:50Z · 5 days · 19.32 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Caldwell 44 (C44)** · `C44` |
| Catalog display name | Caldwell 44 (C44) |
| Type / constellation | Galaxy · Pegasus |
| Catalog magnitude / angular size | 11 · 4′ × 3′ |
| Distance | — |
| Separation | 1.17659° · 70.60′ |
| Catalog description | NGC 7479 is a barred spiral galaxy about 105 million light-years away in the constellation Pegasus. William Herschel discovered it in 1784. NGC 7479 is also recognized as a Seyfert galaxy and a LINER undergoing starburst activity not only on the nucleus and the outer arms, but also across the bar of the galaxy, where most of the stars were formed in the last 100 million years. Polarization studies of this galaxy indicate that it recently underwent a minor merger and that it is unique in the radio continuum, with arms opening in a direction opposite to the optical arms. This feature, along with the asymmetrical arms of the galaxy and the intense star formation activity are attributed to a merger with a smaller galaxy. This galaxy is similar in both size and morphology to the barred spiral NGC 1300. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apbc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=345.0348047%2013.0220685&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 33. [AT2026apbw](https://www.wis-tns.org/object/2026apbw) near NGC3672

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3672 as this object's host. The 1.75278° (105.17′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-21T16:28:09Z · 5 days · 19.2 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5371....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR5371....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3672** · `NGC3672` |
| Catalog display name | NGC3672 |
| Type / constellation | Galaxy · Crater |
| Catalog magnitude / angular size | 11.3 · 2.9′ × 1.69′ |
| Distance | — |
| Separation | 1.75278° · 105.17′ |
| Catalog description | NGC 3672 is an unbarred spiral galaxy in the constellation Crater. The galaxy lies about 80 million light years away from Earth, which means, given its apparent dimensions, that NGC 3672 is approximately 100,000 light years across. It was discovered by William Herschel on March 4, 1786. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apbw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=172.0440291%20-11.3688548&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 34. [AT2026apbx](https://www.wis-tns.org/object/2026apbx) near IC630

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC630 as this object's host. The 1.41199° (84.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-21T16:12:09Z · 5 days · 19.25 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC630** · `IC630` |
| Catalog display name | IC630 |
| Type / constellation | Galaxy · Sextans |
| Catalog magnitude / angular size | 13.5 · 2.12′ × 1.67′ |
| Distance | — |
| Separation | 1.41199° · 84.72′ |
| Catalog description | faint, extremely, excessively small in angular size, stellar, a single star 9.5 south preceding 1'.5 |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apbx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=160.397836%20-8.36476&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 35. [AT2026aprw](https://www.wis-tns.org/object/2026aprw) near IC 1776

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1776 as this object's host. The 0.14575° (8.74′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-21T02:58:59Z · 5 days · 19.72 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.14575° · 8.74′ |
| Catalog description | IC 2574, also known as Coddington's Nebula, is a dwarf spiral galaxy discovered by American astronomer Edwin Foster Coddington in 1898. Located in Ursa Major, a constellation in the northern sky, it is an outlying member of the M81 Group. It is believed that 90% of its mass is in the form of dark matter. IC 2574 does not show evidence of interaction with other galaxies. It is currently forming stars; a UV analysis showed clumps of star formation 85 to 500 light-years in size. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1776 has the different designation IC 2574 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aprw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=31.203291%206.203042&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 36. [AT2026aqeh](https://www.wis-tns.org/object/2026aqeh) near NGC2442

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2442 as this object's host. The 0.10461° (6.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:22:39Z · 1 days · 22.91 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2442** · `NGC2442` |
| Catalog display name | NGC2442 |
| Type / constellation | Galaxy · Volans |
| Catalog magnitude / angular size | 10.6 · 4.68′ × 3.09′ |
| Distance | — |
| Separation | 0.10461° · 6.28′ |
| Catalog description | NGC 2442 and NGC 2443 are two parts of a single intermediate spiral galaxy, commonly known as the Meathook Galaxy or the Cobra and Mouse. It is about 50 million light-years away in the constellation Volans. It was discovered by Sir John Herschel on December 23, 1834 during his survey of southern skies with a 18.25 inch diameter reflecting telescope from an observatory he set up in Cape Town, South Africa. Associated with this galaxy is HIPASS J0731-69, a cloud of gas devoid of any stars. It is likely that the cloud was torn loose from NGC 2442 by a companion. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqeh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=113.8847368%20-69.6050856&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 37. [AT2026aqhi](https://www.wis-tns.org/object/2026aqhi) near IC 921

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 73/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 921 as this object's host. The 1.84194° (110.52′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T05:54:09Z · 1 days · 18.57 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 921** · `IC 921` |
| Catalog display name | IC 10 |
| Type / constellation | Galaxy · UMa |
| Catalog magnitude / angular size | — · 0.29′ × 0.2′ |
| Distance | 2.5 ly |
| Separation | 1.84194° · 110.52′ |
| Catalog description | IC 10 is an irregular galaxy in the constellation Cassiopeia. It was discovered by American astronomer Lewis Swift on 8 October 1887. In 1935 Nicholas Mayall became the first to suggest that the object is extragalactic. Edwin Hubble suspected it might belong to the Local Group of galaxies, but its status remained uncertain for decades. The radial velocity of IC 10 was measured in 1962, and it was found to be approaching the Milky Way at approximately 350 km/s, strengthening the evidence for its membership in the Local Group. Its membership in the group was finally confirmed in 1996 by direct measurements of its distance based on observations of Cepheids; most estimates place the galaxy 2–3 million light years from Earth, with some estimates ranging from 1.5–4.5 million light years. Despite its closeness, the galaxy is rather difficult to study because it lies near the plane of the Milky Way and is therefore  heavily obscured by interstellar matter. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 921 has the different designation IC 10 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqhi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=202.631308%2055.209899&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 38. [AT2026anop](https://www.wis-tns.org/object/2026anop) near IC 4168

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 72/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 4168 as this object's host. The 0.54225° (32.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T06:26:58Z · 11 days · 18.89 L |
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
| Separation | 0.54225° · 32.54′ |
| Catalog description | NGC 4930 is a barred spiral galaxy in the constellation Centaurus. The galaxy lies about 80 million light years away from Earth, which means, given its apparent dimensions, that NGC 4930 is approximately 80,000 light years across. It was discovered by John Herschel on June 8, 1834. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 4168 has the different designation NGC 4930 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anop) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=196.9950167%2040.1330356&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 39. [AT2026aosc](https://www.wis-tns.org/object/2026aosc) near IC4216

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4216 as this object's host. The 0.88305° (52.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T13:22:54Z · 21 days · 19.5 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC4216** · `IC4216` |
| Catalog display name | IC4216 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 13.7 · 2.05′ × 0.77′ |
| Distance | 35,550 kpc |
| Separation | 0.88305° · 52.98′ |
| Catalog description | very faint, considerably large, considerably extended 40deg |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aosc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=198.870622%20-11.568874&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 40. [AT2026aotw](https://www.wis-tns.org/object/2026aotw) near NGC5493

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 72/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5493 as this object's host. The 0.90669° (54.40′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T13:31:16Z · 29 days · 18.52 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC5493** · `NGC5493` |
| Catalog display name | NGC5493 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 11.4 · 2.17′ × 1.92′ |
| Distance | — |
| Separation | 0.90669° · 54.40′ |
| Catalog description | NGC 5493 is a peculiar lenticular galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 2,929±19 km/s, which corresponds to a Hubble distance of 140.9 ± 9.9 Mly (43.20 ± 3.04 Mpc). However, three non-redshift measurements give a much closer mean distance of 64.73 ± 31.32 Mly (19.847 ± 9.602 Mpc). It was discovered by German-British astronomer William Herschel on 22 February 1787. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aotw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=212.5329346%20-5.8856039&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 41. [SN2026anzp](https://www.wis-tns.org/object/2026anzp) near IC1538

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 70/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1538 as this object's host. The 1.71081° (102.65′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.0146 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-18T07:15:52Z · 8 days · 19.06 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5284....1T](https://ui.adsabs.harvard.edu/abs/2026TNSTR5284....1T/abstract) |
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
| Separation | 1.71081° · 102.65′ |
| Catalog description | extremely, excessively faint |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anzp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=2.7263264%2029.2942055&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 42. [AT2026amwa](https://www.wis-tns.org/object/2026amwa) near IC5362

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5362 as this object's host. The 1.03665° (62.20′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T19:33:04Z · 17 days · 18.83 wide |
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
| Subject | **IC5362** · `IC5362` |
| Catalog display name | IC5362 |
| Type / constellation | Galaxy · Sculptor |
| Catalog magnitude / angular size | 12.8 · 1.56′ × 1.43′ |
| Distance | 113,000 kpc |
| Separation | 1.03665° · 62.20′ |
| Catalog description | most extremely faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, a star of 8th magnitude south following |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amwa) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=358.8145717%20-27.7146292&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 43. [AT2026ango](https://www.wis-tns.org/object/2026ango) near IC 739

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 739 as this object's host. The 1.85301° (111.18′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-13T21:54:57Z · 13 days · 18.8 Clear |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5181....1M](https://ui.adsabs.harvard.edu/abs/2026TNSTR5181....1M/abstract) |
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
| Separation | 1.85301° · 111.18′ |
| Catalog description | NGC 3951 is a spiral galaxy located 300 million light-years away in the constellation Leo. It was discovered on April 10, 1785, by astronomer William Herschel. NGC 3951 is a member of a group of 5 galaxies known as [T2015] nest 100412 or the UGC 6846 Group, which is part of the Coma Supercluster. Other members of the group are UGC 6846, UGC 6855, IC 739, and 2MASX J11543515+2352505. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 739 has the different designation NGC 3951 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ango) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=177.876043%2022.0098539&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 44. [AT2026aoyr](https://www.wis-tns.org/object/2026aoyr) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.07171° (4.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:51:30Z · 25 days · 23.73 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.07171° · 4.30′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoyr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=62.046682%20-47.834874&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 45. [AT2026aprt](https://www.wis-tns.org/object/2026aprt) near IC4392

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC4392 as this object's host. The 1.68967° (101.38′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | 0.0 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T13:42:21Z · 21 days · 17.34 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5445....1P](https://ui.adsabs.harvard.edu/abs/2026TNSTR5445....1P/abstract) |
| Classification references | [2026TNSCR5448....1B](https://ui.adsabs.harvard.edu/abs/2026TNSCR5448....1B/abstract) |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC4392** · `IC4392` |
| Catalog display name | IC4392 |
| Type / constellation | Nebula · Virgo |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.68967° · 101.38′ |
| Catalog description | extremely, excessively faint, very small in angular size, much / magnitude extended 80deg , faint a single star south following, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude ≤18.5; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aprt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=215.1526862%20-12.0598032&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 46. [AT2026apzj](https://www.wis-tns.org/object/2026apzj) near NGC864

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC864 as this object's host. The 0.06694° (4.02′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:14:08Z · 11 days · 20.66 w |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.06694° · 4.02′ |
| Catalog description | NGC 864 is a star-forming intermediate spiral galaxy located in the Cetus constellation. It's also classified as an isolated galaxy on the AMIGA catalogue as CIG 96. Its discovery and first description was realized by William Herschel in October 25th, 1785 and the findings made public through his Catalogue of Nebulae and Clusters of Stars, published in 1786. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apzj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=33.8583914%205.9357966&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 47. [AT2026aqhq](https://www.wis-tns.org/object/2026aqhq) near Lynds Bright Nebula 751 (LBN751)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 65/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 751 (LBN751) as this object's host. The 1.31481° (78.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T10:30:12Z · 1 days · 17.99 orange |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 751 (LBN751)** · `LBN751` |
| Catalog display name | Lynds Bright Nebula 751 (LBN751) |
| Type / constellation | HII · Auriga |
| Catalog magnitude / angular size | — · 160′ × 20′ |
| Distance | — |
| Separation | 1.31481° · 78.89′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude ≤18.5; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026aqhq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=86.7210533%2050.84948&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 48. [AT2026aqeg](https://www.wis-tns.org/object/2026aqeg) near Butterfly nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Butterfly nebula as this object's host. The 0.14649° (8.79′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:27:57Z · 1 days · 22.54 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Butterfly nebula** · `IC2220` |
| Catalog display name | Butterfly nebula |
| Type / constellation | reflection nebula · Carina |
| Catalog magnitude / angular size | — · 5′ × 5′ |
| Distance | — |
| Separation | 0.14649° · 8.79′ |
| Catalog description | IC 2220, also known as the Toby Jug Nebula, is a reflection nebula located 1200 light years away in the southern constellation of Carina. The nebula was observed by the Gemini South telescope in 2023. It has an almost symmetrical bipolar structure, made up of gas and dust, reflecting light of the central red giant star HR 3126. This is rarely seen because the end-of-life phase of this type of star is relatively brief. Astronomers think that it is formed following the interaction between the dying red giant and a former companion star. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤0.25°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqeg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=118.9721913%20-59.0436753&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 49. [AT2026aqhj](https://www.wis-tns.org/object/2026aqhj) near IC1538

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 63/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1538 as this object's host. The 1.66138° (99.68′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T19:19:05Z · 1 days · 18.96 L |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.66138° · 99.68′ |
| Catalog description | extremely, excessively faint |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqhj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=5.308683%2028.52336&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 50. [SN2026amak](https://www.wis-tns.org/object/2026amak) near NGC3301

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3301 as this object's host. The 1.54059° (92.44′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.135 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-03T05:59:09Z · 23 days · 19.66 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4973....1P](https://ui.adsabs.harvard.edu/abs/2026TNSTR4973....1P/abstract) |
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

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amak) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=157.5594972%2022.6386746&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 51. [SN2026amfo](https://www.wis-tns.org/object/2026amfo) near NGC3953

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3953 as this object's host. The 1.40605° (84.36′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.06 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T10:51:10Z · 20 days · 19.8 g |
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
| Subject | **NGC3953** · `NGC3953` |
| Catalog display name | NGC3953 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 10.1 · 6.14′ × 3.13′ |
| Distance | — |
| Separation | 1.40605° · 84.36′ |
| Catalog description | NGC 3953 is a barred spiral galaxy located in the constellation Ursa Major. Its velocity with respect to the cosmic microwave background is 1,236±13 km/s, which corresponds to a Hubble distance of 59.4 ± 4.2 Mly (18.22 ± 1.29 Mpc). However, 33 non-redshift measurements give a closer mean distance of 54.10 ± 1.93 Mly (16.588 ± 0.592 Mpc). It was discovered by Pierre Méchain on 12 March 1781. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amfo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=176.184348%2052.1028541&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 52. [AT2026aodv](https://www.wis-tns.org/object/2026aodv) near NGC3198

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3198 as this object's host. The 0.74125° (44.47′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T03:55:27Z · 7 days · 19.56 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5318....1R](https://ui.adsabs.harvard.edu/abs/2026TNSTR5318....1R/abstract) |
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
| Separation | 0.74125° · 44.47′ |
| Catalog description | NGC 3198, also known as Herschel 146 is a barred spiral galaxy in the constellation Ursa Major. It was discovered by German-British astronomer William Herschel on 15 January 1788. NGC 3198 is located in the Leo Spur, which is part of the Virgo Supercluster, and is approximately 47 million light years away. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aodv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=155.917009%2045.2154089&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 53. [AT2026aotz](https://www.wis-tns.org/object/2026aotz) near NGC5713

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5713 as this object's host. The 0.52056° (31.23′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T13:33:04Z · 7 days · 19.78 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC5713** · `NGC5713` |
| Catalog display name | NGC5713 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 11.3 · 2.47′ × 1.7′ |
| Distance | — |
| Separation | 0.52056° · 31.23′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aotz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=219.750447%200.1396631&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 54. [AT2026aowj](https://www.wis-tns.org/object/2026aowj) near IC93

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC93 as this object's host. The 0.89432° (53.66′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-20T04:04:07Z · 6 days · 20.03 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC93** · `IC93` |
| Catalog display name | IC93 |
| Type / constellation | Galaxy · Cetus |
| Catalog magnitude / angular size | 13.6 · 1.21′ × 0.56′ |
| Distance | — |
| Separation | 0.89432° · 53.66′ |
| Catalog description | very faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, little (adv.); long (adj.) extended, a star of 8th magnitude following (eastward) 14s , 1'north |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aowj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=19.2164902%20-17.7901478&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 55. [AT2026aoxh](https://www.wis-tns.org/object/2026aoxh) near NGC5033

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC5033 as this object's host. The 0.63494° (38.10′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T06:13:51Z · 7 days · 19.65 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC5033** · `NGC5033` |
| Catalog display name | NGC5033 |
| Type / constellation | Galaxy · Canes Venatici |
| Catalog magnitude / angular size | 10.7 · 9.84′ × 4.58′ |
| Distance | — |
| Separation | 0.63494° · 38.10′ |
| Catalog description | NGC 5033 is an inclined spiral galaxy located in the constellation Canes Venatici. Its velocity with respect to the cosmic microwave background is 1,101±16 km/s, which corresponds to a Hubble distance of 53.0 ± 3.8 Mly (16.24 ± 1.16 Mpc). Additionally, 25 non-redshift measurements give a similar distance of 53.71 ± 4.38 Mly (16.468 ± 1.344 Mpc). It was discovered by German-British astronomer William Herschel on 1 May 1785. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoxh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=197.674114%2036.283377&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 56. [AT2026aoxp](https://www.wis-tns.org/object/2026aoxp) near IC 1011

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1011 as this object's host. The 0.89754° (53.85′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T13:33:04Z · 7 days · 19.75 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1011** · `IC 1011` |
| Catalog display name | IC 1011 |
| Type / constellation | Galaxy · Vir |
| Catalog magnitude / angular size | — · 0.84′ × 0.56′ |
| Distance | — |
| Separation | 0.89754° · 53.85′ |
| Catalog description | IC 1011 is a barred spiral galaxy with apparent magnitude of 14.7, and with a redshift of z=0.02564 (SIMBAD) or 0.025703 (NASA), yielding a distance of 100 to 120 megaparsecs. Its light takes 349.5 million years to reach Earth. IC 1011's calculated age is approximately 12.95 billion years. The IC designation comes from the Index Catalogue. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoxp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=217.602048%200.323999&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 57. [AT2026aozj](https://www.wis-tns.org/object/2026aozj) near NGC1395

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1395 as this object's host. The 0.45974° (27.58′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-21T07:13:29Z · 5 days · 22.27 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1395** · `NGC1395` |
| Catalog display name | NGC1395 |
| Type / constellation | Galaxy · Eridanus |
| Catalog magnitude / angular size | 9.7 · 4.71′ × 3.97′ |
| Distance | — |
| Separation | 0.45974° · 27.58′ |
| Catalog description | NGC 1395 is an elliptical galaxy located in the constellation Eridanus. It is located at a distance of circa 75 million light years from Earth, which, given its apparent dimensions, means that NGC 1395 is about 130,000 light years across. It was discovered by William Herschel on November 17, 1784. It is a member of the Eridanus Cluster. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aozj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.893107%20-23.413206&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 58. [AT2026aozn](https://www.wis-tns.org/object/2026aozn) near NGC1332

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1332 as this object's host. The 0.84781° (50.87′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-21T07:13:29Z · 5 days · 23.09 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.84781° · 50.87′ |
| Catalog description | NGC 1332 is an almost edge-on elliptical galaxy located in constellation of Eridanus. Situated about 70 million light years away, it is a member of the Eridanus Cluster of galaxies, a cluster of about 200 galaxies. It is also the brightest member of the NGC 1332 Group. It was discovered by William Herschel on 9 December 1784. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aozn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=51.021596%20-22.012183&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 59. [AT2026apal](https://www.wis-tns.org/object/2026apal) near NGC2822

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2822 as this object's host. The 0.99587° (59.75′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-21T08:29:28Z · 5 days · 21.3 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2822** · `NGC2822` |
| Catalog display name | NGC2822 |
| Type / constellation | Galaxy · Carina |
| Catalog magnitude / angular size | 11.4 · 3.96′ × 2.72′ |
| Distance | — |
| Separation | 0.99587° · 59.75′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apal) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=136.2207543%20-69.0357091&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 60. [AT2026apan](https://www.wis-tns.org/object/2026apan) near NGC2822

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2822 as this object's host. The 0.66393° (39.84′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-21T08:29:28Z · 5 days · 20.85 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2822** · `NGC2822` |
| Catalog display name | NGC2822 |
| Type / constellation | Galaxy · Carina |
| Catalog magnitude / angular size | 11.4 · 3.96′ × 2.72′ |
| Distance | — |
| Separation | 0.66393° · 39.84′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apan) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=139.9042551%20-69.2190331&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 61. [AT2026apby](https://www.wis-tns.org/object/2026apby) near NGC3511

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3511 as this object's host. The 0.39406° (23.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-21T16:59:15Z · 5 days · 19.9 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3511** · `NGC3511` |
| Catalog display name | NGC3511 |
| Type / constellation | Galaxy · Crater |
| Catalog magnitude / angular size | 11 · 6.04′ × 2′ |
| Distance | 12,450 kpc |
| Separation | 0.39406° · 23.64′ |
| Catalog description | NGC 3511 is an intermediate spiral galaxy located in the constellation Crater. It is located at a distance of about 41 million light years from Earth, which, given its apparent dimensions, means that NGC 3511 is about 107,000 light years across. It was discovered by William Herschel on December 21, 1786. It lies two degrees west of Beta Crateris. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apby) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=165.921388%20-23.474674&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 62. [AT2026appa](https://www.wis-tns.org/object/2026appa) near NGC1433

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1433 as this object's host. The 0.87378° (52.43′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T04:50:27Z · 7 days · 23.03 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.87378° · 52.43′ |
| Catalog description | NGC 1433 is a barred spiral galaxy with a double ring structure located in the constellation of Horologium. It was discovered by James Dunlop on 28 September 1826, and lies a distance of 46 million light-years from Earth. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026appa) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=56.717251%20-47.519656&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 63. [AT2026apqf](https://www.wis-tns.org/object/2026apqf) near IC1914

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1914 as this object's host. The 0.63248° (37.95′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T04:53:08Z · 7 days · 22.85 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.63248° · 37.95′ |
| Catalog description | spiral? |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apqf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=49.511165%20-49.0081&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 64. [AT2026apru](https://www.wis-tns.org/object/2026apru) near IC 40

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 40 as this object's host. The 0.38039° (22.82′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-21T03:10:08Z · 5 days · 20.18 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 40** · `IC 40` |
| Catalog display name | NGC 977 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 1.05′ × 0.43′ |
| Distance | — |
| Separation | 0.38039° · 22.82′ |
| Catalog description | NGC 977 is a intermediate spiral galaxy in the constellation of Cetus. Its velocity with respect to the cosmic microwave background is 4,356±19 km/s, which corresponds to a Hubble distance of 209.6 ± 14.7 Mly (64.25 ± 4.51 Mpc). Additionally, six non-redshift measurements give a similar mean distance of 217.00 ± 17.56 Mly (66.533 ± 5.384 Mpc). It was discovered by German-British astronomer William Herschel on 28 November 1785. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 40 has the different designation NGC 977 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apru) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=10.073428%202.7561034&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 65. [AT2026aqcx](https://www.wis-tns.org/object/2026aqcx) near IC2200

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2200 as this object's host. The 0.92584° (55.55′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:26:01Z · 1 days · 21.7 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2200** · `IC2200` |
| Catalog display name | IC2200 |
| Type / constellation | Galaxy · Carina |
| Catalog magnitude / angular size | 13.2 · 1.33′ × 0.78′ |
| Distance | — |
| Separation | 0.92584° · 55.55′ |
| Catalog description | extremely, excessively faint, extremely, excessively small in angular size, extremely, excessively extended 65deg , between 2 stars (pl.), suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqcx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=113.8387381%20-61.9347231&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 66. [AT2026aqdi](https://www.wis-tns.org/object/2026aqdi) near IC2200

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2200 as this object's host. The 0.40902° (24.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:26:01Z · 1 days · 21.73 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2200** · `IC2200` |
| Catalog display name | IC2200 |
| Type / constellation | Galaxy · Carina |
| Catalog magnitude / angular size | 13.2 · 1.33′ × 0.78′ |
| Distance | — |
| Separation | 0.40902° · 24.54′ |
| Catalog description | extremely, excessively faint, extremely, excessively small in angular size, extremely, excessively extended 65deg , between 2 stars (pl.), suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqdi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=112.2548338%20-61.9530248&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 67. [AT2026aqdl](https://www.wis-tns.org/object/2026aqdl) near IC2202

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2202 as this object's host. The 0.47239° (28.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:23:58Z · 1 days · 21.32 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2202** · `IC2202` |
| Catalog display name | IC2202 |
| Type / constellation | Galaxy · Volans |
| Catalog magnitude / angular size | 13.6 · 2.16′ × 0.67′ |
| Distance | 46,000 kpc |
| Separation | 0.47239° · 28.34′ |
| Catalog description | extremely, excessively faint, extremely, excessively small in angular size, round |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqdl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=113.2003698%20-67.5106009&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 68. [AT2026aqfy](https://www.wis-tns.org/object/2026aqfy) near IC2200

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 60/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2200 as this object's host. The 0.96336° (57.80′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:26:01Z · 1 days · 21.8 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2200** · `IC2200` |
| Catalog display name | IC2200 |
| Type / constellation | Galaxy · Carina |
| Catalog magnitude / angular size | 13.2 · 1.33′ × 0.78′ |
| Distance | — |
| Separation | 0.96336° · 57.80′ |
| Catalog description | extremely, excessively faint, extremely, excessively small in angular size, extremely, excessively extended 65deg , between 2 stars (pl.), suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqfy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=110.016831%20-62.5093451&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 69. [SN2026anoo](https://www.wis-tns.org/object/2026anoo) near IC 2109

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 57/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 2109 as this object's host. The 0.49280° (29.57′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.064 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T04:07:30Z · 11 days · 20.01 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR5237....1S](https://ui.adsabs.harvard.edu/abs/2026TNSTR5237....1S/abstract) |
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

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anoo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=74.4801326%200.1092465&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 70. [AT2026aowb](https://www.wis-tns.org/object/2026aowb) near Lynds Bright Nebula 1043 (LBN1043)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 1043 (LBN1043) as this object's host. The 1.43396° (86.04′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-20T19:05:07Z · 6 days · 19.25 Clear |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 1043 (LBN1043)** · `LBN1043` |
| Catalog display name | Lynds Bright Nebula 1043 (LBN1043) |
| Type / constellation | HII · Canis Major |
| Catalog magnitude / angular size | — · 20′ × 10′ |
| Distance | — |
| Separation | 1.43396° · 86.04′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026aowb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=105.7705%20-18.698083&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 71. [AT2026aowp](https://www.wis-tns.org/object/2026aowp) near Lynds Bright Nebula 891 (LBN891)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 891 (LBN891) as this object's host. The 1.74379° (104.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-20T21:29:55Z · 6 days · 18.52 Clear |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.74379° · 104.63′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; discovery magnitude in watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026aowp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=106.1485977%2017.5696297&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 72. [AT2026aptr](https://www.wis-tns.org/object/2026aptr) near Hole in a Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Hole in a Cluster as this object's host. The 0.16535° (9.92′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T22:29:54Z · 26 days · 25.29 F087 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.16535° · 9.92′ |
| Catalog description | NGC 6811 is an open cluster in the constellation of Cygnus, near the constellation of Lyra. It has an angular size half that of the full Moon and includes about 1000 stars of roughly similar magnitude. It has also been called "The Hole in the Cluster" or "Hole in a Cluster" because of its dark center. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤0.25°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aptr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=294.465092%2046.520981&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 73. [AT2026aptv](https://www.wis-tns.org/object/2026aptv) near NGC3176

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 55/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3176 as this object's host. The 1.16918° (70.15′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T11:05:55Z · 19 days · 19.38 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3176** · `NGC3176` |
| Catalog display name | NGC3176 |
| Type / constellation | Nebula · Hydra |
| Catalog magnitude / angular size | — · 0.6′ × 0.6′ |
| Distance | — |
| Separation | 1.16918° · 70.15′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aptv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=154.70719%20-18.219218&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 74. [AT2026apsk](https://www.wis-tns.org/object/2026apsk) near Lynds Bright Nebula 906 (LBN906)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 54/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 906 (LBN906) as this object's host. The 0.99218° (59.53′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-18T19:47:36Z · 8 days · 19.33 Clear |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 906 (LBN906)** · `LBN906` |
| Catalog display name | Lynds Bright Nebula 906 (LBN906) |
| Type / constellation | HII · Eridanus |
| Catalog magnitude / angular size | — · 40′ × 30′ |
| Distance | — |
| Separation | 0.99218° · 59.53′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; discovery magnitude in watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026apsk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=69.622612%20-4.6294003&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 75. [AT2026aopw](https://www.wis-tns.org/object/2026aopw) near NGC4026

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4026 as this object's host. The 1.05260° (63.16′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-20T05:07:07Z · 6 days · 19.53 L |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.05260° · 63.16′ |
| Catalog description | NGC 4026 is an edge-on lenticular galaxy in the constellation Ursa Major. It is located at a distance of circa 50 million light years from Earth, which, given its apparent dimensions, means that NGC 4026 is about 80,000 light years across. It was discovered by William Herschel on April 12, 1789. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aopw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=178.793746%2050.152901&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 76. [AT2026apam](https://www.wis-tns.org/object/2026apam) near NGC2822

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2822 as this object's host. The 1.15106° (69.06′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-21T08:29:28Z · 5 days · 20.32 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2822** · `NGC2822` |
| Catalog display name | NGC2822 |
| Type / constellation | Galaxy · Carina |
| Catalog magnitude / angular size | 11.4 · 3.96′ × 2.72′ |
| Distance | — |
| Separation | 1.15106° · 69.06′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apam) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=139.3098961%20-68.5350016&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 77. [AT2026apff](https://www.wis-tns.org/object/2026apff) near NGC3887

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3887 as this object's host. The 1.83858° (110.31′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-21T17:15:38Z · 5 days · 19.88 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.83858° · 110.31′ |
| Catalog description | NGC 3887 is a barred spiral galaxy in the constellation Crater. The galaxy lies about 55 million light years away from Earth, which means, given its apparent dimensions, that NGC 3887 is approximately 60,000 light years across. It was discovered by William Herschel on December 31, 1785. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apff) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=178.457418%20-17.734649&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 78. [AT2026apfg](https://www.wis-tns.org/object/2026apfg) near NGC3672

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3672 as this object's host. The 1.15204° (69.12′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-21T17:11:42Z · 5 days · 20.1 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3672** · `NGC3672` |
| Catalog display name | NGC3672 |
| Type / constellation | Galaxy · Crater |
| Catalog magnitude / angular size | 11.3 · 2.9′ × 1.69′ |
| Distance | — |
| Separation | 1.15204° · 69.12′ |
| Catalog description | NGC 3672 is an unbarred spiral galaxy in the constellation Crater. The galaxy lies about 80 million light years away from Earth, which means, given its apparent dimensions, that NGC 3672 is approximately 100,000 light years across. It was discovered by William Herschel on March 4, 1786. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apfg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=172.385317%20-9.490855&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 79. [AT2026apov](https://www.wis-tns.org/object/2026apov) near NGC1511

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1511 as this object's host. The 1.18305° (70.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T03:15:48Z · 7 days · 22.15 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1511** · `NGC1511` |
| Catalog display name | NGC1511 |
| Type / constellation | Galaxy · Hydrus |
| Catalog magnitude / angular size | 11.3 · 3.66′ × 1.47′ |
| Distance | — |
| Separation | 1.18305° · 70.98′ |
| Catalog description | NGC 1511 is a barred spiral galaxy in the constellation of Hydrus. Its velocity with respect to the cosmic microwave background is 1341 ± 5 km/s, which corresponds to a Hubble distance of 19.76 ± 1.39 Mpc. It was discovered by British astronomer John Herschel on 2 November 1834. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apov) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.667204%20-68.725013&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 80. [AT2026apow](https://www.wis-tns.org/object/2026apow) near IC 2103

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 2103 as this object's host. The 1.68437° (101.06′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T02:40:07Z · 7 days · 21.95 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 2103** · `IC 2103` |
| Catalog display name | NGC 953 |
| Type / constellation | Galaxy · Men |
| Catalog magnitude / angular size | — · 2.02′ × 0.34′ |
| Distance | — |
| Separation | 1.68437° · 101.06′ |
| Catalog description | NGC 953 is an elliptical galaxy in the constellation Triangulum. It has an apparent magnitude of 14.5. It was discovered by German astronomer Heinrich Louis d'Arrest on September 26, 1865. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 2103 has the different designation NGC 953 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apow) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=67.18332%20-75.289413&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 81. [AT2026appg](https://www.wis-tns.org/object/2026appg) near IC1914

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1914 as this object's host. The 1.34071° (80.44′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T04:52:26Z · 7 days · 22.61 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.34071° · 80.44′ |
| Catalog description | spiral? |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026appg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=48.175809%20-48.827963&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 82. [AT2026appk](https://www.wis-tns.org/object/2026appk) near IC1914

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1914 as this object's host. The 1.62310° (97.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T04:53:08Z · 7 days · 21.67 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.62310° · 97.39′ |
| Catalog description | spiral? |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026appk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=48.255674%20-48.361157&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 83. [AT2026appv](https://www.wis-tns.org/object/2026appv) near Triangulum Galaxy

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Triangulum Galaxy as this object's host. The 1.86453° (111.87′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T12:18:50Z · 7 days · 20.63 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Triangulum Galaxy** · `IC 3429` |
| Catalog display name | Triangulum Galaxy |
| Type / constellation | Galaxy · Com |
| Catalog magnitude / angular size | — · 0.38′ × 0.33′ |
| Distance | — |
| Separation | 1.86453° · 111.87′ |
| Catalog description | The Triangulum Galaxy is a spiral galaxy 2.878 million light-years (ly) from Earth in the constellation Triangulum. It is catalogued as Messier 33 or NGC 598. With the D25 isophotal diameter of 18.74 kiloparsecs (61,100 light-years), the Triangulum Galaxy is the third-largest member of the Local Group of galaxies, behind the Andromeda Galaxy and the Milky Way. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026appv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=187.166453%2021.711574&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 84. [AT2026apuh](https://www.wis-tns.org/object/2026apuh) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.99794° (119.88′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-22T14:50:12Z · 4 days · 25.59 F087 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.99794° · 119.88′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apuh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.806183%2073.069525&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 85. [AT2026apuj](https://www.wis-tns.org/object/2026apuj) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.88090° (112.85′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-22T14:33:15Z · 4 days · 26.35 F087 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.88090° · 112.85′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apuj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.602008%2072.865108&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 86. [AT2026aqas](https://www.wis-tns.org/object/2026aqas) near IC2200

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2200 as this object's host. The 1.92501° (115.50′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:18:41Z · 1 days · 21.89 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2200** · `IC2200` |
| Catalog display name | IC2200 |
| Type / constellation | Galaxy · Carina |
| Catalog magnitude / angular size | 13.2 · 1.33′ × 0.78′ |
| Distance | — |
| Separation | 1.92501° · 115.50′ |
| Catalog description | extremely, excessively faint, extremely, excessively small in angular size, extremely, excessively extended 65deg , between 2 stars (pl.), suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqas) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=109.12839%20-61.0263774&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 87. [AT2026aqbj](https://www.wis-tns.org/object/2026aqbj) near NGC2442

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2442 as this object's host. The 1.75928° (105.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:21:22Z · 1 days · 21.52 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2442** · `NGC2442` |
| Catalog display name | NGC2442 |
| Type / constellation | Galaxy · Volans |
| Catalog magnitude / angular size | 10.6 · 4.68′ × 3.09′ |
| Distance | — |
| Separation | 1.75928° · 105.56′ |
| Catalog description | NGC 2442 and NGC 2443 are two parts of a single intermediate spiral galaxy, commonly known as the Meathook Galaxy or the Cobra and Mouse. It is about 50 million light-years away in the constellation Volans. It was discovered by Sir John Herschel on December 23, 1834 during his survey of southern skies with a 18.25 inch diameter reflecting telescope from an observatory he set up in Cape Town, South Africa. Associated with this galaxy is HIPASS J0731-69, a cloud of gas devoid of any stars. It is likely that the cloud was torn loose from NGC 2442 by a companion. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqbj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=111.3725566%20-71.0315323&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 88. [AT2026aqbk](https://www.wis-tns.org/object/2026aqbk) near NGC2640

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2640 as this object's host. The 1.02545° (61.53′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:30:42Z · 1 days · 22.07 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.02545° · 61.53′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqbk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=127.6972999%20-55.5332503&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 89. [AT2026aqcb](https://www.wis-tns.org/object/2026aqcb) near IC2200

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2200 as this object's host. The 1.34171° (80.50′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:26:01Z · 1 days · 21.65 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2200** · `IC2200` |
| Catalog display name | IC2200 |
| Type / constellation | Galaxy · Carina |
| Catalog magnitude / angular size | 13.2 · 1.33′ × 0.78′ |
| Distance | — |
| Separation | 1.34171° · 80.50′ |
| Catalog description | extremely, excessively faint, extremely, excessively small in angular size, extremely, excessively extended 65deg , between 2 stars (pl.), suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqcb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=113.1195279%20-61.1064828&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 90. [AT2026aqdd](https://www.wis-tns.org/object/2026aqdd) near IC2202

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2202 as this object's host. The 1.43356° (86.01′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:23:58Z · 1 days · 22.2 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2202** · `IC2202` |
| Catalog display name | IC2202 |
| Type / constellation | Galaxy · Volans |
| Catalog magnitude / angular size | 13.6 · 2.16′ × 0.67′ |
| Distance | 46,000 kpc |
| Separation | 1.43356° · 86.01′ |
| Catalog description | extremely, excessively faint, extremely, excessively small in angular size, round |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqdd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=113.32095%20-66.2413109&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 91. [AT2026aqew](https://www.wis-tns.org/object/2026aqew) near IC2200

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2200 as this object's host. The 1.76789° (106.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:18:41Z · 1 days · 21.97 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2200** · `IC2200` |
| Catalog display name | IC2200 |
| Type / constellation | Galaxy · Carina |
| Catalog magnitude / angular size | 13.2 · 1.33′ × 0.78′ |
| Distance | — |
| Separation | 1.76789° · 106.07′ |
| Catalog description | extremely, excessively faint, extremely, excessively small in angular size, extremely, excessively extended 65deg , between 2 stars (pl.), suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqew) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=108.8509394%20-61.4440029&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 92. [AT2026aqfh](https://www.wis-tns.org/object/2026aqfh) near IC2202

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2202 as this object's host. The 1.95159° (117.10′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:23:16Z · 1 days · 22.1 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2202** · `IC2202` |
| Catalog display name | IC2202 |
| Type / constellation | Galaxy · Volans |
| Catalog magnitude / angular size | 13.6 · 2.16′ × 0.67′ |
| Distance | 46,000 kpc |
| Separation | 1.95159° · 117.10′ |
| Catalog description | extremely, excessively faint, extremely, excessively small in angular size, round |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqfh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=106.9061912%20-67.3741249&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 93. [AT2026aqfq](https://www.wis-tns.org/object/2026aqfq) near IC2200

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2200 as this object's host. The 1.14649° (68.79′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:18:41Z · 1 days · 21.11 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2200** · `IC2200` |
| Catalog display name | IC2200 |
| Type / constellation | Galaxy · Carina |
| Catalog magnitude / angular size | 13.2 · 1.33′ × 0.78′ |
| Distance | — |
| Separation | 1.14649° · 68.79′ |
| Catalog description | extremely, excessively faint, extremely, excessively small in angular size, extremely, excessively extended 65deg , between 2 stars (pl.), suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqfq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=109.9983487%20-61.7438617&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 94. [AT2026aqfw](https://www.wis-tns.org/object/2026aqfw) near NGC2442

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2442 as this object's host. The 1.15922° (69.55′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:21:58Z · 1 days · 22.18 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2442** · `NGC2442` |
| Catalog display name | NGC2442 |
| Type / constellation | Galaxy · Volans |
| Catalog magnitude / angular size | 10.6 · 4.68′ × 3.09′ |
| Distance | — |
| Separation | 1.15922° · 69.55′ |
| Catalog description | NGC 2442 and NGC 2443 are two parts of a single intermediate spiral galaxy, commonly known as the Meathook Galaxy or the Cobra and Mouse. It is about 50 million light-years away in the constellation Volans. It was discovered by Sir John Herschel on December 23, 1834 during his survey of southern skies with a 18.25 inch diameter reflecting telescope from an observatory he set up in Cape Town, South Africa. Associated with this galaxy is HIPASS J0731-69, a cloud of gas devoid of any stars. It is likely that the cloud was torn loose from NGC 2442 by a companion. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqfw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=115.2833413%20-70.6171676&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 95. [AT2026aqga](https://www.wis-tns.org/object/2026aqga) near NGC2434

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 53/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2434 as this object's host. The 1.32682° (79.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:22:39Z · 1 days · 21.89 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2434** · `NGC2434` |
| Catalog display name | NGC2434 |
| Type / constellation | Galaxy · Volans |
| Catalog magnitude / angular size | 11.3 · 2.69′ × 2.2′ |
| Distance | — |
| Separation | 1.32682° · 79.61′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqga) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=110.0913204%20-69.6707106&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 96. [AT2026alce](https://www.wis-tns.org/object/2026alce) near NGC3319

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3319 as this object's host. The 0.88341° (53.00′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-26T12:16:24Z · 30 days · 19.6 r |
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
| Subject | **NGC3319** · `NGC3319` |
| Catalog display name | NGC3319 |
| Type / constellation | Galaxy · Ursa Major |
| Catalog magnitude / angular size | 11.4 · 3.63′ × 1.77′ |
| Distance | — |
| Separation | 0.88341° · 53.00′ |
| Catalog description | NGC 3319 is a barred spiral galaxy in the constellation Ursa Major. It was discovered by William Herschel on Feb 3, 1788. It is rich in gas and lacks a galactic bulge. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alce) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=160.7376678%2042.2168305&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 97. [AT2026alkq](https://www.wis-tns.org/object/2026alkq) near NGC1187

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1187 as this object's host. The 0.89462° (53.68′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T11:18:29Z · 27 days · 20.03 L |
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
| Separation | 0.89462° · 53.68′ |
| Catalog description | NGC 1187 is a barred spiral galaxy located about 60 million light-years away in the constellation of Eridanus. It was discovered on December 9, 1784 by the astronomer William Herschel. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alkq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=44.6872359%20-22.7889647&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 98. [AT2026amwk](https://www.wis-tns.org/object/2026amwk) near IC148

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC148 as this object's host. The 0.63300° (37.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T00:00:53Z · 17 days · 19.73 wide |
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
| Subject | **IC148** · `IC148` |
| Catalog display name | IC148 |
| Type / constellation | Galaxy · Pisces |
| Catalog magnitude / angular size | 13.8 · 1.82′ × 0.57′ |
| Distance | 9,245 kpc |
| Separation | 0.63300° · 37.98′ |
| Catalog description | most extremely faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, very difficult, 660 south following |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amwk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=25.7719373%2014.5898526&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 99. [AT2026aops](https://www.wis-tns.org/object/2026aops) near IC467

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC467 as this object's host. The 0.97141° (58.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T09:51:45Z · 16 days · 20.34 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC467** · `IC467` |
| Catalog display name | IC467 |
| Type / constellation | Galaxy · Camelopardalis |
| Catalog magnitude / angular size | 12.6 · 1.99′ × 0.94′ |
| Distance | 31,900 kpc |
| Separation | 0.97141° · 58.28′ |
| Catalog description | very faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, suddenly (abruptly) / south suddenly (abruptly) / south faint of 2336 |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aops) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=116.5567235%2079.2225083&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 100. [AT2026aoqm](https://www.wis-tns.org/object/2026aoqm) near NGC3521

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3521 as this object's host. The 0.93148° (55.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T23:05:16Z · 16 days · 22.16 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.93148° · 55.89′ |
| Catalog description | NGC 3521, also known as the Bubble Galaxy, is a flocculent intermediate spiral galaxy located in the constellation Leo. Its velocity with respect to the cosmic microwave background is 1167 ± 26 km/s, which corresponds to a Hubble distance of 56.1 ± 4.1 Mly (17.21 ± 1.26 Mpc). However, 26 non-redshift measurements give a much closer distance of 37.17 ± 1.83 Mly (11.395 ± 0.56 Mpc). It was discovered by German-British astronomer William Herschel on 22 February 1784. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoqm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=165.931583%200.842036&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 101. [AT2026aotd](https://www.wis-tns.org/object/2026aotd) near IC 1827

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1827 as this object's host. The 0.89534° (53.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T04:16:04Z · 21 days · 20.22 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 0.89534° · 53.72′ |
| Catalog description | NGC 2804 is a lenticular galaxy in the constellation of Cancer. Its velocity with respect to the cosmic microwave background is 8580 ± 20 km/s, which corresponds to a Hubble distance of 	126.55 ± 8.86 Mpc. It was discovered by British astronomer John Herschel on 24 February 1827. This galaxy was also observed by the French astronomer Stéphane Javelle on 9 April 1896, and was later added to the Index Catalogue as IC 2455. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1827 has the different designation NGC 2804 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aotd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=40.473919%202.279869&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 102. [AT2026aoup](https://www.wis-tns.org/object/2026aoup) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.30640° (18.38′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:50:50Z · 25 days · 23.55 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.30640° · 18.38′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoup) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=57.6090595%20-48.6423923&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 103. [AT2026aovy](https://www.wis-tns.org/object/2026aovy) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.73952° (44.37′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T01:13:39Z · 9 days · 22.64 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.73952° · 44.37′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aovy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=56.228914%20-49.126514&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 104. [AT2026aowg](https://www.wis-tns.org/object/2026aowg) near IC5338

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5338 as this object's host. The 0.53239° (31.94′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T02:30:08Z · 11 days · 20.22 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC5338** · `IC5338` |
| Catalog display name | IC5338 |
| Type / constellation | Galaxy · Pegasus |
| Catalog magnitude / angular size | 13.7 · 1.26′ × 0.91′ |
| Distance | — |
| Separation | 0.53239° · 31.94′ |
| Catalog description | IC 5337 or JW100, is a spiral galaxy located 800 million light-years away from the Solar System in the constellation of Pegasus. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aowg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=354.3257018%2021.6445177&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 105. [AT2026aows](https://www.wis-tns.org/object/2026aows) near IC3521

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC3521 as this object's host. The 0.52765° (31.66′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T13:12:51Z · 27 days · 19.84 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC3521** · `IC3521` |
| Catalog display name | IC3521 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 13.7 · 1.39′ × 1.03′ |
| Distance | — |
| Separation | 0.52765° · 31.66′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) faint, considerably small in angular size, extended 45deg , brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aows) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=188.183264%206.931714&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 106. [AT2026aoxm](https://www.wis-tns.org/object/2026aoxm) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.56066° (33.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T03:53:09Z · 20 days · 24.4 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.56066° · 33.64′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoxm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.092591%20-48.693905&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 107. [AT2026aoyq](https://www.wis-tns.org/object/2026aoyq) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.90908° (54.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T03:53:09Z · 20 days · 23.36 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.90908° · 54.54′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoyq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=60.744576%20-47.930821&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 108. [AT2026aoys](https://www.wis-tns.org/object/2026aoys) near NGC1398

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1398 as this object's host. The 0.73654° (44.19′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:21:45Z · 20 days · 24.35 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.73654° · 44.19′ |
| Catalog description | NGC 1398 is an isolated barred spiral galaxy exhibiting a double ring structure. It is located 65 million light years from the Earth, in the constellation of Fornax. The galaxy, with a diameter of approximately 292,000 light years, is bigger than the Milky Way. Over 100 billion stars are in the galaxy. The discovery credit for NGC 1398 is often given to Friedrich Winnecke of Karlsruhe, Germany, who observed it on 17 December 1868, while he was searching for comets. German astronomer Wilhelm Tempel had first observed it on 9 October 1861, but he did not publish his observation until 1882. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoys) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.942617%20-26.58746&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 109. [AT2026aozf](https://www.wis-tns.org/object/2026aozf) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.69875° (41.92′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T01:13:39Z · 9 days · 23.05 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.69875° · 41.92′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aozf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=56.626497%20-48.308793&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 110. [AT2026aozg](https://www.wis-tns.org/object/2026aozg) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.56659° (34.00′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T01:13:39Z · 9 days · 22.83 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.56659° · 34.00′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aozg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=56.427561%20-48.945654&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 111. [AT2026aozw](https://www.wis-tns.org/object/2026aozw) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.86828° (52.10′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T03:41:26Z · 27 days · 23.69 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.86828° · 52.10′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aozw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=63.051193%20-48.490221&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 112. [AT2026apbb](https://www.wis-tns.org/object/2026apbb) near IC 19

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 19 as this object's host. The 0.84486° (50.69′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T02:34:15Z · 12 days · 20.11 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 19** · `IC 19` |
| Catalog display name | IC 1101 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | — · 0.79′ × 0.67′ |
| Distance | — |
| Separation | 0.84486° · 50.69′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 19 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apbb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=6.3815797%20-11.287177&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 113. [AT2026apsw](https://www.wis-tns.org/object/2026apsw) near IC 70

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 70 as this object's host. The 0.80177° (48.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T14:54:14Z · 14 days · 22.97 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.80177° · 48.11′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 70 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apsw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=14.672208%20-0.487497&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 114. [AT2026apsz](https://www.wis-tns.org/object/2026apsz) near IC 74

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 74 as this object's host. The 0.96301° (57.78′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T15:00:00Z · 14 days · 22.95 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.96301° · 57.78′ |
| Catalog description | IC 10 is an irregular galaxy in the constellation Cassiopeia. It was discovered by American astronomer Lewis Swift on 8 October 1887. In 1935 Nicholas Mayall became the first to suggest that the object is extragalactic. Edwin Hubble suspected it might belong to the Local Group of galaxies, but its status remained uncertain for decades. The radial velocity of IC 10 was measured in 1962, and it was found to be approaching the Milky Way at approximately 350 km/s, strengthening the evidence for its membership in the Local Group. Its membership in the group was finally confirmed in 1996 by direct measurements of its distance based on observations of Cepheids; most estimates place the galaxy 2–3 million light years from Earth, with some estimates ranging from 1.5–4.5 million light years. Despite its closeness, the galaxy is rather difficult to study because it lies near the plane of the Milky Way and is therefore  heavily obscured by interstellar matter. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 74 has the different designation IC 10 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apsz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=17.398208%203.783728&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 115. [AT2026apuq](https://www.wis-tns.org/object/2026apuq) near IC 876

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 52/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 876 as this object's host. The 0.71792° (43.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T13:23:37Z · 11 days · 20.75 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 876** · `IC 876` |
| Catalog display name | NGC 3914 |
| Type / constellation | Galaxy · Vir |
| Catalog magnitude / angular size | — · 0.9′ × 0.76′ |
| Distance | — |
| Separation | 0.71792° · 43.08′ |
| Catalog description | NGC 3914 is a barred spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 6466 ± 25 km/s, which corresponds to a Hubble distance of 95.38 ± 6.69 Mpc. However, six non-redshift measurements give a distance of 81.2 ± 2.8 Mpc. The galaxy was discovered by German-British astronomer William Herschel on 13 April 1784. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 876 has the different designation NGC 3914 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apuq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=199.5491315%205.1979681&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 116. [SN2026akpx](https://www.wis-tns.org/object/2026akpx) near NGC4208

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4208 as this object's host. The 0.33686° (20.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN II |
| Redshift | 0.02626 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T13:11:55Z · 34 days · 19.36 r |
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

**Why it ranked:** confirmed high-interest transient class; older than 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akpx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=183.7681365%2013.5952094&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 117. [SN2026amff](https://www.wis-tns.org/object/2026amff) near IC3133

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC3133 as this object's host. The 1.88165° (112.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.098 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T12:49:21Z · 29 days · 19.55 i |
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
| Subject | **IC3133** · `IC3133` |
| Catalog display name | IC3133 |
| Type / constellation | Nebula · Virgo |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.88165° · 112.90′ |
| Catalog description | extremely, excessively faint, small in angular size, diffused |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amff) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=183.0782861%208.8827783&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 118. [SN2026amhv](https://www.wis-tns.org/object/2026amhv) near NGC7453

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7453 as this object's host. The 1.94538° (116.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.095 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T02:04:45Z · 20 days · 19.62 r |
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
| Subject | **NGC7453** · `NGC7453` |
| Catalog display name | NGC7453 |
| Type / constellation | Nebula · Aquarius |
| Catalog magnitude / angular size | — · 0.3′ × 0.3′ |
| Distance | — |
| Separation | 1.94538° · 116.72′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amhv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=345.5414199%20-4.4200722&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 119. [SN2026anol](https://www.wis-tns.org/object/2026anol) near NGC2433

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2433 as this object's host. The 1.40051° (84.03′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.06 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T02:14:15Z · 11 days · 19.63 L |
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
| Subject | **NGC2433** · `NGC2433` |
| Catalog display name | NGC2433 |
| Type / constellation | Nebula · Canis Minor |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.40051° · 84.03′ |
| Catalog description | No catalog description available. |

**Why it ranked:** confirmed high-interest transient class; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026anol) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=116.7275169%208.3168734&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 120. [AT2026apfd](https://www.wis-tns.org/object/2026apfd) near IC2962

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2962 as this object's host. The 0.65556° (39.33′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-21T17:07:48Z · 5 days · 19.85 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2962** · `IC2962` |
| Catalog display name | IC2962 |
| Type / constellation | Nebula · Crater |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.65556° · 39.33′ |
| Catalog description | extremely, excessively faint, considerably large, irregular round, 2 stars (pl.) north, following (eastward) |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apfd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=177.92015%20-12.146846&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 121. [AT2026apoz](https://www.wis-tns.org/object/2026apoz) near NGC1557

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1557 as this object's host. The 0.80468° (48.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T03:11:16Z · 7 days · 21.57 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.80468° · 48.28′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apoz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=64.197939%20-69.681422&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 122. [AT2026appc](https://www.wis-tns.org/object/2026appc) near IC1988

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1988 as this object's host. The 0.92286° (55.37′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T04:47:46Z · 7 days · 22.19 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.92286° · 55.37′ |
| Catalog description | extremely, excessively faint, preceding (westward) / pretty (adv., before F. B. L, S) large, round, 2 stars (pl.) near following (eastward), 2 stars (pl.) north preceding |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026appc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.5123%20-40.089449&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 123. [AT2026appn](https://www.wis-tns.org/object/2026appn) near NGC1557

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1557 as this object's host. The 0.89554° (53.73′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T03:11:16Z · 7 days · 22.1 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.89554° · 53.73′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026appn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=65.421921%20-70.980357&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 124. [AT2026appo](https://www.wis-tns.org/object/2026appo) near NGC1252

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1252 as this object's host. The 0.94068° (56.44′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T04:57:45Z · 7 days · 23.04 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.94068° · 56.44′ |
| Catalog description | NGC 1252 is a metal-poor, possible open cluster or open cluster remnant located in the constellation Horologium, containing around 20 stars. Discovered in 1834 by John Herschel, it was described by John Louis Emil Dreyer as an 8th-magnitude star surrounded by a group of 18 or 20 stars. Stars TW Horologii and HD 20286 were once considered to be part of NGC 1252, but this is now not likely. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026appo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=47.639594%20-56.81823&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 125. [AT2026apyp](https://www.wis-tns.org/object/2026apyp) near IC2195

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2195 as this object's host. The 0.79510° (47.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-21T08:32:19Z · 5 days · 20.45 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.79510° · 47.71′ |
| Catalog description | considerably bright, small in angular size, round, brighter middle, or in the middle, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apyp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=110.845412%20-51.322858&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 126. [AT2026aqan](https://www.wis-tns.org/object/2026aqan) near Butterfly nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Butterfly nebula as this object's host. The 0.50086° (30.05′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:27:57Z · 1 days · 22.95 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Butterfly nebula** · `IC2220` |
| Catalog display name | Butterfly nebula |
| Type / constellation | reflection nebula · Carina |
| Catalog magnitude / angular size | — · 5′ × 5′ |
| Distance | — |
| Separation | 0.50086° · 30.05′ |
| Catalog description | IC 2220, also known as the Toby Jug Nebula, is a reflection nebula located 1200 light years away in the southern constellation of Carina. The nebula was observed by the Gemini South telescope in 2023. It has an almost symmetrical bipolar structure, made up of gas and dust, reflecting light of the central red giant star HR 3126. This is rarely seen because the end-of-life phase of this type of star is relatively brief. Astronomers think that it is formed following the interaction between the dying red giant and a former companion star. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqan) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=118.2344334%20-59.096078&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 127. [AT2026aqao](https://www.wis-tns.org/object/2026aqao) near Caldwell 96 (C96)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Caldwell 96 (C96) as this object's host. The 0.76982° (46.19′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:28:39Z · 1 days · 21.82 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Caldwell 96 (C96)** · `C96` |
| Catalog display name | Caldwell 96 (C96) |
| Type / constellation | Open cluster · Carina |
| Catalog magnitude / angular size | 3.8 · 30′ × 30′ |
| Distance | 0.409 kpc |
| Separation | 0.76982° · 46.19′ |
| Catalog description | NGC 2516 is an open star cluster in the southern sky in the constellation Carina discovered by Abbe Lacaille in 1751-1752. It is also called Southern Beehive or the Sprinter. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqao) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=120.0473494%20-60.0274671&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 128. [AT2026aqbf](https://www.wis-tns.org/object/2026aqbf) near Butterfly nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Butterfly nebula as this object's host. The 0.82343° (49.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:27:57Z · 1 days · 22.42 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Butterfly nebula** · `IC2220` |
| Catalog display name | Butterfly nebula |
| Type / constellation | reflection nebula · Carina |
| Catalog magnitude / angular size | — · 5′ × 5′ |
| Distance | — |
| Separation | 0.82343° · 49.41′ |
| Catalog description | IC 2220, also known as the Toby Jug Nebula, is a reflection nebula located 1200 light years away in the southern constellation of Carina. The nebula was observed by the Gemini South telescope in 2023. It has an almost symmetrical bipolar structure, made up of gas and dust, reflecting light of the central red giant star HR 3126. This is rarely seen because the end-of-life phase of this type of star is relatively brief. Astronomers think that it is formed following the interaction between the dying red giant and a former companion star. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqbf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=117.9382039%20-58.6287015&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 129. [AT2026aqbt](https://www.wis-tns.org/object/2026aqbt) near IC2195

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2195 as this object's host. The 0.56175° (33.70′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:36:01Z · 1 days · 21.86 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.56175° · 33.70′ |
| Catalog description | considerably bright, small in angular size, round, brighter middle, or in the middle, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqbt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=112.9617927%20-51.0786191&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 130. [AT2026aqbz](https://www.wis-tns.org/object/2026aqbz) near IC2195

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2195 as this object's host. The 0.59756° (35.85′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:37:18Z · 1 days · 22.05 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.59756° · 35.85′ |
| Catalog description | considerably bright, small in angular size, round, brighter middle, or in the middle, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqbz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=111.3266878%20-51.5995193&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 131. [AT2026aqce](https://www.wis-tns.org/object/2026aqce) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 0.61045° (36.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T01:33:17Z · 1 days · 22.47 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.61045° · 36.63′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqce) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.8560962%20-5.8078859&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 132. [AT2026aqcg](https://www.wis-tns.org/object/2026aqcg) near Caldwell 96 (C96)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Caldwell 96 (C96) as this object's host. The 0.61517° (36.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:28:39Z · 1 days · 20.58 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Caldwell 96 (C96)** · `C96` |
| Catalog display name | Caldwell 96 (C96) |
| Type / constellation | Open cluster · Carina |
| Catalog magnitude / angular size | 3.8 · 30′ × 30′ |
| Distance | 0.409 kpc |
| Separation | 0.61517° · 36.91′ |
| Catalog description | NGC 2516 is an open star cluster in the southern sky in the constellation Carina discovered by Abbe Lacaille in 1751-1752. It is also called Southern Beehive or the Sprinter. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqcg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=118.486282%20-61.1022588&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 133. [AT2026aqco](https://www.wis-tns.org/object/2026aqco) near Caldwell 96 (C96)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Caldwell 96 (C96) as this object's host. The 0.58379° (35.03′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:28:39Z · 1 days · 20.5 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Caldwell 96 (C96)** · `C96` |
| Catalog display name | Caldwell 96 (C96) |
| Type / constellation | Open cluster · Carina |
| Catalog magnitude / angular size | 3.8 · 30′ × 30′ |
| Distance | 0.409 kpc |
| Separation | 0.58379° · 35.03′ |
| Catalog description | NGC 2516 is an open star cluster in the southern sky in the constellation Carina discovered by Abbe Lacaille in 1751-1752. It is also called Southern Beehive or the Sprinter. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqco) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=120.5778079%20-60.4776577&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 134. [AT2026aqdg](https://www.wis-tns.org/object/2026aqdg) near Butterfly nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Butterfly nebula as this object's host. The 0.39865° (23.92′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:27:57Z · 1 days · 22.2 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Butterfly nebula** · `IC2220` |
| Catalog display name | Butterfly nebula |
| Type / constellation | reflection nebula · Carina |
| Catalog magnitude / angular size | — · 5′ × 5′ |
| Distance | — |
| Separation | 0.39865° · 23.92′ |
| Catalog description | IC 2220, also known as the Toby Jug Nebula, is a reflection nebula located 1200 light years away in the southern constellation of Carina. The nebula was observed by the Gemini South telescope in 2023. It has an almost symmetrical bipolar structure, made up of gas and dust, reflecting light of the central red giant star HR 3126. This is rarely seen because the end-of-life phase of this type of star is relatively brief. Astronomers think that it is formed following the interaction between the dying red giant and a former companion star. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqdg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=118.5714639%20-58.8990403&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 135. [AT2026aqdx](https://www.wis-tns.org/object/2026aqdx) near IC2195

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2195 as this object's host. The 0.72208° (43.32′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:37:56Z · 1 days · 23.08 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.72208° · 43.32′ |
| Catalog description | considerably bright, small in angular size, round, brighter middle, or in the middle, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqdx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=111.4919901%20-50.6502834&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 136. [AT2026aqdy](https://www.wis-tns.org/object/2026aqdy) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 0.46450° (27.87′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T01:33:17Z · 1 days · 23.05 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.46450° · 27.87′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqdy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.9478083%20-5.6538093&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 137. [AT2026aqeo](https://www.wis-tns.org/object/2026aqeo) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 0.73813° (44.29′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T01:33:17Z · 1 days · 23.12 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.73813° · 44.29′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqeo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.6579705%20-5.6178732&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 138. [AT2026aqfr](https://www.wis-tns.org/object/2026aqfr) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 0.53281° (31.97′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T01:33:17Z · 1 days · 22.19 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.53281° · 31.97′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqfr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.9489596%20-5.8098998&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 139. [AT2026aqhu](https://www.wis-tns.org/object/2026aqhu) near IC2195

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 50/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2195 as this object's host. The 0.91078° (54.65′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T08:08:39Z · 7 days · 22.2 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.91078° · 54.65′ |
| Catalog description | considerably bright, small in angular size, round, brighter middle, or in the middle, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqhu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=113.542645%20-51.435154&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 140. [AT2026alza](https://www.wis-tns.org/object/2026alza) near IC625

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC625 as this object's host. The 1.41558° (84.93′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T17:31:56Z · 21 days · 19.62 L |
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
| Separation | 1.41558° · 84.93′ |
| Catalog description | extremely, excessively faint, preceding (westward) / pretty (adv., before F. B. L, S) large, extended 110deg , diffused |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026alza) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=161.327969%20-22.660615&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 141. [AT2026aopy](https://www.wis-tns.org/object/2026aopy) near IC 478

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 478 as this object's host. The 1.99293° (119.58′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T10:53:03Z · 10 days · 20.83 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.99293° · 119.58′ |
| Catalog description | IC 5332, also known as PGC 71775, is an intermediate spiral galaxy about 30 million light-years away in the constellation Sculptor. It was discovered by American astronomer Lewis Swift on 19 November 1897. IC 5332 is too faint to be visible to the naked eye, with an apparent magnitude of 10.72. Viewed from earth, it is nearly face on. It has a very small central bulge and open spiral arms accounting for its SABc classification. The galaxy lies in the direction of the galactic south pole. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 478 has the different designation IC 5332 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aopy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=116.3645665%2025.7474879&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 142. [AT2026aoqh](https://www.wis-tns.org/object/2026aoqh) near NGC3169

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3169 as this object's host. The 1.29515° (77.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T22:45:07Z · 16 days · 22.17 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3169** · `NGC3169` |
| Catalog display name | NGC3169 |
| Type / constellation | Galaxy · Sextans |
| Catalog magnitude / angular size | 10.9 · 4.34′ × 2.65′ |
| Distance | — |
| Separation | 1.29515° · 77.71′ |
| Catalog description | NGC 3169 is a spiral galaxy about 75 million light years away in the constellation Sextans. It has the morphological classification SA(s)a pec, which indicates this is a pure, unbarred spiral galaxy with tightly-wound arms and peculiar features. There is an asymmetrical spiral arm and an extended halo around the galaxy. It is a member of the NGC 3166 Group of galaxies, which is a member of the Leo II Groups, a series of galaxies and galaxy clusters strung out from the right edge of the Virgo Supercluster. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoqh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=153.655125%204.757933&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 143. [AT2026aoqk](https://www.wis-tns.org/object/2026aoqk) near IC 632

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 632 as this object's host. The 1.38628° (83.18′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T22:52:19Z · 16 days · 22.28 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.38628° · 83.18′ |
| Catalog description | NGC 5334 is a face-on barred spiral galaxy in the constellation Virgo. Its velocity with respect to the cosmic microwave background is 1668 ± 20 km/s, which corresponds to a Hubble distance of 80.2 ± 5.7 Mly (24.60 ± 1.75 Mpc). However, five non-redshift measurements give a distance of 108.68 ± 7.45 Mly (33.320 ± 2.283 Mpc). It was discovered by German-British astronomer William Herschel on 15 April 1787. It was also observed by American astronomer Lewis Swift on 20 April 1897 and listed in the Index Catalogue as IC 4338. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 632 has the different designation NGC 5334 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoqk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=159.529292%20-1.769244&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 144. [AT2026aoql](https://www.wis-tns.org/object/2026aoql) near IC 632

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 632 as this object's host. The 1.22750° (73.65′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T22:53:45Z · 16 days · 22.73 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.22750° · 73.65′ |
| Catalog description | NGC 5334 is a face-on barred spiral galaxy in the constellation Virgo. Its velocity with respect to the cosmic microwave background is 1668 ± 20 km/s, which corresponds to a Hubble distance of 80.2 ± 5.7 Mly (24.60 ± 1.75 Mpc). However, five non-redshift measurements give a distance of 108.68 ± 7.45 Mly (33.320 ± 2.283 Mpc). It was discovered by German-British astronomer William Herschel on 15 April 1787. It was also observed by American astronomer Lewis Swift on 20 April 1897 and listed in the Index Catalogue as IC 4338. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 632 has the different designation NGC 5334 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoql) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=159.514167%200.7845&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 145. [AT2026aoqo](https://www.wis-tns.org/object/2026aoqo) near IC 673

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 673 as this object's host. The 1.11426° (66.86′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T23:12:28Z · 16 days · 22.06 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.11426° · 66.86′ |
| Catalog description | NGC 673 is an intermediate spiral galaxy in the constellation of Aries. Its velocity with respect to the cosmic microwave background is 4894 ± 20 km/s, which corresponds to a Hubble distance of 235.4 ± 16.5 Mly (72.18 ± 5.06 Mpc). In addition, 31 non redshift measurements give a closer distance of 206.09 ± 5.54 Mly (63.187 ± 1.699 Mpc). The galaxy was discovered by German-British astronomer William Herschel on 4 September 1786. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 673 has the different designation NGC673 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoqo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=167.495375%20-1.203167&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 146. [AT2026aoqp](https://www.wis-tns.org/object/2026aoqp) near NGC3640

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3640 as this object's host. The 1.40386° (84.23′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T23:16:48Z · 16 days · 22.35 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3640** · `NGC3640` |
| Catalog display name | NGC3640 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | 10.4 · 4.33′ × 3.81′ |
| Distance | — |
| Separation | 1.40386° · 84.23′ |
| Catalog description | NGC 3640 is an elliptical galaxy located in the constellation Leo. It is located at a distance of circa 75 million light years from Earth, which, given its apparent dimensions, means that NGC 3640 is about 90,000 light years across. It was discovered by William Herschel on February 23, 1784. It is a member of the NGC 3640 Group of galaxies, which is a member of the Leo II Groups, a series of galaxies and galaxy clusters strung out from the right edge of the Virgo Supercluster. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoqp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=170.3875%201.835475&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 147. [AT2026aoqq](https://www.wis-tns.org/object/2026aoqq) near NGC3640

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3640 as this object's host. The 1.80117° (108.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T23:16:48Z · 16 days · 22.39 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3640** · `NGC3640` |
| Catalog display name | NGC3640 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | 10.4 · 4.33′ × 3.81′ |
| Distance | — |
| Separation | 1.80117° · 108.07′ |
| Catalog description | NGC 3640 is an elliptical galaxy located in the constellation Leo. It is located at a distance of circa 75 million light years from Earth, which, given its apparent dimensions, means that NGC 3640 is about 90,000 light years across. It was discovered by William Herschel on February 23, 1784. It is a member of the NGC 3640 Group of galaxies, which is a member of the Leo II Groups, a series of galaxies and galaxy clusters strung out from the right edge of the Virgo Supercluster. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoqq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=171.375083%201.807797&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 148. [AT2026aorl](https://www.wis-tns.org/object/2026aorl) near IC 2569

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 2569 as this object's host. The 1.06858° (64.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T11:10:13Z · 10 days · 20.19 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 2569** · `IC 2569` |
| Catalog display name | NGC 1954 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | — · 0.67′ × 0.57′ |
| Distance | — |
| Separation | 1.06858° · 64.11′ |
| Catalog description | NGC 1954 is a large spiral galaxy in the constellation of Lepus. Its velocity with respect to the cosmic microwave background is 3,172 ± 4 km/s, which corresponds to a Hubble distance of 46.8 ± 3.3 Mpc Mpc. It was discovered by German-British astronomer William Herschel on 14 December 1786. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 2569 has the different designation NGC 1954 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aorl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=154.547967%2024.610513&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 149. [AT2026aorn](https://www.wis-tns.org/object/2026aorn) near NGC3245

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3245 as this object's host. The 1.88161° (112.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T10:18:04Z · 21 days · 20.33 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3245** · `NGC3245` |
| Catalog display name | NGC3245 |
| Type / constellation | Galaxy · Leo Minor |
| Catalog magnitude / angular size | 10.8 · 3.61′ × 2.3′ |
| Distance | — |
| Separation | 1.88161° · 112.90′ |
| Catalog description | NGC 3245 is a lenticular galaxy in the constellation Leo Minor. It was discovered by William Herschel on April 11, 1785. It is a member of the NGC 3254 Group of galaxies, which is a member of the Leo II Groups, a series of galaxies and galaxy clusters strung out from the right edge of the Virgo Supercluster. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aorn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=155.106886%2027.395124&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 150. [AT2026aose](https://www.wis-tns.org/object/2026aose) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.44274° (86.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T03:49:23Z · 26 days · 23.39 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.44274° · 86.56′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aose) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=60.021915%20-48.290963&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 151. [AT2026aosk](https://www.wis-tns.org/object/2026aosk) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.86010° (111.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:22:22Z · 20 days · 24.01 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.86010° · 111.61′ |
| Catalog description | NGC 1425, also known as IC 1988, is a spiral galaxy around 71 million light-years away in the constellation Fornax. It was discovered by William Herschel on Oct 9, 1790, and it belongs to the Fornax cluster. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aosk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.60909%20-29.106761&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 152. [AT2026aosy](https://www.wis-tns.org/object/2026aosy) near IC 943

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 943 as this object's host. The 1.44155° (86.49′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T13:26:17Z · 10 days · 19.85 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.44155° · 86.49′ |
| Catalog description | NGC 502, also occasionally referred to as PGC 5034 or UGC 922, is a lenticular galaxy in the constellation Pisces. It is located approximately 113 million light-years from the Solar System and was discovered on 25 September 1862 by German astronomer Heinrich Louis d'Arrest. When the Morphological Catalogue of Galaxies was published between 1962 and 1974, the identifications of NGC 502 and NGC 505 were reversed. In reality, NGC 502 is equal to MGC +01-04-041 and not MCG +01-04-043 as noted in the catalogue. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 943 has the different designation NGC 502 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aosy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=206.499377%202.303123&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 153. [AT2026aotu](https://www.wis-tns.org/object/2026aotu) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.84304° (110.58′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T07:35:09Z · 25 days · 27.49 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.84304° · 110.58′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aotu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.374646%2072.95915&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 154. [AT2026aouu](https://www.wis-tns.org/object/2026aouu) near NGC1398

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1398 as this object's host. The 1.00990° (60.59′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:25:10Z · 20 days · 23 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.00990° · 60.59′ |
| Catalog description | NGC 1398 is an isolated barred spiral galaxy exhibiting a double ring structure. It is located 65 million light years from the Earth, in the constellation of Fornax. The galaxy, with a diameter of approximately 292,000 light years, is bigger than the Milky Way. Over 100 billion stars are in the galaxy. The discovery credit for NGC 1398 is often given to Friedrich Winnecke of Karlsruhe, Germany, who observed it on 17 December 1868, while he was searching for comets. German astronomer Wilhelm Tempel had first observed it on 9 October 1861, but he did not publish his observation until 1882. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aouu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.8495648%20-26.9854719&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 155. [AT2026aovf](https://www.wis-tns.org/object/2026aovf) near IC1875

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1875 as this object's host. The 1.25390° (75.23′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T11:04:35Z · 16 days · 20.53 L |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.25390° · 75.23′ |
| Catalog description | extremely, excessively faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, faint double a single star south following irregular north little (adv.); long (adj.) irregular north extremely, excessively |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aovf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=47.375734%20-40.093758&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 156. [AT2026aovm](https://www.wis-tns.org/object/2026aovm) near NGC1398

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1398 as this object's host. The 1.22043° (73.23′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:20:19Z · 29 days · 22.52 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.22043° · 73.23′ |
| Catalog description | NGC 1398 is an isolated barred spiral galaxy exhibiting a double ring structure. It is located 65 million light years from the Earth, in the constellation of Fornax. The galaxy, with a diameter of approximately 292,000 light years, is bigger than the Milky Way. Over 100 billion stars are in the galaxy. The discovery credit for NGC 1398 is often given to Friedrich Winnecke of Karlsruhe, Germany, who observed it on 17 December 1868, while he was searching for comets. German astronomer Wilhelm Tempel had first observed it on 9 October 1861, but he did not publish his observation until 1882. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aovm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.679486%20-27.132461&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 157. [AT2026aowx](https://www.wis-tns.org/object/2026aowx) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.03751° (62.25′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:22:48Z · 29 days · 23.01 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.03751° · 62.25′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aowx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.479901%20-46.948126&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 158. [AT2026aowy](https://www.wis-tns.org/object/2026aowy) near IC724

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC724 as this object's host. The 1.80208° (108.12′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T13:02:47Z · 19 days · 19.9 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.80208° · 108.12′ |
| Catalog description | NGC 3521, also known as the Bubble Galaxy, is a flocculent intermediate spiral galaxy located in the constellation Leo. Its velocity with respect to the cosmic microwave background is 1167 ± 26 km/s, which corresponds to a Hubble distance of 56.1 ± 4.1 Mly (17.21 ± 1.26 Mpc). However, 26 non-redshift measurements give a much closer distance of 37.17 ± 1.83 Mly (11.395 ± 0.56 Mpc). It was discovered by German-British astronomer William Herschel on 22 February 1784. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aowy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=177.085351%207.581553&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 159. [AT2026aoxa](https://www.wis-tns.org/object/2026aoxa) near IC 536

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 536 as this object's host. The 1.45964° (87.58′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T11:35:47Z · 11 days · 20.39 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.45964° · 87.58′ |
| Catalog description | IC 10 is an irregular galaxy in the constellation Cassiopeia. It was discovered by American astronomer Lewis Swift on 8 October 1887. In 1935 Nicholas Mayall became the first to suggest that the object is extragalactic. Edwin Hubble suspected it might belong to the Local Group of galaxies, but its status remained uncertain for decades. The radial velocity of IC 10 was measured in 1962, and it was found to be approaching the Milky Way at approximately 350 km/s, strengthening the evidence for its membership in the Local Group. Its membership in the group was finally confirmed in 1996 by direct measurements of its distance based on observations of Cepheids; most estimates place the galaxy 2–3 million light years from Earth, with some estimates ranging from 1.5–4.5 million light years. Despite its closeness, the galaxy is rather difficult to study because it lies near the plane of the Milky Way and is therefore  heavily obscured by interstellar matter. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 536 has the different designation IC 10 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoxa) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=141.970388%2026.377887&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 160. [AT2026aoxc](https://www.wis-tns.org/object/2026aoxc) near NGC 3377

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 3377 as this object's host. The 1.91820° (115.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T12:08:58Z · 10 days · 20.28 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 3377** · `NGC 3377` |
| Catalog display name | NGC 3377 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | 10.27 · 3.87′ × 1.87′ |
| Distance | — |
| Separation | 1.91820° · 115.09′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoxc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=160.932956%2015.646406&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 161. [AT2026aoyy](https://www.wis-tns.org/object/2026aoyy) near NGC3166

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3166 as this object's host. The 1.87377° (112.43′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T06:38:18Z · 20 days · 23.65 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.87377° · 112.43′ |
| Catalog description | NGC 3166 is a lenticular galaxy in the constellation Sextans. The galaxy lies about 65 million light years away from Earth, which means, given its apparent dimensions, that NGC 3166 is approximately 105,000 light years across. It was discovered by William Herschel on December 19, 1783. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoyy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=151.767673%202.570114&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 162. [AT2026aoze](https://www.wis-tns.org/object/2026aoze) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.81414° (108.85′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T07:26:44Z · 12 days · 23.34 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.81414° · 108.85′ |
| Catalog description | NGC 1425, also known as IC 1988, is a spiral galaxy around 71 million light-years away in the constellation Fornax. It was discovered by William Herschel on Oct 9, 1790, and it belongs to the Fornax cluster. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoze) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.479648%20-28.336547&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 163. [AT2026aozk](https://www.wis-tns.org/object/2026aozk) near IC 5374

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 5374 as this object's host. The 1.87000° (112.20′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T13:46:33Z · 17 days · 22.93 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.87000° · 112.20′ |
| Catalog description | NGC 5374 is a barred spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 4,612±19 km/s, which corresponds to a Hubble distance of 221.9 ± 15.6 Mly (68.02 ± 4.77 Mpc). Additionally, seven non-redshift measurements give a similar mean distance of 224.16 ± 13.31 Mly (68.729 ± 4.081 Mpc). It was discovered by German-British astronomer William Herschel on 12 May 1793. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 5374 has the different designation NGC5374 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aozk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=0.533667%206.351522&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 164. [AT2026aozl](https://www.wis-tns.org/object/2026aozl) near NGC3169

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3169 as this object's host. The 1.68277° (100.97′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T22:40:48Z · 17 days · 22.25 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3169** · `NGC3169` |
| Catalog display name | NGC3169 |
| Type / constellation | Galaxy · Sextans |
| Catalog magnitude / angular size | 10.9 · 4.34′ × 2.65′ |
| Distance | — |
| Separation | 1.68277° · 100.97′ |
| Catalog description | NGC 3169 is a spiral galaxy about 75 million light years away in the constellation Sextans. It has the morphological classification SA(s)a pec, which indicates this is a pure, unbarred spiral galaxy with tightly-wound arms and peculiar features. There is an asymmetrical spiral arm and an extended halo around the galaxy. It is a member of the NGC 3166 Group of galaxies, which is a member of the Leo II Groups, a series of galaxies and galaxy clusters strung out from the right edge of the Virgo Supercluster. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aozl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=153.607708%205.148253&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 165. [AT2026aozr](https://www.wis-tns.org/object/2026aozr) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.12364° (67.42′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T06:26:20Z · 29 days · 23.12 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.12364° · 67.42′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aozr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.8202963%20-49.005251&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 166. [AT2026aozz](https://www.wis-tns.org/object/2026aozz) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.33833° (80.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T07:31:16Z · 17 days · 24.3 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.33833° · 80.30′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aozz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=60.483813%20-48.693976&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 167. [AT2026apbj](https://www.wis-tns.org/object/2026apbj) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.56852° (94.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:51:27Z · 25 days · 24.75 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.56852° · 94.11′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apbj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=60.33421%20-48.93966&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 168. [AT2026apqa](https://www.wis-tns.org/object/2026apqa) near IC2951

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2951 as this object's host. The 1.22905° (73.74′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T11:12:27Z · 27 days · 20.04 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2951** · `IC2951` |
| Catalog display name | IC2951 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | 13.6 · 1.54′ × 0.43′ |
| Distance | — |
| Separation | 1.22905° · 73.74′ |
| Catalog description | a star of 14th magnitude irregular north nebula |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apqa) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=177.114918%2019.44883&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 169. [AT2026apqp](https://www.wis-tns.org/object/2026apqp) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.97250° (118.35′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T19:59:57Z · 20 days · 27 F087 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.97250° · 118.35′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apqp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.303908%2073.332203&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 170. [AT2026apqr](https://www.wis-tns.org/object/2026apqr) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.90561° (114.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:49:26Z · 25 days · 27.21 F129 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.90561° · 114.34′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apqr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.221563%2073.232983&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 171. [AT2026aprc](https://www.wis-tns.org/object/2026aprc) near NGC 4517

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 4517 as this object's host. The 1.91603° (114.96′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-05T13:19:24Z · 21 days · 20.01 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.91603° · 114.96′ |
| Catalog description | NGC 4517 is a spiral galaxy located approximately 40 million light-years away in the constellation of Virgo. It was discovered in 1784 by William Herschel. It is a member of the Virgo II Groups, a series of galaxies and galaxy clusters strung out from the southern edge of the Virgo Supercluster. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aprc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=189.50346%20-1.279985&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 172. [AT2026apre](https://www.wis-tns.org/object/2026apre) near NGC4900

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4900 as this object's host. The 1.35629° (81.38′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T13:24:17Z · 20 days · 20.05 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4900** · `NGC4900` |
| Catalog display name | NGC4900 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 11.4 · 2.13′ × 2.02′ |
| Distance | — |
| Separation | 1.35629° · 81.38′ |
| Catalog description | NGC 4900 is a barred spiral galaxy in the constellation Virgo. It was discovered by William Herschel on April 30, 1786. It is a member of the NGC 4753 Group of galaxies, which is a member of the Virgo II Groups, a series of galaxies and galaxy clusters strung out from the southern edge of the Virgo Supercluster. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apre) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=196.224447%201.656883&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 173. [AT2026aprf](https://www.wis-tns.org/object/2026aprf) near Caldwell 48 (C48)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Caldwell 48 (C48) as this object's host. The 1.80764° (108.46′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T11:40:03Z · 14 days · 21.01 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.80764° · 108.46′ |
| Catalog description | NGC 2775, also known as Caldwell 48, is a spiral galaxy in the constellation Cancer. It is 67 million light-years away from the Milky Way. It was discovered by German-British astronomer William Herschel on 19 December 1783. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aprf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=139.122422%206.073731&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 174. [AT2026apri](https://www.wis-tns.org/object/2026apri) near NGC4457

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4457 as this object's host. The 1.01192° (60.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T12:28:19Z · 9 days · 20.47 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.01192° · 60.72′ |
| Catalog description | NGC 4457 is an intermediate spiral galaxy located about 55 million light-years away in the constellation of Virgo. It is also classified as a LINER galaxy, a class of active galaxy defined by their spectral line emissions. NGC 4457 Is inclined by about 33°. It was discovered by astronomer William Herschel on February 23, 1784. Despite being listed in the Virgo Cluster Catalog as VCC 1145, NGC 4457 is a member of the Virgo II Groups which form an extension of the Virgo cluster. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apri) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=187.490838%204.452242&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 175. [AT2026aprp](https://www.wis-tns.org/object/2026aprp) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.94865° (116.92′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T12:17:05Z · 9 days · 20.57 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.94865° · 116.92′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aprp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=137.571499%2024.929509&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 176. [AT2026apsi](https://www.wis-tns.org/object/2026apsi) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.75554° (105.33′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T11:22:06Z · 14 days · 20.59 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.75554° · 105.33′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apsi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=126.201042%2028.867694&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 177. [AT2026apso](https://www.wis-tns.org/object/2026apso) near IC529

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC529 as this object's host. The 1.24269° (74.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-18T12:49:50Z · 8 days · 20.04 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC529** · `IC529` |
| Catalog display name | IC529 |
| Type / constellation | Galaxy · Camelopardalis |
| Catalog magnitude / angular size | 12.3 · 3.21′ × 1.53′ |
| Distance | 29,200 kpc |
| Separation | 1.24269° · 74.56′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) faint, preceding (westward) / pretty (adv., before F. B. L, S) large, extended |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apso) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=142.947001%2074.6135299&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 178. [AT2026apss](https://www.wis-tns.org/object/2026apss) near IC1696

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1696 as this object's host. The 1.58555° (95.13′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T15:18:43Z · 19 days · 22.91 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1696** · `IC1696` |
| Catalog display name | IC1696 |
| Type / constellation | Galaxy · Cetus |
| Catalog magnitude / angular size | 13.6 · 0.83′ × 0.75′ |
| Distance | 72,050 kpc |
| Separation | 1.58555° · 95.13′ |
| Catalog description | extremely, excessively faint, extremely, excessively small in angular size, 530 north preceding |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apss) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=20.70975%20-0.057903&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 179. [AT2026apsv](https://www.wis-tns.org/object/2026apsv) near IC 5374

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 5374 as this object's host. The 1.97888° (118.73′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T14:39:50Z · 14 days · 22.18 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.97888° · 118.73′ |
| Catalog description | NGC 5374 is a barred spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 4,612±19 km/s, which corresponds to a Hubble distance of 221.9 ± 15.6 Mly (68.02 ± 4.77 Mpc). Additionally, seven non-redshift measurements give a similar mean distance of 224.16 ± 13.31 Mly (68.729 ± 4.081 Mpc). It was discovered by German-British astronomer William Herschel on 12 May 1793. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 5374 has the different designation NGC5374 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apsv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=359.62375%202.628975&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 180. [AT2026apsx](https://www.wis-tns.org/object/2026apsx) near Caldwell 51 (C51)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Caldwell 51 (C51) as this object's host. The 1.11974° (67.18′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T14:54:14Z · 14 days · 22.6 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.11974° · 67.18′ |
| Catalog description | IC 1613 is an irregular dwarf galaxy located on the outskirts of the Local group around 730 kiloparsecs from Earth in the constellation of Cetus near the star 26 Ceti. It has a low mass with its mass only being around 10^8 solar masses. It has played an important role in the calibration of the Cepheid variable period-luminosity relation for estimating distances. Other than the Magellanic Clouds, it is one of the few Local Group dwarf irregular galaxy where RR Lyrae-type variables have been observed; this factor, along with an unusually low abundance of interstellar dust both within IC 1613 and along the line of sight enable especially accurate distance estimates. IC 1613 was discovered in 1906 by Max Wolf, and is approaching Earth at 234 km/s. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apsx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=16.082083%201.003822&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 181. [AT2026apsy](https://www.wis-tns.org/object/2026apsy) near IC 1592

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1592 as this object's host. The 1.77847° (106.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T14:57:07Z · 14 days · 22.79 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 1592** · `IC 1592` |
| Catalog display name | NGC 1198 |
| Type / constellation | Galaxy · Psc |
| Catalog magnitude / angular size | — · 0.86′ × 0.68′ |
| Distance | — |
| Separation | 1.77847° · 106.71′ |
| Catalog description | NGC 1198 is an elliptical galaxy in the constellation of Perseus. Its velocity with respect to the cosmic microwave background is 1419 ± 14 km/s, which corresponds to a Hubble distance of 20.92 ± 1.48 Mpc. It was discovered by French astronomer Édouard Stephan on 6 December 1880. This galaxy was also observed by the American astronomer Lewis Swift on 27 October 1888, and was later added to the Index Catalogue as IC 282. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1592 has the different designation NGC 1198 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apsy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=15.141875%205.601689&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 182. [AT2026aptc](https://www.wis-tns.org/object/2026aptc) near IC 173

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 173 as this object's host. The 1.16761° (70.06′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T15:21:36Z · 14 days · 22.86 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.16761° · 70.06′ |
| Catalog description | IC 3418 is a galaxy in the constellation Virgo. It is most well noted for its tidal tail, which formed after the galaxy collided with the Virgo Cluster some 54 million light years from Earth. The galaxy is home to many starburst regions. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 173 has the different designation IC 3418 as its display name.

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aptc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=29.771%202.151758&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 183. [AT2026aptd](https://www.wis-tns.org/object/2026aptd) near NGC864

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC864 as this object's host. The 1.09490° (65.69′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T15:31:40Z · 14 days · 21.96 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.09490° · 65.69′ |
| Catalog description | NGC 864 is a star-forming intermediate spiral galaxy located in the Cetus constellation. It's also classified as an isolated galaxy on the AMIGA catalogue as CIG 96. Its discovery and first description was realized by William Herschel in October 25th, 1785 and the findings made public through his Catalogue of Nebulae and Clusters of Stars, published in 1786. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aptd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.886917%205.602481&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 184. [AT2026aptg](https://www.wis-tns.org/object/2026aptg) near NGC3169

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3169 as this object's host. The 1.30958° (78.57′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-13T21:23:02Z · 13 days · 23.1 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3169** · `NGC3169` |
| Catalog display name | NGC3169 |
| Type / constellation | Galaxy · Sextans |
| Catalog magnitude / angular size | 10.9 · 4.34′ × 2.65′ |
| Distance | — |
| Separation | 1.30958° · 78.57′ |
| Catalog description | NGC 3169 is a spiral galaxy about 75 million light years away in the constellation Sextans. It has the morphological classification SA(s)a pec, which indicates this is a pure, unbarred spiral galaxy with tightly-wound arms and peculiar features. There is an asymmetrical spiral arm and an extended halo around the galaxy. It is a member of the NGC 3166 Group of galaxies, which is a member of the Leo II Groups, a series of galaxies and galaxy clusters strung out from the right edge of the Virgo Supercluster. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aptg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=154.851542%203.223106&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 185. [AT2026apts](https://www.wis-tns.org/object/2026apts) near IC2951

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2951 as this object's host. The 1.06441° (63.86′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T13:08:41Z · 10 days · 20.51 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC2951** · `IC2951` |
| Catalog display name | IC2951 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | 13.6 · 1.54′ × 0.43′ |
| Distance | — |
| Separation | 1.06441° · 63.86′ |
| Catalog description | a star of 14th magnitude irregular north nebula |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apts) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=176.9633736%2019.9401636&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 186. [AT2026aptu](https://www.wis-tns.org/object/2026aptu) near NGC4125

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4125 as this object's host. The 1.15062° (69.04′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T13:13:38Z · 10 days · 20.47 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4125** · `NGC4125` |
| Catalog display name | NGC4125 |
| Type / constellation | Galaxy · Draco |
| Catalog magnitude / angular size | 9.7 · 5.87′ × 4.58′ |
| Distance | — |
| Separation | 1.15062° · 69.04′ |
| Catalog description | NGC 4125 is an elliptical galaxy in the constellation Draco. It was discovered on 4 January 1850 by English astronomer John Russell Hind. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aptu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=179.7408248%2065.8275865&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 187. [AT2026apuf](https://www.wis-tns.org/object/2026apuf) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.97932° (118.76′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T00:03:30Z · 19 days · 25.89 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.97932° · 118.76′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apuf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.19475%2073.400564&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 188. [AT2026apui](https://www.wis-tns.org/object/2026apui) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.99619° (119.77′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T00:03:30Z · 19 days · 26.97 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.99619° · 119.77′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apui) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.210683%2073.425633&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 189. [AT2026apum](https://www.wis-tns.org/object/2026apum) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.82436° (109.46′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T07:46:00Z · 25 days · 27.27 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.82436° · 109.46′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apum) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.373233%2072.896961&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 190. [AT2026apun](https://www.wis-tns.org/object/2026apun) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.84965° (110.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T07:13:58Z · 25 days · 27.74 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.84965° · 110.98′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apun) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.530987%2072.819669&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 191. [AT2026apup](https://www.wis-tns.org/object/2026apup) near IC900

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC900 as this object's host. The 1.98676° (119.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T12:18:29Z · 10 days · 20.44 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC900** · `IC900` |
| Catalog display name | IC900 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 13.1 · 1.28′ × 0.85′ |
| Distance | 92,700 kpc |
| Separation | 1.98676° · 119.21′ |
| Catalog description | IC 923 is a lenticular galaxy located in Ursa Major. Its redshift is 0.069243 which means the galaxy is 954 million light-years from Earth. IC 923 has apparent dimensions of 0.50 x 0.2 arcmin, meaning it is approximately 139,000 light-years across. IC 923 was discovered in June 1892, by Edward Emerson Barnard and is a member of galaxy group V1CG 588. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apup) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=202.4848453%2010.9384489&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 192. [AT2026apur](https://www.wis-tns.org/object/2026apur) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.64465° (98.68′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T04:06:49Z · 25 days · 25.22 F129 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.64465° · 98.68′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apur) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=262.765854%2072.867294&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 193. [AT2026apxx](https://www.wis-tns.org/object/2026apxx) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.78036° (106.82′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T04:15:23Z · 25 days · 26.92 F106 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.78036° · 106.82′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apxx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.192187%2072.920836&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 194. [AT2026apyf](https://www.wis-tns.org/object/2026apyf) near NGC1398

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1398 as this object's host. The 1.22769° (73.66′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T03:28:51Z · 11 days · 23.22 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.22769° · 73.66′ |
| Catalog description | NGC 1398 is an isolated barred spiral galaxy exhibiting a double ring structure. It is located 65 million light years from the Earth, in the constellation of Fornax. The galaxy, with a diameter of approximately 292,000 light years, is bigger than the Milky Way. Over 100 billion stars are in the galaxy. The discovery credit for NGC 1398 is often given to Friedrich Winnecke of Karlsruhe, Germany, who observed it on 17 December 1868, while he was searching for comets. German astronomer Wilhelm Tempel had first observed it on 9 October 1861, but he did not publish his observation until 1882. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apyf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.61208%20-27.561979&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 195. [AT2026aqhd](https://www.wis-tns.org/object/2026aqhd) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.66030° (99.62′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:32:03Z · 25 days · 26.22 F106 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.66030° · 99.62′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqhd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=262.745967%2072.9335&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 196. [AT2026aqhe](https://www.wis-tns.org/object/2026aqhe) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 45/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.85598° (111.36′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T03:40:43Z · 25 days · 25.57 F106 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.85598° · 111.36′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqhe) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.102787%2073.190256&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 197. [AT2026apbm](https://www.wis-tns.org/object/2026apbm) near Melotte 126 (MEL126)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Melotte 126 (MEL126) as this object's host. The 1.57862° (94.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T13:33:45Z · 7 days · 19.68 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Melotte 126 (MEL126)** · `MEL126` |
| Catalog display name | Melotte 126 (MEL126) |
| Type / constellation | Globular cluster · Virgo |
| Catalog magnitude / angular size | 9.5 · 4.5′ × 4.5′ |
| Distance | 25.2 kpc |
| Separation | 1.57862° · 94.72′ |
| Catalog description | NGC 5634 is a globular cluster in the constellation Virgo, located about 82,000 light years from Earth. NGC 5634 has an apparent magnitude of about 10 and a diameter of 4 or 5 arcminutes. Its Shapley–Sawyer Concentration Class is IV, meaning the cluster shows intermediate rich concentrations. The star near the upper right is the eleventh-magnitude UCAC2 29844847. There is also a bright orange giant, HD 127119, about 1.3 arcminutes away from the cluster. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apbm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=217.5880244%20-7.5444405&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 198. [AT2026apor](https://www.wis-tns.org/object/2026apor) near IC1988

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1988 as this object's host. The 1.95597° (117.36′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T04:47:46Z · 7 days · 22.79 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.95597° · 117.36′ |
| Catalog description | extremely, excessively faint, preceding (westward) / pretty (adv., before F. B. L, S) large, round, 2 stars (pl.) near following (eastward), 2 stars (pl.) north preceding |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apor) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.982701%20-41.353982&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 199. [AT2026apox](https://www.wis-tns.org/object/2026apox) near NGC1557

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1557 as this object's host. The 1.38974° (83.38′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T03:11:53Z · 7 days · 21.87 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.38974° · 83.38′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apox) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=65.515406%20-69.26434&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 200. [AT2026appj](https://www.wis-tns.org/object/2026appj) near NGC1252

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1252 as this object's host. The 1.23148° (73.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T04:57:45Z · 7 days · 21.86 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.23148° · 73.89′ |
| Catalog description | NGC 1252 is a metal-poor, possible open cluster or open cluster remnant located in the constellation Horologium, containing around 20 stars. Discovered in 1834 by John Herschel, it was described by John Louis Emil Dreyer as an 8th-magnitude star surrounded by a group of 18 or 20 stars. Stars TW Horologii and HD 20286 were once considered to be part of NGC 1252, but this is now not likely. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026appj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=48.676434%20-56.650779&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 201. [AT2026appm](https://www.wis-tns.org/object/2026appm) near IC1988

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1988 as this object's host. The 1.57875° (94.73′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T04:47:46Z · 7 days · 21.48 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.57875° · 94.73′ |
| Catalog description | extremely, excessively faint, preceding (westward) / pretty (adv., before F. B. L, S) large, round, 2 stars (pl.) near following (eastward), 2 stars (pl.) north preceding |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026appm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.812862%20-40.553189&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 202. [AT2026apys](https://www.wis-tns.org/object/2026apys) near IC2195

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2195 as this object's host. The 1.57655° (94.59′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T08:08:39Z · 7 days · 22.65 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.57655° · 94.59′ |
| Catalog description | considerably bright, small in angular size, round, brighter middle, or in the middle, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apys) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=114.597151%20-51.545603&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 203. [AT2026apyv](https://www.wis-tns.org/object/2026apyv) near IC2195

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2195 as this object's host. The 1.98416° (119.05′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T08:08:39Z · 7 days · 22.42 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.98416° · 119.05′ |
| Catalog description | considerably bright, small in angular size, round, brighter middle, or in the middle, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apyv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=115.127109%20-51.912349&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 204. [AT2026apyx](https://www.wis-tns.org/object/2026apyx) near IC2195

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2195 as this object's host. The 1.36057° (81.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T08:08:39Z · 7 days · 23.11 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.36057° · 81.63′ |
| Catalog description | considerably bright, small in angular size, round, brighter middle, or in the middle, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apyx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=113.206275%20-50.086629&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 205. [AT2026apze](https://www.wis-tns.org/object/2026apze) near IC2195

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2195 as this object's host. The 1.36434° (81.86′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-21T08:32:19Z · 5 days · 21.22 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.36434° · 81.86′ |
| Catalog description | considerably bright, small in angular size, round, brighter middle, or in the middle, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apze) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=111.362736%20-49.978674&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 206. [AT2026aqaw](https://www.wis-tns.org/object/2026aqaw) near Butterfly nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Butterfly nebula as this object's host. The 1.49689° (89.81′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:29:17Z · 1 days · 21.51 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Butterfly nebula** · `IC2220` |
| Catalog display name | Butterfly nebula |
| Type / constellation | reflection nebula · Carina |
| Catalog magnitude / angular size | — · 5′ × 5′ |
| Distance | — |
| Separation | 1.49689° · 89.81′ |
| Catalog description | IC 2220, also known as the Toby Jug Nebula, is a reflection nebula located 1200 light years away in the southern constellation of Carina. The nebula was observed by the Gemini South telescope in 2023. It has an almost symmetrical bipolar structure, made up of gas and dust, reflecting light of the central red giant star HR 3126. This is rarely seen because the end-of-life phase of this type of star is relatively brief. Astronomers think that it is formed following the interaction between the dying red giant and a former companion star. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqaw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=119.3399885%20-57.6304827&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 207. [AT2026aqbd](https://www.wis-tns.org/object/2026aqbd) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.95939° (117.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T03:43:45Z · 1 days · 21.99 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.95939° · 117.56′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqbd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.3431219%20-27.6324442&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 208. [AT2026aqbo](https://www.wis-tns.org/object/2026aqbo) near NGC2241

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2241 as this object's host. The 1.28773° (77.26′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:20:39Z · 1 days · 21.91 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2241** · `NGC2241` |
| Catalog display name | NGC2241 |
| Type / constellation | Open cluster · Dorado |
| Catalog magnitude / angular size | 13.2 · 1.6′ × 1.6′ |
| Distance | — |
| Separation | 1.28773° · 77.26′ |
| Catalog description | NGC 2241 is an open cluster in the constellation Dorado. Located in the Large Magellanic Cloud, it was discovered by John Herschel on January 31, 1835. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqbo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=98.6455206%20-68.2110911&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 209. [AT2026aqcz](https://www.wis-tns.org/object/2026aqcz) near Butterfly nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Butterfly nebula as this object's host. The 1.20777° (72.47′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:29:17Z · 1 days · 21.93 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Butterfly nebula** · `IC2220` |
| Catalog display name | Butterfly nebula |
| Type / constellation | reflection nebula · Carina |
| Catalog magnitude / angular size | — · 5′ × 5′ |
| Distance | — |
| Separation | 1.20777° · 72.47′ |
| Catalog description | IC 2220, also known as the Toby Jug Nebula, is a reflection nebula located 1200 light years away in the southern constellation of Carina. The nebula was observed by the Gemini South telescope in 2023. It has an almost symmetrical bipolar structure, made up of gas and dust, reflecting light of the central red giant star HR 3126. This is rarely seen because the end-of-life phase of this type of star is relatively brief. Astronomers think that it is formed following the interaction between the dying red giant and a former companion star. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqcz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=120.0431054%20-57.9991915&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 210. [AT2026aqdo](https://www.wis-tns.org/object/2026aqdo) near Butterfly nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Butterfly nebula as this object's host. The 1.66795° (100.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:27:57Z · 1 days · 22.65 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Butterfly nebula** · `IC2220` |
| Catalog display name | Butterfly nebula |
| Type / constellation | reflection nebula · Carina |
| Catalog magnitude / angular size | — · 5′ × 5′ |
| Distance | — |
| Separation | 1.66795° · 100.08′ |
| Catalog description | IC 2220, also known as the Toby Jug Nebula, is a reflection nebula located 1200 light years away in the southern constellation of Carina. The nebula was observed by the Gemini South telescope in 2023. It has an almost symmetrical bipolar structure, made up of gas and dust, reflecting light of the central red giant star HR 3126. This is rarely seen because the end-of-life phase of this type of star is relatively brief. Astronomers think that it is formed following the interaction between the dying red giant and a former companion star. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqdo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=116.0554434%20-58.7560956&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 211. [AT2026aqee](https://www.wis-tns.org/object/2026aqee) near IC2195

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2195 as this object's host. The 1.60489° (96.29′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:37:18Z · 1 days · 22.17 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.60489° · 96.29′ |
| Catalog description | considerably bright, small in angular size, round, brighter middle, or in the middle, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqee) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=111.898989%20-52.8569331&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 212. [AT2026aqey](https://www.wis-tns.org/object/2026aqey) near Butterfly nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Butterfly nebula as this object's host. The 1.06139° (63.68′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:29:17Z · 1 days · 22.16 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Butterfly nebula** · `IC2220` |
| Catalog display name | Butterfly nebula |
| Type / constellation | reflection nebula · Carina |
| Catalog magnitude / angular size | — · 5′ × 5′ |
| Distance | — |
| Separation | 1.06139° · 63.68′ |
| Catalog description | IC 2220, also known as the Toby Jug Nebula, is a reflection nebula located 1200 light years away in the southern constellation of Carina. The nebula was observed by the Gemini South telescope in 2023. It has an almost symmetrical bipolar structure, made up of gas and dust, reflecting light of the central red giant star HR 3126. This is rarely seen because the end-of-life phase of this type of star is relatively brief. Astronomers think that it is formed following the interaction between the dying red giant and a former companion star. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqey) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=119.8332556%20-58.115486&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 213. [AT2026aqfc](https://www.wis-tns.org/object/2026aqfc) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.88305° (112.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T01:33:17Z · 1 days · 23.11 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.88305° · 112.98′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqfc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.4303212%20-3.8891215&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 214. [AT2026aqfd](https://www.wis-tns.org/object/2026aqfd) near Caldwell 96 (C96)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Caldwell 96 (C96) as this object's host. The 1.33359° (80.02′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:28:39Z · 1 days · 22.39 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Caldwell 96 (C96)** · `C96` |
| Catalog display name | Caldwell 96 (C96) |
| Type / constellation | Open cluster · Carina |
| Catalog magnitude / angular size | 3.8 · 30′ × 30′ |
| Distance | 0.409 kpc |
| Separation | 1.33359° · 80.02′ |
| Catalog description | NGC 2516 is an open star cluster in the southern sky in the constellation Carina discovered by Abbe Lacaille in 1751-1752. It is also called Southern Beehive or the Sprinter. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqfd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=121.9769101%20-61.3665397&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 215. [AT2026aqfg](https://www.wis-tns.org/object/2026aqfg) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.84512° (110.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T01:33:17Z · 1 days · 22.52 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.84512° · 110.71′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqfg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=36.4306725%20-3.9830025&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 216. [AT2026aqfi](https://www.wis-tns.org/object/2026aqfi) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.52150° (91.29′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T01:33:17Z · 1 days · 22.39 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.52150° · 91.29′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqfi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.1997153%20-4.5588019&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 217. [AT2026aqfo](https://www.wis-tns.org/object/2026aqfo) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.89798° (113.88′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T01:33:17Z · 1 days · 22.53 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.89798° · 113.88′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqfo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.70513%20-3.6381379&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 218. [AT2026aqfp](https://www.wis-tns.org/object/2026aqfp) near IC2195

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2195 as this object's host. The 1.34700° (80.82′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:37:18Z · 1 days · 21.63 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.34700° · 80.82′ |
| Catalog description | considerably bright, small in angular size, round, brighter middle, or in the middle, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqfp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=111.6467664%20-52.5734348&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 219. [AT2026aqfv](https://www.wis-tns.org/object/2026aqfv) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.45234° (87.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T01:33:17Z · 1 days · 22.47 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.45234° · 87.14′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqfv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.8757931%20-4.1518902&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 220. [AT2026aqgh](https://www.wis-tns.org/object/2026aqgh) near IC2195

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2195 as this object's host. The 1.87819° (112.69′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:37:18Z · 1 days · 20.9 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.87819° · 112.69′ |
| Catalog description | considerably bright, small in angular size, round, brighter middle, or in the middle, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqgh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=112.9054772%20-53.0715623&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 221. [AT2026aqhs](https://www.wis-tns.org/object/2026aqhs) near IC2195

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 43/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2195 as this object's host. The 1.45520° (87.31′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T08:08:39Z · 7 days · 22.3 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.45520° · 87.31′ |
| Catalog description | considerably bright, small in angular size, round, brighter middle, or in the middle, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqhs) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=114.374349%20-50.940721&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 222. [AT2026aopr](https://www.wis-tns.org/object/2026aopr) near NGC1908

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1908 as this object's host. The 0.70946° (42.57′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T05:28:47Z · 10 days · 20.34 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC1908** · `NGC1908` |
| Catalog display name | NGC1908 |
| Type / constellation | Nebula · Orion |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.70946° · 42.57′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aopr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=80.5473307%20-2.4141922&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 223. [AT2026aovj](https://www.wis-tns.org/object/2026aovj) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 0.37180° (22.31′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-18T11:09:24Z · 8 days · 20.94 w |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.37180° · 22.31′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aovj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=137.203457%2023.0958188&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 224. [AT2026aovk](https://www.wis-tns.org/object/2026aovk) near Collinder 173 (CR173)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 173 (CR173) as this object's host. The 0.77760° (46.66′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-20T03:54:04Z · 6 days · 20.96 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Collinder 173 (CR173)** · `CR173` |
| Catalog display name | Collinder 173 (CR173) |
| Type / constellation | Open cluster · Puppis |
| Catalog magnitude / angular size | 0.6 · — |
| Distance | — |
| Separation | 0.77760° · 46.66′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026aovk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=120.365399%20-47.155446&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 225. [AT2026aoxo](https://www.wis-tns.org/object/2026aoxo) near Beehive cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Beehive cluster as this object's host. The 0.59365° (35.62′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T12:57:19Z · 9 days · 20.43 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Beehive cluster** · `CR189` |
| Catalog display name | Beehive cluster |
| Type / constellation | Open cluster · Cancer |
| Catalog magnitude / angular size | 3.1 · 108.6′ × 108.6′ |
| Distance | 0.187 kpc |
| Separation | 0.59365° · 35.62′ |
| Catalog description | (See Praesepe) |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoxo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=129.392505%2019.826356&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 226. [AT2026aoyp](https://www.wis-tns.org/object/2026aoyp) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 0.78398° (47.04′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T03:36:45Z · 27 days · 23.33 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.78398° · 47.04′ |
| Catalog description | faint, small in angular size, considerably extended north-south, suspected |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoyp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=63.279701%20-48.77714&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 227. [AT2026aprb](https://www.wis-tns.org/object/2026aprb) near Gemini nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Gemini nebula as this object's host. The 0.43294° (25.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T11:42:13Z · 14 days · 20.28 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.43294° · 25.98′ |
| Catalog description | NGC 2371-2 is a dual lobed planetary nebula located in the constellation Gemini. Visually, it appears like it could be two separate objects; therefore, two entries were given to the planetary nebula by John Louis Emil Dreyer in the New General Catalogue, so it may be referred to as NGC 2371, NGC 2372, or variations on this name. It has also been called the double bubble nebula. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aprb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=110.95692%2029.29587&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 228. [AT2026apry](https://www.wis-tns.org/object/2026apry) near Hole in a Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Hole in a Cluster as this object's host. The 0.27161° (16.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T21:50:34Z · 26 days · 25.01 F062 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.27161° · 16.30′ |
| Catalog description | NGC 6811 is an open cluster in the constellation of Cygnus, near the constellation of Lyra. It has an angular size half that of the full Moon and includes about 1000 stars of roughly similar magnitude. It has also been called "The Hole in the Cluster" or "Hole in a Cluster" because of its dark center. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apry) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=294.506825%2046.628386&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 229. [AT2026apsl](https://www.wis-tns.org/object/2026apsl) near Hole in a Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Hole in a Cluster as this object's host. The 0.34069° (20.44′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T21:58:49Z · 26 days · 24.08 F106 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.34069° · 20.44′ |
| Catalog description | NGC 6811 is an open cluster in the constellation of Cygnus, near the constellation of Lyra. It has an angular size half that of the full Moon and includes about 1000 stars of roughly similar magnitude. It has also been called "The Hole in the Cluster" or "Hole in a Cluster" because of its dark center. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apsl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=294.755996%2046.550828&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 230. [AT2026apsm](https://www.wis-tns.org/object/2026apsm) near Hole in a Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Hole in a Cluster as this object's host. The 0.37512° (22.51′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T21:58:49Z · 26 days · 25.06 F106 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.37512° · 22.51′ |
| Catalog description | NGC 6811 is an open cluster in the constellation of Cygnus, near the constellation of Lyra. It has an angular size half that of the full Moon and includes about 1000 stars of roughly similar magnitude. It has also been called "The Hole in the Cluster" or "Hole in a Cluster" because of its dark center. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apsm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=293.874638%2046.175239&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 231. [AT2026apst](https://www.wis-tns.org/object/2026apst) near NGC3229

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3229 as this object's host. The 0.78657° (47.19′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-09T22:46:33Z · 17 days · 22.28 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.78657° · 47.19′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apst) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=156.019917%20-0.703197&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 232. [AT2026apxr](https://www.wis-tns.org/object/2026apxr) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 0.86832° (52.10′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T02:01:49Z · 19 days · 23.58 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.86832° · 52.10′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apxr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.548988%20-5.286269&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 233. [AT2026apxu](https://www.wis-tns.org/object/2026apxu) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 0.52082° (31.25′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T04:53:47Z · 9 days · 22.69 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.52082° · 31.25′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apxu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.852851%20-5.756418&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 234. [AT2026aqfe](https://www.wis-tns.org/object/2026aqfe) near Collinder 173 (CR173)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 173 (CR173) as this object's host. The 0.88050° (52.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:34:39Z · 1 days · 22.63 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Collinder 173 (CR173)** · `CR173` |
| Catalog display name | Collinder 173 (CR173) |
| Type / constellation | Open cluster · Puppis |
| Catalog magnitude / angular size | 0.6 · — |
| Distance | — |
| Separation | 0.88050° · 52.83′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026aqfe) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=119.4249765%20-46.8631209&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 235. [AT2026aqgd](https://www.wis-tns.org/object/2026aqgd) near Collinder 173 (CR173)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 173 (CR173) as this object's host. The 0.29861° (17.92′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:34:39Z · 1 days · 22.25 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Collinder 173 (CR173)** · `CR173` |
| Catalog display name | Collinder 173 (CR173) |
| Type / constellation | Open cluster · Puppis |
| Catalog magnitude / angular size | 0.6 · — |
| Distance | — |
| Separation | 0.29861° · 17.92′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026aqgd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=120.7563772%20-46.6242175&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 236. [AT2026aqgt](https://www.wis-tns.org/object/2026aqgt) near Collinder 173 (CR173)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 173 (CR173) as this object's host. The 0.88305° (52.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-20T03:53:28Z · 6 days · 22.24 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Collinder 173 (CR173)** · `CR173` |
| Catalog display name | Collinder 173 (CR173) |
| Type / constellation | Open cluster · Puppis |
| Catalog magnitude / angular size | 0.6 · — |
| Distance | — |
| Separation | 0.88305° · 52.98′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026aqgt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=120.284868%20-45.513046&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 237. [AT2026aqhr](https://www.wis-tns.org/object/2026aqhr) near Hole in a Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 42/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Hole in a Cluster as this object's host. The 0.28342° (17.01′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T12:01:20Z · 20 days · 26.38 F062 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.28342° · 17.01′ |
| Catalog description | NGC 6811 is an open cluster in the constellation of Cygnus, near the constellation of Lyra. It has an angular size half that of the full Moon and includes about 1000 stars of roughly similar magnitude. It has also been called "The Hole in the Cluster" or "Hole in a Cluster" because of its dark center. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqhr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=294.410879%2046.665397&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 238. [AT2026amjd](https://www.wis-tns.org/object/2026amjd) near IC541

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC541 as this object's host. The 1.24889° (74.93′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:46:35Z · 20 days · 20.41 wide |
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
| Subject | **IC541** · `IC541` |
| Catalog display name | IC541 |
| Type / constellation | Nebula · Hydra |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.24889° · 74.93′ |
| Catalog description | most extremely faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, a star of 10th magnitude suddenly (abruptly) / south |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026amjd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=142.8791806%20-3.0308087&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 239. [AT2026aoqd](https://www.wis-tns.org/object/2026aoqd) near Lynds Bright Nebula 702 (LBN702)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 702 (LBN702) as this object's host. The 1.68677° (101.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-20T01:24:16Z · 6 days · 19.97 L |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.68677° · 101.21′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026aoqd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=98.596551%2064.983344&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 240. [AT2026aoqg](https://www.wis-tns.org/object/2026aoqg) near NGC3229

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3229 as this object's host. The 1.89632° (113.78′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T22:43:40Z · 16 days · 22.71 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.89632° · 113.78′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoqg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=154.261833%201.101194&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 241. [AT2026aorc](https://www.wis-tns.org/object/2026aorc) near IC656

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC656 as this object's host. The 1.86058° (111.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-10T21:24:28Z · 16 days · 21.03 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.86058° · 111.63′ |
| Catalog description | very small in angular size, cluster, neb? |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aorc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=165.028917%2016.184086&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 242. [AT2026aore](https://www.wis-tns.org/object/2026aore) near Collinder 173 (CR173)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 173 (CR173) as this object's host. The 1.44730° (86.84′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-20T03:55:22Z · 6 days · 21.53 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Collinder 173 (CR173)** · `CR173` |
| Catalog display name | Collinder 173 (CR173) |
| Type / constellation | Open cluster · Puppis |
| Catalog magnitude / angular size | 0.6 · — |
| Distance | — |
| Separation | 1.44730° · 86.84′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026aore) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=119.0352253%20-47.4289821&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 243. [AT2026aorw](https://www.wis-tns.org/object/2026aorw) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.55829° (93.50′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T06:46:32Z · 20 days · 23.5 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.55829° · 93.50′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aorw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=151.1640647%201.509405&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 244. [AT2026aosx](https://www.wis-tns.org/object/2026aosx) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.07170° (64.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T05:58:53Z · 11 days · 23.4 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.07170° · 64.30′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aosx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=150.83956%200.625765&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 245. [AT2026aotb](https://www.wis-tns.org/object/2026aotb) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.53643° (92.19′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-17T07:14:14Z · 9 days · 23.71 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.53643° · 92.19′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aotb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=150.305942%200.580306&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 246. [AT2026aoum](https://www.wis-tns.org/object/2026aoum) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.78244° (106.95′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T06:30:10Z · 20 days · 23.92 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.78244° · 106.95′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoum) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=151.1322802%201.7376099&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 247. [AT2026aovs](https://www.wis-tns.org/object/2026aovs) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.16555° (69.93′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T06:36:48Z · 20 days · 23.43 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.16555° · 69.93′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aovs) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=151.039111%200.9876&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 248. [AT2026aovv](https://www.wis-tns.org/object/2026aovv) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.95010° (117.01′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T06:37:28Z · 20 days · 23.32 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.95010° · 117.01′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aovv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=150.684204%201.697609&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 249. [AT2026aovx](https://www.wis-tns.org/object/2026aovx) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.48174° (88.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:22:22Z · 20 days · 23.43 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.48174° · 88.90′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aovx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.053567%20-26.845883&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 250. [AT2026aowl](https://www.wis-tns.org/object/2026aowl) near Lynds Bright Nebula 617 (LBN617)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 617 (LBN617) as this object's host. The 1.25151° (75.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T03:38:21Z · 7 days · 20.02 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 617 (LBN617)** · `LBN617` |
| Catalog display name | Lynds Bright Nebula 617 (LBN617) |
| Type / constellation | HII · Cepheus |
| Catalog magnitude / angular size | — · 450′ × 300′ |
| Distance | — |
| Separation | 1.25151° · 75.09′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026aowl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.4572533%2086.8299211&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 251. [AT2026aoww](https://www.wis-tns.org/object/2026aoww) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.30394° (78.24′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T06:46:17Z · 20 days · 23.69 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.30394° · 78.24′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoww) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=151.346242%201.305639&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 252. [AT2026aoxn](https://www.wis-tns.org/object/2026aoxn) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.31499° (78.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T06:40:22Z · 20 days · 23.77 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.31499° · 78.90′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoxn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=151.522954%201.36165&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 253. [AT2026aoyv](https://www.wis-tns.org/object/2026aoyv) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.77102° (106.26′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T06:36:48Z · 20 days · 23.6 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.77102° · 106.26′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoyv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=151.316018%201.783126&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 254. [AT2026aoyx](https://www.wis-tns.org/object/2026aoyx) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.35920° (81.55′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T06:37:28Z · 20 days · 23.68 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.35920° · 81.55′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoyx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=151.318697%201.354702&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 255. [AT2026aozo](https://www.wis-tns.org/object/2026aozo) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.02143° (61.29′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T05:21:45Z · 20 days · 23.43 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.02143° · 61.29′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aozo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.9452333%20-26.8391558&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 256. [AT2026apaz](https://www.wis-tns.org/object/2026apaz) near Skull Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Skull Nebula as this object's host. The 1.55913° (93.55′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T02:32:54Z · 12 days · 19.95 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Skull Nebula** · `NGC 246` |
| Catalog display name | Skull Nebula |
| Type / constellation | Planetary nebula · Cet |
| Catalog magnitude / angular size | — · 4′ × 3.5′ |
| Distance | 1,600 ly |
| Separation | 1.55913° · 93.55′ |
| Catalog description | NGC 246 is a planetary nebula in the constellation Cetus. It was discovered in 1785 by William Herschel. The nebula and the stars associated with it are listed in several catalogs, as summarized by the SIMBAD database. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apaz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=11.2752281%20-10.3869897&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 257. [AT2026apba](https://www.wis-tns.org/object/2026apba) near NGC56

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC56 as this object's host. The 1.34182° (80.51′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T04:08:07Z · 12 days · 20.2 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC56** · `NGC56` |
| Catalog display name | NGC56 |
| Type / constellation | Nebula · Pisces |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.34182° · 80.51′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apba) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=4.8562153%2013.3424704&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 258. [AT2026apbg](https://www.wis-tns.org/object/2026apbg) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.49686° (89.81′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T02:40:01Z · 25 days · 22.85 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.49686° · 89.81′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apbg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.279461%20-4.503722&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 259. [AT2026apbi](https://www.wis-tns.org/object/2026apbi) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.06457° (63.87′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T06:36:04Z · 20 days · 23.6 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.06457° · 63.87′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apbi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=150.91485%200.722036&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 260. [AT2026apfi](https://www.wis-tns.org/object/2026apfi) near NGC2875

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2875 as this object's host. The 1.72444° (103.47′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-14T12:38:59Z · 12 days · 20.17 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2875** · `NGC2875` |
| Catalog display name | NGC2875 |
| Type / constellation | Nebula · Leo |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.72444° · 103.47′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apfi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=143.1043512%2010.8493706&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 261. [AT2026apsd](https://www.wis-tns.org/object/2026apsd) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.91532° (114.92′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T06:35:24Z · 20 days · 23.74 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.91532° · 114.92′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apsd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=149.918043%200.612327&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 262. [AT2026apse](https://www.wis-tns.org/object/2026apse) near IC656

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC656 as this object's host. The 1.90568° (114.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-27T12:21:53Z · 29 days · 20.25 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.90568° · 114.34′ |
| Catalog description | very small in angular size, cluster, neb? |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apse) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=162.188062%2016.470338&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 263. [AT2026apsg](https://www.wis-tns.org/object/2026apsg) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.13920° (68.35′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T07:07:46Z · 19 days · 23.37 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.13920° · 68.35′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apsg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=151.208905%201.06739&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 264. [AT2026apta](https://www.wis-tns.org/object/2026apta) near IC1651

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1651 as this object's host. The 1.27503° (76.50′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-12T15:00:00Z · 14 days · 22.82 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.27503° · 76.50′ |
| Catalog description | a star of 13th magnitude with nebula, chiefly north north following |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apta) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=19.169625%203.056872&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 265. [AT2026apth](https://www.wis-tns.org/object/2026apth) near NGC3229

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3229 as this object's host. The 1.39700° (83.82′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T22:53:45Z · 10 days · 22.42 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.39700° · 83.82′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apth) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=156.346375%201.370667&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 266. [AT2026apvf](https://www.wis-tns.org/object/2026apvf) near IC 2973

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 2973 as this object's host. The 0.82186° (49.31′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-26T12:53:34Z · 61 days · 19.43 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.82186° · 49.31′ |
| Catalog description | NGC 623 is a large elliptical galaxy located in the Sculptor constellation at a distance of about 400 million light-years away from the Milky Way. It was discovered by British astronomer John Herschel on 30 November 1837. NGC 623 is a large elliptical galaxy located in the Sculptor constellation at a distance of about 400 million light-years away from the Milky Way. It was discovered by British astronomer John Herschel on 30 November 1837. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 2973 has the different designation NGC 623 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; discovery magnitude in watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apvf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=178.306909%2032.553944&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 267. [AT2026apwm](https://www.wis-tns.org/object/2026apwm) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.86372° (111.82′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-08T06:57:19Z · 18 days · 24.19 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.86372° · 111.82′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apwm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=150.781528%201.657009&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 268. [AT2026apwn](https://www.wis-tns.org/object/2026apwn) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.48664° (89.20′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:20:16Z · 11 days · 23.54 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.48664° · 89.20′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apwn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=150.367616%200.603469&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 269. [AT2026apwp](https://www.wis-tns.org/object/2026apwp) near NGC3123

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3123 as this object's host. The 1.60209° (96.13′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-15T07:40:22Z · 11 days · 23.62 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.60209° · 96.13′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apwp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=151.537016%201.654444&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 270. [AT2026apza](https://www.wis-tns.org/object/2026apza) near Melotte 66 (MEL66)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Melotte 66 (MEL66) as this object's host. The 1.66789° (100.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-19T08:09:16Z · 7 days · 22.24 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Melotte 66 (MEL66)** · `MEL66` |
| Catalog display name | Melotte 66 (MEL66) |
| Type / constellation | Open cluster · Puppis |
| Catalog magnitude / angular size | 7.8 · — |
| Distance | — |
| Separation | 1.66789° · 100.07′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026apza) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=113.892324%20-47.124841&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 271. [AT2026apzg](https://www.wis-tns.org/object/2026apzg) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.56637° (93.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-29T05:23:17Z · 27 days · 23.65 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.56637° · 93.98′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apzg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.6079%20-27.307836&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 272. [AT2026apzw](https://www.wis-tns.org/object/2026apzw) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.00164° (60.10′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-01T02:40:01Z · 25 days · 23.18 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.00164° · 60.10′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apzw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=36.121042%20-4.820575&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 273. [AT2026aqcs](https://www.wis-tns.org/object/2026aqcs) near Collinder 147 (CR147)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 147 (CR147) as this object's host. The 1.70616° (102.37′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:38:40Z · 1 days · 21.16 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Collinder 147 (CR147)** · `CR147` |
| Catalog display name | Collinder 147 (CR147) |
| Type / constellation | Open cluster · Puppis |
| Catalog magnitude / angular size | 7.8 · — |
| Distance | — |
| Separation | 1.70616° · 102.37′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026aqcs) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=109.0754404%20-47.196363&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 274. [AT2026aqev](https://www.wis-tns.org/object/2026aqev) near Melotte 66 (MEL66)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Melotte 66 (MEL66) as this object's host. The 1.01166° (60.70′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-25T06:36:39Z · 1 days · 22.66 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Melotte 66 (MEL66)** · `MEL66` |
| Catalog display name | Melotte 66 (MEL66) |
| Type / constellation | Open cluster · Puppis |
| Catalog magnitude / angular size | 7.8 · — |
| Distance | — |
| Separation | 1.01166° · 60.70′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026aqev) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=112.8736235%20-48.1936717&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 275. [AT2026aqhb](https://www.wis-tns.org/object/2026aqhb) near Collinder 173 (CR173)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 35/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 173 (CR173) as this object's host. The 1.16509° (69.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-20T03:53:28Z · 6 days · 22.14 z |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Collinder 173 (CR173)** · `CR173` |
| Catalog display name | Collinder 173 (CR173) |
| Type / constellation | Open cluster · Puppis |
| Catalog magnitude / angular size | 0.6 · — |
| Distance | — |
| Separation | 1.16509° · 69.91′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 7 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026aqhb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=119.679528%20-45.367865&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 276. [AT2026aozm](https://www.wis-tns.org/object/2026aozm) near Collinder 285 (CR285)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 34/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 285 (CR285) as this object's host. The 0.97371° (58.42′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-11T21:33:07Z · 15 days · 21.12 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.97371° · 58.42′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026aozm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=179.106458%2057.575006&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 277. [AT2026akws](https://www.wis-tns.org/object/2026akws) near NGC4280

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 28/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4280 as this object's host. The 1.06062° (63.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T13:05:46Z · 50 days · 18.45 r |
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
| Separation | 1.06062° · 63.64′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; discovery magnitude ≤18.5; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026akws) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=184.8398831%20-12.6746754&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 278. [AT2026aprj](https://www.wis-tns.org/object/2026aprj) near IC 943

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 28/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 943 as this object's host. The 1.31247° (78.75′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T13:28:36Z · 34 days · 19.29 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.31247° · 78.75′ |
| Catalog description | NGC 502, also occasionally referred to as PGC 5034 or UGC 922, is a lenticular galaxy in the constellation Pisces. It is located approximately 113 million light-years from the Solar System and was discovered on 25 September 1862 by German astronomer Heinrich Louis d'Arrest. When the Morphological Catalogue of Galaxies was published between 1962 and 1974, the identifications of NGC 502 and NGC 505 were reversed. In reality, NGC 502 is equal to MGC +01-04-041 and not MCG +01-04-043 as noted in the catalogue. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 943 has the different designation NGC 502 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aprj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=207.263311%201.934986&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 279. [AT2026aprv](https://www.wis-tns.org/object/2026aprv) near IC 1568

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 28/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1568 as this object's host. The 1.22630° (73.58′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-25T05:17:33Z · 31 days · 19.36 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.22630° · 73.58′ |
| Catalog description | NGC 4378 is a spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 2,903±24 km/s, which corresponds to a Hubble distance of 139.7 ± 9.8 Mly (42.82 ± 3.02 Mpc). Also, six non-redshift measurements give a similar distance of 136.50 ± 16.23 Mly (41.850 ± 4.975 Mpc). It was discovered by German-British astronomer William Herschel on 2 February 1786. It is a member of the Virgo Cluster, listed as VCC 785. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1568 has the different designation NGC4378 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; discovery magnitude in watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aprv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=9.0394632%207.6406723&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 280. [AT2026apvi](https://www.wis-tns.org/object/2026apvi) near IC162

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 28/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC162 as this object's host. The 0.20909° (12.55′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-07T06:27:44Z · 49 days · 20.53 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 0.20909° · 12.55′ |
| Catalog description | most extremely faint, small in angular size, little (adv.); long (adj.) extended |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤0.25°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apvi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=26.796343%2010.456543&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 281. [AT2026aopq](https://www.wis-tns.org/object/2026aopq) near Lynds Dark Nebula 1434 (LDN1434)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Dark Nebula 1434 (LDN1434) as this object's host. The 1.29256° (77.55′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-16T04:47:49Z · 10 days · 20.24 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Dark Nebula 1434 (LDN1434)** · `LDN1434` |
| Catalog display name | Lynds Dark Nebula 1434 (LDN1434) |
| Type / constellation | Dark nebula · Perseus |
| Catalog magnitude / angular size | — · 56.81′ × 56.81′ |
| Distance | — |
| Separation | 1.29256° · 77.55′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026aopq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=55.4242202%2038.2904518&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 282. [AT2026aovh](https://www.wis-tns.org/object/2026aovh) near Lynds Bright Nebula 762 (LBN762)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 762 (LBN762) as this object's host. The 1.88747° (113.25′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-06T04:53:49Z · 20 days · 20.02 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.88747° · 113.25′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026aovh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=46.652166%2017.702453&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 283. [AT2026apqb](https://www.wis-tns.org/object/2026apqb) near Lynds Bright Nebula 688 (LBN688)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 688 (LBN688) as this object's host. The 1.13705° (68.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-30T03:28:15Z · 26 days · 20.74 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 688 (LBN688)** · `LBN688` |
| Catalog display name | Lynds Bright Nebula 688 (LBN688) |
| Type / constellation | HII · Aries |
| Catalog magnitude / angular size | — · 60′ × 30′ |
| Distance | — |
| Separation | 1.13705° · 68.22′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026apqb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=30.945892%2021.369256&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 284. [AT2026apqy](https://www.wis-tns.org/object/2026apqy) near Lynds Bright Nebula 870 (LBN870)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 870 (LBN870) as this object's host. The 1.72040° (103.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-07T06:01:41Z · 19 days · 20.65 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.72040° · 103.22′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026apqy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=51.618548%20-10.995592&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 285. [AT2026apzk](https://www.wis-tns.org/object/2026apzk) near Lynds Bright Nebula 975 (LBN975)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 27/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 975 (LBN975) as this object's host. The 1.19843° (71.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-12-02T10:27:59Z · 24 days · 21.04 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 975 (LBN975)** · `LBN975` |
| Catalog display name | Lynds Bright Nebula 975 (LBN975) |
| Type / constellation | HII · Eridanus |
| Catalog magnitude / angular size | — · 120′ × 30′ |
| Distance | — |
| Separation | 1.19843° · 71.91′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; discovered within 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026apzk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=74.7928646%20-11.1143514&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 286. [SN2026aijo](https://www.wis-tns.org/object/2026aijo) near NGC1055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 23/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1055 as this object's host. The 1.04255° (62.55′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ic |
| Redshift | 0.027 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T12:08:33Z · 51 days · 20.25 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4472....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4472....1O/abstract) |
| Classification references | [2026TNSCR4876....1S](https://ui.adsabs.harvard.edu/abs/2026TNSCR4876....1S/abstract) |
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
| Separation | 1.04255° · 62.55′ |
| Catalog description | NGC 1055 is an edge-on spiral galaxy located in the constellation Cetus. The galaxy has a prominent nuclear bulge crossed by a wide, knotty, dark lane of dust and gas. The spiral arm structure appears to be elevated above the galaxy's plane and obscures the upper half of the bulge. It was discovered by German-British astronomer William Herschel on December 18, 1783, from his home in Slough, England. |

**Why it ranked:** confirmed high-interest transient class; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aijo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=39.6063896%20-0.1862657&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 287. [SN2026aika](https://www.wis-tns.org/object/2026aika) near IC 1776

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 23/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1776 as this object's host. The 1.83590° (110.15′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | SN Ia |
| Redshift | 0.086 |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-03T05:55:04Z · 53 days · 20.36 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4468....1M](https://ui.adsabs.harvard.edu/abs/2026TNSTR4468....1M/abstract) |
| Classification references | [2026TNSCR4611....1H](https://ui.adsabs.harvard.edu/abs/2026TNSCR4611....1H/abstract) |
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
| Separation | 1.83590° · 110.15′ |
| Catalog description | IC 2574, also known as Coddington's Nebula, is a dwarf spiral galaxy discovered by American astronomer Edwin Foster Coddington in 1898. Located in Ursa Major, a constellation in the northern sky, it is an outlying member of the M81 Group. It is believed that 90% of its mass is in the form of dark matter. IC 2574 does not show evidence of interaction with other galaxies. It is currently forming stars; a UV analysis showed clumps of star formation 85 to 500 light-years in size. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1776 has the different designation IC 2574 as its display name.

**Why it ranked:** confirmed high-interest transient class; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aika) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=32.2256869%207.7038283&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 288. [AT2026aihv](https://www.wis-tns.org/object/2026aihv) near IC1560

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 18/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1560 as this object's host. The 0.24051° (14.43′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-03T05:33:49Z · 53 days · 20.16 r |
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
| Subject | **IC1560** · `IC1560` |
| Catalog display name | IC1560 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.24051° · 14.43′ |
| Catalog description | extremely, excessively faint; = 164? |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤0.25°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aihv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=9.2720168%202.8668924&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 289. [AT2026aopu](https://www.wis-tns.org/object/2026aopu) near Hole in a Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 18/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Hole in a Cluster as this object's host. The 0.14644° (8.79′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-28T05:37:27Z · 89 days · 24.95 F062 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.14644° · 8.79′ |
| Catalog description | NGC 6811 is an open cluster in the constellation of Cygnus, near the constellation of Lyra. It has an angular size half that of the full Moon and includes about 1000 stars of roughly similar magnitude. It has also been called "The Hole in the Cluster" or "Hole in a Cluster" because of its dark center. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤0.25°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aopu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=294.412369%2046.520995&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 290. [AT2026apcj](https://www.wis-tns.org/object/2026apcj) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 18/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 0.14675° (8.80′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:23:14Z · 57 days · 22.7 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.14675° · 8.80′ |
| Catalog description | faint, small in angular size, considerably extended north-south, suspected |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤0.25°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apcj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=64.6265384%20-49.0141426&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 291. [AT2026apqv](https://www.wis-tns.org/object/2026apqv) near Hole in a Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 18/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Hole in a Cluster as this object's host. The 0.24740° (14.84′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-28T06:13:38Z · 89 days · 22.89 F087 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.24740° · 14.84′ |
| Catalog description | NGC 6811 is an open cluster in the constellation of Cygnus, near the constellation of Lyra. It has an angular size half that of the full Moon and includes about 1000 stars of roughly similar magnitude. It has also been called "The Hole in the Cluster" or "Hole in a Cluster" because of its dark center. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤0.25°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apqv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=294.575825%2046.215122&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 292. [AT2026apqw](https://www.wis-tns.org/object/2026apqw) near Hole in a Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 18/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Hole in a Cluster as this object's host. The 0.09346° (5.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-28T06:08:04Z · 89 days · 24.71 F146 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.09346° · 5.61′ |
| Catalog description | NGC 6811 is an open cluster in the constellation of Cygnus, near the constellation of Lyra. It has an angular size half that of the full Moon and includes about 1000 stars of roughly similar magnitude. It has also been called "The Hole in the Cluster" or "Hole in a Cluster" because of its dark center. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤0.25°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apqw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=294.227829%2046.456839&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 293. [AT2026aprq](https://www.wis-tns.org/object/2026aprq) near Hole in a Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 18/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Hole in a Cluster as this object's host. The 0.07824° (4.69′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-18T09:46:38Z · 69 days · 25.35 F146 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.07824° · 4.69′ |
| Catalog description | NGC 6811 is an open cluster in the constellation of Cygnus, near the constellation of Lyra. It has an angular size half that of the full Moon and includes about 1000 stars of roughly similar magnitude. It has also been called "The Hole in the Cluster" or "Hole in a Cluster" because of its dark center. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤0.25°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aprq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=294.266575%2046.457553&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 294. [AT2026apzu](https://www.wis-tns.org/object/2026apzu) near NGC56

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 18/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC56 as this object's host. The 1.89817° (113.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T06:04:51Z · 50 days · 19.17 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC56** · `NGC56` |
| Catalog display name | NGC56 |
| Type / constellation | Nebula · Pisces |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.89817° · 113.89′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; discovery magnitude in watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apzu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=3.5319883%2010.5694604&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 295. [AT2026aihd](https://www.wis-tns.org/object/2026aihd) near NGC 157

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 157 as this object's host. The 0.28769° (17.26′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T10:41:59Z · 55 days · 19.99 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4452....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4452....1O/abstract) |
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
| Separation | 0.28769° · 17.26′ |
| Catalog description | Extended HIPASS source |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aihd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=8.9811902%20-8.4466936&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 296. [AT2026aorp](https://www.wis-tns.org/object/2026aorp) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.51973° (31.18′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-08T07:50:04Z · 48 days · 23.68 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.51973° · 31.18′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aorp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.587434%20-47.508268&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 297. [AT2026aovt](https://www.wis-tns.org/object/2026aovt) near NGC4754

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC4754 as this object's host. The 0.73529° (44.12′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-22T13:16:08Z · 34 days · 20.01 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC4754** · `NGC4754` |
| Catalog display name | NGC4754 |
| Type / constellation | Galaxy · Virgo |
| Catalog magnitude / angular size | 10.5 · 4.16′ × 1.95′ |
| Distance | — |
| Separation | 0.73529° · 44.12′ |
| Catalog description | NGC 4754 is a barred lenticular galaxy located about 53 million light-years away in the constellation of Virgo. NGC 4754 was discovered by astronomer William Herschel on March 15, 1784. It forms a non-interacting pair with the edge-on lenticular galaxy NGC 4762. NGC 4754 is a member of the Virgo Cluster. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aovt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=193.770857%2011.578296&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 298. [AT2026aoyh](https://www.wis-tns.org/object/2026aoyh) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.72328° (43.40′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T05:21:55Z · 50 days · 24.01 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.72328° · 43.40′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoyh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=57.980521%20-48.30334&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 299. [AT2026aozp](https://www.wis-tns.org/object/2026aozp) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.32172° (19.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T05:25:37Z · 51 days · 24.16 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.32172° · 19.30′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aozp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.7983143%20-47.6472443&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 300. [AT2026aozu](https://www.wis-tns.org/object/2026aozu) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.69444° (41.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-08T07:49:26Z · 48 days · 23.73 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.69444° · 41.67′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aozu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.0971524%20-49.2999853&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 301. [AT2026apar](https://www.wis-tns.org/object/2026apar) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.88625° (53.17′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-08T07:49:26Z · 48 days · 23.1 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.88625° · 53.17′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apar) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=57.0964968%20-49.7364052&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 302. [AT2026apcf](https://www.wis-tns.org/object/2026apcf) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.53217° (31.93′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:23:14Z · 57 days · 23.72 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.53217° · 31.93′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apcf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.6653567%20-47.4525605&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 303. [AT2026apcy](https://www.wis-tns.org/object/2026apcy) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.84462° (50.68′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-31T04:26:38Z · 56 days · 22.54 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.84462° · 50.68′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apcy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.6446546%20-48.6854418&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 304. [AT2026apde](https://www.wis-tns.org/object/2026apde) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.72847° (43.71′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T04:28:27Z · 51 days · 23.1 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.72847° · 43.71′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apde) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.0337701%20-48.0421889&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 305. [AT2026apdp](https://www.wis-tns.org/object/2026apdp) near NGC1398

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1398 as this object's host. The 0.97493° (58.50′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-11T05:39:57Z · 45 days · 23.77 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.97493° · 58.50′ |
| Catalog description | NGC 1398 is an isolated barred spiral galaxy exhibiting a double ring structure. It is located 65 million light years from the Earth, in the constellation of Fornax. The galaxy, with a diameter of approximately 292,000 light years, is bigger than the Milky Way. Over 100 billion stars are in the galaxy. The discovery credit for NGC 1398 is often given to Friedrich Winnecke of Karlsruhe, Germany, who observed it on 17 December 1868, while he was searching for comets. German astronomer Wilhelm Tempel had first observed it on 9 October 1861, but he did not publish his observation until 1882. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apdp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.7615906%20-26.8077875&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 306. [AT2026apdu](https://www.wis-tns.org/object/2026apdu) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 0.48696° (29.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T05:21:55Z · 50 days · 23.45 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.48696° · 29.22′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apdu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.4800235%20-47.6450196&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 307. [AT2026apuy](https://www.wis-tns.org/object/2026apuy) near IC677

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC677 as this object's host. The 0.52101° (31.26′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-03T12:48:52Z · 53 days · 19.69 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC677** · `IC677` |
| Catalog display name | IC677 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | 13.7 · 1.43′ × 0.6′ |
| Distance | — |
| Separation | 0.52101° · 31.26′ |
| Catalog description | faint, preceding (westward) / pretty (adv., before F. B. L, S) large, gradually brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apuy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=167.739428%2012.150159&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 308. [AT2026apvb](https://www.wis-tns.org/object/2026apvb) near IC 536

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 536 as this object's host. The 0.49555° (29.73′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-26T11:17:51Z · 61 days · 19.99 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.49555° · 29.73′ |
| Catalog description | IC 10 is an irregular galaxy in the constellation Cassiopeia. It was discovered by American astronomer Lewis Swift on 8 October 1887. In 1935 Nicholas Mayall became the first to suggest that the object is extragalactic. Edwin Hubble suspected it might belong to the Local Group of galaxies, but its status remained uncertain for decades. The radial velocity of IC 10 was measured in 1962, and it was found to be approaching the Milky Way at approximately 350 km/s, strengthening the evidence for its membership in the Local Group. Its membership in the group was finally confirmed in 1996 by direct measurements of its distance based on observations of Cepheids; most estimates place the galaxy 2–3 million light years from Earth, with some estimates ranging from 1.5–4.5 million light years. Despite its closeness, the galaxy is rather difficult to study because it lies near the plane of the Milky Way and is therefore  heavily obscured by interstellar matter. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 536 has the different designation IC 10 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apvb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=140.744072%2024.796378&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 309. [AT2026apve](https://www.wis-tns.org/object/2026apve) near IC 5374

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 5374 as this object's host. The 0.84639° (50.78′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-28T04:25:28Z · 59 days · 20 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.84639° · 50.78′ |
| Catalog description | NGC 5374 is a barred spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 4,612±19 km/s, which corresponds to a Hubble distance of 221.9 ± 15.6 Mly (68.02 ± 4.77 Mpc). Additionally, seven non-redshift measurements give a similar mean distance of 224.16 ± 13.31 Mly (68.729 ± 4.081 Mpc). It was discovered by German-British astronomer William Herschel on 12 May 1793. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 5374 has the different designation NGC5374 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apve) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=0.879189%205.088794&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 310. [AT2026apvk](https://www.wis-tns.org/object/2026apvk) near NGC3412

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3412 as this object's host. The 0.63171° (37.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-27T12:52:17Z · 60 days · 19.84 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3412** · `NGC3412` |
| Catalog display name | NGC3412 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | 10.5 · 3.96′ × 2.17′ |
| Distance | — |
| Separation | 0.63171° · 37.90′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apvk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=163.039069%2013.752804&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 311. [AT2026apwh](https://www.wis-tns.org/object/2026apwh) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 0.87676° (52.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:22:31Z · 57 days · 23.43 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.87676° · 52.61′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apwh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=57.339585%20-49.734071&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 312. [AT2026apzn](https://www.wis-tns.org/object/2026apzn) near IC607

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC607 as this object's host. The 0.59323° (35.59′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-15T14:45:47Z · 41 days · 21.3 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC607** · `IC607` |
| Catalog display name | IC607 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | 13.2 · 1.27′ × 0.96′ |
| Distance | — |
| Separation | 0.59323° · 35.59′ |
| Catalog description | most extremely faint, preceding (westward) / pretty (adv., before F. B. L, S) small in angular size, round, very difficult, a single star south preceding |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apzn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=155.8686177%2016.1700813&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 313. [AT2026aqae](https://www.wis-tns.org/object/2026aqae) near IC 234

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 234 as this object's host. The 0.94865° (56.92′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T08:40:55Z · 55 days · 20.82 w |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.94865° · 56.92′ |
| Catalog description | IC 1101 is a class S0 supergiant (cD) lenticular galaxy at the center of the Abell 2029 galaxy cluster. It has an isophotal diameter at about 123.65 to 169.61 kiloparsecs. It possesses a diffuse core which is the largest core of any galaxy known to date, and contains a supermassive black hole, one of the largest discovered. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 234 has the different designation IC 1101 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqae) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=38.7763399%20-0.5203801&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 314. [AT2026aqaf](https://www.wis-tns.org/object/2026aqaf) near Arp 147

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Arp 147 as this object's host. The 0.98118° (58.87′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T08:30:08Z · 55 days · 21.07 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Arp 147** · `IC 5319` |
| Catalog display name | Arp 147 |
| Type / constellation | Galaxy · Peg |
| Catalog magnitude / angular size | — · 0.73′ × 0.64′ |
| Distance | 430 ly |
| Separation | 0.98118° · 58.87′ |
| Catalog description | Arp 147 is an interacting pair of ring galaxies. It lies 430 million to 440 million light years away in the constellation Cetus and does not appear to be part of any significant galaxy group. The system was originally discovered in 1893 by Stephane Javelle and is listed in the Atlas of Peculiar Galaxies. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqaf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=352.0670603%2013.4867397&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 315. [AT2026aqgq](https://www.wis-tns.org/object/2026aqgq) near IC1696

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 15/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1696 as this object's host. The 0.64433° (38.66′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-02T08:53:17Z · 54 days · 21.22 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1696** · `IC1696` |
| Catalog display name | IC1696 |
| Type / constellation | Galaxy · Cetus |
| Catalog magnitude / angular size | 13.6 · 0.83′ × 0.75′ |
| Distance | 72,050 kpc |
| Separation | 0.64433° · 38.66′ |
| Catalog description | extremely, excessively faint, extremely, excessively small in angular size, 530 north preceding |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqgq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=20.4264093%20-1.9107233&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 316. [AT2026ahnp](https://www.wis-tns.org/object/2026ahnp) near Sharpless 122 (SH2-122)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 10/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Sharpless 122 (SH2-122) as this object's host. The 1.14206° (68.52′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-29T21:24:40Z · 58 days · 18.54 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4363....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4363....1O/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Sharpless 122 (SH2-122)** · `SH2-122` |
| Catalog display name | Sharpless 122 (SH2-122) |
| Type / constellation | HII · Pegasus |
| Catalog magnitude / angular size | — · 40′ × 40′ |
| Distance | — |
| Separation | 1.14206° · 68.52′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; discovery magnitude in watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026ahnp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=348.1295893%2014.583413&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 317. [AT2026ahum](https://www.wis-tns.org/object/2026ahum) near NGC 2207 / IC 2163

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 2207 / IC 2163 as this object's host. The 1.36723° (82.03′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-28T17:21:07Z · 59 days · 21.42 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4402....1X](https://ui.adsabs.harvard.edu/abs/2026TNSTR4402....1X/abstract) |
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
| Separation | 1.36723° · 82.03′ |
| Catalog description | NGC 2207 and IC 2163 are a pair of colliding spiral galaxies about 80 million light-years away in the constellation Canis Major. NGC 2207 was discovered by British astronomer John Herschel on 24 January 1835, while IC 2163 was discovered by Herbert Howe on 11 February 1898. The pair together carry the nickname the Cosmic Owl. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ahum) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=33.9675485%203.8797345&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 318. [AT2026ainu](https://www.wis-tns.org/object/2026ainu) near NGC1637

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1637 as this object's host. The 1.60137° (96.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-02T15:16:16Z · 54 days · 19.94 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4493....1O](https://ui.adsabs.harvard.edu/abs/2026TNSTR4493....1O/abstract) |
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
| Separation | 1.60137° · 96.08′ |
| Catalog description | NGC 1637 is an isolated, non-interacting intermediate spiral galaxy in the constellation Eridanus, about a degree to the WNW of the star Mu Eridani. It was discovered by German-British astronomer William Herschel on 1 February 1786. It is located at a distance of about 9.77 ± 1.82 Mpc (31.9 ± 5.9 Mly) from the Milky Way. The galaxy is inclined at an angle of 31.1° to the line of sight from the Earth and the long axis is oriented along a position angle of 16.3°. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ainu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=68.7867676%20-2.5860735&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 319. [AT2026ajbe](https://www.wis-tns.org/object/2026ajbe) near IC 180

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 180 as this object's host. The 1.55682° (93.41′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-31T20:45:36Z · 56 days · 21.27 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4558....1X](https://ui.adsabs.harvard.edu/abs/2026TNSTR4558....1X/abstract) |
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
| Separation | 1.55682° · 93.41′ |
| Catalog description | NGC 664 is a spiral galaxy in the constellation of Pisces. Its velocity with respect to the cosmic microwave background is 5137 ± 21 km/s, which corresponds to a Hubble distance of 247.1 ± 17.3 Mly (75.77 ± 5.31 Mpc). In addition, six non redshift measurements give a closer distance of 218.91 ± 3.66 Mly (67.117 ± 1.123 Mpc). It was discovered by British astronomer John Herschel on 24 September 1830. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 180 has the different designation NGC664 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ajbe) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=29.6887026%2022.074469&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 320. [AT2026aooz](https://www.wis-tns.org/object/2026aooz) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.29069° (77.44′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T05:21:49Z · 44 days · 23.53 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.29069° · 77.44′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aooz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.2411363%20-48.8711634&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 321. [AT2026aopd](https://www.wis-tns.org/object/2026aopd) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.53989° (92.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:23:28Z · 57 days · 22.77 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.53989° · 92.39′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aopd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.4889726%20-48.3712543&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 322. [AT2026aopl](https://www.wis-tns.org/object/2026aopl) near IC 1419

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1419 as this object's host. The 1.63184° (97.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T00:32:03Z · 57 days · 22.63 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 1.63184° · 97.91′ |
| Catalog description | NGC 1198 is an elliptical galaxy in the constellation of Perseus. Its velocity with respect to the cosmic microwave background is 1419 ± 14 km/s, which corresponds to a Hubble distance of 20.92 ± 1.48 Mpc. It was discovered by French astronomer Édouard Stephan on 6 December 1880. This galaxy was also observed by the American astronomer Lewis Swift on 27 October 1888, and was later added to the Index Catalogue as IC 282. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1419 has the different designation NGC 1198 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aopl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=332.2410861%20-9.2230981&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 323. [AT2026aopn](https://www.wis-tns.org/object/2026aopn) near NGC7585

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7585 as this object's host. The 1.31006° (78.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T01:54:33Z · 57 days · 21.89 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.31006° · 78.60′ |
| Catalog description | NGC 7585 is a lenticular galaxy with a peculiar shape resulting from an interaction between two galaxies. It is located 145 million light years away in the constellation Aquarius which, given its apparent dimensions, means that NGC 7585 is about 100,000 light years across. It was discovered by William Herschel on September 20, 1784. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aopn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=349.4448171%20-5.9590292&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 324. [AT2026aoqe](https://www.wis-tns.org/object/2026aoqe) near NGC3640

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC3640 as this object's host. The 1.64538° (98.72′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-19T22:46:33Z · 37 days · 21.65 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC3640** · `NGC3640` |
| Catalog display name | NGC3640 |
| Type / constellation | Galaxy · Leo |
| Catalog magnitude / angular size | 10.4 · 4.33′ × 3.81′ |
| Distance | — |
| Separation | 1.64538° · 98.72′ |
| Catalog description | NGC 3640 is an elliptical galaxy located in the constellation Leo. It is located at a distance of circa 75 million light years from Earth, which, given its apparent dimensions, means that NGC 3640 is about 90,000 light years across. It was discovered by William Herschel on February 23, 1784. It is a member of the NGC 3640 Group of galaxies, which is a member of the Leo II Groups, a series of galaxies and galaxy clusters strung out from the right edge of the Virgo Supercluster. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoqe) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=168.770542%202.564242&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 325. [AT2026aoso](https://www.wis-tns.org/object/2026aoso) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.81072° (108.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-29T12:54:17Z · 58 days · 27.65 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.81072° · 108.64′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoso) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=262.998567%2073.148389&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 326. [AT2026aotm](https://www.wis-tns.org/object/2026aotm) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.82690° (109.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T06:23:41Z · 50 days · 26.32 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.82690° · 109.61′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aotm) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.386737%2072.892356&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 327. [AT2026aoto](https://www.wis-tns.org/object/2026aoto) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.85120° (111.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T07:28:29Z · 50 days · 27.27 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.85120° · 111.07′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoto) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.131296%2073.161711&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 328. [AT2026aotr](https://www.wis-tns.org/object/2026aotr) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.80614° (108.37′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T06:41:45Z · 50 days · 27.14 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.80614° · 108.37′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aotr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=262.985183%2073.145875&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 329. [AT2026aous](https://www.wis-tns.org/object/2026aous) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.25874° (75.52′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T05:30:31Z · 50 days · 23.24 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.25874° · 75.52′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aous) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=60.2650349%20-48.1783392&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 330. [AT2026aovd](https://www.wis-tns.org/object/2026aovd) near NGC578

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC578 as this object's host. The 1.59802° (95.88′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-29T11:45:16Z · 58 days · 20.34 L |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC578** · `NGC578` |
| Catalog display name | NGC578 |
| Type / constellation | Galaxy · Cetus |
| Catalog magnitude / angular size | 11.1 · 4.82′ × 2.92′ |
| Distance | 18,250 kpc |
| Separation | 1.59802° · 95.88′ |
| Catalog description | NGC 578 is a spiral galaxy in the constellation Cetus. The galaxy lies about 60 million light years away from Earth, which means, given its apparent dimensions, that NGC 578 is approximately 110,000 light years across. It was discovered by John Herschel on November 11, 1835. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aovd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=21.054589%20-23.356926&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 331. [AT2026aovo](https://www.wis-tns.org/object/2026aovo) near IC2035

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2035 as this object's host. The 1.01940° (61.16′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-08T08:11:48Z · 48 days · 23.66 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.01940° · 61.16′ |
| Catalog description | faint, very small in angular size, round |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aovo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.7254538%20-46.468454&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 332. [AT2026aoxl](https://www.wis-tns.org/object/2026aoxl) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.38151° (82.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T07:08:21Z · 57 days · 22.1 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.38151° · 82.89′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoxl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=60.344167%20-47.187204&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 333. [AT2026aoye](https://www.wis-tns.org/object/2026aoye) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 1.74905° (104.94′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:15:01Z · 57 days · 22.04 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.74905° · 104.94′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoye) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.83814%20-29.446605&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 334. [AT2026aoyi](https://www.wis-tns.org/object/2026aoyi) near IC2035

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2035 as this object's host. The 1.12898° (67.74′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-08T07:50:04Z · 48 days · 24.13 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.12898° · 67.74′ |
| Catalog description | faint, very small in angular size, round |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoyi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=62.546433%20-46.628159&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 335. [AT2026aoyj](https://www.wis-tns.org/object/2026aoyj) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.76123° (105.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T05:45:39Z · 47 days · 23.18 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.76123° · 105.67′ |
| Catalog description | NGC 1425, also known as IC 1988, is a spiral galaxy around 71 million light-years away in the constellation Fornax. It was discovered by William Herschel on Oct 9, 1790, and it belongs to the Fornax cluster. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoyj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.751025%20-29.080184&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 336. [AT2026aoym](https://www.wis-tns.org/object/2026aoym) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 1.81287° (108.77′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T06:49:00Z · 44 days · 23.54 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.81287° · 108.77′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoym) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.400162%20-29.658387&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 337. [AT2026aoyn](https://www.wis-tns.org/object/2026aoyn) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 1.46050° (87.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-14T06:24:54Z · 42 days · 22.95 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.46050° · 87.63′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoyn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.517823%20-29.657555&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 338. [AT2026aozs](https://www.wis-tns.org/object/2026aozs) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.20606° (72.36′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-08T08:16:57Z · 48 days · 23.63 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.20606° · 72.36′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aozs) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=57.703094%20-50.0323473&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 339. [AT2026apas](https://www.wis-tns.org/object/2026apas) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 1.45907° (87.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T07:48:51Z · 47 days · 23.41 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.45907° · 87.54′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apas) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.3273675%20-29.6249&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 340. [AT2026apat](https://www.wis-tns.org/object/2026apat) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.93685° (116.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T05:21:55Z · 50 days · 23.96 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.93685° · 116.21′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apat) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.3116325%20-49.7630865&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 341. [AT2026apau](https://www.wis-tns.org/object/2026apau) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.32940° (79.76′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T02:37:40Z · 51 days · 23.08 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.32940° · 79.76′ |
| Catalog description | NGC 1425, also known as IC 1988, is a spiral galaxy around 71 million light-years away in the constellation Fornax. It was discovered by William Herschel on Oct 9, 1790, and it belongs to the Fornax cluster. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apau) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.1388402%20-29.3721177&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 342. [AT2026apbd](https://www.wis-tns.org/object/2026apbd) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.15152° (69.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-11T05:47:38Z · 45 days · 23.94 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.15152° · 69.09′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apbd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.788596%20-49.451084&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 343. [AT2026apbq](https://www.wis-tns.org/object/2026apbq) near NGC1398

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1398 as this object's host. The 1.55091° (93.05′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:15:38Z · 57 days · 23.06 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.55091° · 93.05′ |
| Catalog description | NGC 1398 is an isolated barred spiral galaxy exhibiting a double ring structure. It is located 65 million light years from the Earth, in the constellation of Fornax. The galaxy, with a diameter of approximately 292,000 light years, is bigger than the Milky Way. Over 100 billion stars are in the galaxy. The discovery credit for NGC 1398 is often given to Friedrich Winnecke of Karlsruhe, Germany, who observed it on 17 December 1868, while he was searching for comets. German astronomer Wilhelm Tempel had first observed it on 9 October 1861, but he did not publish his observation until 1882. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apbq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.468526%20-27.417614&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 344. [AT2026apbr](https://www.wis-tns.org/object/2026apbr) near NGC1398

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1398 as this object's host. The 1.35867° (81.52′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:16:19Z · 57 days · 22.75 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.35867° · 81.52′ |
| Catalog description | NGC 1398 is an isolated barred spiral galaxy exhibiting a double ring structure. It is located 65 million light years from the Earth, in the constellation of Fornax. The galaxy, with a diameter of approximately 292,000 light years, is bigger than the Milky Way. Over 100 billion stars are in the galaxy. The discovery credit for NGC 1398 is often given to Friedrich Winnecke of Karlsruhe, Germany, who observed it on 17 December 1868, while he was searching for comets. German astronomer Wilhelm Tempel had first observed it on 9 October 1861, but he did not publish his observation until 1882. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apbr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.183522%20-27.610724&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 345. [AT2026apbs](https://www.wis-tns.org/object/2026apbs) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.61786° (97.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:15:38Z · 57 days · 22.6 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.61786° · 97.07′ |
| Catalog description | NGC 1425, also known as IC 1988, is a spiral galaxy around 71 million light-years away in the constellation Fornax. It was discovered by William Herschel on Oct 9, 1790, and it belongs to the Fornax cluster. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apbs) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.781549%20-29.377634&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 346. [AT2026apca](https://www.wis-tns.org/object/2026apca) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.81948° (109.17′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-31T04:29:26Z · 56 days · 22.58 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.81948° · 109.17′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apca) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.7282706%20-49.6999634&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 347. [AT2026apce](https://www.wis-tns.org/object/2026apce) near NGC1340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1340 as this object's host. The 1.80738° (108.44′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T02:37:40Z · 51 days · 23.32 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.80738° · 108.44′ |
| Catalog description | NGC 1340 is an elliptical galaxy located in the constellation Fornax. Its speed relative to the cosmic microwave background is 1,126 ± 17 km/s, which corresponds to a Hubble Distance of 16.6 ± 1.2 Mpc. It was discovered by the German-British astronomer William Herschel in 1790, but it was added to the New General Catalog under the designation NGC 1344 later. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apce) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=51.760174%20-29.2819502&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 348. [AT2026apcg](https://www.wis-tns.org/object/2026apcg) near NGC7606

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7606 as this object's host. The 1.83886° (110.33′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T00:57:17Z · 57 days · 22.16 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7606** · `NGC7606` |
| Catalog display name | NGC7606 |
| Type / constellation | Galaxy · Aquarius |
| Catalog magnitude / angular size | 11 · 5.26′ × 4.47′ |
| Distance | — |
| Separation | 1.83886° · 110.33′ |
| Catalog description | NGC 7606 is a spiral galaxy located in the constellation Aquarius. It is located at a distance of about 100 million light years from Earth, which, given its apparent dimensions, means that NGC 7606 is about 200,000 light years across. It was discovered by William Herschel on September 28, 1785. The galaxy is included in the Herschel 400 Catalogue. It lies 45 arcminutes northeast from psi2 Aquarii. It can be seen with a 4 inch telescope but its visibility is greatly affected by light pollution. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apcg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=351.5958062%20-8.8188114&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 349. [AT2026apch](https://www.wis-tns.org/object/2026apch) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.98715° (119.23′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:25:48Z · 57 days · 22.24 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.98715° · 119.23′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apch) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=60.3917437%20-49.5337554&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 350. [AT2026apci](https://www.wis-tns.org/object/2026apci) near IC2035

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2035 as this object's host. The 1.02180° (61.31′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:23:14Z · 57 days · 23.12 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.02180° · 61.31′ |
| Catalog description | faint, very small in angular size, round |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apci) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=62.3644561%20-46.5364561&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 351. [AT2026apcl](https://www.wis-tns.org/object/2026apcl) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.73977° (104.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:15:01Z · 57 days · 22.9 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.73977° · 104.39′ |
| Catalog description | NGC 1425, also known as IC 1988, is a spiral galaxy around 71 million light-years away in the constellation Fornax. It was discovered by William Herschel on Oct 9, 1790, and it belongs to the Fornax cluster. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apcl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.7762206%20-28.2887816&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 352. [AT2026apcu](https://www.wis-tns.org/object/2026apcu) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.11774° (67.06′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:23:14Z · 57 days · 23.24 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.11774° · 67.06′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apcu) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=61.1966303%20-46.9611319&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 353. [AT2026apcx](https://www.wis-tns.org/object/2026apcx) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.18756° (71.25′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:25:48Z · 57 days · 22.32 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.18756° · 71.25′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apcx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.8480898%20-48.2814925&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 354. [AT2026apdb](https://www.wis-tns.org/object/2026apdb) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.73045° (103.83′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T05:21:55Z · 50 days · 23.49 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.73045° · 103.83′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apdb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.8742494%20-50.2452434&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 355. [AT2026apdi](https://www.wis-tns.org/object/2026apdi) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.63618° (98.17′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:15:20Z · 57 days · 22.94 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.63618° · 98.17′ |
| Catalog description | NGC 1425, also known as IC 1988, is a spiral galaxy around 71 million light-years away in the constellation Fornax. It was discovered by William Herschel on Oct 9, 1790, and it belongs to the Fornax cluster. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apdi) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.685332%20-29.6313254&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 356. [AT2026apdn](https://www.wis-tns.org/object/2026apdn) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.45493° (87.30′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:22:51Z · 57 days · 23.37 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.45493° · 87.30′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apdn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.3730509%20-49.3456656&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 357. [AT2026apdo](https://www.wis-tns.org/object/2026apdo) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.64232° (98.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-31T04:25:58Z · 56 days · 23.37 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.64232° · 98.54′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apdo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=59.7903192%20-48.4678903&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 358. [AT2026apdq](https://www.wis-tns.org/object/2026apdq) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.46525° (87.91′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:23:33Z · 57 days · 23.16 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.46525° · 87.91′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apdq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=62.0637754%20-49.3620788&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 359. [AT2026apdt](https://www.wis-tns.org/object/2026apdt) near NGC1398

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1398 as this object's host. The 1.18002° (70.80′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:15:20Z · 57 days · 22.52 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.18002° · 70.80′ |
| Catalog description | NGC 1398 is an isolated barred spiral galaxy exhibiting a double ring structure. It is located 65 million light years from the Earth, in the constellation of Fornax. The galaxy, with a diameter of approximately 292,000 light years, is bigger than the Milky Way. Over 100 billion stars are in the galaxy. The discovery credit for NGC 1398 is often given to Friedrich Winnecke of Karlsruhe, Germany, who observed it on 17 December 1868, while he was searching for comets. German astronomer Wilhelm Tempel had first observed it on 9 October 1861, but he did not publish his observation until 1882. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apdt) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=54.5625132%20-27.5098191&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 360. [AT2026apdw](https://www.wis-tns.org/object/2026apdw) near NGC7606

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7606 as this object's host. The 1.37215° (82.33′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T00:57:17Z · 57 days · 22.12 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7606** · `NGC7606` |
| Catalog display name | NGC7606 |
| Type / constellation | Galaxy · Aquarius |
| Catalog magnitude / angular size | 11 · 5.26′ × 4.47′ |
| Distance | — |
| Separation | 1.37215° · 82.33′ |
| Catalog description | NGC 7606 is a spiral galaxy located in the constellation Aquarius. It is located at a distance of about 100 million light years from Earth, which, given its apparent dimensions, means that NGC 7606 is about 200,000 light years across. It was discovered by William Herschel on September 28, 1785. The galaxy is included in the Herschel 400 Catalogue. It lies 45 arcminutes northeast from psi2 Aquarii. It can be seen with a 4 inch telescope but its visibility is greatly affected by light pollution. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apdw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=351.0679082%20-8.9631285&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 361. [AT2026apfa](https://www.wis-tns.org/object/2026apfa) near IC 1507

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1507 as this object's host. The 1.72588° (103.55′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T01:12:08Z · 57 days · 22.5 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.72588° · 103.55′ |
| Catalog description | IC 1613 is an irregular dwarf galaxy located on the outskirts of the Local group around 730 kiloparsecs from Earth in the constellation of Cetus near the star 26 Ceti. It has a low mass with its mass only being around 10^8 solar masses. It has played an important role in the calibration of the Cepheid variable period-luminosity relation for estimating distances. Other than the Magellanic Clouds, it is one of the few Local Group dwarf irregular galaxy where RR Lyrae-type variables have been observed; this factor, along with an unusually low abundance of interstellar dust both within IC 1613 and along the line of sight enable especially accurate distance estimates. IC 1613 was discovered in 1906 by Max Wolf, and is approaching Earth at 234 km/s. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1507 has the different designation IC 1613 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apfa) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=356.5059207%20-0.0331075&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 362. [AT2026apga](https://www.wis-tns.org/object/2026apga) near NGC1527

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1527 as this object's host. The 1.77940° (106.76′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T05:24:57Z · 51 days · 24.2 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.77940° · 106.76′ |
| Catalog description | NGC 1527 is a lenticular galaxy in the constellation of Horologium. Its velocity with respect to the cosmic microwave background is 1,178±17 km/s, which corresponds to a Hubble distance of 56.7 ± 4.1 Mly (17.37 ± 1.27 Mpc). Additionally, 10 non-redshift measurements give a mean distance of 55.87 ± 3.62 Mly (17.130 ± 1.111 Mpc). It was discovered by Scottish astronomer James Dunlop on 28 September 1826. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apga) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=60.881495%20-49.484312&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 363. [AT2026appp](https://www.wis-tns.org/object/2026appp) near IC5152

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5152 as this object's host. The 1.81556° (108.93′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-30T11:53:51Z · 87 days · 20.24 L |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.81556° · 108.93′ |
| Catalog description | IC 5152 is an irregular galaxy 5.8 million light-years from Earth in the constellation Indus. It was discovered by DeLisle Stewart in 1908. It is an open question as to whether it is an outlying member of the Local Group. It is one of the easiest galaxies to resolve into stars, but there is a bright foreground star right in front of it that makes deep observations difficult. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026appp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=333.365069%20-50.649478&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 364. [AT2026apqk](https://www.wis-tns.org/object/2026apqk) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.72177° (103.31′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-29T13:21:31Z · 58 days · 27.34 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.72177° · 103.31′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apqk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=262.820629%2073.046219&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 365. [AT2026apqo](https://www.wis-tns.org/object/2026apqo) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.81410° (108.85′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-07T15:11:40Z · 49 days · 27.32 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.81410° · 108.85′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apqo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.3873%2072.843069&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 366. [AT2026apqq](https://www.wis-tns.org/object/2026apqq) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.80049° (108.03′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T06:17:54Z · 50 days · 27.03 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.80049° · 108.03′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apqq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.285571%2072.900025&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 367. [AT2026apty](https://www.wis-tns.org/object/2026apty) near IC2000

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2000 as this object's host. The 1.02616° (61.57′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-29T02:45:30Z · 88 days · 24.95 F062 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.02616° · 61.57′ |
| Catalog description | considerably bright, large, extremely, excessively extended 80deg , very much / magnitude brighter middle, or in the middle |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apty) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.837717%20-48.909725&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 368. [AT2026apvh](https://www.wis-tns.org/object/2026apvh) near IC 189

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 189 as this object's host. The 1.89416° (113.65′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T07:13:18Z · 51 days · 20.61 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 189** · `IC 189` |
| Catalog display name | NGC 2685 |
| Type / constellation | Galaxy · Ari |
| Catalog magnitude / angular size | — · 0.78′ × 0.67′ |
| Distance | — |
| Separation | 1.89416° · 113.65′ |
| Catalog description | NGC 2685 is a lenticular and polar ring Seyfert Type 2 galaxy in the constellation Ursa Major. Its velocity with respect to the cosmic microwave background is 1003 ± 9 km/s, which corresponds to a Hubble distance of 48.2 ± 3.4 Mly (14.79 ± 1.05 Mpc). Additionally, eight non-redshift measurements give a distance of 42.56 ± 3.01 Mly (13.050 ± 0.924 Mpc). It was discovered by German astronomer Wilhelm Tempel on 18 August 1882. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 189 has the different designation NGC 2685 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apvh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=32.536282%2023.607821&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 369. [AT2026apvs](https://www.wis-tns.org/object/2026apvs) near IC 5126

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 5126 as this object's host. The 1.93913° (116.35′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-09-29T03:24:03Z · 88 days · 20.34 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC 5126** · `IC 5126` |
| Catalog display name | NGC 5135 |
| Type / constellation | Galaxy · Aqr |
| Catalog magnitude / angular size | — · 0.37′ × 0.32′ |
| Distance | 194 ly |
| Separation | 1.93913° · 116.35′ |
| Catalog description | NGC 5135 is a barred spiral galaxy located in the constellation Hydra. It is located at a distance of about 200 million light years from Earth. It was discovered by John Herschel on May 8, 1834. It is a Seyfert galaxy. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 5126 has the different designation NGC 5135 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apvs) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=323.467527%20-5.315725&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 370. [AT2026apwq](https://www.wis-tns.org/object/2026apwq) near NGC1425

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC1425 as this object's host. The 1.87747° (112.65′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T05:46:16Z · 47 days · 23.68 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.87747° · 112.65′ |
| Catalog description | NGC 1425, also known as IC 1988, is a spiral galaxy around 71 million light-years away in the constellation Fornax. It was discovered by William Herschel on Oct 9, 1790, and it belongs to the Fornax cluster. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apwq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.781128%20-28.816644&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 371. [AT2026apyd](https://www.wis-tns.org/object/2026apyd) near NGC7727

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7727 as this object's host. The 1.00173° (60.10′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-01T06:08:19Z · 86 days · 20.01 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7727** · `NGC7727` |
| Catalog display name | NGC7727 |
| Type / constellation | Galaxy · Aquarius |
| Catalog magnitude / angular size | 10.6 · 3.61′ × 2.75′ |
| Distance | — |
| Separation | 1.00173° · 60.10′ |
| Catalog description | NGC 7727 is a peculiar galaxy in the constellation Aquarius. It harbors two galactic nuclei, each containing a supermassive black hole, separated 1,600 light years apart. It was discovered by German-British astronomer William Herschel on 27 November 1785. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apyd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=354.1886473%20-11.4456781&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 372. [AT2026apzv](https://www.wis-tns.org/object/2026apzv) near Caldwell 44 (C44)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Caldwell 44 (C44) as this object's host. The 1.55013° (93.01′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T08:25:28Z · 55 days · 21.47 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Caldwell 44 (C44)** · `C44` |
| Catalog display name | Caldwell 44 (C44) |
| Type / constellation | Galaxy · Pegasus |
| Catalog magnitude / angular size | 11 · 4′ × 3′ |
| Distance | — |
| Separation | 1.55013° · 93.01′ |
| Catalog description | NGC 7479 is a barred spiral galaxy about 105 million light-years away in the constellation Pegasus. William Herschel discovered it in 1784. NGC 7479 is also recognized as a Seyfert galaxy and a LINER undergoing starburst activity not only on the nucleus and the outer arms, but also across the bar of the galaxy, where most of the stars were formed in the last 100 million years. Polarization studies of this galaxy indicate that it recently underwent a minor merger and that it is unique in the radio continuum, with arms opening in a direction opposite to the optical arms. This feature, along with the asymmetrical arms of the galaxy and the intense star formation activity are attributed to a merger with a smaller galaxy. This galaxy is similar in both size and morphology to the barred spiral NGC 1300. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apzv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=345.7758139%2010.7821749&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 373. [AT2026aqaa](https://www.wis-tns.org/object/2026aqaa) near IC1508

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1508 as this object's host. The 1.27239° (76.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T08:38:34Z · 55 days · 21.35 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1508** · `IC1508` |
| Catalog display name | IC1508 |
| Type / constellation | Galaxy · Pegasus |
| Catalog magnitude / angular size | 13.4 · 0.76′ × 0.37′ |
| Distance | — |
| Separation | 1.27239° · 76.34′ |
| Catalog description | faint, preceding (westward) / pretty (adv., before F. B. L, S) large, extended north-south |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqaa) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=357.4760652%2012.4784631&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 374. [AT2026aqgk](https://www.wis-tns.org/object/2026aqgk) near IC 1568

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1568 as this object's host. The 1.54965° (92.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-02T07:54:52Z · 54 days · 21.75 w |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.54965° · 92.98′ |
| Catalog description | NGC 4378 is a spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 2,903±24 km/s, which corresponds to a Hubble distance of 139.7 ± 9.8 Mly (42.82 ± 3.02 Mpc). Also, six non-redshift measurements give a similar distance of 136.50 ± 16.23 Mly (41.850 ± 4.975 Mpc). It was discovered by German-British astronomer William Herschel on 2 February 1786. It is a member of the Virgo Cluster, listed as VCC 785. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1568 has the different designation NGC4378 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqgk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=11.320851%206.0519408&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 375. [AT2026aqgn](https://www.wis-tns.org/object/2026aqgn) near NGC 615

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC 615 as this object's host. The 1.39983° (83.99′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-02T08:56:05Z · 54 days · 21.44 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC 615** · `NGC 615` |
| Catalog display name | NGC 615 |
| Type / constellation | Galaxy · Cet |
| Catalog magnitude / angular size | 11.66 · 3.18′ × 1.16′ |
| Distance | — |
| Separation | 1.39983° · 83.99′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqgn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=24.1144455%20-5.9820089&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 376. [AT2026aqgo](https://www.wis-tns.org/object/2026aqgo) near IC 1568

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1568 as this object's host. The 1.50928° (90.56′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-02T07:54:52Z · 54 days · 21.37 w |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.50928° · 90.56′ |
| Catalog description | NGC 4378 is a spiral galaxy in the constellation of Virgo. Its velocity with respect to the cosmic microwave background is 2,903±24 km/s, which corresponds to a Hubble distance of 139.7 ± 9.8 Mly (42.82 ± 3.02 Mpc). Also, six non-redshift measurements give a similar distance of 136.50 ± 16.23 Mly (41.850 ± 4.975 Mpc). It was discovered by German-British astronomer William Herschel on 2 February 1786. It is a member of the Virgo Cluster, listed as VCC 785. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 1568 has the different designation NGC4378 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqgo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=11.2893819%206.0782781&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 377. [AT2026aqhl](https://www.wis-tns.org/object/2026aqhl) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.93974° (116.38′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-03T22:10:03Z · 84 days · 25.16 F129 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.93974° · 116.38′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqhl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.717604%2072.961906&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 378. [AT2026aqho](https://www.wis-tns.org/object/2026aqho) near NGC6340

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 8/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC6340 as this object's host. The 1.98491° (119.09′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-01T09:55:28Z · 86 days · 26.67 F158 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.98491° · 119.09′ |
| Catalog description | NGC 6340 is an unbarred spiral galaxy in the northern constellation of Draco. It was discovered by German-British astronomer William Herschel on June 6, 1788. The galaxy is located approximately 55 million light-years (17 Mpc) away, and is receding with a heliocentric radial velocity of 1,217 km/s. It is the largest member of a triplet of galaxies known as the NGC 6340 group. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqho) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=263.771967%2073.058614&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 379. [AT2026ahro](https://www.wis-tns.org/object/2026ahro) near IC1800

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1800 as this object's host. The 0.47928° (28.76′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-29T19:33:36Z · 58 days · 20.12 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | [2026TNSTR4393....1X](https://ui.adsabs.harvard.edu/abs/2026TNSTR4393....1X/abstract) |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC1800** · `IC1800` |
| Catalog display name | IC1800 |
| Type / constellation | Nebula · Triangulum |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.47928° · 28.76′ |
| Catalog description | extremely, excessively faint, small in angular size; extremely, excessively small in angular size Cl? |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ahro) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=36.800835%2031.0212588&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 380. [AT2026aixd](https://www.wis-tns.org/object/2026aixd) near NGC7826

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7826 as this object's host. The 0.88565° (53.14′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T09:57:26Z · 51 days · 20 L |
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
| Subject | **NGC7826** · `NGC7826` |
| Catalog display name | NGC7826 |
| Type / constellation | Nebula · Cetus |
| Catalog magnitude / angular size | — · 12′ × 12′ |
| Distance | — |
| Separation | 0.88565° · 53.14′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aixd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=0.4635406%20-21.0490467&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 381. [AT2026aoox](https://www.wis-tns.org/object/2026aoox) near Hole in a Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Hole in a Cluster as this object's host. The 0.30140° (18.08′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-31T20:54:40Z · 56 days · 25.03 F146 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.30140° · 18.08′ |
| Catalog description | NGC 6811 is an open cluster in the constellation of Cygnus, near the constellation of Lyra. It has an angular size half that of the full Moon and includes about 1000 stars of roughly similar magnitude. It has also been called "The Hole in the Cluster" or "Hole in a Cluster" because of its dark center. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoox) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=294.131748%2046.660708&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 382. [AT2026aooy](https://www.wis-tns.org/object/2026aooy) near Hole in a Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Hole in a Cluster as this object's host. The 0.35281° (21.17′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-27T05:44:36Z · 60 days · 26.27 F146 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.35281° · 21.17′ |
| Catalog description | NGC 6811 is an open cluster in the constellation of Cygnus, near the constellation of Lyra. It has an angular size half that of the full Moon and includes about 1000 stars of roughly similar magnitude. It has also been called "The Hole in the Cluster" or "Hole in a Cluster" because of its dark center. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aooy) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=294.81029%2046.49234&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 383. [AT2026aour](https://www.wis-tns.org/object/2026aour) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 0.96169° (57.70′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T05:25:37Z · 51 days · 23.62 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.96169° · 57.70′ |
| Catalog description | faint, small in angular size, considerably extended north-south, suspected |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aour) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=63.0316177%20-48.6953284&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 384. [AT2026apaq](https://www.wis-tns.org/object/2026apaq) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 0.65843° (39.51′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T04:49:08Z · 50 days · 23.03 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.65843° · 39.51′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apaq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.968856%20-5.8321511&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 385. [AT2026apcb](https://www.wis-tns.org/object/2026apcb) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 0.83310° (49.99′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T07:11:26Z · 57 days · 23.16 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.83310° · 49.99′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apcb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.7015727%20-26.5076879&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 386. [AT2026apcp](https://www.wis-tns.org/object/2026apcp) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 0.92321° (55.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T04:49:45Z · 50 days · 23.75 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.92321° · 55.39′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apcp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.0883%20-6.382734&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 387. [AT2026apcw](https://www.wis-tns.org/object/2026apcw) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 0.90384° (54.23′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T05:25:37Z · 51 days · 23.42 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.90384° · 54.23′ |
| Catalog description | faint, small in angular size, considerably extended north-south, suspected |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apcw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=63.7746594%20-48.1386537&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 388. [AT2026apdd](https://www.wis-tns.org/object/2026apdd) near IC2069

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2069 as this object's host. The 0.64454° (38.67′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T06:43:05Z · 51 days · 23.6 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.64454° · 38.67′ |
| Catalog description | most extremely faint, small in angular size, round, suspected |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apdd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=65.6622861%20-47.8703122&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 389. [AT2026apey](https://www.wis-tns.org/object/2026apey) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 0.92568° (55.54′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:13:47Z · 57 days · 21.51 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.92568° · 55.54′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apey) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=36.2645638%20-5.830195&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 390. [AT2026aprz](https://www.wis-tns.org/object/2026aprz) near Hole in a Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Hole in a Cluster as this object's host. The 0.26009° (15.61′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-23T22:15:19Z · 64 days · 25.63 F106 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.26009° · 15.61′ |
| Catalog description | NGC 6811 is an open cluster in the constellation of Cygnus, near the constellation of Lyra. It has an angular size half that of the full Moon and includes about 1000 stars of roughly similar magnitude. It has also been called "The Hole in the Cluster" or "Hole in a Cluster" because of its dark center. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aprz) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=293.944571%2046.372417&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 391. [AT2026apsa](https://www.wis-tns.org/object/2026apsa) near Hole in a Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Hole in a Cluster as this object's host. The 0.31489° (18.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-11T21:51:01Z · 45 days · 26.05 F106 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.31489° · 18.89′ |
| Catalog description | NGC 6811 is an open cluster in the constellation of Cygnus, near the constellation of Lyra. It has an angular size half that of the full Moon and includes about 1000 stars of roughly similar magnitude. It has also been called "The Hole in the Cluster" or "Hole in a Cluster" because of its dark center. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apsa) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=294.751746%2046.493622&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 392. [AT2026apsh](https://www.wis-tns.org/object/2026apsh) near Hole in a Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Hole in a Cluster as this object's host. The 0.34803° (20.88′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-18T08:47:30Z · 69 days · 26.11 F146 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.34803° · 20.88′ |
| Catalog description | NGC 6811 is an open cluster in the constellation of Cygnus, near the constellation of Lyra. It has an angular size half that of the full Moon and includes about 1000 stars of roughly similar magnitude. It has also been called "The Hole in the Cluster" or "Hole in a Cluster" because of its dark center. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apsh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=294.810004%2046.475222&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 393. [AT2026aptq](https://www.wis-tns.org/object/2026aptq) near Hole in a Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Hole in a Cluster as this object's host. The 0.39661° (23.80′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T01:31:37Z · 50 days · 26.6 F146 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.39661° · 23.80′ |
| Catalog description | NGC 6811 is an open cluster in the constellation of Cygnus, near the constellation of Lyra. It has an angular size half that of the full Moon and includes about 1000 stars of roughly similar magnitude. It has also been called "The Hole in the Cluster" or "Hole in a Cluster" because of its dark center. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aptq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=294.870658%2046.506222&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 394. [AT2026aptw](https://www.wis-tns.org/object/2026aptw) near Hole in a Cluster

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Hole in a Cluster as this object's host. The 0.31476° (18.89′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-11T21:51:01Z · 45 days · 25.19 F106 |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.31476° · 18.89′ |
| Catalog description | NGC 6811 is an open cluster in the constellation of Cygnus, near the constellation of Lyra. It has an angular size half that of the full Moon and includes about 1000 stars of roughly similar magnitude. It has also been called "The Hole in the Cluster" or "Hole in a Cluster" because of its dark center. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aptw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=294.751558%2046.493619&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 395. [AT2026apvn](https://www.wis-tns.org/object/2026apvn) near Hind's variable nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Hind's variable nebula as this object's host. The 0.68414° (41.05′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-20T08:58:21Z · 67 days · 20.55 i |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Hind's variable nebula** · `NGC1555` |
| Catalog display name | Hind's variable nebula |
| Type / constellation | reflection nebula · Taurus |
| Catalog magnitude / angular size | 10 · 1.82′ × 1.35′ |
| Distance | — |
| Separation | 0.68414° · 41.05′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apvn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=64.526563%2019.591354&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 396. [AT2026apzo](https://www.wis-tns.org/object/2026apzo) near IC5248

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5248 as this object's host. The 0.48211° (28.93′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T05:17:57Z · 50 days · 21.32 w |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 0.48211° · 28.93′ |
| Catalog description | suspected (13.5 mag) |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apzo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=341.0531824%200.1269665&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 397. [AT2026apzs](https://www.wis-tns.org/object/2026apzs) near NGC7471

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7471 as this object's host. The 0.56498° (33.90′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T06:25:03Z · 50 days · 20.57 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC7471** · `NGC7471` |
| Catalog display name | NGC7471 |
| Type / constellation | Nebula · Aquarius |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 0.56498° · 33.90′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apzs) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=345.2184971%20-23.1828233&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 398. [AT2026aqgl](https://www.wis-tns.org/object/2026aqgl) near IC353

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC353 as this object's host. The 0.27085° (16.25′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-02T08:58:43Z · 54 days · 21.03 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **IC353** · `IC353` |
| Catalog display name | IC353 |
| Type / constellation | Nebula · Taurus |
| Catalog magnitude / angular size | — · 181.97′ × 30.2′ |
| Distance | — |
| Separation | 0.27085° · 16.25′ |
| Catalog description | IC 4040 is a type SABc spiral galaxy with a bar in Coma Berenices. It is located 353 million light-years away from the Solar System and has an estimated diameter of 105,000 light-years making it slightly larger than the Milky Way. IC 4040 was discovered on April 12, 1891, by Guillaume Bigourdan and is a member of the Coma Cluster. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqgl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.3515081%2025.5917416&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 399. [AT2026aqgr](https://www.wis-tns.org/object/2026aqgr) near IC 71

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 5/100

**Decision note:** Hold until the AstroGuide catalog identity conflict is resolved.

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 71 as this object's host. The 0.95667° (57.40′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-02T08:50:28Z · 54 days · 21.4 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 0.95667° · 57.40′ |
| Catalog description | IC 2944, also known as the Running Chicken Nebula, the Lambda Centauri Nebula or the λ Centauri Nebula, is an open cluster with an associated emission nebula found in the constellation Centaurus, near the star λ Centauri. It features Bok globules, which are frequently a site of active star formation. However, no evidence for star formation has been found in any of the globules in IC 2944. Other designations for IC 2944 include RCW 62, G40 and G42. |

> **Catalog data caution:** Catalog identity conflict: canonical ID IC 71 has the different designation IC 2944 as its display name.

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqgr) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=14.8307162%20-7.5854499&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 400. [AT2026ahdf](https://www.wis-tns.org/object/2026ahdf) near IC5385

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5385 as this object's host. The 1.10352° (66.21′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-26T16:00:28Z · 61 days · 20.8 r |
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
| Separation | 1.10352° · 66.21′ |
| Catalog description | extremely, excessively faint (not verified) |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026ahdf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=1.8184969%201.0041608&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 401. [AT2026aopf](https://www.wis-tns.org/object/2026aopf) near NGC7453

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC7453 as this object's host. The 1.40017° (84.01′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T01:23:06Z · 57 days · 22.44 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.40017° · 84.01′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aopf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=346.7548214%20-6.2077355&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 402. [AT2026aoph](https://www.wis-tns.org/object/2026aoph) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.45214° (87.13′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T07:12:03Z · 57 days · 22.96 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.45214° · 87.13′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoph) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.0982394%20-26.8461991&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 403. [AT2026aovp](https://www.wis-tns.org/object/2026aovp) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.69432° (101.66′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-11T04:07:07Z · 45 days · 23.36 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.69432° · 101.66′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aovp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=36.6428384%20-4.3626449&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 404. [AT2026aoyc](https://www.wis-tns.org/object/2026aoyc) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.08443° (65.07′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:13:02Z · 57 days · 22.32 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.08443° · 65.07′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoyc) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=34.46995%20-6.089105&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 405. [AT2026aoyd](https://www.wis-tns.org/object/2026aoyd) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.23899° (74.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:15:01Z · 57 days · 22.82 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.23899° · 74.34′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoyd) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.796804%20-27.022913&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 406. [AT2026aoyk](https://www.wis-tns.org/object/2026aoyk) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.69065° (101.44′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T07:48:12Z · 47 days · 23.67 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.69065° · 101.44′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aoyk) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=52.756384%20-27.487704&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 407. [AT2026aozq](https://www.wis-tns.org/object/2026aozq) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.46060° (87.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-07T04:09:38Z · 49 days · 22.83 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.46060° · 87.64′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aozq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.8816137%20-4.1336229&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 408. [AT2026aozv](https://www.wis-tns.org/object/2026aozv) near IC2069

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2069 as this object's host. The 1.38260° (82.96′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-05T06:43:05Z · 51 days · 23.93 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.38260° · 82.96′ |
| Catalog description | most extremely faint, small in angular size, round, suspected |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aozv) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=65.415761%20-47.027459&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 409. [AT2026apbe](https://www.wis-tns.org/object/2026apbe) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.93990° (116.39′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-12T06:49:37Z · 44 days · 24.19 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.93990° · 116.39′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apbe) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=51.885876%20-27.342114&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 410. [AT2026apbf](https://www.wis-tns.org/object/2026apbf) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.91870° (115.12′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-11T04:07:04Z · 45 days · 23.17 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.91870° · 115.12′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apbf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=36.066638%20-3.71333&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 411. [AT2026apbp](https://www.wis-tns.org/object/2026apbp) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.65763° (99.46′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-09T05:46:16Z · 47 days · 23.17 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.65763° · 99.46′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apbp) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=53.075934%20-27.513032&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 412. [AT2026apcn](https://www.wis-tns.org/object/2026apcn) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.99798° (119.88′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-31T05:23:10Z · 56 days · 23.44 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.99798° · 119.88′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apcn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.2354364%20-3.5183247&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 413. [AT2026apda](https://www.wis-tns.org/object/2026apda) near IC1992

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1992 as this object's host. The 1.30189° (78.11′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:25:48Z · 57 days · 20.44 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.30189° · 78.11′ |
| Catalog description | stellar, pointlike |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apda) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=58.2908205%20-50.7062965&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 414. [AT2026apdf](https://www.wis-tns.org/object/2026apdf) near IC2055

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2055 as this object's host. The 1.37729° (82.64′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:23:14Z · 57 days · 23.27 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.37729° · 82.64′ |
| Catalog description | faint, small in angular size, considerably extended north-south, suspected |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apdf) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=64.5040371%20-47.5472869&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 415. [AT2026apdh](https://www.wis-tns.org/object/2026apdh) near IC 1623

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC 1623 as this object's host. The 1.91568° (114.94′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T01:10:51Z · 57 days · 23.18 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.91568° · 114.94′ |
| Catalog description | IC 1623 is a galaxy merger in the constellation Cetus. The galaxy lies about 250 million light years away from Earth, which means, given its apparent dimensions, that IC 1623 is approximately 115,000 light years across. It was discovered by Lewis Swift on November 19, 1897. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apdh) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=358.961382%20-1.609783&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 416. [AT2026apdj](https://www.wis-tns.org/object/2026apdj) near IC2069

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC2069 as this object's host. The 1.62390° (97.43′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-31T04:30:06Z · 56 days · 22.69 z |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.62390° · 97.43′ |
| Catalog description | most extremely faint, small in angular size, round, suspected |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apdj) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=65.2098291%20-46.8305467&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 417. [AT2026apdl](https://www.wis-tns.org/object/2026apdl) near Robin's Egg Nebula

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Robin's Egg Nebula as this object's host. The 1.69202° (101.52′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T07:11:26Z · 57 days · 22.52 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.69202° · 101.52′ |
| Catalog description | NGC 1360, also known as the Robin's Egg Nebula, is a planetary nebula in the constellation of Fornax. It was identified as a planetary nebula due to its strong radiation in the OIII (oxygen) bands. Reddish matter, believed to have been ejected from the original star before its final collapse, is visible in images. It is slightly fainter than IC 2003. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apdl) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=51.7591174%20-26.8514449&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 418. [AT2026apfb](https://www.wis-tns.org/object/2026apfb) near IC5344

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC5344 as this object's host. The 1.78529° (107.12′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T01:01:49Z · 57 days · 21.79 r |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.78529° · 107.12′ |
| Catalog description | very faint, large, others near |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apfb) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=354.4881501%20-6.7226379&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 419. [AT2026apvg](https://www.wis-tns.org/object/2026apvg) near NGC2279

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC2279 as this object's host. The 1.57183° (94.31′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-04T11:56:34Z · 52 days · 20.08 r |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **NGC2279** · `NGC2279` |
| Catalog display name | NGC2279 |
| Type / constellation | Nebula · Gemini |
| Catalog magnitude / angular size | — · — |
| Distance | — |
| Separation | 1.57183° · 94.31′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apvg) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=102.81221%2034.872391&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 420. [AT2026apvo](https://www.wis-tns.org/object/2026apvo) near Collinder 154 (CR154)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Collinder 154 (CR154) as this object's host. The 1.28707° (77.22′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-16T10:53:52Z · 71 days · 19.95 g |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.28707° · 77.22′ |
| Catalog description | NGC 2420 is an open cluster in the constellation Gemini. It was discovered by German-British astronomer William Herschel on 19 November 1783. The cluster is about two billion years old and it is located 10,000 light years away. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apvo) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=115.107012%2020.37878&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 421. [AT2026apvw](https://www.wis-tns.org/object/2026apvw) near Lynds Bright Nebula 574 (LBN574)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 574 (LBN574) as this object's host. The 0.73073° (43.84′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-01T05:18:45Z · 86 days · 20.58 g |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Lynds Bright Nebula 574 (LBN574)** · `LBN574` |
| Catalog display name | Lynds Bright Nebula 574 (LBN574) |
| Type / constellation | HII · Pisces |
| Catalog magnitude / angular size | — · 40′ × 10′ |
| Distance | — |
| Separation | 0.73073° · 43.84′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026apvw) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=8.425392%2018.282439&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 422. [AT2026apyn](https://www.wis-tns.org/object/2026apyn) near NGC894

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify NGC894 as this object's host. The 1.92236° (115.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-10-30T03:14:06Z · 57 days · 22.37 i |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.92236° · 115.34′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apyn) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=35.746696%20-3.620717&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 423. [AT2026apzq](https://www.wis-tns.org/object/2026apzq) near IC1604

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify IC1604 as this object's host. The 1.47126° (88.28′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-06T07:58:09Z · 50 days · 21.03 w |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.47126° · 88.28′ |
| Catalog description | preceding (westward) / pretty (adv., before F. B. L, S) faint, very small in angular size, a single star 7.5 north preceding, faint a single star near south preceding (= 333?) |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026apzq) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=12.7459873%20-15.9408167&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 424. [AT2026apzx](https://www.wis-tns.org/object/2026apzx) near Wolf-Lundmark-Melotte

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Wolf-Lundmark-Melotte as this object's host. The 1.01007° (60.60′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T06:50:21Z · 55 days · 21.25 w |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.01007° · 60.60′ |
| Catalog description | The Wolf–Lundmark–Melotte Galaxy (WLM) is a barred irregular galaxy discovered in 1909 by Max Wolf, located on the outer edges of the Local Group. The discovery of the nature of the galaxy was accredited to Knut Lundmark and Philibert Jacques Melotte in 1926. It is located in the constellation of Cetus. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; nearby catalog subject is a galaxy.

[TNS object](https://www.wis-tns.org/object/2026apzx) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=359.4959528%20-15.7768917&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 425. [AT2026aqad](https://www.wis-tns.org/object/2026aqad) near Lynds Bright Nebula 434 (LBN434)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 434 (LBN434) as this object's host. The 0.80570° (48.34′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T08:35:46Z · 55 days · 20.72 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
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
| Separation | 0.80570° · 48.34′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤1°.

[TNS object](https://www.wis-tns.org/object/2026aqad) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=356.3127328%209.1917872&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 426. [AT2026aqah](https://www.wis-tns.org/object/2026aqah) near Lynds Bright Nebula 853 (LBN853)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Lynds Bright Nebula 853 (LBN853) as this object's host. The 1.56632° (93.98′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T12:06:18Z · 55 days · 20.89 w |
| Latest public photometry | Not available in the staged feed |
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
| Separation | 1.56632° · 93.98′ |
| Catalog description | No catalog description available. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°.

[TNS object](https://www.wis-tns.org/object/2026aqah) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=60.1925202%20-1.4211147&fov=0.5&survey=P%2FDSS2%2Fcolor)

### 427. [AT2026aqai](https://www.wis-tns.org/object/2026aqai) near Melotte 242 (MEL242)

**Recommendation:** `hold` · **Priority:** `watch` · **Score:** 0/100

> **Catalog image:** No provenance-safe hosted AstroGuide catalog thumbnail is available.

> **Near-field only:** TNS does not identify Melotte 242 (MEL242) as this object's host. The 1.82719° (109.63′) match is contextual, not a physical association.

| TNS context | Value |
|---|---|
| Current classification | transient_candidate |
| Redshift | — |
| TNS host | Not supplied |
| Host redshift | — |
| Discovery | 2026-11-01T06:40:06Z · 55 days · 21.36 w |
| Latest public photometry | Not available in the staged feed |
| Public spectra | 0 |
| Discovery reference | — |
| Classification references | — |
| TNS remarks | — |
| Enrichment | `partial` via tns_staged_daily_delta, astroguide_catalog |
| Enrichment retrieved | Staged record timestamp |
| Enrichment gaps | tns_reported_host, latest_public_photometry, latest_public_spectrum |

| AstroGuide catalog context | Value |
|---|---|
| Subject | **Melotte 242 (MEL242)** · `MEL242` |
| Catalog display name | Melotte 242 (MEL242) |
| Type / constellation | Globular cluster · Aquarius |
| Catalog magnitude / angular size | 11.2 · 3′ × 3′ |
| Distance | 25.8 kpc |
| Separation | 1.82719° · 109.63′ |
| Catalog description | NGC 7492 is a globular cluster in the constellation Aquarius. It was discovered by the astronomer William Herschel on September 20, 1786. It resides in the outskirts of the Milky Way, about 80,000 light-years away, more than twice the distance between the Sun and the center of the galaxy, and is a benchmark member of the outer galactic halo. The cluster is immersed in, but does not kinematically belong to, the Sagittarius Stream. |

**Why it ranked:** unclassified transient candidate; older than 30 days; fainter than watch band; separation ≤2°; recognizable AstroGuide subject.

[TNS object](https://www.wis-tns.org/object/2026aqai) · [Aladin coordinate view](https://aladin.u-strasbg.fr/AladinLite/?target=346.9284549%20-13.7925863&fov=0.5&survey=P%2FDSS2%2Fcolor)

## Policy notes

- Discovery magnitude is not a current magnitude; candidates may have faded.
- Confirmed high-interest classifications, age ≤30 days, discovery magnitude ≤18.5, separation ≤0.25°, nearby galaxies, and recognizable catalog subjects raise the score.
- The 18.5–19.5 magnitude band remains lower-priority watch material.
- Known CVs, variable stars, AGN/QSOs, asteroids/minor planets, and artifacts are rejected.
- Candidates outside AstroGuide's catalog fields are not necessarily uninteresting; they are outside this deliberately scoped queue.
