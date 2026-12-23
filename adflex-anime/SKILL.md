---
version: 0.2.0
name: adflex-anime
description: |
  Make anime with AdFlex: a short scene with one real wow moment, an
  anime ad for a product or shop, an anime character, or a series that
  keeps its look. A picture first, then the film, sharper on request. Load
  it before any AdFlex anime tool, a price question included. Use when:
  "make an anime", "anime ad for my cafe", "anime fight scene", "turn me
  into an anime character", "manga style video", "next scene of our
  anime", "render my anime clip in 1080p", "اعمل أنمي", "إعلان أنمي
  لمطعمي", "مشهد قتال أنمي", "حوّلني لشخصية أنمي", "كمّل مسلسل الأنمي".
  Chain with adflex-brand for facts, adflex-video-edit to join scenes or
  add music, and adflex-social-publish to post. NOT for: an anime look
  on a video that already exists (use adflex-video-remix), images and
  videos that are not anime (use adflex-generate), a person reviewing a
  product on a phone (use adflex-ugc-ad), or a swipe set (use
  adflex-carousel).
argument-hint: "[idea or product] [where it will be shown] [length]"
---

# AdFlex Anime

One idea goes in. A short anime scene comes out that feels like the best ten seconds of a real series: every shot directed, everything alive, and one moment people tell a friend about.

## Step 0: Connection

1. If no AdFlex tools (such as `list_businesses`) are available, ask the user to add the connector, then stop:
   - Claude Code: `claude mcp add --transport http --scope user adflex https://api.adflex.ai/api/mcp`, then `/mcp` to sign in.
   - Other clients: add the HTTP MCP server `https://api.adflex.ai/api/mcp` and sign in.
2. On an auth or scope error, ask the user to reconnect AdFlex with `/mcp`.
3. With more than one business, call `list_businesses` once and pass `business_id` everywhere. Never guess a brand.

## 1. Find the story

Write the scene as one sentence with **until**:

> Hungry winter chases a soup through the city, **until** a grandmother tells it to wait in line.

- **Before "until"** something is already moving, and there is something to lose. **After it** comes one surprise that changes the whole place.
- **Big against small.** The tiny thing wins, or the giant thing stops for it.
- **A stranger can retell it** in one sentence. "And then, and then" means two clips.
- **Know what it tells the viewer** before you write a shot: "the storm arrived, your order arrived first". The clip has no writing in it, so that message goes into one or two spoken words, or the caption.

`references/scenes.md` shows six kinds of story and two complete scenes, a chase and a tender one. **Read it before your first scene.**

**For a business,** the thing that wins is really theirs: the product, the cup, the color of the apron. `get_business_context` (free) says who they are. Is a real product in it, and you have no photo? Ask for one in the same message as the ideas; without it you draw the product from their words.

## 2. One message: idea, look, price

Say everything in one short message, and end it with one question.

- **Idea:** three new "until" sentences made for this user, your pick marked. If they told you what happens, only theirs, in one sentence. A product, an occasion or a mood isn't an idea yet.
- **Look:** one line on how it is drawn. `references/looks-and-fixes.md` helps to choose.
- **Shape:** 9:16 for Instagram, TikTok and stories, 16:9 for YouTube and websites. Not said? Take 9:16.
- **Length:** 10 to 14 seconds. Not said? Take 12.
- **Price:** the design sheet and the film in 480p. The film's price per second is in `get_anime_catalog`. `gen_image` has its own price: ask with `confirm_credits: 0`, the settings of section 3, and any short text. On 23 December 2026 a sheet was 35 credits, from a photo too, and 480p was 65 a second, so 12 seconds are 35 and then 780. Don't bring up sharper versions yet.

The question: "Pick one, and I'll draw its design sheet for [price] credits." Their pick is the yes to the sheet. If they said "do it all", ask once, for both prices together.

## 3. Sheet, film, and sharper on request

