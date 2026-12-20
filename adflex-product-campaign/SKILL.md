---
version: 0.2.0
name: adflex-product-campaign
description: |
  Turn one product photo into a small ready campaign with AdFlex: a hero
  image, sizes for feed and story, a short video, captions, and posts
  scheduled after the user approves. One idea, one look, one price shown
  first. Use when: "make a campaign for this product", "launch our new
  sauce", "I have one product photo, make everything", "a week of posts
  for this product", "images, a video and captions for this", "حملة
  لمنتجي", "اعمل حملة إعلانية", "إطلاق منتج جديد", "محتوى أسبوع
  لهالمنتج", "صور وفيديو وكابشن لهالمنتج". Also for changes to one: "I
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

First read what exists, free: the product link (`read_creative_references`), `get_brand_kit`, `get_business_context`, and the library (`list_assets`). Then ask only what is missing, one at a time, with ready options:

| Missing | Ask | If they don't mind |
|---|---|---|
| Product photo | "Send one clear photo of the product." | Needed. A link to a product page with a photo is enough |
| Goal | "Launch, an offer, or a reminder that you exist?" | Launch |
| Size | "Small, standard or full?" (see below) | Small |

An offer needs the exact price, dates and terms from the user. Never invent them.

## 2. Offer a size

| Size | What they get |
|---|---|
| **Small** | 1 hero image for the feed (4:5), 1 story image (9:16), a caption with a second option |
| **Standard** | Small, plus 1 short video (9:16, 5–6 s) and 1 more feed image, a caption for each post |
| **Full** | Standard, plus a 5-slide carousel and a posting plan for one week |

**Read `references/best-models.md` before the first price.** Pass its pick as `model_id` on every image and video, and use its cheaper pick to fit a budget. Don't try models that aren't in it. Check the price of each piece with `confirm_credits: 0` and show one total, with the model names and one cheaper option. If the user gives a budget, fit the campaign to it and say what you left out.

## 3. Write one idea

Before any image, write a short campaign card and get a yes:

- **Idea:** one sentence a customer would repeat.
- **Main fact:** the strongest true thing about the product.
- **Headline:** 6 words or fewer, in the user's language.
- **Look:** place, light, two or three colors (from the brand kit), one prop at most.
- **Pieces:** the list, with formats, models and the total credits.

If another brand could use the idea by changing the logo, it isn't finished. Read `references/campaign-card.md` for examples and the caption plan.

## 4. Make the pieces in this order

1. **Hero image first.** `gen_image` from the real product photo, `product_identity: "exact"`. Approve it before anything else. Every other piece comes from it.
2. **Other sizes.** `gen_image` `edit_existing` from the approved hero with the new `aspect_ratio`: "extend the scene, keep the product, light and headline unchanged". Don't crop a 4:5 into a story.
3. **Second feed image.** Same look, another view: a detail, or the product in use.
4. **Video.** `gen_video` `image_to_video` from the approved hero **without text on it**. One camera move, one small action. Text moves badly in video.
5. **Carousel.** `gen_storyboard` with the product photo as the `product` reference and the hero as `style`.
6. **Captions.** One per post, each with a different job (see `references/campaign-card.md`).

Models are in `references/best-models.md`. Steps, prompts and fixes are in `references/production.md`.

## 5. Check the set, not only each piece

- Is it the same product in every piece: shape, color, label, size?
- Is every word spelled right? Read Arabic letter by letter.
- Do the pieces look related when seen side by side?
- Are the price, the date and the claims exactly what the user gave?
- Is nothing important near the top or bottom of the story image, where the app puts its buttons?

Use `inspect_media` on the set (free, up to 9 images). Say plainly what is not perfect. Redo only the bad piece, with a new price and a new yes.

## 6. Deliver and schedule

1. Show the pieces in order, with the caption under each.
2. Ask once: "Schedule them, or keep them as drafts?"
3. To schedule: `list_social_accounts`, then `schedule_post` for each post. The first call shows a preview. Show all previews together as one calendar: day, time with timezone, account, piece, caption.
4. After a clear yes, repeat each call with `confirm: true`. Report each post on its own. Never repeat a confirmed post: check `list_scheduled_posts` first.

Making the pieces and posting them are **two separate approvals**. A yes to the price is not a yes to post.

## Credits and approval

1. Call the paid tool with a stable `operation_id` and **without** `confirm_credits`. Small actions may run automatically within the connection's daily allowance. Everything else returns a price.
2. Show the campaign total once, and the price of each step as you reach it. Wait for a yes.
3. Repeat the **exact same call** with `confirm_credits` set to the approved amount. A changed prompt, count or quality needs a new price.
4. After a timeout, reuse the `operation_id` or poll `get_generation_details`. Never start the job again.
5. When something ran automatically, say what it cost. Keep a running total.

## Rules

- **Stop after the hero** if the user doesn't like it. Don't build a campaign on a weak image.
- **"I don't like it" is not a new order.** Ask what is wrong, or offer two or three directions. Make nothing until the user picks one and says yes to its price.
- **Only true claims**, from the user or the product page.
- **No ad buying.** This skill makes and posts content. It doesn't open ad accounts or spend an ad budget.
- Reply in the user's language, briefly. No JSON, IDs or tool names in chat.

## References

- `references/campaign-card.md`: campaign cards, headline tests, the caption plan and the posting plan.
- `references/production.md`: prompts for each piece, keeping the product the same, and fixes.
- `references/best-models.md`: which model for which job, with sources.
