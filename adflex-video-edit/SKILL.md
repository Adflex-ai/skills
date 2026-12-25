---
version: 0.3.0
name: adflex-video-edit
description: |
  Video finishing with AdFlex: import, look inside, cut, join, mute,
  mix, write down what is said, and grab frames. Load it before any
  AdFlex import, cut, join, mute, mix or inspect tool, even for one
  quick edit. Use when the user asks, in any language (Arabic too), for
  things like: "import this reel", "trim this clip", "cut from 0:03 to
  0:09", "join these clips", "remove the sound", "add this voiceover to
  the video", "put this song on it", "grab the last frame", "what
  happens in this video", "transcribe this video", "what does she say",
  "the hand looks wrong at the end", "bring back the original sound",
  "add captions to this video". Chain with adflex-generate for missing
  voice, music or shots, and adflex-social-publish to post. NOT for: new
  footage (use adflex-generate), AI changes such as swaps, lip sync,
  style or extension (use adflex-video-remix), multi-step Workflows (use
  adflex-workflows), or posting (use adflex-social-publish).
argument-hint: "[video url or file] [trim | join | mute | mix | frame | inspect | transcribe]"
---

# AdFlex Video Edit

Finish footage that already exists: cut it, join it, fix its sound, or tell the user what is in it. Nothing new is filmed here.

## Step 0: Connection

1. If no AdFlex tools (such as `list_businesses`) are available, ask the user to add the connector, then stop:
   - Claude Code: `claude mcp add --transport http --scope user adflex https://api.adflex.ai/api/mcp`, then `/mcp` to sign in.
   - Other clients: add the HTTP MCP server `https://api.adflex.ai/api/mcp` and sign in.
2. On an auth or scope error, ask the user to reconnect AdFlex with `/mcp`.
3. With more than one business, call `list_businesses` once and pass `business_id` everywhere.

## 1. Get the footage

- Use the user's file, a clip made in this chat, or a public Reel or YouTube link. TikTok links can't be read, so ask for the file.
- Use the exact video they linked. Never a similar one.
- Bring it in once, and use the newest version for each next step.

## 2. Pick the edit

| The user wants | Do |
|---|---|
| A shorter clip | Trim it |
| Several clips as one | Join them in order |
| No sound | Remove the sound |
| Voice, music or effects | Mix them in |
| One soundtrack instead of the old one | Replace the sound |
| A still from the video | Save a frame |
| To know what is in it | Look at it, or listen to it |
| The words written down | Make a transcript |

`references/finishing-recipes.md` has the steps for each one.

## 3. Edit well

- **Cut on meaning.** Start just before the action and end just after it. Never cut inside a spoken word.
- **Cut dead air** at both ends of every clip. It makes the biggest difference.
- **Keep the original shape and sound** unless they ask to change them. When you join clips, say clearly that the sound stays, or the result is silent.
- **Join at full quality,** 1080p, for anything that will be posted.
- **The voice comes first.** Keep music well under it, about -20 dB, and let it drop while someone speaks. Fade it in and out.
- **Fix by cutting.** A strange hand, an extra person or a bad ending can often be trimmed away. Offer that before making the shot again.

## 4. Give it rhythm

- **The first two seconds decide.** Open on the strongest moment, not on the introduction.
- **Cut on movement:** a hand moving, a head turning. The eye follows it and doesn't see the cut.
- **Change the view at every cut:** wide, close, detail. Two similar shots in a row look like a mistake.
- **Hold a shot until it is understood, then leave.** One to two seconds for a detail, two to four for a face that speaks.
- **Let the voice lead the picture.** The next line can start while the last shot is still there.
- **Cut to the music:** picture changes on the beat, and the film ends on its last hit, not after it.
- **Silence is a tool.** Half a second without music before the main line makes it stronger.
- **End on one thing:** the product, the face or the offer. Hold it long enough to read.

## 5. Look and listen honestly

- You see chosen moments, not every frame. Say what you checked.
- Pictures don't prove what is said. Listen only when the question is about sound.
- A transcript is in the language that was spoken. Names and dialect words need a human check. Label a translation as a translation.

See `references/inspection.md`.

## 6. What belongs elsewhere

- **New voice, music, effects or shots:** make them first with adflex-generate, then come back.
- **Swaps, lip sync, another style, a longer or sharper clip:** adflex-video-remix.
- **Captions on the picture, overlays, speed changes, color grading:** not available here. Say so and offer the closest option. Never report an edit that didn't happen.

## 7. Deliver

Check the start, the cuts, the end and the sound. Then show the final video and offer one next step. **If the user also wants it posted, load adflex-social-publish before any posting tool.** Reply in the user's language, briefly, with no codes or tool names.

## References

- `references/finishing-recipes.md`: the steps, sound levels and recipes for each edit.
- `references/inspection.md`: how to look at footage and report what you can and can't tell.
