# Looks and fixes

`get_anime_catalog` has the live list of styles, prices and lengths. This page only helps to choose.

## What each look brings along

AdFlex adds the look to every Anime Cast picture and every clip, with its own light, things and camera: `modern_tv` asks for gentle camera slides, `hand_drawn_film` for afternoon sun and wind in the grass, even in a paved street at night. That helps a single picture or a scene AdFlex writes for you, and fights with shots you wrote yourself. For those send `style_id: null` and describe the drawing in your text. `gen_image` doesn't know the look either way, so say it in words.

| You want | `style_id` | It brings (your words for `gen_image`) |
|---|---|---|
| A scene you direct shot by shot | `null` | nothing: the drawing sentence in your scene does it |
| A safe, modern choice | `modern_tv` | thin clean lines, flat color with one hard shadow, bright painted background |
| Warm: food, family, nature | `hand_drawn_film` | soft pencil lines, watercolor, green and blue sky, afternoon light. Daytime only |
| Memories of the 90s | `retro_cel_90s` | thick even ink lines, flat cel paint, slightly faded colors, light film grain |
| A big loud battle | `shounen_action` | bold outlines, speed lines, flying debris, glowing energy |
| A dark duel | `dark_sakuga` | rough black brush ink, deep shadows, one red accent |
| Magic and power | `glowing_elemental` | fire, water or lightning that lights a dark scene |
| Serious, grown-up, city | `realistic_seinen` | natural proportions, muted colors, detailed streets |
| Love, beauty, perfume | `shoujo` | very fine lines, large bright eyes, petals and sparkles, pastel glow |
| Robots, tech | `mekha` | giant robots, armor plates, cold steel, camera looking up |
| Neon city, chrome | `retro_scifi_80s` | airbrushed chrome, magenta and cyan, city at night |
| Cute, toys, stickers | `chibi` | big head, tiny body, soft thick outline, candy colors |
| A loud brand, fashion, music | `neon_angular`, `crisp_pop`, `duotone_opening` | flat blocks of strong color, sharp shapes, poster framing |

The other looks (paper, clay, pixels, simple 3D and more) have names that say what they are. For those, change the first line of the scene too: "Stop-motion paper from the first frame to the last."

Not sure? Take `modern_tv`, or draw the same opening picture in two looks and let the user choose. That is two pictures, so show both prices.

## Special cases

- **The next scene of a series.** The same approved sheet can start any new clip, so nobody changes. To go on without a cut in the same place, start from the last frame (`extract_video_frame`, free), taken from the 1080p version if there is one. Look at it with `inspect_media` first: who is there, and on which side. New place: a new sheet with the same character and the new place. `get_anime_series` shows the clips so far; `update_anime_series` changes the look for the next ones. Join scenes with adflex-video-edit (free).
- **A saved AI Influencer.** Put their `element_id` from `list_brand_elements` in `cast_ids` when you create the series. A wrong one is refused there, before anything costs credits. When `gen_image` draws the picture, pass the same ID in `element_ids` and write their `@handle` in the prompt.
- **The user's own drawing** can be the opening picture as it is, or one panel of the sheet. Upload it first.
- **A product that must end sharp.** Draw the last moment too, with the settings of the sheet: `gen_image` with `task_type: "combine_multiple"`, the approved sheet as `character` and the photo as `product`, in the same shape. Pass it as `end_frame_url`, and let the last shot describe that same picture. It is one more picture in the price.

## Longer scenes and fights

- **From 15 seconds up,** AdFlex adds its own curve to your text: calm for the first quarter, rising until 60%, the peak from 60% to 85%, then a quiet end. Fit your shots to it. For 20 seconds that is 0-5, 5-12, 12-17 and 17-20. A second surprise is a second clip.
- **A hit has four parts:** the wind-up, the contact, what it breaks, and what settles last. Give the contact its own shot.
- **When two people pass each other,** say where each one stands after it.

## The 12-frame version

Real anime moves in steps. Set `frame_rate_id` to `"12"` before the draft (8 and 16 work too), and the clip also comes with a free 12-frame version next to the original: `frameRateUrl` in `get_anime_clip_status`. Empty? Read the status again. The user can also switch it on the clip's page. Use it for a single finished clip; to cut, join or continue, use the original. It steps the camera too, so leave wide flying shots on `auto`. It can't be trimmed here, so after a design sheet it still opens on the sheet: use it for clips that start from an ordinary picture.

