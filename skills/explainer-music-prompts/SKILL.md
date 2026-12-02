---
name: Explainer music prompts
description: >-
  Use this when an explainer, promo or product video needs a soundtrack: writing
  text-to-music prompts (Suno, Udio, ElevenLabs Music, Stable Audio, MusicGen,
  etc.) or a music brief timed to the voiceover and visual beats.
---
# Explainer music prompts

Turns a video's script, VO timing and brand into music-generation prompts and a cue sheet, using the music-composition reference library (CC BY 4.0, by SJY051: https://github.com/sjy051/music-composition). If a local checkout of that library is already available, use it and honour any `SOURCE-COMMIT` (or equivalent) version pin. Otherwise clone or fetch it from the public repository and record the commit you used. Do not assume a machine-specific install path.

## 1. Gather the inputs
- The script, plus VO word timings if a recording exists (for example `vo-words.json`). Without timings, estimate from the script at about 2.5 words per second.
- Beat structure: hook, problem, solution, features, close/CTA, with start and end times for each.
- Brand feel: two or three adjectives from the brand guide, and any reference tracks the user likes.
- Total length, delivery channel (web, social, pitch), and whether the music sits under VO (it nearly always does).
- The target generator, if the user has one. Otherwise write prompts that work across text-to-music tools.

## 2. Read only what you need from the library
1. Start with `references/00-navigation.md`.
2. For explainers and ads, read `references/genres/media-and-commercial-music.md`.
3. For narrative arc, read `references/genres/film-tv-scoring.md` and `references/form/narrative-and-transitions.md`.
4. For build and drop, and space for the voice, read `references/production-aware/energy-and-dynamics.md` and `references/production-aware/arrangement-for-mix.md`.
5. For AI tool workflow, read `references/techniques/algorithmic-and-AI-assisted.md`.
6. For style references, read `references/research/style-reference-and-copyright.md`. Never ask a generator to imitate a named artist or a specific song. Describe the musical traits instead.
7. Optionally, for quick idea starters, read `assets/musical-brainstorming-cards.md` and `assets/form-templates.md`.
Load one to three files per question, not the whole library.

## 3. Design the music
- Map an energy curve to the beats. The problem section should be tense or sparse, the solution should open up (a key moment like "Welcome to …" gets a lift or a hit), and the close should resolve cleanly under the CTA, then end on the end card or fade out.
- Pick concrete parameters: tempo (BPM), key and mode, meter, main instruments, texture density per beat, and where hits, risers or stops land, with timestamps.
- Leave room for the VO. Avoid busy midrange melody and vocals while someone is speaking, keep the density lower under speech, and let it rise in the pauses.
- Choose a length that covers the video plus about 2 seconds of tail.

## 4. Write the deliverables
1. **A one-paragraph music brief** in plain words: mood, arc and why it fits the brand.
2. **A main prompt** of 1 to 3 sentences, in the order generators read best: genre or style, mood, tempo, key, instruments, structure and arc, then "instrumental, no vocals", and the length. Example structure: "Modern minimal electronic underscore, optimistic and confident, 104 BPM in D major, soft plucked synths, warm pads, light kick from 0:12, tense sparse intro, builds to an uplifting lift at 0:20, steady groove, resolves to a clean ending at 0:55, instrumental, no vocals."
3. **Two or three variants**, each changing one variable (for example a warmer acoustic version, or a more cinematic one) so the user can compare.
4. **A cue sheet**: a table of timestamp, beat, VO line, and the music action (enter, thin out, lift, hit, resolve, fade).
5. **Tool notes** when a specific generator is chosen: its length limits, any style or tag fields, and whether it supports sections or extending a track. Verify current tool behaviour with a quick web search rather than assuming.

## 5. After generation
- Check the result against the cue sheet. If the music doesn't line up, prefer an edit or arrangement (cut, loop or crossfade) over regenerating.
- Duck the music under the VO and lift it in the pauses, and keep the final mix around -16 LUFS for web.
- Change only what the user asks for in later rounds, and suggest other musical tweaks instead of applying them.
- Credit the generator and the library as their licences require.
