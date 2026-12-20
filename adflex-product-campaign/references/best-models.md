# Best models

Which AdFlex model to use for each job, and why.

**Checked:** 2026-12-19
**Review by:** 2027-01-19

How the picks were made: the top places in two public blind-vote rankings (Arena and Artificial Analysis), then "is it in AdFlex", then "does it accept the user's files", then price. Where no public ranking exists, the table says so.

## Rules

1. **The user's choice wins.** If they name a model, use it. Say so only if it can't do the job.
2. **Pick for the job, then pass `model_id`.** Take the best pick in the table that accepts the user's inputs, length and ratio.
3. **Check it once.** Before the first paid call on a model in this conversation, call `get_model_info` (free). It must be active and accept the inputs. If not, use the next pick in the same row. If none fits, omit `model_id` so AdFlex chooses, and say so.
4. **Say it in one line with the price:** the model, the quoted credits, and the cheaper pick. Example: "PixVerse V7, 350 credits for 5 s. MAGI-2 would be 175." Don't turn it into a menu, and don't ask again after a yes.
5. **"Cheapest" or "just testing" → the cheaper pick.** For video, test with a short clip or a lower `quality_tier` first.
6. **The quote is the price.** Credits below were read on the checked date and only help to compare.
7. **Use the model's display name only.** Never say or guess where AdFlex runs a model or what AdFlex pays.
8. **Past "Review by"?** Still use the table, but trust `get_model_info` over it, and don't call a pick "the best right now".

## Images (`gen_image`)

| Job | Best pick | Cheaper | Choose another when |
|---|---|---|---|
| Ad, social post, poster, text in the image | GPT Image 2.5 Sunburst `gpt-image-2-5-sunburst` (45 credits, 11–124 by quality) | The same model at `quality_tier: "low"` (11), or Seedream 5.5 `seedream-5-5` (26–45) | Final hero work: GPT Image 2.6 Sunburst `gpt-image-2-6-sunburst` (70, 39–171) |
| Product photo, edit a photo, combine photos | GPT Image 2.5 Sunburst (up to 16 references) | Seedream 5.5 (up to 10 references) | The label must be as close as possible: compare with GPT Image 2.6 Sunburst |
| New subject on a transparent background | Nano Banana 3 `nano-banana-3` (50, 35–320) | Seedream 5.5 | The image already exists: `remove_background` |
| SVG file | Nano Banana 3, `output_format: "svg"` | | Arabic lettering: make a normal image, vector letters break Arabic |
| Animated GIF | GPT Image 2.6 Sunburst, `output_format: "gif"` | | |
| Very large size (4K, 8K) | Nano Banana 3 | | |

- Seedream 5.5 has no 4:5. For a 4:5 feed post, the cheaper choice is GPT Image 2.5 Sunburst at `low`.
- Carousels and storyboards (`gen_storyboard`) use one fixed model. There is nothing to pick.

## Video (`gen_video`)

| Job | Best pick | Cheaper | Choose another when |
|---|---|---|---|
| Video from text | Muse Video 2 `muse_video_2` (150 a second, 720p, 4–30 s, always with sound) | Gemini Omni Flash 1.2 `gemini_omni_flash_1_2` (63 a second, 18–190; 3–15 s; 16:9 or 9:16) | 1080p or 2K, no sound, or longer than 30 s: PixVerse V7 `pixverse_v7` (70 a second, 35–245) |
| Animate a photo (the photo is the first frame) | PixVerse V7 | MAGI-2 `magi_2` (35 a second, 1080p, 4–30 s) | First **and** last frame: HappyWan `happywan` (95 a second, 50–190, 2–45 s), or MAGI-2 |
| Change an existing video | Muse Video 2 (`video_edit_mode: true`) | HappyWan (`video_edit_mode: true`, source 2–45 s) | Swap a product or a person: `gen_genjutsu`, which has no model to pick |

- **Muse Video 2 takes a photo only as a reference, not as the exact first frame.** Use PixVerse V7 when the video must start on the user's photo.
- **Set `quality_tier` yourself for a final.** When it is left out, most routes render at a low tier. Use 720p or 1080p.
- **Draft first** (`draft: true`) works only on Seedance 2.5 `seedance_2_5` and Kling 4.5 Preview `kling_video_4_5_preview`.
- Upscaling: omit `model_id`.

