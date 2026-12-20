# AdFlex Skills

Teach your AI agent to do marketing work. Send a product photo, say what you need in Arabic or English, and get back photos, video ads, captions and scheduled posts, made on your own [AdFlex](https://adflex.ai) account.

![12 skills](https://img.shields.io/badge/skills-12-blueviolet.svg) ![version 0.2.0](https://img.shields.io/badge/version-0.2.0-green.svg)

> "اعمل إعلان UGC لهالكريم، لهجة سعودية، 15 ثانية."
>
> The agent writes three openings, shows you the price, waits for your yes, then makes the video and checks that the label is still right.

## Start

In **Claude Code**, type these three lines. The last one signs you in:

```
/plugin marketplace add adflex-ai/skills
/plugin install adflex@adflex
/mcp
```

In **Cursor, Codex and other agents**:

```bash
npx skills add adflex-ai/skills
```

Then connect AdFlex to that agent: [INSTALL.md](./INSTALL.md) has the line for each one. If you'd rather not do it by hand, send your agent the link to [INSTALL_FOR_AGENTS.md](./INSTALL_FOR_AGENTS.md).

## Things to ask for

- "I have one photo of our new sauce. Make a small launch campaign."
- "اعمل إعلان UGC لهالكريم، لهجة سعودية، 15 ثانية."
- "Make a 9:16 ad for my coffee cart with a Levantine voiceover."
- "Animate this product photo into a 6 second slow push-in."
- "Import this Instagram reel, cut 0:03 to 0:11, and put my music under it."
- "Swap the sneaker in this reel for our product."
- "Make a 5-slide carousel about our summer menu and schedule it for Friday 6pm Riyadh time."
- "How did my reels do over the last 30 days?"
- "Put my serum on a marble counter, keep the label exactly as it is."
- "Dub this video to Arabic and match the lips."
- "Turn our price list into a branded Arabic PDF."
- "What's in my brand kit, and how many credits do I have?"

## The twelve skills

You don't need to remember these names. The agent picks the skill from your request.

### Ads and campaigns

- **[adflex-ugc-ad](./adflex-ugc-ad)**: Creator-style video ads from one product photo: review, unboxing, demo, or problem and solution. Three hooks to choose from, the real product in every clip, and no invented claims.
- **[adflex-product-campaign](./adflex-product-campaign)**: One product photo becomes a small campaign: hero image, story size, short video, captions and scheduled posts, all with one idea and one total price.
- **[adflex-talking-ad](./adflex-talking-ad)**: Polished spoken videos: presenters, narrated product films and short films with dialogue. Picks the speech method, casts one voice, sizes clips to the measured audio, and finishes the cut. Strong on Arabic dialects.
- **[adflex-carousel](./adflex-carousel)**: Sets of 1–9 related images: swipe carousels, product sets, storyboards and moodboards, with single-frame edits, then posted as a carousel.

### Photos, videos and sound

- **[adflex-product-photo](./adflex-product-photo)**: Product stills from the real product photo or as a concept: catalog packshots, lifestyle scenes, banners, background changes, cut-outs and product sheets.
- **[adflex-generate](./adflex-generate)**: Images, GIFs, videos, voiceovers, music and sound effects. Picks the best model for the job, shows the price and a cheaper option. Includes the Arabic talking-video recipes.
- **[adflex-video-remix](./adflex-video-remix)**: Change an existing video with AI: product and person swaps with AdFlex Genjutsu, lip sync and dubbing, motion transfer, scene edits, extension and upscale.
- **[adflex-video-edit](./adflex-video-edit)**: Zero-credit finishing: import Reels and YouTube videos, trim, join, mute, mix voiceover/music/effects, mux a soundtrack, grab frames, transcribe and inspect footage.
- **[adflex-workflows](./adflex-workflows)**: Native AdFlex Workflows: dependent multi-step productions saved as a graph, quoted once, run once, monitored and recovered. Also voice change and precise image edits.

### Brand, documents and posting

- **[adflex-brand](./adflex-brand)**: Free lookups and source reads: brand kit, business context and credit balance, saved memories, brand elements, the asset library, past generations, websites, product pages and PDFs.
- **[adflex-documents](./adflex-documents)**: Branded PDFs (price lists, menus, one-pagers, media kits, flyers) in English or Arabic from real items, and reading existing PDFs. Zero credits.
- **[adflex-social-publish](./adflex-social-publish)**: Write captions, then draft, schedule, publish, reschedule and cancel posts on the connected social accounts with preview-then-confirm, and report real Facebook and Instagram post insights.

## How the model is chosen

You describe the result and the skill picks the model. Picks come from public rankings where people compare results without seeing the model names. Each one is written down with its source and date in [the best-model guide](./shared/best-models.md), which also says where no ranking exists. If you name a model yourself, yours is used.

## What it won't do behind your back

- **Credits:** video, AdFlex Genjutsu and Workflows always show a price and wait for your yes. Small actions, such as one image or a voiceover, may run automatically inside a daily allowance on your connection, and the agent tells you what they cost. Price questions never spend credits.
- **Posting:** schedule, publish, reschedule and cancel always show a preview and need your confirmation. Drafts are free and private.
- **Facts:** product claims come from what you supply or from pages you link; the skills never invent prices, ingredients or results.
- **People:** no real person's face or voice without their permission, and no fake customer reviews.

## Privacy and license

The skills are text files and collect nothing. What you send to AdFlex follows the [AdFlex privacy policy](https://adflex.ai/en/privacy). The text is free to use under the [MIT license](./LICENSE).

Want to improve a skill? Start with [CONTRIBUTING.md](./CONTRIBUTING.md).
