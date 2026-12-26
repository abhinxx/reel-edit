# Edits for Mac: tools and traps

The tool set follows the screen: home shows few tools, the editor many. Times are timeline seconds. Canvas is 0-1, x/y = the
element's centre. First written in November 2026; dates show when something was checked.
**The app has changed since. The live tool list wins over this file.** Checked against it on 2026-12-26: there is no
`transcribeClip`, and `findPauses`, `quietPoint`, `loudness`, `audioLevels`, `frameSheet` take no `path` any more, only
`id`: a timeline clip (times = timeline seconds) or a library item (times = source seconds). To measure a file, bring
it in with `importToMediaBin` and use its library id. Other recipes below were not re-tested.

## Getting in
- Tools missing or "Cannot reach Edits": ask the creator to open Edits with automation turned on (Settings), then reconnect its MCP server. Only home tools
  showing: call `appState` and open the project.
- Prefer a named tool, then the app's UI actions (`appState`, `selectTool`, `editValueField`), then computer use. Never kill apps.

## What moves when you change something
- **Cutting the main track:** turn ripple on for all tiers first. Things inside the cut vanish, later ones shift, one that spans it
  keeps its old end (trim it). Check the next three joins.
- **Re-cutting a finished section:** note its overlays, remove them, cut, rebuild from the new word times. Moving many by hand drifts.
- **A new shape or text** lands on top and hides captions: move it below them in the same step.
- **A card that pops from small** shows what's behind it for 0.2 s: end the old layers at its first frame.
- **Drawing cards with PIL:** draw on RGB and apply the rounded mask last, or text edges turn see-through (check alpha is 255).
- **Read back after every split, trim or delete:** ids and times change, and some reads are stale.

