---
version: 0.3.0
name: adflex-generate
description: |
  Make images, videos, voiceovers, music and sound effects with AdFlex,
  with the best model for the job. Load it before any AdFlex gen_ tool.
  Use when the user asks, in any language (Arabic too), for things like:
  "make a video of our shop", "create a poster image", "bring this photo
  to life", "Arabic voiceover", "make music for this", "add a sound
  effect", "make a GIF", "remove the background", "which model is best
  for this", "who makes your video model", "fix one line in the clip".
  Chain with adflex-video-edit to cut and mix, and adflex-social-publish
  to post. NOT for: product stills (adflex-product-photo), creator-style
  ads (adflex-ugc-ad), presenter or narrated ads (adflex-talking-ad),
  anime (adflex-anime), image sets (adflex-carousel), a full campaign
  for one product (adflex-product-campaign), changing an existing video
  (adflex-video-remix), PDFs (adflex-documents), or multi-step Workflows
  (adflex-workflows).
argument-hint: "[what to make] [photo or video] [model]"
---

# AdFlex Generate

Turn a request into a finished image, video, voiceover, song or sound that is ready to use. The tools explain their own settings. This skill is about choosing well and checking the result.

## Step 0: Connection

1. If no AdFlex tools (such as `list_businesses`) are available, the connector is missing. Ask the user to add it, then stop:
   - Claude Code: `claude mcp add --transport http --scope user adflex https://api.adflex.ai/api/mcp`, then `/mcp` to sign in.
   - Other clients: add the HTTP MCP server `https://api.adflex.ai/api/mcp` and complete the OAuth sign-in.
2. If a tool fails with an auth or scope error, tell the user to run `/mcp` (or reconnect AdFlex in their client) and sign in again.
3. If the user has more than one business, call `list_businesses` once and pass `business_id` on every call. Never guess a brand.

## 1. Understand the request

Most requests need no question. When something is missing and changes the result, ask one short question with choices, and mark your suggestion:

| Missing | Ask |
|---|---|
| Where it will be used | "Feed post, story or reel, or website?" |
| Video length | "A 5-second loop, a 10-second clip, or longer?" |
| Arabic voice | "Saudi, Gulf, Levantine, Egyptian, or formal Arabic?" |
| A vague idea | Offer three one-line ideas and let them pick |

No answer, or "you choose": take your suggestion, say what you chose, and go on.

For a business, read the brand first (`get_brand_kit`, `get_business_context`) and use its colors, letters and tone. Product facts come from the user or their page. Never invent a claim.

## 2. Choose the size

| Where it goes | Shape |
|---|---|
| Instagram or Facebook feed | 4:5 |
| Story, reel, TikTok, Shorts | 9:16 |
| Website, YouTube, presentation | 16:9 |
| Profile picture, square post | 1:1 |

## 3. Choose the best model

The user shouldn't need to know model names. You pick, and you say why in a few words.

1. The user named a model: use it.
2. Otherwise read `references/best-models.md`, find the job and take the best pick that fits the user's files, length and shape.
3. Check once with `get_model_info` that it is available.

Asked "which model is best for …"? Answer from the same file: the pick, the reason, and the date it was checked. If that job has no public ranking, say so.

## 4. Use the skill made for the job

| The user wants | Skill |
|---|---|
| A product photo | adflex-product-photo |
| A full set for one product | adflex-product-campaign |
| A creator-style ad | adflex-ugc-ad |
| A presenter or a narrated ad | adflex-talking-ad |
| Anime | adflex-anime |
| Several matching images | adflex-carousel |
| A change to an existing video | adflex-video-remix |
| A PDF | adflex-documents |
| Several steps as one job | adflex-workflows |

Not installed, or nothing fits? Make it from here with `gen_image`, `gen_video`, `gen_voiceover`, `gen_music` or `gen_sound_effect`.

## 5. Make it well

- **Picture first, then motion.** For a product, a person or a brand, make the still and get the user's OK. Then bring it to life.
- **Describe what the eye sees,** in this order: who or what, doing what, where, the light and its direction, the distance, the mood. Real things, not praise: "steam in warm side light", not "beautiful".
- **For a video,** start with the camera and the action. One camera move, one action, and a clear end. When it starts from a picture, describe only the movement.
- **For a voice,** choose it by dialect, age and mood, and say how the line should feel.
- **For music,** say the mood, the instruments, the speed, a start without a wait, and a clean end.
- **Keep what is real.** Use the user's own photo of the product or person, and say what must not change.
- **Keep people and products the same.** Write a short card once: face, hair, clothes and voice for a person; shape, color and label for a product; colors and light for the look. Paste it word for word every time, and start each piece from the same approved picture. A person saved in AdFlex (`list_brand_elements`) keeps their face and voice.
- **Think in a set.** The next piece should look like it came from the same day and the same camera.
- **Exact words stay exact.** Give any spoken or written line word for word, in its own script.
- **Unsure about the motion?** Try a short, simple version first.
- **A person speaking,** above all in Arabic, needs its own recipe: `references/talking-video.md`.

`references/prompting.md` shows how to write a request that works, and `references/tools.md` has the details of each tool.

## 6. Check before you show

- Does it show what the user asked for?
- Are faces, hands and the product right, from the first moment to the last?
- Is every word spelled right? Is there no invented writing or logo?
- Is the shape right for the place it will be used?

Something is wrong? Make the smallest fix: cut a bad moment out first (adflex-video-edit), then redo only the part that failed. Never redo the whole piece for one flaw.

## 7. Deliver

Show the result and say plainly what isn't perfect. Offer one next step: edit it, or post it. **If the user also wants it posted, load adflex-social-publish before any posting tool.**

Reply in the user's language and dialect, briefly, with no codes or tool names. Never disclose or guess which providers run AdFlex models. If asked, say you can't share that, and offer to pick the best model for the job.

## References

- `references/best-models.md`: the best model for each job, a second pick, and where the pick comes from.
- `references/prompting.md`: how to describe images and videos, and keep a person or product the same.
- `references/talking-video.md`: speech recipes, pronunciation, pacing and fixing a bad take.
- `references/media-inputs.md`: how to use the user's own files.
- `references/tools.md`: details of each tool.
- `references/troubleshooting.md`: common problems and what to do.
