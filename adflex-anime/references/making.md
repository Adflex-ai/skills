# Making the sheet and the film

The steps in order, with the settings that were tested.

## Steps

1. **Series**. It keeps the settings for every clip in it. Continue one from `list_anime_series`, or `create_anime_series` with a short name, `aspect_ratio` and `style_id` (`null` when you write the shots yourself, see "Direct it" in `SKILL.md`).
2. **Design sheet.** Draw it as below. Look at it yourself with `inspect_media`: the same face in every panel, hands, the product and its label, no writing. Then show the sheet with the sheet form in `SKILL.md`, and wait for the yes.
3. **Draft.** `gen_anime_clip` with the approved sheet as `start_frame_url`, your written scene as `prompt`, `duration`, and `quality: "480p"`. It takes a few minutes; follow it with `get_anime_clip_status`. **One draft is enough:** a scene written shot by shot comes out nearly the same every time. Don't offer more to choose from.
4. **Trim the sheet off**. The clip opens on the sheet, for a blink or for a whole second. Look at 0.2, 0.4, 0.6, 0.8, 1, 1.2 and 1.4 seconds with `inspect_video` and take the first one that shows the film. Then `assemble_video_clips` with that one clip, that second as `start_seconds` in `clip_trims`, and `audio_mode: "preserve"`. It keeps its 24 pictures a second. Refused right after the draft? Wait half a minute and send it again with a new `operation_id`.
5. **Sharper, only when they ask.** The 480p film is enough to watch and to decide. Offer more when they ask for it, or once, when they like the film and want to post it or advertise with it: on a full phone screen 480p looks soft. Give its price first, and never start it unasked. Trim and join first, sharpen last.
   - **Sharpen it** first: `gen_video` with `task_type: "video_upscale"`, the finished film as `source_url`, `quality_tier: "1080p"`, **`fps: 24`** and a short `prompt` such as "The same film, sharper". You get the same film with clean lines. Without `fps` it comes back with 30 pictures a second and invented ones in between. Only a film joined from several parts already has 30: there write `fps: 30`. Look at a face and the label once more before you show it.
   - **Render it again:** `render_anime_clip`, within 14 days of the draft, then trim it at the same second. Only for someone who wants the sharpest there is.

## The design sheet

The clip sees one picture only. In a scene with many angles, one view of a face isn't enough, and what isn't there gets invented. So draw one picture with four to six clean panels:

- the hero, full figure from the front, and the face again, large;
- the second person, or the product;
- the thing that moves: a scooter, a cup, a sword;
- the place, empty, with its light;
- the big thing of the surprise.

Use `gen_image` with `task_type: "create_from_scratch"`, `model_id: "gpt-image-2-5-flare"`, `quality_tier: "high"` (small panels need it) and `attach_brand_logo: false`, and **always pass `aspect_ratio`**: the clip takes its shape from the sheet. Write that every panel is drawn by the same hand, how it is drawn, which color belongs to whom, and "no numbers, no writing".

- **A real product or person:** the same call with `task_type: "combine_multiple"`, the photo in `reference_roles` as `product` or `identity`, and a `preserve` list of what must not change (shape, colors, label). For a product add `product_identity: "exact"`, and give it a large panel of its own.
- **The same people in a new place:** the same call with `task_type: "character_consistency"` and the approved sheet as `character`.

Write what the eye sees, not one word for it: "the sword fully inside its black scabbard, only the red handle showing", not "a sheathed sword".

## Shorter ways

- **In a hurry:** skip the picture. Give `gen_anime_clip` the "until" sentence with a few details, up to 1,500 characters, with `style_id`, `genre_id`, `palette_id`, `tempo_id` and `quality: "480p"`. AdFlex writes the shots and draws the first frame itself.
- **Only a picture or a character:** `gen_anime_clip` with `kind: "image"` (Anime Cast), in the shape they need (1:1 for a profile). No video plan.

The user's own drawing, a saved AI Influencer, a product that must end sharp: see "Special cases" in `looks-and-fixes.md`.
