# Workflow recipes

Node type names below are examples the server has used. Confirm each one with `get_workflow_capabilities` before saving a graph.

## One voice across several unscripted talking clips

Use when natural (unscripted) Arabic speech is generated per clip and the voice must match across clips.

1. One video node per clip (Gemini Omni Flash 1.2, up to 15 s each).
2. Each clip feeds an `audio.voice-changer` node on its video port.
   - The first clip keeps its own track.
   - The others use `voiceRef` = the first clip when the capabilities show voice cloning available; otherwise one house voice for all.
   - A saved AI Influencer, or a business with its own cloned voice (`fish_…`), keeps that saved voice in the voice changer of every clip, the first included: put it in `params.voice` and wire no `voiceRef`. A library voice works the same way.
3. `video.merge-audio` with mode `replace` for each clip.
4. Optional `video.assemble` to join them.

A Gemini voice can't be used here. The voice changer keeps the words, timing and emotion, and changes only who is speaking.

## Change the voice in one recording or video

1. `input.video` or `input.audio`, bound to the user's file.
2. `audio.voice-changer` with `params.voice`, or `voiceRef` from a sample of the target voice when the capabilities show cloning available. Copy a real person's voice only with their permission.
3. For a video: `video.merge-audio` with mode `replace`, then `output.collect`.

The new sound is speech only. Music in the original may be lost or damaged, so ask for a version without music, or add music back afterwards.

Different words, not only a different voice? That is lip sync or dubbing: adflex-video-remix.

## Precise image edits

`image.editor` does one edit at a time. Read its exact params with `get_workflow_capabilities` (`nodeTypes: ["image.editor"]`).

| User wants | Mode |
|---|---|
| Cut to an exact frame | crop |
| Brighter, warmer, straighter | adjust |
| Turn 4:5 into 16:9 without losing anything | expand |
| A new background | background |
| The same scene from another angle | camera |
| Other light | relight |
| Another art style | restyle |

Graph: `input.image` → `image.editor` → `output.collect`. For several versions of the same subject (angles, expressions), use `image.variations`. For more detail and size, use `image.upscale`.

## Talking product ad

1. Script: dialect lines of 8 words or fewer from supplied facts only: a moment the viewer knows, the name once with the one fact that answers it, one clear action. The other facts go in the picture or the caption.
2. One talking clip per line, about 0.6 s per word + 2 s, with a room still (no person) as a reference on every talking shot and a designed first frame per close-up.
3. Up to two inserts from designed stills, each with a sound effect or a converted voice-over line.
4. `video.assemble` with `tightenTails`, `audioFades` and `normalizeLoudness`. Clips should total 1.2–1.4× the final length.

## Template image edit

1. `list_workflow_templates`, pick the image-edit template.
2. `prepare_workflow_draft` with the template, the source image as `sourceAsset` (role `source`, or `product` for a product image), and the instruction.
3. Prepare, run, poll.

## Storyboard to clips

1. `image.storyboard` node with storyboard references bound to the product or character.
2. One `video.generate` node per frame, with the frame wired to its `start` port.
3. `video.assemble`, then audio nodes if available.

## When not to use a Workflow

- One clip, one image, one voiceover: adflex-generate.
- A trim, mute or mix of existing media: adflex-video-edit.
- "Every Monday", "keep generating until…", "pause so I can review": not supported. Run separate jobs instead.
