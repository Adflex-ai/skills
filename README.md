# AdFlex Skills

[العربية](./README.ar.md) · ![13 skills](https://img.shields.io/badge/skills-13-blueviolet.svg) ![version 0.2.0](https://img.shields.io/badge/version-0.2.0-green.svg)

Teach your AI agent to do marketing work. Send a product photo, say what you need in Arabic or English, and get back photos, video ads, captions and scheduled posts, made on your own [AdFlex](https://adflex.ai) account.

| You send this | You get this | Or a UGC video | Or a post in Arabic |
|:---:|:---:|:---:|:---:|
| ![A bottle of olive oil on a messy shop counter](./.github/images/shop-photo.jpg) | ![The same bottle in front of an old stone mill](./.github/images/product-ad.jpg) | ![A woman holding a tube of sunscreen next to her face](./.github/images/ugc-video.jpg) | ![A poster of karak tea with an Arabic headline](./.github/images/arabic-post.jpg) |

<sub>Made with AdFlex. The brands and the person are invented.</sub>

## Start

You need an agent such as Claude Code, Codex or Cursor, and an [AdFlex](https://adflex.ai) account with credits. Nothing is spent while you install.

**The easy way.** Paste this into your agent:

```
Install AdFlex Skills for me. The steps are here:
https://raw.githubusercontent.com/adflex-ai/skills/main/INSTALL_FOR_AGENTS.md
```

**In Claude Code**, you can also type these three lines. The last one signs you in:

```
/plugin marketplace add adflex-ai/skills
/plugin install adflex@adflex
/mcp
```

Other ways are in [INSTALL.md](./INSTALL.md).

## Skills

Just ask for what you need. The agent picks the skill.

| You get | Say something like | Skill |
|---|---|---|
| A video of a person showing your product | "اعمل إعلان فيديو لهالكريم، لهجة سعودية" | [adflex-ugc-ad](./adflex-ugc-ad) |
| A full launch from one photo: images, video, captions and posts | "I have one photo of our new sauce. Make a small campaign." | [adflex-product-campaign](./adflex-product-campaign) |
| A presenter or a voice telling your story | "Make a 20 second ad with a Jordanian presenter." | [adflex-talking-ad](./adflex-talking-ad) |
| A short anime scene with one moment nobody expects | "Make an anime ad for my coffee shop." | [adflex-anime](./adflex-anime) |
| A set of images people swipe through | "Make 5 slides about our summer menu." | [adflex-carousel](./adflex-carousel) |
| Better photos of your product | "Put my serum on a marble counter. Keep the label the same." | [adflex-product-photo](./adflex-product-photo) |
| Any other image, video, voice or music | "Make a calm 30 second song for my café." | [adflex-generate](./adflex-generate) |
| A change inside a video you already have | "Swap the shoe in this video for ours." | [adflex-video-remix](./adflex-video-remix) |
| A video cut, joined or given new sound, for free | "Cut 0:03 to 0:11 and put my music on it." | [adflex-video-edit](./adflex-video-edit) |
| A big job with many steps, under one price | "Make the photo, the voice and the video in one go." | [adflex-workflows](./adflex-workflows) |
| Your logo, colors, files and credit balance | "How many credits do I have?" | [adflex-brand](./adflex-brand) |
| A price list, menu or flyer as a PDF, for free | "اعمل قائمة أسعار بالعربي جاهزة للطباعة" | [adflex-documents](./adflex-documents) |
| Captions written and posts scheduled | "Schedule this for Friday at 6pm, Riyadh time." | [adflex-social-publish](./adflex-social-publish) |

## Models

You describe the result and the skill picks the model. Picks come from public rankings where people compare results without seeing the model names. Each one is written down with its source and date in [the best-model guide](./shared/best-models.md), which also says where no ranking exists. If you name a model yourself, yours is used.

## Safety

- **Credits:** video, anime, AdFlex Genjutsu and Workflows always show a price and wait for your yes. Small actions, such as one image or a voiceover, may run automatically inside a daily allowance on your connection, and the agent tells you what they cost. Price questions never spend credits.
- **Posting:** schedule, publish, reschedule and cancel always show a preview and need your confirmation. Drafts are free and private.
- **Facts:** product claims come from what you supply or from pages you link; the skills never invent prices, ingredients or results.
- **People:** no real person's face or voice without their permission, and no fake customer reviews.

## Privacy and license

The skills are text files and collect nothing. What you send to AdFlex follows the [AdFlex privacy policy](https://adflex.ai/en/privacy). The text is free to use under the [MIT license](./LICENSE).

Want to improve a skill? Start with [CONTRIBUTING.md](./CONTRIBUTING.md).
