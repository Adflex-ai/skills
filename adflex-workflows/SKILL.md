---
version: 0.2.0
name: adflex-workflows
description: |
  Build, run and fix AdFlex Workflows: saved jobs with several steps
  that run once, as one job. Also the way to change a voice in a
  recording and to make precise image edits (extend the frame, relight,
  move the camera). Use when the user asks, in any language (Arabic
  too), for things like: "make this a workflow", "run the whole
  pipeline", "one voice across all these clips", "change the voice in
  this video", "expand this image to 16:9", "re-run the failed steps",
  "is my workflow done", "cancel the workflow". Chain with
  adflex-generate for single pieces and adflex-social-publish to post.
  NOT for: one image, clip or voiceover (use adflex-generate), simple
  trims or mixes (use adflex-video-edit), or loops, repeating schedules
  and pause-for-review (Workflows run once).
argument-hint: "[what the job should output] [source files]"
---

# AdFlex Workflows

A Workflow does several steps as one job: the result of one step goes into the next, without anyone passing files by hand.

## Step 0: Connection

1. If no AdFlex tools (such as `list_businesses`) are available, ask the user to add the connector, then stop:
   - Claude Code: `claude mcp add --transport http --scope user adflex https://api.adflex.ai/api/mcp`, then `/mcp` to sign in.
   - Other clients: add the HTTP MCP server `https://api.adflex.ai/api/mcp` and sign in.
2. On an auth or scope error, ask the user to reconnect AdFlex with `/mcp`.
3. With more than one business, call `list_businesses` once and pass `business_id` everywhere.

## 1. Is a Workflow the right way?

- **Yes:** several clips that need the same voice, a full video with voice, clips and joining, or a ready template.
- **Yes, even for one step,** when only a Workflow can do it: change the voice in a recording, make a picture wider, move its camera or change its light.
- **No:** one image, clip or voiceover (adflex-generate), or a simple cut or mix (adflex-video-edit).

A Workflow runs once. It doesn't repeat on a schedule or stop in the middle for a review. Don't promise that.

## 2. Plan it

1. Say what the finished result is, in one sentence.
2. Write the steps backward from it: what does the last step need?
3. Collect the inputs: the user's files, the exact script, the voice, the brand look.
4. Look for a ready template first (`list_workflow_templates`). Build your own only if none fits.

Keep it small. Every step must feed the result.

## 3. Build it well

- **Use only steps that exist.** Ask `get_workflow_capabilities` for the live list. Never invent one.
- **Choose the model for every step that makes media.** An empty one uses a default that may not suit the job. Take the pick from `references/best-models.md` and check that the step offers it. A model the user names always wins.
- **One voice, one look, one person.** Write one card for the look and one for the person, and use them word for word in every step. One approved picture feeds every clip.
- **Get the pictures right first.** Agree on the person, the product and the place before the long job starts. A weak picture makes every later step weak.
- **Plan the edit too:** the order, the length of each clip, where the voice starts, and how it ends.
- **Exact lines stay exact,** in their own script.
- **Send every final result to the output step,** or nobody will see it.

`references/recipes.md` has ready plans, and `references/lifecycle.md` has the details of each step.

## 4. Run it

1. Save the draft and show the user the steps and what they will get.
2. Start it when they agree.
3. Check on it calmly. Don't promise a time.
4. Some steps failed? Keep what worked and run only the rest again.
5. Something changed? Update the draft, then show it again.

Never start the same job twice after a timeout: check first whether it is already running. Don't rebuild failed steps outside the Workflow. Cancelling (`cancel_workflow_run`) can't be undone, so confirm it with the user.

## 5. Check and deliver

Watch the result as one piece: the order, the voice, the joins and the sound. Show the finished files, not the steps. **If the user also wants it posted, load adflex-social-publish before any posting tool.**

Reply in the user's language, briefly, with no codes. Never disclose or guess which providers run AdFlex models.

## References

- `references/recipes.md`: plans for common jobs.
- `references/lifecycle.md`: every Workflow tool, with retries and errors.
- `references/best-models.md`: the best model for each job, a second pick, and where the pick comes from.