1. **Series** (free). It keeps the settings for every clip in it. Continue one from `list_anime_series`, or `create_anime_series` with a short name, `aspect_ratio` and `style_id` (`null` when you write the shots yourself, see section 4).
2. **Design sheet.** Draw it as below. Look at it yourself with `inspect_media` (free): the same face in every panel, hands, the product and its label, no writing. Write the scene (section 4) and get the film's price with it. Then show the sheet and ask: "Shall I bring it to life for [price]?"
3. **Draft.** `gen_anime_clip` with the approved sheet as `start_frame_url`, your written scene as `prompt`, `duration`, and `quality: "480p"`. It takes a few minutes; follow it with `get_anime_clip_status`. **One draft is enough:** a scene written shot by shot comes out nearly the same every time. Don't offer more to choose from.
4. **Trim the sheet off** (free). The clip opens on the sheet, for a blink or for a whole second. Look at 0.2, 0.4, 0.6, 0.8, 1, 1.2 and 1.4 seconds with `inspect_video` and take the first one that shows the film. Then `assemble_video_clips` with that one clip, that second as `start_seconds` in `clip_trims`, and `audio_mode: "preserve"`. It keeps its 24 pictures a second. Refused right after the draft? Wait half a minute and send it again with a new `operation_id`.
5. **Sharper, only when they ask.** The 480p film is enough to watch and to decide. Offer more when they ask for it, or once, when they like the film and want to post it or advertise with it: on a full phone screen 480p looks soft. Never start it unasked. Trim and join first, sharpen last.
   - **Sharpen it** (6 credits a second, so 72 for 12 seconds): `gen_video` with `task_type: "video_upscale"`, the finished film as `source_url`, `quality_tier: "1080p"`, **`fps: 24`** and a short `prompt` such as "The same film, sharper". You get the same film with clean lines. Without `fps` it comes back with 30 pictures a second and invented ones in between. Only a film joined from several parts already has 30: there write `fps: 30`. Look at a face and the label once more before you show it.
   - **Render it again** (230 credits a second): `render_anime_clip`, within 14 days of the draft, then trim it at the same second. Name it only as the dearest way, for someone who wants the sharpest there is.

### The design sheet

The clip sees one picture only. In a scene with many angles, one view of a face isn't enough, and what isn't there gets invented. So draw one picture with four to six clean panels:

- the hero, full figure from the front, and the face again, large;
- the second person, or the product;
- the thing that moves: a scooter, a cup, a sword;
- the place, empty, with its light;
- the big thing of the surprise.

Use `gen_image` with `task_type: "create_from_scratch"`, `model_id: "gpt-image-2-5-flare"`, `quality_tier: "high"` (small panels need it) and `attach_brand_logo: false`, and **always pass `aspect_ratio`**: the clip takes its shape from the sheet. Write that every panel is drawn by the same hand, how it is drawn, which color belongs to whom, and "no numbers, no writing".

- **A real product or person:** the same call with `task_type: "combine_multiple"`, the photo in `reference_roles` as `product` or `identity`, and a `preserve` list of what must not change (shape, colors, label). For a product add `product_identity: "exact"`, and give it a large panel of its own.
- **The same people in a new place:** the same call with `task_type: "character_consistency"` and the approved sheet as `character`.

Write what the eye sees, not one word for it: "the sword fully inside its black scabbard, only the red handle showing", not "a sheathed sword".

### Shorter ways

- **In a hurry:** skip the picture. Give `gen_anime_clip` the "until" sentence with a few details, up to 1,500 characters, with `style_id`, `genre_id`, `palette_id`, `tempo_id` and `quality: "480p"`. AdFlex writes the shots and draws the first frame itself, in one price.
- **Only a picture or a character:** `gen_anime_clip` with `kind: "image"` (Anime Cast), in the shape they need (1:1 for a profile). No video plan.

The user's own drawing, a saved AI Influencer, a product that must end sharp: see "Special cases" in `references/looks-and-fixes.md`.

## 4. Direct it

You are the episode director now, not someone filling in a prompt. This is where the level comes from: a beautiful picture that hardly moves is not anime, and that goes for a tender story too.

**Decide five things before the first shot**

1. **What is felt, and hidden.** She has missed her son for years. All she will say is "you're late".
2. **What carries it through the world.** Never only a face. The steam of his cup flies across the sea to fetch him. The bigger the feeling, the more of the world it moves.
3. **The one picture nobody has seen.** He runs home on that steam, over the waves. It gets the longest shot of the chase, and the rest leads to it.
4. **The journey of the light.** Warm kitchen, cold city, warm kitchen. The viewer should know where they are from the color alone.
5. **The one stop.** Where everything that moved holds its breath, and the word or look that lands there.

