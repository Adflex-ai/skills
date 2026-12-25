---
version: 0.3.0
name: adflex-product-campaign
description: |
  Turn one product photo into a small ready campaign with AdFlex: a hero
  image, sizes for feed and story, a short video, captions, and posts
  scheduled after the user approves. One idea, one look. Use when the
  user asks, in any language (Arabic too), for things like: "make a
  campaign for this product", "launch our new sauce", "I have one
  product photo, make everything", "a week of posts for this product",
  "images, a video and captions for this". Also for changes to one: "I
  don't like the campaign image". Chain with adflex-brand for facts and
  adflex-social-publish to schedule. NOT for: one product image (use
  adflex-product-photo), one video (use adflex-generate), a
  creator-style video (use adflex-ugc-ad), one carousel (use
  adflex-carousel), or buying and managing paid ads.
argument-hint: "[product photo or link] [goal: launch | offer | awareness] [channels]"
---

# AdFlex Product Campaign

One product photo goes in. A small campaign comes out that looks like one brand made it on purpose: the same product, the same idea, the same light, in every size.

## Step 0: Connection

1. If no AdFlex tools (such as `list_businesses`) are available, ask the user to add the connector, then stop:
   - Claude Code: `claude mcp add --transport http --scope user adflex https://api.adflex.ai/api/mcp`, then `/mcp` to sign in.
   - Other clients: add the HTTP MCP server `https://api.adflex.ai/api/mcp` and sign in.
2. Scheduling needs permission to publish. On an auth or scope error, ask the user to reconnect AdFlex with `/mcp`.
3. With more than one business, call `list_businesses` once and pass `business_id` everywhere. Never guess a brand.

## 1. Brief: at most three short questions

First read what exists: the product page, the brand kit and the library. Then ask only what is missing, one at a time:

| Missing | Ask | If they don't mind |
|---|---|---|
| Product photo | "Send one clear photo of the product, or its link." | Needed |
| Goal | "Launch, an offer, or a reminder that you exist?" | Launch |
| Size | "Small, standard or full?" | Small |

An offer needs the exact price, dates and terms from the user. Never invent them.

| Size | What they get |
|---|---|
| **Small** | 1 main image for the feed, 1 story image, a caption with a second option |
| **Standard** | Small, plus 1 short video and 1 more feed image, a caption for each post |
| **Full** | Standard, plus a 5-slide carousel and a posting plan for one week |

## 2. Write one idea

Before any image, write a short campaign card and ask if they like it:

- **Idea:** one sentence a customer would repeat.
- **Main fact:** the strongest true thing about the product.
- **Headline:** 6 words or fewer, in the user's language.
- **Look:** place, light, two or three colors from the brand, one prop at most.
- **Pieces:** the list, with their shapes and the total credits for all of them. `confirm_credits: 0` gives a price without charging; for a piece whose picture isn't made yet, use the rate from `get_model_info` and say "about".

If another brand could use the idea by changing the logo, it isn't finished. `references/campaign-card.md` has examples and the caption plan.

## 3. Keep it one campaign

Write a **look card** from the campaign card before the first image: the place, the light and its direction, the two or three colors, the surface, the prop, the letters of the headline. Paste it word for word into every piece.

- **The product always comes from the original photo,** never from a picture made earlier. A copy of a copy drifts.
- **One hero, many views.** Each piece shows the same moment from another side: the whole scene, a detail, a hand using it, the result.
- **Same headline style** and the same logo place everywhere.
- **People:** if someone appears, it is the same person in every piece, in the same clothes.
- **Save it.** Give the user the look card at the end, so the next campaign can continue this one.

The posts tell a small story in order: make them curious, show it, prove one fact, answer a doubt, remind them.

## 4. Make the pieces in this order

Models are in `references/best-models.md`. Read it before the first image.

1. **Main image,** 4:5, from the real product photo. Get the user's OK before anything else. Every other piece comes from it.
2. **Story,** 9:16. Extend the main image upward and downward. Don't crop it.
3. **Second feed image.** The same look, another view: a detail, or the product in use.
4. **Video,** 9:16, 5 to 6 seconds. Start from the main image **without text on it**. One camera move, one small action.
5. **Carousel.** The product photo keeps the product right, and the main image sets the look.
6. **Captions.** One per post, each with a different job.

The steps and fixes for each piece are in `references/production.md`.

## 5. Check the set, not only each piece

- Is it the same product in every piece: shape, color, label, size?
- Do the pieces look related side by side?
- Is every word spelled right? Read Arabic letter by letter.
- Are the price, the date and the claims exactly what the user gave?
- Is nothing important near the top or bottom of the story, where the app puts its buttons?

Say plainly what is not perfect. Redo only the bad piece.

## 6. Deliver and schedule

1. Show the pieces in order, with the caption under each.
2. Ask once: "Schedule them, or keep them as drafts?"
3. To schedule, **load adflex-social-publish before any posting tool.** Show all posts together as one calendar: day, time, account, piece, caption. Post only after a clear yes.

Liking the pieces is **not** a yes to post them. Ask for that separately.

## Rules

- **Stop after the main image** if the user doesn't like it. Don't build a campaign on a weak image.
- **"I don't like it" is not a new order.** Ask what is wrong, or offer two or three directions. Make nothing until the user picks one.
- **Only true claims**, from the user or the product page.
- **No ad buying.** This skill makes and posts content. It doesn't run paid ads.
- Reply in the user's language, briefly, with no codes or tool names. Never disclose or guess which providers run AdFlex models.

## References

- `references/campaign-card.md`: campaign cards, headline tests, the caption plan and the posting plan.
- `references/production.md`: how to make each piece, keep the product the same, and fix problems.
- `references/best-models.md`: which model for which job, with sources.
