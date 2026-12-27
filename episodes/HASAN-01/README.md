# HASAN-01 — portable editing package

Arabic documentary Short for «محدش قالك»: the mausoleum in Sultan Hasan's mosque and the historical mystery of his burial.

## Start here
Read CLAUDE.md. Run `python3 restore_reviews.py` once to reconstruct both exact reference MP4s from their checked-in parts (SHA-256 verified). The script and Haytham voice are approved; the attached edit is a reference only to improve, not an approved final publication.

| File | Purpose |
|---|---|
| SCRIPT-ar-EG.txt | Exact approved script |
| voice.wav | Dry approved 48 kHz PCM24 mono narration, 68.284 s |
| voice-timing.json | Per-paragraph real starts, duration, spoken text |
| captions.tsv / HASAN-01-captions.ass / HASAN-01-captions.srt | Editorial cue plan, styled burn-in, subtitle interchange; timings between voice anchors are approximate |
| visuals/ | 6 original image/source plates actually used |
| HASAN-01-Visual-Credits.txt | Source URLs, attributions, terms, AI and archive disclosure |
| shots.json / render.py | Relative, editable cut list and reusable FFmpeg renderer |
| review/HASAN-01-Mobile-Review.mp4 | Restore from review/parts via restore_reviews.py; prior review (720×1280, 30 fps, 13.26 MB) |
| review/HASAN-01-Review-Final.mp4 | Restore from review/parts via restore_reviews.py; prior higher bitrate review master (1080×1920, 30 fps, 30.48 MB) |
| restore_reviews.py / review/REVIEW-PARTS.json | Reconstruct both reference MP4s byte-for-byte; no network needed |
| MANIFEST.json | Paths, byte sizes and SHA-256 integrity hashes for included files |

All file references are relative to this folder. The inputs are independent of the existing video exports. No third-party login, API key or credential is included; no automatic publishing exists.

## Local render
Prerequisites: Python 3, FFmpeg and FFprobe with libx264 + libass, and installed font Noto Sans Arabic. No pip modules are required.

```sh
cd episodes/HASAN-01
python3 render.py HASAN-01-Claude-Candidate.mp4 voice.wav
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of compact HASAN-01-Claude-Candidate.mp4
ffmpeg -v error -xerror -i HASAN-01-Claude-Candidate.mp4 -f null -
```

For a smaller review copy (using the newly reviewed render):
```sh
ffmpeg -i HASAN-01-Claude-Candidate.mp4 -vf scale=720:1280:flags=lanczos -c:v libx264 -preset veryfast -b:v 1500k -maxrate 1750k -bufsize 3000k -pix_fmt yuv420p -c:a aac -b:a 96k -ar 48000 -movflags +faststart HASAN-01-Claude-Mobile.mp4
```
The prior reference file was full-decoded and verified. The portable renderer is the same validated rendering approach and corrected concat timing; it has not been rerun after packaging. All new edits should be individually checked. Ask the owner to compare the exact new video against the existing channel before authorizing any release. Read the visual credits sheet before public distribution.
