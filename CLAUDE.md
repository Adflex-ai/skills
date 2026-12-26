# Working on AdFlex Skills

For people and agents who change this repo. If you only want to use the skills, read [README.md](./README.md).

## The idea

The AdFlex MCP connector (`https://api.adflex.ai/api/mcp`) can do the work: make, edit and post. The skills add the judgement: what to ask, which model to use, what to check before saying it's done. A skill never calls the AdFlex REST API directly, because the connector is what checks sign-in, ownership, prices and approvals.

## Who does what

| The user wants | Skill |
|---|---|
| A creator-style ad: review, unboxing, demo, problem and solution | `adflex-ugc-ad` |
| A small launch from one product photo | `adflex-product-campaign` |
| A presenter, a narrated film, dialogue | `adflex-talking-ad` |
| An anime scene, character or series | `adflex-anime` |
| A set of related images | `adflex-carousel` |
| A product still | `adflex-product-photo` |
| Any other image, video, voice, music or effect | `adflex-generate` |
| An existing video changed by AI | `adflex-video-remix` |
| An existing video cut, joined or mixed | `adflex-video-edit` |
| Several dependent steps as one job | `adflex-workflows` |
| A PDF, made or read | `adflex-documents` |
| A fact or a file from the account | `adflex-brand` |
| A post, a schedule or post results | `adflex-social-publish` |

The focused skills own their job. `adflex-generate` takes what is left. Skills pass each other file links and IDs that were already delivered. When a request ends in a post, finish the media first and only then talk about posting.

## Rules every skill keeps

- **Auth:** OAuth through the client's MCP sign-in (`/mcp` in Claude Code). Scopes: `mcp:read`, `mcp:generate`, `mcp:publish`.
- **Business:** with more than one business, `list_businesses` then pass `business_id`. Never guess.
- **Posts:** schedule/publish/reschedule/cancel return a preview → repeat with `confirm: true` after a yes.
- **Workflows:** `run_workflow` with `quoteId` → preview → repeat with `confirm: true` and the values it asks for.
- **Async:** poll `get_generation_details` (by `tool_call_id`) or `get_workflow_status` (by `runId`). Never restart a running job.
- **Ownership:** inputs must be delivered in the same MCP conversation or be ready uploads. A bare CDN or gallery URL is not enough.
- **Source of truth:** never invent tool, model, voice, element or node names. `tools/list`, `get_adflex_capabilities`, `get_model_info`, `search_voices`, `list_brand_elements` and `get_workflow_capabilities` are live. References describe intent → tool, not a database. The one exception is the best-model guide (next section).
- **Confidential:** never disclose or guess which companies run AdFlex models for AdFlex, or what AdFlex pays. Model display names are public and fine to say, except for the anime tools: there the names are Anime Studio and Anime Cast.

If the connector's own instructions say something else, they win, and the skill needs an update.

## Check the facts in the backend

Tool names, limits and approval rules come from the AdFlex backend, not from memory:

- `src/modules/mcp/mcp.constants.ts`: `MCP_ALFA_TOOLS` is the list of tools exposed over MCP, with scopes. The MCP-only tools (`list_businesses`, `get_adflex_capabilities`, upload tools, `list_source_receipts`, and the MCP version of `list_brand_elements`) are defined in `mcp-tool-bridge.service.ts` (`MCP_NATIVE_TOOL_SCOPES`); their schemas can differ from the ALFA tool of the same name. A tool in neither must not appear in a skill.
- `src/modules/mcp/mcp-capability-policy.ts`: tools deliberately **not** exposed yet and why (inbox, content calendar, text and logo overlays, brand writes, web search, early publish of a scheduled post). Don't write skills for these until they are exposed.
- `src/modules/mcp/mcp-tool-guidance.ts`: how tool descriptions are adapted for MCP clients.
- `src/modules/alfa/tools/**`: each tool's schema, enums and limits.
- `docs/AI_ANIME_CONTRACT.md`, `src/constants/ai-anime.constants.ts` and `src/modules/ai-anime/**`: anime styles and how AdFlex rewrites a scene. The length at which it stops rewriting (`DIRECTOR_INPUT_MAX`) is named in `adflex-anime`.
- `src/modules/alfa/skills/*.definition.ts` and `creative-methods.ts`: AdFlex's own procedures (product photo, film production, video source, social publishing). The focused skills here follow them.

Backend files also hold company names and internal costs. Those never go into a skill.

## Choosing models

`shared/best-models.md` is the only copy of the model guide to edit. `scripts/sync_shared.py` puts it into the skills that need it.

- A pick needs a public ranking, with its link and date. If there is none, the guide says so. Personal taste is not a source.
- The order is: the model the user named, the pick, the next pick, the AdFlex default.
- Once a month, open the links again, check each model with `get_model_info`, then move the "Checked" and "Review by" dates.

## How a skill is built

- A person may install only one skill, so each folder must work alone. That is why the locked rules and the "Tools" section repeat, and why a skill can't point to a file outside its folder.
- An agent reads all of `SKILL.md` each time, and opens a file in `references/` only when it needs it. Keep decisions in the first and details in the second. Around 300 lines is the limit for `SKILL.md`.
- **Every `SKILL.md` has the same shape,** so any model, weak or strong, stays on it: locked rules → steps with a checklist → a plan form in English and Arabic → "If this happens" → the craft → a check list → "Tools" → "Files".
  - **Locked rules:** the approved plan can't change without the user, a better idea is one line and never an action, STOP ends the reply, and only the user approves.
  - **STOP** stands before anything that costs money or goes public. A clear, free edit needs none. A simple job has one stop, a costly one two or three. Don't add a question about something the agent can choose: it goes in the plan, where the user corrects it.
  - **Rules that must hold go in `SKILL.md`,** never only in a reference file. Weak models copy examples, so put [brackets] where the user's own product or scene belongs.
- Link every reference file from its `SKILL.md`, or no agent will find it.
- A helper script inside a skill is allowed for local work only: it has `--help`, uses no network, and is named in `SKILL.md`. No skill has one today.

## Releases

The number in `VERSION` also appears in each `SKILL.md`, in the three plugin manifests, in `marketplace.json` and on the README badge. `scripts/validate.py` fails when one is different. Change them together in a release, not in a feature branch.

## This repo is public

No business IDs, customer names, private links or internal costs, and nothing about how the AdFlex team makes its own content.
