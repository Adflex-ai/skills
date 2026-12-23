# Slide layouts

## Slide orders

**Content carousel**
1. Hook: the claim or question, large.
2. The problem, or the first point.
3. The second point.
4. Proof, or the offer.
5. The action.

**Product carousel**
1. The whole product.
2. A detail or texture.
3. In use.
4. Its size, or what is included.
5. The action. A price only if the user gave one.

**Storyboard**
Beginning, rising action, high point, close. One moment per picture, with the distance named: wide, medium or close.

**Moodboard**
One look across different subjects: colors, light, texture, letters.

## Keeping the subject the same

- Give the real photo of the product or person as the reference for all slides. Keep it separate from pictures that only show a style.
- No photo? Let the first slide set the look for the rest.
- A label can still come out a little different. Compare it with the photo.

## One continuous scene

For "continues from slide to slide", make **one** wide picture and cut it. The joins then match, because it is one image.

1. `gen_image` with `model_id: "gpt-image-2-5-sunburst"`, `quality_tier: "high"`, `aspect_ratio: "21:9"` (three 4:5 slides). One image. For two slides use `3:2`. For more than three, say that the scene can only join in groups of three.
2. Write the prompt as **one landscape photo**: one camera, one horizon, one path running edge to edge. Say where things stand in plain words ("near the left", "in the middle", "near the right"), with open scenery between them. Never write "slide", "panel", "third", "carousel" or "triptych": the model then draws separate frames.
3. Look at the wide picture before cutting. Gaps, borders or a break in the path mean it failed: say so and offer one retry.
4. Cut it into equal parts with your own image tool if you have one (ask first if it needs permission), each trimmed to 4:5. No subject may sit on a cut. If you can't cut files, give the wide picture and say where to cut.
5. To post the slides, upload the cut files first. The wide picture's own link is not a slide.

## Common problems

| Problem | Do this |
|---|---|
| It is still working | Wait and check again. Never start the same set twice |
| Finished slides are hard to find | Look in the library with `list_assets` |
| The subject changes between slides | Add its real photo as a reference |
| Wrong words on one slide | `edit_storyboard_scene` with the exact text |
| The feed refuses the shape | Make it again at 4:5, or post it as stories |
| The user wants one image with several panels | That is one image: use adflex-generate |
| The user wants the slides to move | Each finished slide can start a video: use adflex-generate |
