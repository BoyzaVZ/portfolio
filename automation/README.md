# Automation Tools

Small Python utilities from the production pipeline. Standard library
only; `video_qc.py` additionally needs `ffmpeg`/`ffprobe` on PATH.

| Tool | Purpose |
|---|---|
| `video_qc.py` | Pre-publish gates: clean decode, resolution, duration, loudness (≈ −16 LUFS) |
| `subtitle_check.py` | SRT validation: monotonic timing, overlaps, on-screen duration |
| `scaffold_episode.py` | New episode folder with beat-sheet template + publish checklist |
| `secret_scan.py` | Scan a folder for credential-shaped strings before publishing |

## Examples

```bash
python3 video_qc.py episode.mp4
python3 subtitle_check.py episode.srt --max-duration 68.8
python3 scaffold_episode.py A12 "Judul Episode" --beats 13
python3 secret_scan.py .
```
