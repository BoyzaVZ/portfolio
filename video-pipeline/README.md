# Video Pipeline

How one short-form episode (9:16, 65–85 seconds) goes from idea to
published video. Written for the BVZClips fact format; the BoyzaVZ
satire format shares the same skeleton with a different visual style.

## 1. Topic & fact validation

- Pick a subject that is rarely covered: animals, the body, nature,
  size comparisons, myth vs. fact, DIY mechanics.
- Every fact and number is checked against a trusted source before
  scripting. No validated number, no episode.
- Preferred shape: small subject + extreme capability + tiered numbers
  + one familiar comparison the viewer can picture.

## 2. Script & beats

- The story must finish inside the episode — no cliffhanger padding.
- Split into 10–14 beats. Each beat gets: narration line, visual
  description, one key movement, on-screen label text.
- The strangest event becomes the hook in the first 2–3 seconds.
- Light humour at 2–3 points; closing line asks a choice question.

## 3. Voice-over

- Indonesian voice-over, directed per beat: pitch and rate vary,
  punchlines get emphasis, comedy pauses are scripted.
- Every take is listen-checked. Flat or obviously synthetic delivery
  is regenerated, never shipped.
- Narration is retimed to the beat sheet so visuals and voice land
  together.

## 4. Visuals (isometric 2.5D)

- One locked style per channel for a consistent feed identity.
- Wide/medium framing, subject whole; zoom only when the beat needs it.
- Labels never cover the vital object.
- Real, expressive movement in every scene — a single wobbling frame
  is a failed scene.

## 5. Assembly

- Scenes rendered headlessly (HTML/CSS/JS motion graphics via Chrome),
  composited with FFmpeg.
- Subtitles burned in, timed to the retimed narration.
- Loudness normalised to ≈ −16 LUFS for short-form platforms.

## 6. QC gates (all must pass)

1. Full decode without errors (`automation/video_qc.py`).
2. Resolution / fps / duration match the channel spec.
3. Loudness within tolerance.
4. Subtitle timing monotonic and inside the runtime
   (`automation/subtitle_check.py`).
5. Frame spot-check: no off-model, cropped, or label-covered subjects.
6. Preview frame is a large contrasting object — never a logo or
   black screen.

A failed gate means regenerate the scene, not patch the output.

## 7. Publishing

- Twice-daily slots aligned to audience prime time.
- AI-content label on, short title with a number, closing question
  repeated in the caption.
- Per-platform verification after posting: public, playable to the
  end, label present, no copyright flags. No reposting.
