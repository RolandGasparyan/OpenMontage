# R0 EVIDENCE — ASTRA 1080p

Owner: ORCH-03 + ORCH-11  
Reference: ASTRA R02 1080p  
Master audio: OVA-BARI-SYNC-48k24.wav  
Output: `projects/ova-bari-final-polish/artifacts/r-mode/ref/`

Verdict from this producing context: **SELF-CHECK - not PASS**

QI-15 still has to re-read these files. This page only records the measurements.

## Line counts

| File | Lines | Bytes |
|---|---|---|
| probe.json | 31 | 732 |
| cuts.txt | 24 | 244 |
| scene.txt | 79 | 12098 |
| cut stills | 24 files | — |
| sheet_01.jpg … sheet_05.jpg | 5 files | — |
| black.txt | 29 | 2866 |
| freeze.txt | 53 | 4761 |
| loudness.txt | 47 | 3610 |
| loudness_master.txt | 29 | 1745 |
| colorstats.txt | 720 | 22591 |
| audio_stream.csv | 1 | aac,48000,2 |
| audio_master.csv | 1 | pcm_s24le,48000,2 |

Empty files: none. NaN: none.

## Acceptance (a)–(e)

a. probe.json: duration 147.830 s, fps 24, 1920x1080, h264, audio 2 ch. True.  
b. cuts.txt: N = 24 timestamps. N/2 = 12 over 147.83 s. True.  
c. cut stills: 24 JPEGs for 24 timestamps. True.  
d. loudness.txt: input_i `-14.08`, input_tp `-1.47`. True.  
e. no NaN, no empty file. True.

## Container

- Duration 147.830 s
- 1920x1080, 24 fps, h264 High, yuv420p, bt709, 16:9
- AAC LC 48000 Hz stereo
- Bitrate 12769 kb/s
- File size 235975147 bytes

## Cuts

24 scene-change timestamps, 25 shots.

```
4.041667
9.208333
12.916667
16.291667
21.541667
27.541667
33.541667
39.541667
45.541667
51.541667
57.541667
63.541667
69.541667
75.541667
81.541667
87.541667
93.541667
99.541667
104.041667
108.083333
112.291667
117.541667
123.541667
129.541667
```

ASL: mean 5.913 s, median 6.000 s, min 3.375 s, max 18.288 s. Cuts per 10 s: 1.624. Shots ≥ 20 s: 0. Longest shot: 18.288 s (shot 25).

## Black / freeze

blackdetect d=0.1 pix_th=0.10: no black segments.

freezedetect n=0.003 d=0.5: 8 holds

| start | duration | end |
|---|---|---|
| 0.375 | 0.542 | 0.917 |
| 3.000 | 0.500 | 3.500 |
| 32.000 | 0.583 | 32.583 |
| 33.042 | 0.500 | 33.542 |
| 45.042 | 0.500 | 45.542 |
| 49.708 | 0.583 | 50.292 |
| 50.292 | 0.583 | 50.875 |
| 51.042 | 0.500 | 51.542 |

## Loudness

Picture AAC: input_i -14.08 LUFS, input_tp -1.47 dBTP, input_lra 15.10 LU  
Master WAV: input_i -14.04 LUFS, input_tp -1.96 dBTP, input_lra 15.10 LU

## Colour (cut stills, signalstats)

YAVG min 56.33 / median 66.61 / max 78.23  
SATAVG min 8.85 / median 15.78 / max 20.59

## Command substitutions

- `ffprobe` → `/tmp/om-bin/ffprobe` shim
- `-vsync vfr` → `-fps_mode vfr` on ffmpeg 9