## Speech

| Job | Start with | Notes |
|---|---|---|
| Voiceover | ElevenLabs v4 Turbo `elevenlabs-v4-turbo` (40 credits per 1,000 characters) | Acted or emotional lines: ElevenLabs v4 `elevenlabs-v4` (80) |
| The business's own cloned voice (`fish_…`) | Fish Audio S2.1 Pro `fish-audio-s2-1-pro` (25) | The only model that speaks with it |
| A person says one line in a new clip | Gemini Omni Flash 1.2 | Put the exact line in the prompt. No separate audio file |
| A person speaks a recording in a new clip | Wan 3.0 `wan_3_0` (80 a second, 40–160) | Recording up to 15 s. Works with `reference_images`, not with a first frame |
| The same, over 15 s or with an exact first frame | Seedance 2.5 `seedance_2_5` (195 a second, 90–475) | Recording up to 30 s. Refuses recognizable real faces |
| One photo of a person plus one recording, up to 2 minutes | HeyGen Avatar 6 `heygen_avatar_6` (140 a second) | The clip runs as long as the recording |
| New speech on a video that already exists | sync-3 `sync_3` (105 a second, up to 300 s) | Changes the mouth, keeps the scene |
| Copy the moves of a video onto a character | Kling 3.0 Pro Motion `kling_video_3_0_pro_motion` (100 a second) | One character image, source 3–30 s |

Only the voiceover row has a public ranking, and it is not about Arabic. The other rows are AdFlex's own guidance. Never call them "ranked best".

**Arabic words inside an image:** no public ranking covers the models AdFlex has. Start with GPT Image 2.5 Sunburst at `quality_tier: "high"`, give the exact words, and read every letter in the result. If a word is wrong, try once more with GPT Image 2.6 Sunburst or Nano Banana 3, with a new quote.

## Where the picks come from

| Job | Ranking (read 17–19 December 2026) | Result |
|---|---|---|
| Image from text | [Arena](https://benchmarklist.com/arenas/arena_ai_text_to_image/) | GPT Image 2.5 Sunburst is 1st |
| Image from text | [Artificial Analysis](https://artificialanalysis.ai/image/leaderboard/text-to-image) | GPT Image 2.6 Sunburst is 1st, 2.5 Sunburst is 3rd |
| Image edit | [Arena](https://benchmarklist.com/arenas/arena_ai_image_edit/) | GPT Image 2.5 Sunburst is 1st |
| Image edit | [Artificial Analysis](https://artificialanalysis.ai/image/leaderboard/editing) | GPT Image 2.5 Sunburst is 4th, too close to the top to separate |
| Video from text | [Arena](https://benchmarklist.com/arenas/arena_ai_text_to_video/) | Muse Video 2 is 1st, Gemini Omni Flash 1.2 is 2nd |
| Video from text | Artificial Analysis | Muse Video 2 is 1st, PixVerse V7 is 2nd |
| Animate a photo | [Artificial Analysis](https://artificialanalysis.ai/video/leaderboard/image-to-video) | PixVerse V7 and HappyWan share 1st, MAGI-2 is 5th |
| Animate a photo | [Arena](https://benchmarklist.com/arenas/arena_ai_image_to_video/) | Muse Video 2 is 1st. PixVerse V7 and HappyWan are not listed yet |
| Edit a video | [Arena](https://benchmarklist.com/arenas/arena_ai_video_edit/) and [Artificial Analysis](https://artificialanalysis.ai/video/leaderboard/video-editing) | Muse Video 2 is 1st in both. HappyWan shares 2nd in Artificial Analysis |
| Voiceover | [Artificial Analysis](https://artificialanalysis.ai/text-to-speech/leaderboard) | ElevenLabs v4 Turbo is 2nd |

The Arena links open a public copy of its boards. Seedance 2.6 and Kling 4.5 Preview are in AdFlex but too new to be ranked, so they are not picks yet.

A ranking shows what people preferred on average. It doesn't promise an exact label, a face or a dialect. Always check the result.
