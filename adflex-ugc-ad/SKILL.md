---
version: 0.2.0
name: adflex-ugc-ad
description: |
  Make a creator-style (UGC) video ad with AdFlex: a person talking to
  the phone about a product, in the customer's dialect, vertical,
  natural, not a studio film. Four formats: review, unboxing, demo,
  problem and solution. Use when: "make a UGC ad", "UGC video for my
  product", "a creator trying our cream", "unboxing video", "TikTok
  style ad", "someone reviewing our app", "فيديو UGC", "إعلان يوجيسي",
  "بنت بتجرب المنتج", "فيديو فتح علبة", "ريفيو للمنتج", "إعلان ستايل تيك
  توك". Also for changes to one: "same ad, another opening". Chain with
  adflex-brand for product facts, adflex-video-edit to finish and
  adflex-social-publish to post. NOT for: a presenter, spokesperson or
  narrated film (use adflex-talking-ad), swapping a person or product in
  an existing video (use adflex-video-remix), or a full campaign (use
  adflex-product-campaign).
argument-hint: "[product photo or link] [review | unboxing | demo | problem-solution] [dialect]"
---

# AdFlex UGC Ad

A UGC ad should look like a real person filmed it on a phone and sound like your customer talks. It wins when the first two seconds stop the scroll, the product is clearly visible, and nothing in it is invented.

## Step 0: Connection

1. If no AdFlex tools (such as `list_businesses`) are available, ask the user to add the connector, then stop:
   - Claude Code: `claude mcp add --transport http --scope user adflex https://api.adflex.ai/api/mcp`, then `/mcp` to sign in.
   - Other clients: add the HTTP MCP server `https://api.adflex.ai/api/mcp` and sign in.
2. On an auth or scope error, ask the user to reconnect AdFlex with `/mcp`.
3. With more than one business, call `list_businesses` once and pass `business_id` everywhere. Never guess a brand.

## 1. Brief: at most three short questions

Take what you can from the conversation, the product link (`read_creative_references`) and the library. Ask only what is still missing, one at a time, with ready options:

| Missing | Ask | If they don't mind |
|---|---|---|
| Product photo | "Send one clear photo of the product, or its link." | Needed. Don't invent the product |
| Format | "Review, unboxing, demo, or problem and solution?" | Demo |
| Dialect | "Who is it for: Saudi, Gulf, Levantine, Egyptian, or English?" | Must be answered for Arabic. Take it from the brand only when it is stated there |

Don't ask about the rest. Use: vertical 9:16, 12 to 20 seconds, 2 or 3 clips, one person, natural light at home.

## 2. Pick the format

| Format | The story | Best for |
|---|---|---|
| **Review** | Holds it, says what they notice, says who it suits | Beauty, food, apps |
| **Unboxing** | Opens the box, first reaction, shows what is inside | Gifts, gadgets, fashion |
| **Demo** | Uses it in one real moment, shows the result you can see | Tools, kitchen, cleaning, apps |
| **Problem and solution** | Shows the annoying moment, then the product fixing it | Services, home, everyday products |

Read `references/formats.md` for the beats, a sample script and the shot list of each format.

## 3. Write the script

- Short spoken lines, 8 words or fewer, in the chosen dialect. Not formal Arabic unless asked.
- Line 1 is the hook. Offer **three hooks** and mark the one you suggest.
- Then: the product in use, one true fact, and a simple last line ("link in bio", "order today").
- Only facts from the user or the product page. No invented price, result, number or ingredient.
- Keep any line the user wrote word for word.

**It must stay honest.** The person is AI-made, so they are a presenter, not a customer. Don't write "I've used it for a month", "it cleared my skin" or a fake star rating. Say what can be seen or what the brand states: "the cap clicks shut", "they say it lasts 12 hours". If the user has a real customer quote, use it as the brand's quote. Tell the user once that many platforms ask to label AI-made people.

## 4. Choose how the person speaks

| Situation | Way |
|---|---|
| Each clip has one line, no special voice needed | **Native speech:** one `gen_video` per line on Gemini Omni Flash 1.2, up to 15 s, with the exact line in the prompt |
| A set voice, a saved AI Influencer, or the brand's own voice | **Recording first:** one `gen_voiceover` per line, then one `gen_video` per line driven by that audio |
| Hands only, no face | One voice over silent clips, mixed at the end |

With native speech, the voice can change from clip to clip. For the same voice in every clip, use "recording first", or a voice changer Workflow (adflex-workflows).

Models for each way are in `references/best-models.md`. Full recipes and prompts are in `references/production.md`.

## 5. Make it

1. **Show everything once:** format, script, shot list, model, total credits and a cheaper option. Wait for a yes.
2. **First image.** `gen_image` (`combine_multiple`, or `edit_existing` from the product photo) with the person holding the **real** product, 9:16. Review it with the user. This image decides the face, the room and the label for the whole ad.
3. **Clips.** One line and one action per clip. Pass the approved image as the first frame or as a reference, as the model accepts. Change the framing between clips: medium, close on the hands, medium.
4. **One or two product close-ups** from the product photo, with a small sound or a voice line over them.
5. **Finish** (free): `assemble_video_clips` with `audio_mode=preserve` and `resolution: "1080p"`, cutting silence at both ends. Music is optional: `mix_audio_to_video` at about -22 dB under the voice.

## 6. Check before you deliver

- Is the product the right shape and color, with a readable label, **from the first second to the last** of every clip? Look at several moments, not only the first frame.
- Are the words right, and is the sound loud enough? `inspect_audio` with `expected_texts` (free). It can't judge accent, so ask the user to listen.
- Are the hands, teeth and eyes normal? `inspect_video` at a few moments.
- Does it look like a phone video, not a studio film?
- No invented subtitles or signs in the picture.

Say what you checked and what you couldn't. Fix the cheapest way: trim first, then redo only the bad clip, with a new price and a new yes.

Then offer one next step: a second version with another hook, or a post (adflex-social-publish). **If the user also wants it posted, load adflex-social-publish before any posting tool.** A yes to a price is never a yes to post.

## Credits and approval

1. Call the paid tool with a stable `operation_id` and **without** `confirm_credits`. Small actions may run automatically within the connection's daily allowance. Everything else returns a price.
2. Show the price once with what will be made. Wait for a yes.
3. Repeat the **exact same call** with `confirm_credits` set to the approved amount. A changed script, count or quality needs a new price.
4. `confirm_credits: 0` only checks the price. After a timeout, reuse the `operation_id` or poll `get_generation_details`. Never start the job again.
5. When something ran automatically, say what it cost.

## Rules

- **Consent.** A real person's face needs their permission. Never imitate a celebrity, a known creator or a real customer.
- **Health, money and children:** use only the claims the user can prove, in their exact words.
- **No extra paid takes** without a yes.
- Reply in the user's language and dialect, briefly. Prompts in English, spoken lines in their own script. No JSON, IDs or tool names in chat.

## References

- `references/formats.md`: the four formats, with beats, hooks, Arabic samples and shot lists.
- `references/production.md`: prompts, the phone look, speech recipes, multi-clip voice, and fixes.
- `references/best-models.md`: which model for which job, with sources.
