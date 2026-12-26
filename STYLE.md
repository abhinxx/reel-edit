# Looks that worked

A menu, not a law. Each entry says what kind of reel it came from and why it worked, so you can tell whether the reason holds this
time. Choose after SKILL.md > Start. The same look twice in a row is a warning sign.

**The bar for all of them:** would Apple ship this frame? One type family, aligned edges, sharp logos, nothing there "for the sake of
it". Check at 1080x1920, not on a thumbnail.

## Choosing
| Look | Suits | Why it worked | Wrong when |
|---|---|---|---|
| Face + building collage | lists, deals, explainers | layers stick and add up, so the viewer sees progress | the point is emotional, or there's little to show |
| Footage-led | places, events, stories, processes | shows the world being described; the face returns for feeling | there's no real footage of the thing |
| Minimal | a clear opinion, short tips | nothing competes with the delivery | the idea is unfamiliar and needs pictures |
| Music-led | montage, trailer | every visible change lands on a hit | the words carry the reel |

## Overlays
- **Flat and opaque.** No drop shadow, blur or glow on cards: see-through cards were unreadable over a face.
- **Layered around the speaker** for an idea: pieces appear on their words, stay together, then leave on one cut. A new big card
  replaces everything behind it at that frame, otherwise the old one shows around its edges.
- **Logos** on a white tile or the brand's own dark one, official and sharp. A real flag, never a drawn one.
- **Proof** is the real page: official, English, shown as a page (about 0.75-0.85 wide) and not cropped into giant text. To point
  at something, a crop that leads with it, or one ring. No highlighter pen, no zoom strip of the same page on top.
- **Steps** become pictures of the steps (a switch turning on, a bar filling), not a text list.
- **Photos of the creator** come only from the creator. No invented photos of them, certificates or results.
- **Placement:** find the face first (`detectSubjects`). Usually the band above it, y 0.12-0.42. Clear of hair, eyes, mouth.
- **Movement** is in the overlays: short entrances (up to 0.3 s: pop, slight toss, rise), no idle drift, exits on a cut. On the creator's
  footage only when asked; between layouts a straight cut.
- **A persistent element** (counter "3/7", deadline, comment keyword) orients the viewer. Small, near a top corner, in when first
  mentioned, clear of hair and Instagram's buttons. Custom-made if the native text looks cheap.

## Card kit (from the deals reel; `scripts/cards.py`)
SF Pro, labels 34-44 px, numbers 60-130. Dark #161618 with a 2 px hairline, or white with ink #111111. Secondary text #EBEBF5 at
65 %. Radius 34, full pills, tiles 420x150 in two columns with 28 px gaps. Highlight #123C78, sale red #FF2D55, yellow for counters.
Pieces: section chip, deadline calendar, price box (real price struck through, deal price big), comparison with one column
highlighted, sticker on a corner. Round numbers ("$5,000", not "$4,470") because they're heard once.

**Chat card** for a dialogue or a joke: beige #EDE3CF, the creator's side orange #D9774F right, the other side #2B2B25 left, small "seen".
The reply lands on its spoken word.

**Cold open:** the payoff line replayed first in black and white with grain and a "Later in this video" chip, so it reads as a preview.

## Text
- Section labels for footage-led reels: HelveticaNeue-Bold about 44, white with black outline, top centre, switching on the word.
- Punch lines: short, one every few beats. If every line has one, none of them is a punch.
- Hold at least about a second. If the rhythm is faster, cut the footage behind held text.
- Safe area: y 0.115-0.766, sides 0.033, nothing right of x 0.907 below y 0.60. No em dashes.

## Captions
The house style is **one word at a time**, no punctuation. Change it here if yours differs.
- **Starting look for a talking head,** one creator's settings: HelveticaNeue-Bold, size 90, white, centred, outline (black
  as rendered), x 0.5, y 0.69533, animation `fligShortHardCut` (preset "Short Hard Cut"). Edits doesn't report the outline's exact
  colour or thickness; compare a frame at full size.
- **Why there:** on the chest just under the chin, above Instagram's text (about y 0.77). Another framing needs another height and
  size, so look at the chin. Once the creator changes it, that's this reel's look (SKILL.md > Rebuilding).
- **Over white pages:** a dark opaque pill (#161616, 0.8 x 0.065) behind the line, on a layer under the captions.
- **The key hook line** can be one designed block (`scripts/captions.py block()`): small white uppercase lines around one big
  pale-yellow line (#F8FB96), built as it's said. One block, not two in a row; remove the captions beneath it.

## Sound
A sound backs one thing worth noticing. Short (under 0.7 s), soft, peaking near -20 dB, 6-10 dB under the voice.
- **Why so quiet:** at voice level the viewer stops listening to the speaker. With nothing new on screen, it reads as a glitch.
- **Match kind to moment.** Clicks only where a screen is used. No whooshes or cartoon sounds; money sounds only if the creator picks one.
- New catalogue sounds arrive at volume 1, as loud as the voice: set the level in the same step. The creator's own additions keep theirs.
- Dense sound (26 in 82 s) worked in one tutorial because each was short and soft. A calm reel may need none.

| Moment | Sound | Volume |
|---|---|---|
| Straight cut to a new section | Footstep (muffled) | 0.4 |
| List items landing | Pop | 0.2 |
| A point or reveal | Notification (chat) 7 | 0.45 |
| Success | Notification (chime) 3 | 0.3 |
| A screen being used | Mouse click (single) 1 | 0.25 |
| Send, share | New message | 0.25 |
| One big total, once | Coin collect (gaming) | 0.4 |
| A notification card | Notification (pop-up) 8 | 0.25 |

## Endings
- The call to action is spoken ("Comment KEYWORD") and shown. It can come early and stay.
- Let the goodbye breathe, with something on screen. If it feels rushed, the cause is often the line before it cut too tight.
- In the tutorial reel, one card per spoken phrase worked (want it? / it's free / comment box typing / message arriving / follow).
- Keep the human lines ("the link is free, you can find it online"). Seasonal touches when the words invite them.
