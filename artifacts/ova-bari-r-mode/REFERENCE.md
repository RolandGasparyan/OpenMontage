# REFERENCE — Ո՞վ ա բարի / ASTRA R02

Human twin of `REFERENCE.json`. Numbers come from R0 files and the cut stills. New values stay empty until a new cut exists.

Artist on camera: no. Platform: YouTube. Runtime lock: 147.83 s.

| # | Axis | Kind | Reference value | Tolerance |
|---|---|---|---|---|
| 1 | Runtime & beat grid | IDENTITY | 147.83 s, 24 cuts / 25 shots, 1.624 cuts per 10 s, 120.000 bpm grid phase 0.0375 s | ± 0.0 s |
| 2 | ASL distribution | IDENTITY | median 6.000 s, mean 5.913 s, min 3.375 s, max 18.288 s | ± 15% |
| 3 | Cut grammar | IDENTITY | 20/24 cuts on-beat (83.3%) at ±80 ms; 4 off-beat: 9.208, 12.917, 16.292, 112.292 | ± 10 pts |
| 4 | Shot scale mix | IDENTITY | ECU 16% / CU 12% / MS 36% / WS 32% / EWS 4% | ± 10 pts |
| 5 | Movement inventory | IDENTITY | static 100%, handheld 0, dolly 0, crane 0, steadicam 0, mean move 0.0 s | ± 10 pts |
| 6 | Lens & depth feel | IDENTITY | 16:9; families macro ECU, portrait CU/MS, wide establish; dominant portrait | ± 1 family |
| 7 | Palette | IDENTITY | warm wood / burgundy / amber, low-key; YAVG median 66.61, SATAVG median 15.78 | same family |
| 8 | Light logic | CRAFT | practical lamps; warm key; some wides still have unnamed fill | raise ratio discipline |
| 9 | Locations & dressing | CRAFT | 1 location: wooden courtroom | ≤ ref count |
| 10 | Performance mode | IDENTITY | lip-sync 32.61% / dance 0% / narrative 67.39% | ± 10 pts |
| 11 | Sound architecture | CRAFT | stereo song bed, 0 isolated diegetic layers per 10 s, hard cuts, −14.04 LUFS / −1.96 dBTP / LRA 15.10 | ≥ ref |
| 12 | Text/graphics/VFX | CRAFT | 0 titles; VFX already in picture: eye crack, giant hands, ending light | invisible craft |

## Shot list from cuts.txt

| Shot | In | Out | Dur | Scale |
|---|---|---|---|---|
| 01 | 0.000 | 4.042 | 4.042 | MS |
| 02 | 4.042 | 9.208 | 5.167 | ECU |
| 03 | 9.208 | 12.917 | 3.708 | ECU |
| 04 | 12.917 | 16.292 | 3.375 | MS |
| 05 | 16.292 | 21.542 | 5.250 | MS |
| 06 | 21.542 | 27.542 | 6.000 | WS |
| 07 | 27.542 | 33.542 | 6.000 | CU |
| 08 | 33.542 | 39.542 | 6.000 | MS |
| 09 | 39.542 | 45.542 | 6.000 | MS |
| 10 | 45.542 | 51.542 | 6.000 | CU |
| 11 | 51.542 | 57.542 | 6.000 | MS |
| 12 | 57.542 | 63.542 | 6.000 | WS |
| 13 | 63.542 | 69.542 | 6.000 | WS |
| 14 | 69.542 | 75.542 | 6.000 | WS |
| 15 | 75.542 | 81.542 | 6.000 | WS |
| 16 | 81.542 | 87.542 | 6.000 | ECU |
| 17 | 87.542 | 93.542 | 6.000 | ECU |
| 18 | 93.542 | 99.542 | 6.000 | WS |
| 19 | 99.542 | 104.042 | 4.500 | CU |
| 20 | 104.042 | 108.083 | 4.042 | MS |
| 21 | 108.083 | 112.292 | 4.208 | MS |
| 22 | 112.292 | 117.542 | 5.250 | MS |
| 23 | 117.542 | 123.542 | 6.000 | WS |
| 24 | 123.542 | 129.542 | 6.000 | WS |
| 25 | 129.542 | 147.830 | 18.288 | EWS |

## Beat-grid note

librosa reported 117.454 bpm and a first onset at 16.602 s, after the quiet open. A 120.000 bpm grid with phase 0.0375 s places 20 of 24 cuts inside 80 ms. That grid is the identity clock.

## Lock

`REFERENCE.json` is still `R1_DRAFT`. Hash is recorded in `REFERENCE.sha256`. QI-15 has not frozen it.
