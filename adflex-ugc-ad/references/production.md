# UGC production

Check limits with `get_model_info` before using a model named here. If the connector says something different, the connector is right.

## The phone look

Put these in every image and video prompt:

- "Filmed on a phone held at arm's length, vertical 9:16, slight natural hand movement."
- "Window daylight, real home, a few everyday objects, nothing staged."
- "Natural skin with texture, no beauty filter, no studio light, no film grading."
- "No text, no subtitles, no logos except the product's own label."

Avoid: cinematic, dramatic, 8K, bokeh, commercial, perfect. These words bring back the studio look.

## The first image

`gen_image` with the product photo:

- `task_type: combine_multiple` with a person photo (role `identity`) and the product photo (role `product`). Use it when the user supplied a person or a saved character.
- `task_type: edit_existing` with the product photo only, when the person is new.
- `product_identity: "exact"`, `aspect_ratio: "9:16"`.

Prompt shape:

> A woman in her late twenties in a bright kitchen, holding the bottle from the reference next to her face, looking at the phone camera, about to speak. Keep the bottle exactly as in the reference: shape, size, colors and label text unchanged. [phone look lines]

Write one **look block** (age, hair, clothes, room, light) and paste it unchanged into every later prompt.

A saved AI Influencer or character: `list_brand_elements`, pass its ID in `element_ids` and name its `@handle`. If it returns a `voice`, use that voice for every line.

## Native speech, one line per clip

`gen_video` on Gemini Omni Flash 1.2 (`gemini_omni_flash_1_2`):

- Start on the approved image: `task_type: image_to_video`, `source_url` = the image. Or pass images in `reference_images` when the framing should change. Both go up to 15 s. A first **and** last frame pair goes up to 10 s.
- Frames and references can't be used together.
- `aspect_ratio: "9:16"`, `quality_tier: "720p"` or higher, `on_camera_speech_language` such as `ar-PS`, `ar-SA` or `ar-EG`.

Prompt shape:

> Handheld phone selfie. She brings the bottle a little closer to the camera. The front label faces the camera and stays readable for the whole clip; the bottle never turns or tilts. She says, in natural everyday Palestinian Arabic, not formal Arabic: "لحظة، شوفوا هالكريم." Warm, quick, friendly young female voice. Then a small closed-lip smile. No other speech, no music, no subtitles.

- **Never ask for a turn, a tilt or "toward the light"** in a clip that should show the label. The model turns the product, and the back comes out plain. To show the inside or the back, use a separate close-up made from a real photo of that side.
- The line appears once, word for word, in its own script. Add tashkeel only where a word can be read two ways.
- Describe the voice with the same words in every clip. This keeps it close, not identical.

## Recording first, for one exact voice

1. `search_voices` for the model and dialect, then `gen_voiceover` per line with one `voice_id`. Join lines under 4 words.
2. `gen_video` per line on Wan 3.0 (`wan_3_0`): the line's `audioUrl` in `reference_audios`, the approved image in `reference_images`, `duration` = `durationSeconds` rounded up plus 1 second.
3. Prompt: `Starting on the first frame the speaker says, in the voice and timing of Audio 1: "<line>"; then a silent closed-lip smile; no other dialogue, music or subtitles.`
4. If the exact recording must be heard, lay it back over the clip with `mix_audio_to_video`, `source_audio_mode: replace` (free).

`best-models.md` lists the models for recordings over 15 seconds and for one photo plus one recording.

## One voice across native clips

Good clips, but the voice changes? Use a Workflow (adflex-workflows): each clip goes through `audio.voice-changer`, then `video.merge-audio` puts the new voice back. A business's own saved cloned voice works here too. It changes the voice, not the words or the lips.

## Hands only

1. Silent clips of hands and product. Turn sound off only on models that allow it, or remove it after (`remove_video_audio`, free).
2. `gen_voiceover` with one voice for all lines.
3. `mix_audio_to_video` with each line at the start of its clip.

## When something is wrong

| Problem | Cheapest fix |
|---|---|
| Looks like a studio ad | Redo the first image with the phone look lines. Remove words like "cinematic" |
| The label is gone after a second | The product turned. Keep the part before the turn (trim, free) and put a label close-up after it, or redo the clip with the label line above |
| The voice is quiet | Check with `inspect_audio`, `scope: signal`. An average near -35 dB is too low. Say so before posting. When you join 2 or more clips, a Workflow `video.assemble` step with `normalizeLoudness` can fix it |
| The label changed | Redo from the original product photo, not from an edited copy. Keep the label facing the camera and the movement small |
| The product is too big or too small | Say its real size: "about the size of a lipstick" |
| Extra fingers at one moment | Trim it out (free) |
| The face changed between clips | Use the same approved image and the same look block |
| One word is wrong | Drop the phrase if the line still works, or redo that clip only |
| Sounds formal or from another country | Name the dialect and city, and add "everyday speech". Then try "recording first" with a matching voice |
| Subtitles appeared | Add "no subtitles, no on-screen text" and redo that clip |
| The user wants captions burned in | These tools don't do it. Give the text, and suggest adding captions in the app where they post |
