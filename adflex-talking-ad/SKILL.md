---
version: 0.3.0
name: adflex-talking-ad
description: |
  Make a polished spoken video with AdFlex: a presenter or spokesperson,
  a narrated product film, or a short film with dialogue, with one
  steady voice and matched lips. Strong on Arabic dialects. Use when the
  user asks, in any language (Arabic too), for things like:
  "spokesperson video", "talking head ad", "presenter for our clinic",
  "narrated product video", "ad with a voiceover", "30 second ad with
  dialogue", "make her say this line". Chain with adflex-brand for
  facts, adflex-product-photo for the product still, and
  adflex-video-edit to finish. NOT for: creator-style UGC, reviews or
  unboxing (use adflex-ugc-ad), new speech or lip sync on a video that
  already exists (use adflex-video-remix), only an audio file (use
  adflex-generate), or silent clips (use adflex-generate).
argument-hint: "[message or product] [who speaks] [language or dialect] [length]"
---

# AdFlex Talking Ad

In a talking ad, speech decides everything: who says what, in which voice, and for how long. Get the words and the voice right first, then build the pictures around them.

## Step 0: Connection

1. If no AdFlex tools (such as `list_businesses`) are available, ask the user to add the connector, then stop:
   - Claude Code: `claude mcp add --transport http --scope user adflex https://api.adflex.ai/api/mcp`, then `/mcp` to sign in.
   - Other clients: add the HTTP MCP server `https://api.adflex.ai/api/mcp` and sign in.
2. On an auth or scope error, ask the user to reconnect AdFlex with `/mcp`.
3. With more than one business, call `list_businesses` once and pass `business_id` everywhere. Never guess a brand.

## 1. Brief

Take what you can from the chat, the product page and the brand. Ask only for what is missing, one thing at a time:

- **Facts.** Only what the user or their page says. Never invent a use, an ingredient, a result or a price.
- **Audience and dialect.** If it isn't clear, ask: "Saudi, Gulf, Levantine, Egyptian, or formal Arabic?"
- **Speaker.** "A person on camera, or only a voice over the pictures?" The person can be from a photo, a saved character, or new.
- **Shape and length.** 9:16 unless they ask for another. 15 to 30 seconds suits most ads.

An ad that looks filmed on a phone, a review or an unboxing belongs to adflex-ugc-ad.

## 2. Write the script

- Short lines, 8 words or fewer, the way people really talk.
- Order: the strongest fact first, the product name, the product in use, the occasion, then one clear action. No greeting, no filler.
- Count about 0.6 seconds a word, plus two seconds of air. Too long? Cut words, never speed up the voice.
- Read it aloud. A line you stumble on gets shorter.
- For each line, write what the person does while saying it.
- Keep any line the user wrote word for word.

Show the script and the plan together, once, before you make anything. A changed line needs a new OK.

## 3. Choose how it speaks

| The ad | The way |
|---|---|
| One line, one clip, any fitting voice | The person says it inside the clip |
| Several lines, or one set voice | Record the voice first, then make each clip follow its recording |
| One photo of a person and one recording | Bring the photo to life with the recording |
| Nobody on camera | One voice over the pictures |
| A video that already exists | adflex-video-remix |

Read `references/speech-methods.md` for the steps of each way, and `references/best-models.md` for the model. A model the user names always wins.

## 4. Keep the same speaker

1. **Look for a saved person first** (`list_brand_elements`). A saved AI Influencer brings their own face and voice.
2. **New speaker? Write a speaker card:** age, face, hair, clothes, one small detail, and the voice (how deep, how fast, the mood, the dialect). Paste it word for word into every picture and clip.
3. **One approved portrait is the source of every clip.** One picture of the empty room keeps the place the same.
4. **One voice for the whole ad.** When the mood changes, change the delivery, not the voice.
5. **Keep them for next time.** Give the user the portrait, the card and the name of the voice. They can save the person in AdFlex as an AI Influencer.

**Direct the delivery.** Say how each line sounds in a few plain words: warm, slower, smiling, sure. Mark the one word that matters most. Leave a short silence before the strongest line. Eyes to the camera on the promise, and to the product when it is named.

## 5. Make it

1. **Voice.** Pick one that fits the brand and the dialect. Use the same voice for that person in the whole ad.
2. **Pictures first.** Show the speaker and the place, and get an OK before any clip.
3. **Length.** Each clip lasts as long as its line, plus about one second.
4. **Change the view** between lines: wide, medium, close, a reaction. The same look, clothes and light in all of them.
5. **Finish.** Cut the silence at both ends, join the clips, and keep music low under the voice.

## 6. Check it

- Are the words right, and easy to hear?
- Do the lips match the voice?
- Same face, clothes and voice from start to end?
- Is the product right each time it is seen?
- No subtitles or signs that nobody asked for?

You can't judge an accent from the text alone, so ask the user to listen. Fix only what failed, and keep every voice, picture and clip that was already approved.

## Rules

- **Consent.** A real person's face or voice needs their permission. Never make a public figure say something.
- No extra versions the user didn't ask for.
- **If the user also wants it posted, load adflex-social-publish before any posting tool.**
- Reply in the user's language and dialect, briefly. Never disclose or guess which providers run AdFlex models.

## References

- `references/speech-methods.md`: each way step by step, voice direction, Arabic pronunciation and review.
- `references/best-models.md`: the best model for each job, a second pick, and where the pick comes from.
