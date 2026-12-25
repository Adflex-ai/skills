---
version: 0.3.0
name: adflex-carousel
description: |
  Sets of 1 to 9 matching images with AdFlex: swipe carousels, product
  sets, storyboards and moodboards. Change one slide at a time, then
  post the set. Use when the user asks, in any language (Arabic too),
  for things like: "make a carousel", "5 slides about our new menu",
  "swipe post", "product set from different angles", "storyboard this
  ad", "moodboard for the campaign", "change slide 3". Chain with
  adflex-brand for facts, adflex-social-publish to schedule, and
  adflex-generate to animate a frame. NOT for: one image (use
  adflex-generate or adflex-product-photo), one sheet with several views
  in a single file (adflex-generate), a full campaign with video (use
  adflex-product-campaign), PDFs (use adflex-documents), or video.
argument-hint: "[topic or story] [carousel | storyboard | moodboard] [slides] [ratio]"
---

# AdFlex Carousel

Make a set of images that look like one post from one brand: a swipe carousel, a product set, a storyboard or a moodboard. The tools explain their own settings. This skill is about making the set good.

## Step 0: Connection

1. If no AdFlex tools (such as `list_businesses`) are available, ask the user to add the connector, then stop:
   - Claude Code: `claude mcp add --transport http --scope user adflex https://api.adflex.ai/api/mcp`, then `/mcp` to sign in.
   - Other clients: add the HTTP MCP server `https://api.adflex.ai/api/mcp` and sign in.
2. On an auth or scope error, ask the user to reconnect AdFlex with `/mcp`.
3. With more than one business, call `list_businesses` once and pass `business_id` everywhere. Never guess a brand.

## 1. Understand the post

Know three things before you design: what it is about, who it is for, and what the reader should do at the end. Ask only for what is missing, one short question at a time.

- **Facts** come from the user, their website or their files. Never invent a price, a date or a claim.
- **The kind of set:** teach or persuade (a content carousel), show one product (a product carousel), tell a story (a storyboard), or collect a look (a moodboard).

## 2. Keep the brand

Read the brand kit before you design, and use it on every slide:

- **Colors:** one main color, one accent, one background. The same three on every slide.
- **Letters:** one style for titles and one for small text.
- **Tone:** write the way the brand talks.
- **Logo:** small, in the same corner, on posts that will be published. Leave it off moodboards and drafts.
- **Product or person:** use the user's real photo, and keep the same shape, label and face on every slide.

No brand kit? Take the colors from the logo or the website, or ask for one main color.

Turn this into a short **look card**: colors, letters, where the title sits, where the logo sits, the kind of pictures, and the light. Use the same card, word for word, for the whole set and for every later fix. That is what makes ten posts look like one brand.

## 3. Choose the size

| Where it goes | Shape |
|---|---|
| Instagram or Facebook feed | 4:5, tall. It fills the most screen |
| Story | 9:16. A feed carousel can't use this shape |
| Square, when asked | 1:1 |
| Website or presentation | 16:9 |

Every slide has the same shape. Keep words, faces and the logo well inside the edges: the app covers some of them, and the profile grid trims the first slide.

## 4. Plan the slides

Five slides is a good start. Use more only when the content needs it; a set has nine at most.

1. **First slide:** the hook. One strong line, large, that makes people swipe.
2. **Middle slides:** one idea each. A short title and one line of text.
3. **Last slide:** one clear action, such as order, visit or message.

**Make people swipe.** The first slide opens a question that only the next one answers: a number, a mistake, a before without its after. Each middle slide gives something and leaves a reason to go on. Let something lead the eye to the side: an arrow, a line, or an object that is cut by the edge.

**Make it easy to read.** One title of 6 words or fewer and one line under it. The title is at least twice as large as the text. Strong contrast, and nothing busy behind the words. A slide is read in two seconds.

**Give the set a rhythm.** The titles stay in the same place, while the pictures change: far, close, a detail, a hand. Show the user the plan, one line per slide, before you make anything.

## 5. Make it

Use `gen_storyboard` for the whole set, so the slides are made together and match. Give it the exact words of each slide and the brand look in one or two sentences. It works in the background, so wait for the finished slides.

One picture that continues from slide to slide is made another way: see `references/layouts.md`.

## 6. Check every slide

- Is every word spelled right? In Arabic, are the letters joined and in the right order?
- Do all slides look like the same brand: colors, letters, logo place?
- Is the product or person the same on each one?
- Can you read it on a phone?
- Does the first slide make you want to swipe?

One slide is wrong? Fix only that slide with `edit_storyboard_scene`, not the whole set.

## 7. Deliver

Show the slides in order and say plainly what isn't perfect. Offer one next step: a caption, or posting it. **If the user also wants it posted, load adflex-social-publish before any posting tool.** Post only once all slides are finished.

Reply in the user's language, briefly. Never disclose or guess which providers run AdFlex models.

## References

- `references/layouts.md`: slide orders for each kind of set, one scene across several slides, and common problems.