| | Action: a chase, a fight, a launch, most ads | Heart: a meeting, a memory, a greeting |
|---|---|---|
| Up to the stop | about one shot a second | the same: the feeling races through the world |
| Camera | never still, every cut changes distance and angle | travels with the thing that carries the feeling |
| After the stop | one or two short shots, a joke or a look | two or three close ones, one or two seconds each: hands, then the face |

Write it in English, 1,600 to 3,000 characters. AdFlex rewrites a text of up to 1,500 characters into its own shots. A longer one keeps yours, and always needs your own picture.

```
The first frame is a design sheet, not part of the film: hold it for 6 frames, hard cut to Shot 1, and never show panels again.
[12] shots in [12] seconds, hard cuts. Hand-drawn 2D TV anime, sakuga key animation: poses snap, smear frames, thick-to-thin ink lines, flat color with one hard shadow, painted background with straight, rigid buildings. Real speed or faster, no slow motion, no posing. Shots 1 to [n] start in the middle of the action and cut at its peak; the camera stays within two meters, moves in every shot and shakes on every hit.
[The "until" sentence.] [NAME, age: hair, clothes, one detail.] [One color] belongs only to [NAME]; the rest is [two colors]. [NAME] always moves to the [left], [the danger] is always behind.
1, 0-0.8 s: [Where the camera is.] [One thing that happens, already happening.]
2, 0.8-1.6 s: ...
Sound: [one instrument], a hit on every cut, faster until Shot [n], then nothing. [Four real sounds.] No writing[ except the label on the product].
```

**Shot by shot**

- **Open on the strangest picture,** in the first second, already moving. No establishing shot.
- **Change the distance at every cut:** a wheel, the whole rider, one box, a stairway from the side. Two shots of the same size in a row feel like one. Save the one huge, wide picture for the end of the chase.
- **One event per shot, with a result.** "An ice spear bursts out of the road and tears off her mirror" is an instruction. "Ice everywhere" is a mood.
- **It gets worse each time,** and takes something new: the street lamps, the mirror, the stairs, the road, the way out. Never the same danger twice.
- **Show what is at stake** once, close: the box, the ring, the last cup. Show there, too, the small rule the ending needs: the ice touches the steam, and melts.
- **One light for each place.** When the scene moves, its color moves with it.
- **One flash.** "One black-and-white impact frame", on the biggest hit only.
- **Then stop everything.** The loudest moment cuts to one shot of up to two seconds in which nothing moves and nothing sounds, except one word or one small click. It only works because everything before it moved. The surprise is there, or right after it.
- **Not the ending everyone knows.** A burst of light that beats the dark, a shockwave, a hero in front of the moon: ask what the big thing really wants, and let the ending answer it.
- **End close,** within two seconds: a face, a hand, the product. A wide or slow ending loses all of it. The last picture is a joke or a look, never just the hero standing there.

**Read it back before you ask for the film's price.** Free, and it saves hundreds of credits.

- **As the director:** would you put your name on it? Find the weakest shot and write it again. Then the next one.
- **As the animator:** one event in one place per shot. Can it happen? Who stands behind whom, which hand, which way do they run? Name the thing in every hand: "she pours tea" made her pour it out of her son's cup, "from a steel teapot" doesn't.
- **As a stranger** who sees only the shots: by the second shot they know who wants what. At which second would they scroll away? Fix that second.
- **The last picture** is one small action that only this story could have. A hug, a sunset or a lone tear belongs to everyone: the steam wipes her tear before he can see it.

**So the clip comes out right**

