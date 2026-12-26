# UGC production

**Price first.** With AdFlex, `confirm_credits: 0` gives a price without charging. For a clip whose picture isn't made yet, use the rate from `get_model_info` and say "about". Give one total for the whole ad: one picture for each clip, and every second of video.

**Models for this ad, with AdFlex:** the image on GPT Image 2.5 Sunburst (`gpt-image-2-5-sunburst`), every clip on Gemini Omni Flash 1.2 (`gemini_omni_flash_1_2`), and the person speaks inside the clip. Write these in the plan. Open `best-models.md` only if one of them isn't available or the user asks for something else. "Recording first" below is only for a user who asks for one exact voice.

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

> [The person and the place from the approved plan], holding the [product] from the reference next to [her] face, looking at the phone camera, about to speak. Keep the [product] exactly as in the reference: shape, size, colors and label text unchanged. [phone look lines]

Write one **look block** from the approved person line (age, face, hair, small detail, clothes, room, light): the same details, none added, none dropped. Paste it unchanged into every later prompt.

**Who holds the phone?** Alone: one arm reaches to the camera, and one hand is free. Someone else is filming (their voice or hand is in the script): both of the person's hands are in the picture, and nobody reaches to the camera.

A saved AI Influencer or character: `list_brand_elements`, pass its ID in `element_ids` and name its `@handle`. If it returns a `voice`, use that voice for every line.

## Start pictures

Every clip starts from its own picture. When all clips start from the same one, the ad jumps back at every cut, and lids and hands go wrong.

`gen_image`, `task_type: combine_multiple`, `reference_images`: the approved image first (role `identity`), then the real product photo (role `product`), `aspect_ratio: "9:16"`.

> The same person, clothes, room and light as the first reference. [The first moment of this clip, from its row: where the hands are, what is on the table.] Exactly one [product], [open, its lid lying on the table | closed], exactly as in the second reference, label to the camera. [phone look lines]

- **The product is used in this clip?** It is already open, and what comes out of it is already on the spoon, the hand or the plate.
- **The close-up:** hands, product and what it is used on, filling the picture. No face. The same sleeve and the same table.
- **Look before you make the clip:** one product, the right number of hands, the label right, open or closed as in the row. Something wrong? That is a redo: say it, with its price.

## Native speech, one line per clip

`gen_video` on Gemini Omni Flash 1.2 (`gemini_omni_flash_1_2`):

- Start on the clip's own start picture: `task_type: image_to_video`, `source_url` = that picture. Or pass images in `reference_images` when the framing should change. Both go up to 15 s. A first **and** last frame pair goes up to 10 s.
- Frames and references can't be used together.
- `aspect_ratio: "9:16"`, `quality_tier: "720p"` or higher, `on_camera_speech_language` for the customers' country, such as `ar-PS`, `ar-SA` or `ar-EG`; the nearest one if theirs isn't listed.

Prompt shape:

> Handheld phone selfie. [What we see, from the approved row.] The front label faces the camera and stays readable for the whole clip; the [product] never turns or tilts. There is only one [product] in the whole clip, and it stays [open | closed]. She says, in [the dialect], everyday speech, not formal: "[the exact line]" [The voice from the person line.] Then a small closed-lip smile. No other speech, no music, no subtitles.

- **Never ask for a turn, a tilt or "toward the light"** in a clip that should show the label. The model turns the product, and the back comes out plain. To show the inside or the back, use a separate close-up made from a real photo of that side.
- **In the close-up** the person is heard and not seen: "Her voice, off camera, says …", and nothing about lips or a smile.
- The line appears once, word for word, in its own script. Add tashkeel only where a word can be read two ways.
- Describe the voice with the same words in every clip. This keeps it close, not identical.

## Recording first, for one exact voice

1. `search_voices` for the model and dialect, then `gen_voiceover` per line with one `voice_id`. Join lines under 4 words.
2. `gen_video` per line on Wan 3.0 (`wan_3_0`): the line's `audioUrl` in `reference_audios`, the approved image in `reference_images`, `duration` = `durationSeconds` rounded up plus 1 second.
3. Prompt: `Starting on the first frame the speaker says, in the voice and timing of Audio 1: "<line>"; then a silent closed-lip smile; no other dialogue, music or subtitles.`
4. If the exact recording must be heard, lay it back over the clip with `mix_audio_to_video`, `source_audio_mode: replace`.

`best-models.md` lists the models for recordings over 15 seconds and for one photo plus one recording.

## One voice across native clips

Good clips, but the voice changes? Use a Workflow (adflex-workflows): each clip goes through `audio.voice-changer`, then `video.merge-audio` puts the new voice back. A business's own saved cloned voice works here too. It changes the voice, not the words or the lips.

## Hands only

1. Silent clips of hands and product. Turn sound off only on models that allow it, or remove it after (`remove_video_audio`).
2. `gen_voiceover` with one voice for all lines.
3. `mix_audio_to_video` with each line at the start of its clip.

## When something is wrong

| Problem | Smallest fix |
|---|---|
| Looks like a studio ad | Redo the first image with the phone look lines. Remove words like "cinematic" |
| The label is gone after a second | The product turned. Keep the part before the turn (trim) and put a label close-up after it, or redo the clip with the label line above |
| The voice is quiet | Check with `inspect_audio`, `scope: signal`. An average near -35 dB is too low. Say so before posting. When you join 2 or more clips, a Workflow `video.assemble` step with `normalizeLoudness` can fix it |
| The label changed | Redo from the original product photo, not from an edited copy. Keep the label facing the camera and the movement small |
| The product is too big or too small | Say its real size: "about the size of a lipstick" |
| Extra fingers at one moment | Trim it out |
| The face changed between clips | Make the start picture again from the approved image, with the same look block |
| A second product appears, or a lid comes and goes | Redo that clip from a start picture where it is already right, with the "only one" line |
| One word is wrong | Drop the phrase if the line still works, or redo that clip only |
| Sounds formal or from another country | Name the dialect and city, and add "everyday speech". Then try "recording first" with a matching voice |
| Subtitles appeared | Add "no subtitles, no on-screen text" and redo that clip |
| The user wants captions burned in | These tools don't do it. Give the text, and suggest adding captions in the app where they post |