## Recipes
- **Copy (before a massive change):** `duplicateProject {id}` (home) -> `renameProject` -> `openProject {id, name:""}`. Clip ids via `clips`.
- **Transcribe (worked 2026-12-25):** put the clip on a SCRATCH project's timeline, `generateCaptions {source:"video",
  language:"en"}`, read `captions` (word tokens with times). Never in a project the creator has touched: it changes the caption
  set. A local speech model, if there is one, gives a second opinion.
- **Cut point:** `quietPoint {id, seconds, window:0.02-0.1}`. `belowSpeechDb` >= 30 is clean; < 20 the
  words touch.
- **Assemble / cut:**
  1. `splitAt {id, times:[...]}`: returns the pieces with ids.
  2. `clearSelection`, then `selectById {addToSelection:true}` for each piece to drop.
  3. One `delete`.
  - With overlays present, `setRippleTiers {tier1:true, tier2:true}` first.
- **Reorder:** `reorderClip {id, position}`, where position is the final index.
- **Pauses:** `findPauses {id, start:<clip start>, duration:<clip len>, minDuration:0.28, thresholdDb:-48}`.
  Shrink each pause to ~0.1 s (split at s+0.05 and e-0.05, delete the middle).
- **Volume:** `loudness {id}` gives LUFS; `setVolume {id, volume:1.5}` is about +3.5 dB.
- **Label text:**
  1. `addText {text, atSeconds, duration}`
  2. `setTextFont {family:"HelveticaNeue-Bold"}`
  3. `setTextStyle {size, bold, color}`
  4. `setTextPosition`
  5. `setTextAnimation none`
  6. `setEmphasis {style:"outline", color:"#000000"}`
- **Logo / photo:** `addOverlay {path, startSeconds, x, y, scale}`. Scale = fraction of canvas width; default
  length 3 s. Overlays trim correctly: `trim {side:"right", deltaSeconds}`, negative lengthens.
- **Chat card:** `addShape {x,y,width,height,color,opacity:1,cornerRadius:0.04,...}`. It lands on a NEW TOP layer
  and hides the texts, so `moveToLayer {id, toLayer:<empty lower index from tracks>}`. Bubbles use `setEmphasis
  backgroundPill`.
- **Captions (verified 2026-12-14, all by tools, ~10 min for 25 captions):**
  1. `generateCaptions {source:"video", language:"en", curseWords:false}` (one call; 29 phrase captions for 82 s).
  2. `deleteCaptions {id}` the ones under the custom hook block and the stray ~0.03 s fragments at cut points.
  3. `editCaption {id, text}` for misheard names ("Claude do it" -> "Claude Duet") AND to strip punctuation:
     Short Hard Cut shows "accounts," even with `hidesPunctuation:true`. Keep the same word count and the word
     timing stays; strip only trailing . , ? ! (keep "$2,000", "step-by-step", "don't").
  4. The style goes in step 1 (`generateCaptions {style:"Short Hard Cut"}`): one word at a time, sets the serif Poster font.
     Then bring back the reel's own look: SKILL.md > Rebuilding without losing the look.
  5. `setTextFont {id, family:"HelveticaNeue-Bold"}` per caption, AFTER every `editCaption`: editing the text
     resets the font to the preset's.
  6. `setTextStyle {id, size}` and `setTextPosition {id, x:0.5, y}` per caption, with this reel's values (preset default y 0.75).
  7. `captions` can keep showing fontName Poster after the change. `elements` and `getElement` read the real font, size
     and position (checked 2026-12-26). Look at a frame too. Steps 5-6 are parallel calls, one message each.
  8. Over white screenshots: `addShape` a dark pill per caption span (STYLE.md > Captions), then `moveToLayer` it
     under the captions (see the trap on layers below).
  5. `captions` output is big (~70 KB): read it from the saved file with a short script.
  6. Phrase breaks (only for phrase styles like Simple): `splitCaption {id, time}` between words (word times = take transcript + clip offset; they match the
     caption times). Returns `newIds` [first, second]; split the second again for 3+ pieces. Simple pages anything over
     ~23 chars by itself, mid-phrase: keep every caption under that. Verify on the export (caption band crop grid).
  7. Captions live on one overlay track near the top; a new `addShape` lands ABOVE it: `moveToLayer` it one below.
     A shape is a full-canvas image: `setTransform y` moves the whole canvas (band at y .76 -> set y .5 - .04).
- **Look (the default check, seconds):** `frameSheet {times, columns, cellWidth}` (no id = the edit) renders the live
  timeline at those times and returns the image inline. Use it while working instead of exporting. Its saved copy under
  `~/.claude/projects/.../tool-results/` is the readable one.
- **Face box:** `detectSubjects {id, start, end, kinds:["face"], sampleEvery:0.5}` (x/y = top-left of the box).
- **Fresh take (verified 2026-12-05):** `newProject` -> `setProjectDynamicRange` SDR -> `importToMediaBin {path}` ->
  `addMediaPanelItemsToTimeline {aliasIds:[alias]}` (no other args) lands the whole take on the main track. `addMedia` is
  audio only (music/soundEffect/voiceover). Reorder after split/delete: `reorderClip` position = final 0-based index.
- **Pauses in one call:** `findPauses {id:<library id of the take>, start:0, duration:<len>}` returns SOURCE times; map to
  each clip with startTime + (src - sourceInPoint), split all, delete all in one go.
- **Check the cut by ear:** transcribe the EXPORT (a local speech model, or a scratch project as in Transcribe) and compare it with
  the plan: a missing or half word = move the cut. `scripts/joins.py` gives frames, levels and silences per join.
- **`export` never overwrites** (2026-12-26): give a path where no file exists yet.
- **Learned 2026-12-26:** a new project can come up 16:9, so `setCanvas` 9:16. `setTextStyle` size is in canvas points
  (captions ~84-90), not the number `captions` reports. `applyEdits` does up to 128 trims/moves/volumes in one undo step.
  1080x1920 PNG overlays at scale 1 land exactly.
- **Fresh takes, other route (UNVERIFIED):** `newProject` -> `setProjectDynamicRange` SDR -> `importToMediaBin {path}` ->
  `mediaBin` for alias ids. Then either `addMediaPanelItemsToTimeline {aliasIds, sourceIn, sourceOut, startTime}`
  per range (may land off the main track: `convertToMain`), or put the whole take on main and split/delete
  (the verified route).
- **Video overlay (verified 2026-11-18):** `addOverlay {path:<.MOV/.MP4>, x:.5, y:.5, scale:1}` = full-screen cut-in. Length =
  the whole clip and its AUDIO IS ON: `setVolume 0`, `trim right`, then `slipClip {id, deltaSeconds}` to pick the source window
  (bounds stay put). `.MOV` imports fine; HEIC: `sips -s format jpeg` first.
- **Quiet point in source time:** `quietPoint {id:<library id of the take>, seconds}` works after the clip is cut.
- **Stills for collages without ffmpeg:** `scripts/frame <video> <sec> <out.jpg>`, then PIL crop. Contact sheets and
  caption checks: `scripts/sheet`, `scripts/capcheck` (see SKILL.md > Finish).
- **Motion check (UNVERIFIED):** `previewVideo` when a still frame can't show the problem. Check an overlay's
  real size with `getTransform` if `scale` looks off.
- **Export (verified 2026-12-10):** `setExportSettings {resolutionType:"HD", resolution:"1080x1920",
  aspectRatio:"nineBySixteen", frameRate:<project fps>, quality:"high", dynamicRange:"SDR"}` -> `export {path}` ->
  `wait 50` -> `exportStatus` (a 90 s reel takes < 50 s). Settings can reset between sessions (one export came out
  2662x3156): check the file's dimensions after every export.
- **Animated overlay (verified 2026-12-05):** `addOverlay` (3 s default) -> `trim {side:"right", deltaSeconds: 3 - wanted}`
  -> `setTransformKeyframes {id, keyframes:'[{"time":0,"x","y","scale","rotation"},...]'}`, time relative to the
  element start (readback with `getTransformKeyframes` shows absolute times). Keyframes replace `setTransform`.
  Generate all calls from one spec file (start, end, x, y, scale, keyframes) and snap times to frames (1/60).
- **Swap an overlay's picture** keeping timing and motion: `replaceElementMedia {id, path}`.
- **Sound effects (verified 2026-12-14):** `searchSoundEffects {query}` -> catalog id. `pause` first (a playing
  playhead shifts placement), `seek {seconds}`, then `addSoundEffect {effect:<id>}` lands at the playhead; one
  seek+add per message. Then `setVolume` from the table in STYLE.md > Sound (never leave 1).
  - `replaceSoundEffect` only takes the 5 bundled files. To swap a catalog sound: `deleteSoundEffect`, then
    seek + `addSoundEffect` at the same time.
  - Their Saved tab can't be browsed (`category:"saved"` refused) and search misses plain "Pop": `addSoundEffect
    {effect:"Pop"}` by title works.
  - Ids: Pop 1946614579464123, Footstep (muffled) 1684406430017544, Notification (chat) 7 1920487918566736,
    Notification (chime) 3 1174306264877592, Notification (chat) 2 1415693766642916, New message 506946915748494,
    Mouse click (single) 1 801813285845459, Notification (pop-up) 8 1710789010643308, Coin collect (gaming)
    1150347147072659. Other short soft ones: Bubble pop 2 1702242484929241, Select click 1049882101431770,
    Button press (light) 1665240381612897, Pop (digital) 1694075919012499.
  - **Measure the level:** `audioLevels` can't read a sound element. Export, then `audioLevels {id:<library id of the export>,
    start, duration:0.4, hop:0.05}` at each sound vs the previous export at the same seconds: same voice, so the
    difference is the effect. Target: peak ~-20 dB.
  - They may add sounds on a second audio track; read every audio track (`tracks`, then `elements {trackId}`).
- **Look effects:** `applyFilter` `color_wide_lut14` = Greyscale; `applyEffect` `video_film_grain`. Apply to one
  clip piece (split it out first) for a cold open.
- **Split in source time:** `splitAt {id, times:[source s], snap:"sourceFrameCeil"}` returns the piece ids.
- **Ripple across overlays:** with `setRippleTiers {tier1:true, tier2:true}`, overlays and sounds after a cut move
  left with it; one that spans the cut keeps its old END, so trim it by the cut length.

## Native kit (catalogs read 2026-12-14; check these before building anything in PIL)
- **Text:** `addText` -> `applyTextPreset` (73: caption styles + looks) -> `setTextAnimation` (77: typewriter, scaleIn,
  fligPop, fligStamp, fligHeadline, fligStepByStep (word by word), fligWordHighlightBox, fligReveal, slideInLeft...).
- **Panels:** `addShape` (filled rect, rounded, any colour): backgrounds that fill a zone, scrims, cards.
- **Effects** (`applyEffect`, 148, video elements): video_simple_blur / video_cutout_blur (blur), video_push_zoom,
  video_zoom_in, video_steady_in, video_blur_fade_in, video_soft_mask_in, video_fade_in/out, video_film_grain.
- **Transitions** (`addTransition` at main-track clip boundaries, 51): dissolve, slide_up/down, zoom, wipe, blur.
- **Masks / crops:** `setMask` rectangle|ellipse|line (relative to the content; corner radius, feather, invert);
  `cropClip` also works as a real crop. After a crop, transform x/y positions the CENTRE OF THE CROPPED picture.
- **Layouts:** `splitScreen {id, layout, panels, background, gap}` builds a two-panel layout from one element.
- Catalog ids: `listCatalog {kind}` (transition, videoEffect, filter, lut, textAnimation, textPreset, captionStyle,
  font, emphasisStyle, maskShape).

## Traps (each one cost time)
- **The `frameSheet` file is saved in the app container** (Bash can't read it): use the tool-results copy.
- **`slipClip` on an overlay wipes its keyframes:** slip first, set keyframes last.
- **A negative LEFT `trim` on a still shifts the whole clip** (its end moves too). Read back, then fix with a right trim.
- **`replaceElementMedia` with a file name it has seen reuses the cached alias** (`reusedExistingAlias:true`) and
  shows the OLD picture. After rebuilding a PNG, save it under a new name (`x_b.png`, `x_c.png`) and replace with that.
- **`setExportSettings` resolution is `WxH`** (`1080x1920`), not `1080p`.
- **`addSoundEffect` can land at the END of the timeline** instead of the playhead (first add after other edits).
  Read the sound track back (`elements {trackId}`) and `move` strays to their time.
- **`replaceElementMedia` can drop an overlay's pose** (it jumped up and shrank). Re-set its keyframes after a replace.
- **A new `addShape` lands on the top layer, above the captions** (it hid them). `moveToLayer {id, toLayer:N}`:
  N = the element's position in the `tracks` list (0 = main video). Pick a layer above the content it must cover
  and below the caption track that is empty for the shape's whole span (e.g. a layer holding only the last ending
  card). Several shapes can share that layer. Check with a frame.
- **Pillow can't draw flag emoji** (two-codepoint sequences need raqm). Single emoji work with Apple Color Emoji at size 160.
- **`beatMarkers` / `audioOnsets`:** an even grid / every sound, and library songs are unreadable. Never cut on them.
- **Music `trim`:** a right-trim once moved twice the delta. Read back and correct.
- **Keyframed overlay:** their drag adds a keyframe and the overlay starts gliding. To pin it, `removeTransformKeyframe`
  each one, then `setTransform`.
- **Deleting a track's last piece removes the track** ("track not found"): add new pieces to an existing track.
- **A 20 dB `quietPoint` can still be mid-word.** Cutting "this" at 60.32 left "th..." and ate the next word's
  start. Use `findPauses {thresholdDb:-45, minDuration:0.02}` on a 1-2 s window for the real gap, then transcribe
  the export.
- **Playback can start on its own** after some calls; sounds added while playing land late. `pause` before `seek`.
- **Transcript word times run up to ~0.3 s off.** A cut "between" touching words dropped "they": re-transcribe every cut
  under 20 dB, widen with `trim left` negative.
- **`fligStamp` needs ~0.8 s to settle**; on shorter text it shows mid-zoom. Use `fligShortPop` under 0.6 s.
- **Sandbox:** imports and exports only under `~/Movies`, with absolute paths, never `~`.
- **After any split, trim or delete, ids and times change.** Re-read before the next edit.
- `duplicateProject` is a home-screen tool only. `transcriptJumpCut` is in the docs but wasn't exposed.
- **First trim on text or a caption sets duration = endTime - delta** (it grows). Later trims are relative. Fix:
  a second trim with delta = current duration - wanted duration. A caption trim may also move it in time or onto
  another track: `move {id, toSeconds}` it back.
- **Caption trims drop words** whose stored token times fall past the new end. `editCaption` resets the end to
  the token span. To shorten a caption:
  1. `splitCaption {id, time}`. It refuses a time with no token on one side, so try another time.
  2. `deleteCaptions {id}` the unwanted piece.
  3. `editCaption` each remaining piece's text.
  4. If a piece overlaps the next caption, `move` it slightly earlier. Overlapping captions render garbled.
- **`generateCaptions` leaves 1-word stray captions (~0.03 s) at cut points** from word fragments ("cave", "Like"):
  scan `captions` for tiny durations and `deleteCaptions {id}` them.
- **`generateCaptions` adds a second set on top** of the existing one. `deleteCaptions {}` wipes every caption,
  their hand edits included. Avoid both once they have touched the captions.
- **Stale reads:** after a multi-delete, `clips`/`captions`/`getElement` can show old times. Trust `elements` +
  `frameSheet`.
- **`addText` can land at the wrong time.** Read back `startTime`; `move` if needed.
- **A new shape covers everything below it**: `moveToLayer`.
- **Never:** `selectSpeedPanelPreset` / `dragSpeedPanelCurve` (they crash the app); posting tools. Library music
  exports silent through automation: leave music to them.
- **New projects start HDR:** `setProjectDynamicRange` SDR before export.
