---
version: 0.2.0
name: adflex-video-remix
description: |
  Change a video that already exists with AI in AdFlex: swap a product
  or outfit, replace the person, give new speech with matched lips, copy
  its moves onto a character, change the look, continue it, or upscale
  it. Use when the user asks, in any language (Arabic too), for things
  like: "put our product in this reel", "replace the person with our
  character", "lip sync this video", "dub this video to Arabic", "make
  him say this instead", "do this dance with my character", "make this
  clip anime style", "continue this video", "upscale this clip". Chain
  with adflex-video-edit to import and trim. NOT for: trims, joins or
  mixing (use adflex-video-edit), changing only the voice (use
  adflex-workflows), a new anime scene (use adflex-anime), or a new
  video from text or a photo (use adflex-generate).
argument-hint: "[source video] [what changes] [reference images or speech] [what must stay]"
---

# AdFlex Video Remix

A video goes in, a changed video comes out. The skill is in changing one thing well and leaving everything else alone.

## Step 0: Connection

1. If no AdFlex tools (such as `list_businesses`) are available, ask the user to add the connector, then stop:
   - Claude Code: `claude mcp add --transport http --scope user adflex https://api.adflex.ai/api/mcp`, then `/mcp` to sign in.
   - Other clients: add the HTTP MCP server `https://api.adflex.ai/api/mcp` and sign in.
2. On an auth or scope error, ask the user to reconnect AdFlex with `/mcp`.
3. With more than one business, call `list_businesses` once and pass `business_id` everywhere. Never guess a brand.

## 1. Get the real video

- Use the user's own file, or a public Reel or YouTube link. TikTok links can't be read, so ask for the file.
- For a new product or person, ask for clear photos: front view, good light, nothing covering them.
- Can't get the video? Ask for the file. Never make a similar one and call it an edit.

Use only clips the user has the right to change.

## 2. Say what changes and what stays

Write one line for each before you start: the person, the product and its label, the place, the camera, the action, the sound. Keep to it.

Not sure what they want? Ask one question: "Replace the person, change only what they say, or copy the moves onto someone new?"

## 3. Pick the way

| The user wants | The way |
|---|---|
| Another person in the clip | AdFlex Genjutsu (`gen_genjutsu`), recast |
| Another product, object or outfit | AdFlex Genjutsu (`gen_genjutsu`), swap |
| Another look, color or style | A video edit |
| New words with matching lips, or a dub | Record the new voice first, then lip sync |
| The same moves on another character | Motion transfer |
| Another voice, same words | adflex-workflows |
| A longer clip | Extend it |
| A sharper clip | Upscale it |
| Only a cut, join or mix | adflex-video-edit |

Swapping a person or a product is always AdFlex Genjutsu, not a normal video edit. It has no model to choose. For the rest, take the pick in `references/best-models.md`. A model the user names always wins. `references/operations.md` has the steps for each way.

## 4. Do it well

- **Trim first.** Work only on the part that needs the change.
- **Good source, good result.** One person, face toward the camera, steady light.
- **Photos that agree.** All reference photos show the same person or product, with the most important one first. Best is a photo from the same angle and in similar light as the clip.
- **For a person,** give the face from the front, the half side, and the full body in the clothes they should wear.
- **For a product,** give the side that the camera sees, and say its real size. A tall bottle can't replace a flat box in the same hand.
- **Look for the hard moments first:** a hand crossing the face, a fast turn, the product leaving the picture. Cut around them, or try the hardest three seconds first.
- **Match the scene:** the new thing takes its light, shadow and blur from the clip, not from the photo.
- **Several clips of one story?** Use the same photos and the same words for each, so the person stays the same.
- **Keep the original shape** and the original sound, unless they ask otherwise.
- **For a dub,** show the new words first and wait for an OK. Keep them about as long as the original.

## 5. Check it

Compare it with the original:

- Is the new person or product there, and the old one gone, in every moment?
- Is the rest of the scene the same: place, camera, action?
- Do hands touch things in a believable way?
- Is the sound still there, and do the lips match?

Say plainly what isn't perfect. An exact label or a frame-perfect copy can't be promised. If it was refused or came out wrong, read why and change the photo or the clip that caused it. Don't just send the same thing again.

## Rules

- **Consent.** No real person is replaced, dubbed or given new words without their permission. Never make a public figure say something.
- **If the user also wants it posted, load adflex-social-publish before any posting tool.**
- Reply in the user's language, briefly, with no codes. Never disclose or guess which providers run AdFlex models.

## References

- `references/operations.md`: the steps for each way, with checks and common problems.
- `references/best-models.md`: the best model for each job, a second pick, and where the pick comes from.
