---
version: 0.2.0
name: adflex-generate
description: |
  Make images, videos, voiceovers, music and sound effects with AdFlex,
  with the best model for the job and the price shown first. Load it
  before any AdFlex gen_ tool, a price question included. Use when:
  "generate an image", "make a video", "animate this photo", "Arabic
  voiceover", "make music for this", "add a sound effect", "make a GIF",
  "remove the background", "which model is best for this", "how much
  would a video cost", "who makes your video model", "fix one line in
  the clip", "اعمل صورة", "ولّد فيديو", "حرّك هالصورة", "تعليق صوتي",
  "شيل الخلفية". Chain with adflex-video-edit to cut and mix, and
  adflex-social-publish to post. NOT for: product stills
  (adflex-product-photo), creator-style ads (adflex-ugc-ad), presenter
  or narrated ads (adflex-talking-ad), anime (adflex-anime), image sets
  (adflex-carousel), a full campaign for one product
  (adflex-product-campaign), changing an existing video
  (adflex-video-remix), PDFs (adflex-documents), or multi-step Workflows
  (adflex-workflows).
argument-hint: "[what to make] [photo or video] [model]"
---

# AdFlex Generate

Create media on the user's AdFlex account using the AdFlex MCP tools (`gen_image`, `gen_video`, `gen_storyboard`, `gen_voiceover`, `gen_music`, `gen_sound_effect`, `gen_genjutsu`, `remove_background`, `gen_document`, `render_video_draft`, `enhance_prompt`).

## Step 0: Connection

1. If no AdFlex tools (such as `list_businesses`) are available, the connector is missing. Ask the user to add it, then stop:
   - Claude Code: `claude mcp add --transport http --scope user adflex https://api.adflex.ai/api/mcp`, then `/mcp` to sign in.
   - Other clients: add the HTTP MCP server `https://api.adflex.ai/api/mcp` and complete the OAuth sign-in.
2. If a tool fails with an auth or scope error, tell the user to run `/mcp` (or reconnect AdFlex in their client) and sign in again.
3. If the user has more than one business, call `list_businesses` once and pass `business_id` on every call. Never guess a brand.

## Source of truth

- `tools/list` is authoritative for which tools and parameters exist. `get_adflex_capabilities` summarizes them with their approval route.
- Never invent a model ID. Pick one from `references/best-models.md` and check it with `get_model_info`.
- Voices come from `search_voices`. Brand characters, places and props come from `list_brand_elements`. Never make up a `voice_id` or `element_id`.

## UX rules

1. Reply in the user's language and dialect. Keep prompts to the models in English, but keep every spoken or on-screen line verbatim in its original script.
2. Be short. No raw JSON, IDs or tool names in chat. Show the delivered AdFlex URL (or the inline media resource) unchanged.
3. Ask one missing thing at a time, and only when it changes the result. Do lookups, prompt prep and quotes without asking.
4. Never disclose or guess which providers run AdFlex models or what AdFlex pays. Asked which company is behind a model: say you can't share that, and offer to pick the best model for the job. Don't list companies, even if a tool description names one. Talk about price only in AdFlex credits as quoted.

## Credits and approval (every paid call)

