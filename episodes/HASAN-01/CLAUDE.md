# HASAN-01 | Claude production handoff

## Task
Improve or rebuild the Arabic history Short for «محدش قالك». Use the supplied human-approved script and the approved Egyptian Haytham narration, not a replacement voice. Run python3 restore_reviews.py once to reassemble both exact reference exports from review/parts. The two current video exports are references only; editorial quality has not been approved. Preserve the facts, Egyptian Arabic, disclosure labels, and previous-channel visual identity (dark, warm, textured history scenes; compact white Arabic captions with sparing red emphasis).

## Inputs and constraints
- The owner-approved words are in SCRIPT-ar-EG.txt. Do not edit or expand them without owner approval. Keep the dry WAV unchanged; voice-timing.json contains the spoken numeric expansions and real paragraph timings. The name يلبغا العمري should not be silently replaced.
- Captions: captions.tsv is the editable timed cue list; ASS and SRT are supplied. Read Arabic right-to-left, shape glyphs, center text, use short lines, protect margins above platform UI and verify against VO by watching. Do not split a single bidi line with markup that reverses words.
- Source images in visuals/ include licensed contemporary exterior and doorway photos, public-domain architectural archive images of the courtyard and mausoleum, and one original three-panel painted historical reconstruction (use panel indices 0–2 as in shots.json). Verify the specific structure is Sultan Hasan, not adjacent al-Rifa'i mosque. Historical scenes are interpretive; label on screen «إعادة تخيّل بالذكاء الاصطناعي». Archive images must be visibly labeled as nineteenth-century illustrations. No portraits or actual body, fabricated archive records, graphic violence, or an empty tomb implying nobody is buried there.
- Read HASAN-01-Visual-Credits.txt. Preserve author credits and license links. Do not fetch copyrighted footage/music, or distribute provider-generated voice separately beyond the authorized project without checking its terms.
- Portrait 1080×1920, 30 fps CFR, H.264 yuv420p BT.709 SDR; AAC 48 kHz. Approved voice is about 68.284 seconds, original edit runs 68.30. Target ~−16 LUFS and ≤−1.5 dBTP. Keep voice-only unless original or appropriately licensed SFX are authorized. No copyrighted music.
- Deliver a 1080 master and a mobile review under 18 MiB (e.g. 720×1280). Watch and listen to full export; sample opening, architecture, transitions, subtitles, and ending. Run ffmpeg decode check and ffprobe.
- The user has approved script and voice only. No upload to social media, Buffer scheduling, automatic publication or new third-party services. Work locally and await explicit video approval.

## Existing renderer
Python 3, FFmpeg/FFprobe (libx264 and libass) and Noto Sans Arabic installed in the local environment. Read README.md. render.py consumes relative files; shots.json is the actual source selection and cuts; the existing mobile/master are not production inputs. Use a new output filename.