- **The sheet can eat the start.** It covers the first 0.2 to 1 second. Give Shot 1 a little over a second, with its event in the second half. If the event is gone anyway, say so.
- **The picture wins.** Read your scene next to the sheet: the same people, things and colors, in the same state. What differs, change in the text, which is free.
- **What breaks stays broken.** Don't break anything that is seen whole again later, like a headlight.
- **Give the small figure something to do.** In a wide shot she ducks over the bowl; without it she stands there like a doll.
- **Say who is where** when it matters, and name the clothes again in a short close-up of a hand or an arm.
- **Leave out** a big thing that crosses right in front of the camera (it becomes a black wall), a very low camera with two bodies over each other (extra legs), and a dolly zoom on a city (it bends).
- **`style_id: null` when you write the shots yourself.** Your text already says how it is drawn, and every look adds its own light and camera. `genre_id`, `palette_id`, `tempo_id` and `language_id` stay on `auto`.
- **Speech:** one or two words are the strongest, and the safest. Name the speaker, the language and dialect (their customers'; not known? the user's), the feeling, and the exact words in their own script: `TETA says in Palestinian Arabic, dry: "اِستنّى."` Add what it means, who it is said to and where the stress falls, as in the second scene of `references/scenes.md`. One vowel mark can turn "you" into "she", so put marks only where you are sure. For a longer line count two words a second and finish a second before the end. Close with "Every spoken word is in [that language]." A native speaker should hear it first.
- **Sound is always on.** One instrument tied to the cuts gives the rhythm. A real song is easier to add later, in the app where they post or with adflex-video-edit; then write "No music".

## 5. Check, then show

Look at the draft with `inspect_video` (free): at the start, twice in the chase, at the silence, at the surprise, and just before the end.

- **Is it alive?** There is a new picture about every second up to the stop, and nothing stands still except that one silence. If it looks like a row of beautiful stills, it isn't ready to show.
- **Can you tell what happened,** and what it says to the viewer?
- The same faces, clothes, colors and product from start to end. Hands are right. Nobody is missing from their own scooter, and the bowl that should be empty is empty.
- It is still a drawing, with no writing in it except the product's own label.
- Spoken words are right (`inspect_audio`, free). It hears which word was said, not whether it sounds natural: that takes a native ear. It can miss a single word under music: trim that shot out with `assemble_video_clips` (free) and check it alone before you call it wrong.

Frames don't show timing, lips or accent. Say so, and ask the user to watch it once with sound. Say honestly what you think of it. For an ad, add one caption line with the message, in the language of their customers. Offer one next step: one change, the next scene, or posting it.

Fix the cheapest way first; `references/looks-and-fixes.md` has the list. Change **one** thing per new draft.

## Credits and approval

1. **Price first.** Section 2 gives the prices of the first message. After that, call `gen_anime_clip`, `render_anime_clip` and `gen_video` with a stable `operation_id` and without `confirm_credits`, and `gen_image` with `confirm_credits: 0`. You get the price and nothing runs, not even a 30-credit picture.
2. **Then the yes.** Send the call with `confirm_credits` set to the price they accepted, and don't ask twice for the same price. If the real price is higher, nothing runs and you get the new one: show it and wait.
3. A yes covers only the step you asked about. "Do it all" covers the sheet and the draft in your plan. Stop anyway if the sheet is wrong, and ask before a new one. It costs the same again, which is little next to a draft.
4. After a timeout, reuse the same `operation_id`, or read `get_anime_clip_status` or `get_generation_details`. Never start the job again. A new take needs a new `operation_id`, and so does a free step that was refused.

## Rules

- **Names:** the film is made by Anime Studio, and a picture with `kind: "image"` by Anime Cast. Never say or guess which model or company is behind those two. The design sheet is drawn by GPT Image 2.5 Flare; say so if they ask. Prices only in AdFlex credits.
- **No names of shows, studios, artists or their characters** in what you write for the tools. Pick the nearest look and make an original character.
- **Characters are adults.** The age setting starts at 18.
- **Only true claims** about a product, from the user or their page.
- Reply in the user's language and dialect, briefly. No JSON, IDs or tool names in chat. Show the picture or the finished film, and the clip's page when the answer has a `deepLink` (on https://adflex.ai). That page keeps the untrimmed draft.
- **If the user also wants it posted, load adflex-social-publish before any posting tool.** A yes to a price is never a yes to post.

## References

- `references/scenes.md`: six kinds of story with examples, and two complete scenes with their design sheets and the reasons behind them.
- `references/looks-and-fixes.md`: what each look brings along, special cases, longer scenes and fights, and the cheapest fix for each problem.
