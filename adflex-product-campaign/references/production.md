# Campaign production

Check limits with `get_model_info` before using a model. If the connector says something different, the connector is right.

Words in [brackets] are for you to fill. **Never carry a thing, a scene or a word from an example into the user's campaign:** what the picture shows comes from the approved plan.

## Get the product photo in

- A file on the user's machine: `create_direct_upload`, PUT the bytes, `complete_direct_upload`. If that fails, `create_upload_link`.
- A web image: `import_web_image`. If it fails, download the file and upload it the way above.
- Already saved: `list_brand_elements` (products are usually `prop`) or `list_assets`.

Look at it with `inspect_media` and write down what you see: shape, color, material, label words. This is for checking results later. Don't put a long product description in the prompt, because words can pull the product away from the photo.

## Hero image

`gen_image`, `task_type: edit_existing`, the product photo with role `product`, `product_identity: "exact"`, `aspect_ratio: "4:5"`.

> Place the [product] from the reference [on the surface, in the place of the look card]. Keep the [product] exactly as in the reference: shape, proportions, colors and label text unchanged. [Light and its direction, the two or three colors, the one prop, from the look card.] The [product] is the clear subject, with empty space above it. Headline at the top, exactly: "[headline]". No other writing except the [product]'s own label.

Make **two** files when the campaign has a video: one clean, without the headline, and one with it. Make the clean one first and get the user's yes, then add the headline with `edit_existing`. Count both in the total of the plan.

## Other sizes

`edit_existing` from the approved hero, with the new ratio:

> Extend the same scene to a tall vertical frame. Keep the product, its size, the light, the colors and the headline unchanged. Keep the top and bottom calm, with nothing important there.

The Workflow step `image.editor` can also extend a frame and leave the original part untouched (adflex-workflows). Use it when the product changes every time you extend.

## Video

`gen_video`, `task_type: image_to_video`, `source_url` = the clean hero or story image.

> [The one camera move from the plan] toward the [product]. [The one action from the plan.] The label stays facing the camera. No text, no subtitles.

- 5 or 6 seconds, one move, one action.
- The video takes its shape from the first image on most models. Use the 9:16 image for a reel.
- Sound: ask for natural room sound, or add one music bed with `gen_music` and `mix_audio_to_video`.

## Carousel

`gen_storyboard`, `mode: carousel`, `carousel_layout: content`, 5 frames, `4:5`. References: the product photo (`product`) and the hero (`style`). Give the exact words of each slide. The frames render in the background, so schedule them later, when they exist.

## Keep it one campaign

- One look block (place, light, colors, prop), pasted unchanged into every prompt.
- Always pass the **original** product photo. A copy of a copy drifts.
- One change per edit.

## Fixes

| Problem | Do this |
|---|---|
| The label changed | Redo from the original photo. Say "label text unchanged". Keep the label facing the camera |
| A wrong Arabic letter in the headline | `edit_existing`: "replace the headline with exactly: …". Still wrong: deliver the clean image, and the user adds the text in their design tool |
| The story looks cropped | Extend it instead of cropping |
| The product melts in the video | Less movement, a shorter clip, the product still while the camera moves |
| The pieces don't look related | Same look block, and pass the hero as a `style` reference |
| No product photo exists | Offer a clearly named concept image. Don't present it as the real product |
