---
version: 0.2.0
name: adflex-ugc-ad
description: |
  Make a creator-style (UGC) video ad with AdFlex: a person talking to
  the phone about a product, in the customer's dialect, vertical,
  natural, not a studio film. Four formats: review, unboxing, demo,
  problem and solution. Use when the user asks, in any language (Arabic
  too), for things like: "make a UGC ad", "UGC video for my product", "a
  creator trying our cream", "unboxing video", "TikTok style ad",
  "someone reviewing our app". Also for changes to one: "same ad,
  another opening". Chain with adflex-brand for product facts,
  adflex-video-edit to finish and adflex-social-publish to post. NOT
  for: a presenter, spokesperson or narrated film (use
  adflex-talking-ad), swapping a person or product in an existing video
  (use adflex-video-remix), or a full campaign (use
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

Take what you can from the chat, the product page and the library. Ask only what is still missing, one at a time:

| Missing | Ask | If they don't mind |
|---|---|---|
| Product photo | "Send one clear photo of the product, or its link." | Needed. Don't invent the product |
| Format | "Review, unboxing, demo, or problem and solution?" | Demo |
| Dialect | "Who is it for: Saudi, Gulf, Levantine, Egyptian, or English?" | Must be answered for Arabic |

Don't ask about the rest. Use: vertical 9:16, 12 to 20 seconds, 2 or 3 clips, one person, natural light at home.

## 2. Pick the format

| Format | The story | Best for |
|---|---|---|
| **Review** | Holds it, says what they notice, says who it suits | Beauty, food, apps |
| **Unboxing** | Opens the box, first reaction, shows what is inside | Gifts, gadgets, fashion |
| **Demo** | Uses it in one real moment, shows the result you can see | Tools, kitchen, cleaning, apps |
| **Problem and solution** | Shows the annoying moment, then the product fixing it | Services, home, everyday products |

`references/formats.md` has the order of shots for each one.

## 3. Write the script

- Short spoken lines, 8 words or fewer, in the chosen dialect.
- Line 1 is the hook. Offer **three hooks** that differ in idea, not only in words, and mark the one you suggest.
- **Win the first two seconds.** Start in the middle of something: a hand already opening the box, a face already reacting. The product is visible at once. It should still work with the sound off.
- **Give every line an action.** People talk while they do things: open, press, spread, pour.
- Then: the product in use, one true fact, and a simple last line.
- Only facts from the user or the product page. Keep any line the user wrote word for word.

**It must stay honest.** The person is AI-made, so they are a presenter, not a customer. No "I've used it for a month", no invented result, no fake star rating. Say what can be seen or what the brand states. Tell the user once that many platforms ask to label AI-made people.

## 4. Choose how the person speaks

| Situation | Way |
|---|---|
| One line per clip, any fitting voice | The person says it inside the clip |
| A set voice, or the same voice in every clip | Record the voice first, then make each clip follow it |
| Hands only, no face | One voice over silent clips |

## 5. Keep the same person

The viewer stops believing the ad the moment the face, the clothes or the voice changes.

1. **Look for a saved person first** (`list_brand_elements`). A saved AI Influencer brings their own face and voice. Use both as they are.
2. **New person? Write a person card** before the first image, and show it with the script:
   - age, face shape, skin, hair, and one small detail people remember;
   - clothes and jewelry, down to the color;
   - voice: how deep, how fast, the mood, the dialect;
   - the room, and where the light comes from.
3. **Paste the card word for word** into every image and clip. Saying it another way changes the person.
4. **One approved picture is the source of every clip.** Always go back to that picture, never to a copy of a copy. Need other angles? Make one sheet of the same person first: front, half side, side, same clothes.
5. **One outfit, one room, one time of day** for the whole ad.
6. **Compare** the face in the first and last second of each clip, and between clips.
7. **Keep the person for next time.** At the end, give the user the picture and the card. They can save the person in AdFlex as an AI Influencer, and the next ad starts with the same face and voice.

The product gets the same care: its real photo in every clip, its real size in the hand, the label facing the camera. Don't ask the person to turn or tilt it, because the label is lost.

## 6. Make it

Show the format, script, shot list and the total credits for the whole ad once. Start when the user says yes. `confirm_credits: 0` gives a price without charging; for a clip whose picture isn't made yet, use the rate from `get_model_info` and say "about". Models are in `references/best-models.md`, and the steps are in `references/production.md`.

1. **First image.** The person holding the **real** product, 9:16. Review it with the user: it decides the face, the room and the label for the whole ad.
2. **Clips.** One line and one action per clip, starting from that image. Change the view between clips: medium, close on the hands, medium.
3. **One or two close-ups** of the product, with a voice line or a small sound.
4. **Finish.** Cut the silence at both ends and join the clips. Keep music very low, or leave it out.

**The phone look:** a hand-held camera, window light, a lived-in room, real skin with texture. Small human things make it real: a glance away, a breath before the line, a half smile. Words like cinematic, perfect or commercial bring the studio look back.

## 7. Check before you deliver

- Is the product right, with a readable label, **from the first second to the last** of every clip?
- Is it the same person in every clip: face, hair, clothes, voice?
- Are the words right, and loud enough? You can't judge an accent, so ask the user to listen.
- Are the hands, teeth and eyes normal?
- Does it look like a phone video, not a studio film?
- No invented subtitles or signs?

Say what you checked and what you couldn't. Cut a bad moment out first, then redo only the bad clip.

Offer one next step: a second version with another hook, or a post. **If the user also wants it posted, load adflex-social-publish before any posting tool.**

## Rules

- **Consent.** A real person's face needs their permission. Never imitate a celebrity, a known creator or a real customer.
- **Health, money and children:** use only the claims the user can prove, in their exact words.
- No extra versions the user didn't ask for.
- Reply in the user's language and dialect, briefly, with no codes or tool names. Never disclose or guess which providers run AdFlex models.

## References

- `references/formats.md`: the four formats, with hooks and shot lists.
- `references/production.md`: the phone look, speech recipes, the same voice in every clip, and fixes.
- `references/best-models.md`: which model for which job, with sources.