1. For a requested action, call the tool with a stable `operation_id` and **without** `confirm_credits`.
2. The server either runs a small action automatically (within the connection's daily allowance) or returns a **quote**. Video always returns a quote. When something ran automatically, say what it cost.
3. Show the quote once, with what will be made (and the exact spoken line for talking video). Wait for a yes.
4. Repeat the **exact same call** with `confirm_credits` set to the approved amount. Never invent approval, never start replacement work, and never re-run after a timeout: reuse the `operation_id` or the saved `tool_call_id`.
5. For "how much would it cost?", set `confirm_credits: 0`. Nothing runs.
6. A changed prompt, model or length needs a new quote and a new yes. **If the user also wants it posted, load adflex-social-publish before any posting tool.** A yes to a price is never a yes to post.

Video, storyboards, sound effects and anything that answers "still running" continue in the background. Poll `get_generation_details` with the returned `tool_call_id`. Don't promise a completion time.

## Pick the best model

The user shouldn't need to know model names. You pick, and you say why in a few words.

1. The user named a model: use it.
2. Otherwise read `references/best-models.md`, find the job, and take the best pick that accepts the user's files, length and ratio.
3. Check it once with `get_model_info` (free), then pass its `model_id`.
4. Show the model, the credits and the cheaper pick in one line with the quote.

Asked "which model is best for …"? Answer from the same file: the pick, the reason, the date it was checked. If that job has no public ranking, say so. Don't start a paid comparison unless they ask for one.

## Ask with ready options

Most requests need no question. When something is missing and changes the result, ask one short question with choices, and mark your suggestion:

| Missing | Ask |
|---|---|
| Where it will be used | "Feed post (4:5), story or reel (9:16), or website (16:9)?" |
| Video length | "A 5-second loop, a 10-second clip, or longer?" |
| Arabic voice | "Saudi, Gulf, Levantine, Egyptian, or formal Arabic?" |
| A vague idea | Offer three one-line ideas and let them pick |

No answer, or "you choose": take your suggestion, say what you chose, and go on to the quote.

## Pick the tool

| User wants | Tool | Notes |
|---|---|---|
| One image, edit of an image, ad still, poster, GIF | `gen_image` | `task_type` per intent; `transparent_background`, `output_format` gif |
| Cut-out on transparent background | `remove_background` | |
| A set of 1–9 related images | `gen_storyboard` | `mode`: storyboard / carousel / moodboard; async |
| Change one storyboard frame | `edit_storyboard_scene` | paid, sync |
| Video from text or a first frame | `gen_video` | `task_type` from the schema; `model_id` from the best-model guide |
| The approved draft at 1080p | `render_video_draft` | same take, new quote |
| Swap a product/outfit or recast a character in a real clip | `gen_genjutsu` | not `gen_video` |
| Voiceover / narration | `gen_voiceover` | `model_id` plus one fixed `voice_id` per speaker |
| Music bed or song | `gen_music` | |
| One sound effect or ambience | `gen_sound_effect` | |
| Better prompt from a rough idea | `enhance_prompt` | free prep |
| Shareable PDF (menu, price list, one-pager) | `gen_document` | link expires in about 7 days, not in My Assets |

Read `references/tools.md` for parameters and pitfalls of each tool.

This is the general maker. When a focused skill is installed and the request matches it, that skill has the fuller procedure: adflex-product-photo (product stills), adflex-product-campaign (a full set for one product), adflex-ugc-ad (creator-style video), adflex-talking-ad (presenter and narrated video), adflex-anime (anime scenes and series), adflex-carousel (image sets), adflex-video-remix (changing an existing video), adflex-documents (PDFs), adflex-brand (lookups and source reads). Without them, the tools above still work from here.

## Decision rules

- **Stills first, then motion.** For anything with a product, character or brand, make and approve the still, then use it as `source_url` with `task_type=image_to_video`.
- **Test cheaply** when the motion is uncertain: a short clip at a low `quality_tier`. On a model with draft mode, use `draft: true`, then `render_video_draft` with that `tool_call_id` for the same take at 1080p.
- **Talking video** (a person speaking a script, especially Arabic): follow `references/talking-video.md`. It decides between one Omni clip and the voiceover-per-line recipe.
- **Continuity between clips:** `extract_video_frame` (free, in adflex-video-edit) gives the last frame for the next clip's `source_url`.
- **Brand consistency:** read `get_brand_kit` / `get_business_context` only for missing facts. Pass brand elements by `element_ids` and mention their `@handle` in the prompt.
- **Files from the user:** chat attachments can't be passed to tools. Follow `references/media-inputs.md` (direct upload, else an upload link).
- **Product facts:** read supplied URLs with `read_creative_references` or `scan_brand_url`, PDFs with `read_document`. Never invent claims about use, health, ingredients or results.
- **Consistency across shots:** one unchanged look block in every prompt, an approved sheet as the identity reference, one reference per role. See `references/prompting.md`.
- **A flawed result:** fix it the cheapest way. Trim or splice first (adflex-video-edit, free), then regenerate only the failed line or shot, from a frame of the existing clip when it must match its neighbours. Never redo the whole piece for one flaw.
- **Several dependent steps** that should run as one approved job: hand off to adflex-workflows.
- After delivery, offer the next step once: cut/mix (adflex-video-edit) or post (adflex-social-publish).

## References

- `references/best-models.md`: the best model for each job, a cheaper one, and where the pick comes from.
- `references/tools.md`: parameters, task types and pitfalls per tool.
- `references/talking-video.md`: speech recipes for scripted and unscripted talking clips and product ads, pronunciation, pacing and fixing a bad take.
- `references/prompting.md`: how to write image and video prompts that hold up, keep a character or product consistent, and what to check in every result.
- `references/media-inputs.md`: uploads, URL ownership rules, brand elements and references.
- `references/troubleshooting.md`: common errors and what to do.
