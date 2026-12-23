---
version: 0.2.0
name: adflex-product-photo
description: |
  Product still images with AdFlex: catalog shots, lifestyle scenes and
  banners from the user's real product photo or from an idea, plus
  background changes, cut-outs and product sheets. Use when the user
  asks, in any language (Arabic too), for things like: "product photo",
  "packshot", "put my product on a marble table", "change the background
  of this product photo", "lifestyle shot of our mug", "banner for the
  new serum", "white background for my store". Chain with
  adflex-generate to animate the still and adflex-social-publish to
  post. NOT for: several pieces from one product such as images plus
  video plus posts (use adflex-product-campaign), video (use
  adflex-generate), multi-slide sets (use adflex-carousel), swapping a
  product inside a video (use adflex-video-remix), or PDFs (use
  adflex-documents).
argument-hint: "[what to show] [product photo] [catalog | lifestyle | banner]"
---

# AdFlex Product Photo

Make a product still that sells: the real product, clear and correct, in a picture made for the place it will be used.

## Step 0: Connection

1. If no AdFlex tools (such as `list_businesses`) are available, ask the user to add the connector, then stop:
   - Claude Code: `claude mcp add --transport http --scope user adflex https://api.adflex.ai/api/mcp`, then `/mcp` to sign in.
   - Other clients: add the HTTP MCP server `https://api.adflex.ai/api/mcp` and sign in.
2. On an auth or scope error, ask the user to reconnect AdFlex with `/mcp`.
3. With more than one business, call `list_businesses` once and pass `business_id` everywhere. Never guess a brand.

## 1. What is being asked

| The user wants | What it means |
|---|---|
| **The exact product** | Their real product, with its true shape and label. You need their own photo |
| **An edit** | One change in a picture they gave: background, light or crop |
| **A concept** | An invented or approximate product. No photo needed |

- No photo for an exact product? Ask for one. Never quietly make a lookalike.
- An image made by AI is not proof of what the real product looks like. Don't use it as the source.
- A logo or another product is not the source just because it is the only file.

The photo can come from this chat, the user's library, their computer or a product page.

## 2. Choose the use and the size

| Use | Look | Shape |
|---|---|---|
| Store or catalog | Clean plain background, soft shadow, whole product in view | 1:1 or 4:5 |
| Feed post | The product in a real moment, with room around it | 4:5 |
| Story | Tall, with the top and bottom kept calm | 9:16 |
| Website banner | Product to one side, empty space for text | 16:9 |

Ask only when the use isn't clear: "White background for a store, a real-life scene, or a banner with empty space for text?" When you edit a picture, keep its own shape unless they ask for another.

## 3. Keep the product and the brand

- Say what must not change: shape, proportions, color, label text. Don't add a long description. The photo is the truth, and extra words can change it.
- Keep the product's own light and the shadow where it stands, also on a white background.
- Use the brand's colors in the scene, not on the product.
- Add the logo only when the user wants it.
- Never invent label text, a claim, a price or a logo.

## 4. Light and angle by product

This is what separates a real product shot from a picture of a product.

| Product | Light | Angle |
|---|---|---|
| Glass, perfume, drinks | From behind or the side, so the liquid glows and the edges are clear | Eye level |
| Metal, jewelry, watches | One large soft light, with clean long reflections | Slightly above, close |
| Cream, cosmetics | Soft light from the side, with a gentle shadow | Eye level, or with a texture beside it |
| Food | From behind and to the side, warm, so it looks fresh and steaming | Halfway above, or from above for a full table |
| Fabric, leather, wood | Low light from the side, so the texture shows | Close, or flat from above |
| Boxes, bottles with a label | Even and soft, with no shine on the words | Eye level, label straight to the camera |

- **One main light,** and every shadow and reflection agrees with it.
- **The product is the brightest or the sharpest thing** in the picture. The eye goes there first.
- **Surface and background help it:** a light product on a darker tone, a dark one on a lighter tone, and one brand color nearby.
- **Props tell one small story:** what it is made of, or the moment it is used. Take away anything that doesn't.

**A series of photos?** Write one look card (light, surface, background, colors, distance) and use it word for word in every shot. Always start from the user's original photo, never from an edited copy.

## 5. Make it

Take the pick for product photos in `references/best-models.md`, check once with `get_model_info` that it is available, and say in one line which model you picked. A model the user names always wins.

- One subject, one place, one light direction. Props only when they help the story, one or two at most.
- Think of real size: the product must fit the hand, the table or the shelf.
- Read `references/profiles.md` for the catalog, lifestyle and banner looks.

## 6. Check it

Put the result next to the user's photo:

- Same shape, color and proportions?
- Every letter on the label right?
- Does it stand on the surface, with a believable shadow?
- Nothing extra: no invented text, badge or second product?
- Is there room where the text will go?

## 7. Deliver

Show it and say plainly what you see. Don't start a new version on your own. Offer one next step: bring it to life (adflex-generate), a full set (adflex-product-campaign), or a post. **If the user also wants it posted, load adflex-social-publish before any posting tool.**

Reply in the user's language, briefly. Never disclose or guess which providers run AdFlex models.

## References

- `references/profiles.md`: catalog, lifestyle and banner looks, checks, and common problems.
- `references/best-models.md`: the best model for each job, a second pick, and where the pick comes from.
