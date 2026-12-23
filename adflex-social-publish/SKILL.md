---
version: 0.2.0
name: adflex-social-publish
description: |
  Write captions and post with AdFlex: draft, schedule, publish, move
  and cancel posts on the connected Facebook, Instagram, TikTok,
  LinkedIn, X and YouTube accounts, and read real Facebook and Instagram
  results. Nothing goes out before the user confirms a preview. Load it
  before any AdFlex posting, account or insights tool. Use when the user
  asks, in any language (Arabic too), for things like: "write a
  caption", "write a post about our offer", "publish this to TikTok",
  "give me 3 hooks", "post this", "schedule this for tomorrow 9am",
  "move my post to Friday", "cancel the scheduled post", "did it go
  live", "how did my posts do", "how did my reels do last month". Chain
  with adflex-generate to make the image or video first. NOT for: making
  media (use adflex-generate), editing footage (use adflex-video-edit),
  paid ad campaigns, replying to comments or messages, or results for
  networks other than Facebook and Instagram.
argument-hint: "[caption or idea] [media] [when] [accounts]"
---

# AdFlex Social Publish

Write posts people want to read, and put them on the right account at the right time. Nothing goes out before the user says yes.

## Step 0: Connection

1. If no AdFlex tools (such as `list_businesses`) are available, ask the user to add the connector, then stop:
   - Claude Code: `claude mcp add --transport http --scope user adflex https://api.adflex.ai/api/mcp`, then `/mcp` to sign in.
   - Other clients: add the HTTP MCP server `https://api.adflex.ai/api/mcp` and sign in.
2. Posting needs the `mcp:publish` scope. On an auth or scope error, ask the user to reconnect AdFlex and allow publishing.
3. With more than one business, call `list_businesses` once and pass `business_id` everywhere.

## Always

1. **Post or schedule only when the user asks for it in this chat.** Drafts are always fine.
2. **Show it first.** Every post, schedule, move or cancel gives a preview. Show the account, the time, the caption and the media, and go ahead only after a clear yes.
3. **A yes to anything else is not a yes to post,** such as liking an image. Not sure what the yes was for? Ask once more.
4. **Never post twice.** If something times out, check whether it went out before you try again.
5. **Never say a post is live** until its status says so.

## 1. Write the caption

- Know what the post should do: sell, teach, remind or start a talk.
- **The first line does the work.** It must make sense alone, before the "more" cut.
- **Build it in four steps:** the hook, one true detail that proves it, what it means for the reader, one clear action.
- Write to one person, the way they talk. Concrete beats clever: "baked at 5 this morning" says more than "always fresh".
- The caption adds something the picture doesn't show. Never describe the picture.
- One action per post: visit, order, save, send or answer. Don't beg for comments.
- Short lines with space between them. An emoji only if the brand uses them.
- Use the brand's tone, and the reader's language and dialect. If the dialect isn't clear, ask once.
- Only facts from the user or their page. Never invent a price, an offer or a date.

Give **three captions with different ideas** and mark the one you suggest. Asked for hooks only? Give five first lines of 8 words or fewer. When the user wants only words, stop there. More in `references/captions.md`.

## 2. Match the place

| Place | What works |
|---|---|
| Instagram feed | Image or carousel, 4:5. Five hashtags at most |
| Facebook feed | Image or carousel, 4:5. Longer text is fine |
| Story | One image or video, 9:16. Few words |
| Reel, TikTok, Shorts | One video, 9:16. Strong first second |
| X | 280 characters. One sharp thought |
| LinkedIn | A useful point first, then the story |

- Instagram and TikTok need an image or a video. No visual yet? Make one first with adflex-generate or adflex-carousel.
- An animated GIF works only on X and LinkedIn.

**One idea, several networks?** Rewrite it for each one: the first line, the length and the tone. Never paste the same text everywhere.

**Several posts?** Give each one another job, such as teach, show, prove, offer or talk, and don't put two offers in a row. The feed should look like one brand and sound like one person.

## 3. Post it

1. **Check the accounts** (`list_social_accounts`). An account that needs to be connected again blocks the post: show the link the tool gives.
2. **Agree on the time,** with the city or time zone. No idea when? Look at when their best posts went out (`list_published_posts`) and suggest one time.
3. **Ask who can see it** before a TikTok or YouTube post. Never choose public or private for the user.
4. **Show the preview,** wait for the yes, then confirm. Media for a draft goes in with `attach_media_to_draft`.
5. **Report** what happened to each post.

YouTube Shorts, and TikTok posts that need a choice of who can see them, can only be posted now, not scheduled. A post that is already scheduled (`list_scheduled_posts`) can be moved (`reschedule_post`) or cancelled (`cancel_scheduled_post`), but not sent early: point the user to the scheduled posts page, and never make a copy.

## 4. How did it do?

For Facebook and Instagram, use `get_post_insights`. "Lately", "last month" or no time given means 30 days. Say which days you cover. Give the main number, what did best and one thing to try next. Say only what the numbers show, and read `references/insights.md` before you report them.

Reply in the user's language, briefly, with no codes.

## References

- `references/captions.md`: how to write captions and hashtags, and what each network needs.
- `references/insights.md`: how to read and report results honestly.
