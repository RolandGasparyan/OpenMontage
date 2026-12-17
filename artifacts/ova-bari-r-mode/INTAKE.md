# R5 intake — found package

ORCH-00 filled the five R5 items from files already on disk after the user said to use everything found.

1. Reference video: `/Users/roland/Documents/Codex/2026-12-03/https-higgsfield-ai-asset-video-https/outputs/OVA-BARI-ASTRA/OVA-BARI-ASTRA-1080p.mp4`
2. Final master audio: `/Users/roland/Documents/Codex/2026-12-03/https-higgsfield-ai-asset-video-https/outputs/OVA-BARI-ASTRA/OVA-BARI-SYNC-48k24.wav`
3. Artist and track: REINCARNATION / Roland Gasparyan — Ո՞վ ա բարի (Ova Bari)
4. Target platform: YouTube, 16:9, 24 fps, Rec.709
5. Artist on camera: no. Wooden courtroom puppets. The artist’s voice is on the master.

R-MODE takes one reference. ASTRA R02 1080p is the locked picture. Other found films stay listed in `FOUND.md` as separate lineages.

## Tool notes

- Native `ffprobe` is absent. R0 container and audio-stream commands ran through `/tmp/om-bin/ffprobe`, an ffmpeg `-i` shim that emits the requested JSON/CSV fields.
- ffmpeg 9 on this machine rejects `-vsync`. Cut stills used `-fps_mode vfr`, the equivalent variable-frame extract.