## Fixes, cheapest first

Every trim and join here is `assemble_video_clips` with `audio_mode: "preserve"`, and free. A film joined from several parts has 30 pictures a second, so sharpen it with `fps: 30`, after joining.

| You see | Do this |
|---|---|
| A bad start or end | Trim it: one clip, one trim. A new 1080p render is the same take, so trim that one too |
| A dead or wrong part in the middle | Can the story live without it? Cut it out: the same clip twice in `video_urls`, one trim up to that part and one from after it, both at a cut, with `aspect_ratio`. The sheet goes off in the same step. Say how long the film is now |
| It moves too smoothly | The 12-frame version. Free |
| One shot is wrong and the story needs it | Make only that shot again (see below), for about a quarter of a new draft |
| The ending needs a moment more | A new clip of 3 seconds or more from the last frame (see The next scene), joined on. Show its price |
| An action scene feels slow, like a row of beautiful stills | Count the cuts. Under one a second: write more and shorter shots, a different distance in each, and "no slow motion, no posing" |
| The middle feels like one long shot | Two shots of the same size or the same danger follow each other. Change one, or drop it |
| The sheet stays on screen or comes back | Trim more. Next draft: keep the first sentence of the scene exactly as it is |
| It looks like 3D or a photo | Keep the drawing sentence. Redraw the sheet flatter |
| The wow is weak | Make the part before it quieter and cut the sound just before it. Open the shot on the wow itself, and write how big it is and what it does to the place |
| An event is missing | Give it its own shot, one second or longer |
| A face, coat or product changes | It wasn't clear in the sheet. Redraw it with that detail large, and name it again in that shot. What a picture can't show, like the hair under a hat, needs words in the scene |
| A thing turns up twice, or in the wrong hand | Too many things in that shot. Keep two or three, and say who holds what |
| The product or its label is wrong at the end | Trim the end, or draw the last moment too (see Special cases) |
| Extra people | Write "Exactly two people" at the top and again in the wide shot |
| People swap sides | Say who is on the left and the right in every shot |
| A dark wall covers the screen | Something crosses close to the camera. Take it out of the text |
| Buildings bend | No dolly zoom. Write "straight, rigid buildings" |
| Writing appears | Take the signs and labels out of the sheet. A real product keeps its own label |
| The line is rushed or cut off | Fewer words, finished a second before the end |
| The accent is wrong, or a word sounds strange | Name the dialect and the city, shorten the line, and write how the word is said, with the stress in capitals: "t'akh-KHART". Make only that shot again (see below). Last resort, for a speaker who is far away or turned: `gen_voiceover`, laid over with `mix_audio_to_video` and `source_audio_mode: "replace"`. It also removes the clip's own sounds |
| The opening picture is refused | It must be a still JPEG, PNG or WebP on AdFlex, 300 pixels or more on each side, between 2:5 and 5:2 |
| A saved character is refused | They aren't an AI Influencer. Draw the opening picture with `gen_image` and their photo |
| The clip failed | Read the reason and change the text before a new try. Credits for a failed video come back; the opening picture stays |

## Making one shot again

Two paid steps, a picture and a 3 second clip. Show both prices together and ask once. For the clip's price use the sheet as a stand-in picture.

1. `extract_video_frame` just after the shot begins (free).
2. `gen_image` with `task_type: "edit_existing"`, that frame first in `reference_images`, and the sheet's model and settings. Name the one thing that changes, and say that everything else stays.
3. `gen_anime_clip` from that picture, `duration: 3`, more than 1,500 characters: "One single shot, no cuts", the camera as it was in that shot, and what happens second by second.
4. `assemble_video_clips` with three parts: the draft up to the shot, the new clip cut to the length of the old shot, the rest of the draft. Take the parts from the untrimmed draft, so its seconds still fit.
5. **The sound.** Does somebody speak in that shot, or is it the silent one? Join with `audio_mode: "preserve"` and leave the sheet out. In a chase the music would jump, so join the whole draft, sheet included, with `audio_mode: "silent"`, lay the draft's own sound back with `mux_audio_to_video` (`duration_mode: "source_audio"`), and trim the sheet off last. All free.

The film now has 720p and 30 pictures a second.
