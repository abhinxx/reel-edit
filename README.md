# reel-edit

**A Claude skill that edits reels like a director.** It works inside Instagram's Edits app for Mac: it finds the idea and the hook, cuts on
picture and sound, builds the visuals, and has the result picked apart before you see it.

![Five frames from finished reels: a cold open, a tool collage, a price card, a split layout and a comment notification](docs/hero.jpg)

## What it does

### Cuts on evidence, not on the transcript
A transcript says where a word is. It doesn't show the hand that starts a gesture you cut away. For every join, the skill lines up each
frame with the sound level and lists every silence.

![Before and after of the same cut, with frames above the sound level](docs/cut-check.jpg)

*Real output from one reel: a rough version, and the same moment after this check.*

### Builds ideas in layers
An unfamiliar idea gets several images around the speaker, each landing on its word, so the viewer connects them.

![Logos and files appearing one by one around the speaker](docs/layers.jpg)

### Keeps the face clear
No room for a card? Zoom in slightly with the top edge fixed, so the shirt is cropped and not the head.

![A card touching the hair, and the same card clear of it after a slight zoom](docs/head-room.jpg)

### Captions one word at a time
In step with the mouth. The key hook line can be one designed block.

![Single-word captions and a designed hook block](docs/captions.jpg)

## How it thinks

Every principle in [`SKILL.md`](SKILL.md) comes with its reason, a technique, and **how it goes wrong when applied blindly**. Some of them:

| Principle | Applied blindly |
|---|---|
| Judge each second by what lands with the sound off | a visual on every line, even where the face alone is stronger |
| Pace is how fast something new arrives, not how short the reel is | every breath removed, and the person sounds machine-cut |
| A note is evidence of a purpose | a licence to change things nobody mentioned |
| One mistake is not a rule | a ban that hurts the next, different video |

Only a short safety list always holds, such as never overwriting your changes and never installing anything without asking.

```mermaid
flowchart LR
  A[What kind of reel?] --> B[Idea, hook, order]
  B --> C[Cut on picture and sound]
  C --> D[Visuals, section by section]
  D --> E[Captions]
  E --> F{Three fresh reviewers}
  F -- real mistakes --> C
  F -- pass --> G[Draft in Edits]
```

The reviewers are a first-time viewer with the sound off, a strict editor, and a director. Two rounds at most.

## Set it up

You need a Mac, [Claude Code](https://code.claude.com/docs/en/overview), and Instagram's Edits app for Mac connected to Claude as an MCP
server named `edits`.

```bash
git clone https://github.com/abhinxx/reel-edit.git ~/.claude/skills/reel-edit
```

Build the three small frame tools once (needs Apple's command line tools):

```bash
cd ~/.claude/skills/reel-edit/scripts && for t in sheet frame capcheck; do swiftc -O $t.swift -o $t; done
```

The card and caption scripts also need Python's Pillow. Then ask Claude: *"Edit this reel: ~/Movies/take.mov"*.

## What's inside

| File | What it holds |
|---|---|
| [`SKILL.md`](SKILL.md) | how to think, and the steps from footage to finished draft |
| [`STYLE.md`](STYLE.md) | looks that worked, why, and when they're wrong. Make this one yours |
| [`EDITS.md`](EDITS.md) | how the Edits tools behave, and their traps |
| [`scripts/`](scripts) | frame sheets, cut checks, cards, captions, beat detection |

## Limits

- It can't hear. It measures sound and reads frames, so the last word on how a voice sounds is yours.
- Edits changes often. The tool notes are dated, and the live tool list wins.

## Credits

Ideas adapted from [video-use](https://github.com/browser-use/video-use), [koubo-cut](https://github.com/cedar1-bit/video-editing-skills),
[talking-head-editor](https://github.com/jihatasika-cmd/talking-head-editor) and
[reel-machine](https://github.com/Jacobmedford/reel-machine). No code was copied from them. Product names and logos in the screenshots
belong to their owners. This project isn't affiliated with Instagram or Anthropic.
