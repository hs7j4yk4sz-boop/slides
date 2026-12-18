# NFC Summit 2027 — team deck site

This repo (`hs7j4yk4sz-boop/slides`, **public**) is the internal website where the NFC team finds, presents and shares the 2027 decks: horizontal presentations (general, no prices; event decks with their offers) and vertical business decks (`offers/`, with prices).
It is a static site (no framework, no build on the server): Vercel serves the files as they are.
The decks themselves are generated from Python specs in `src/`, so every change goes through the source, never through the generated HTML.

**The repo is public**: never commit private data (personal emails or phone numbers, contracts, client lists, unpublished deals beyond what the decks already show).

## Layout

| Path | What it is | Edit by hand? |
|---|---|---|
| `src/gp.py` `src/fp.py` `src/aff.py` `src/ksp.py` + `src/ksa.py` (slides in `src/ksa/`) `src/fpd.py` + `src/sed.py` (slides in `src/fpd/`, `src/sed/`) `src/ai.py` `src/cs.py` `src/sa.py` | One spec per deck: the slides in order, their text, their media and their speaker notes | **Yes — this is where content changes** |
| `src/nfclib.py` | The slide templates (cover, statement, pause_video, pause_dragon, value_offer, closing…) and `DECK_CSS` | Only for a design change that applies to every deck |
| `src/build_site.py` | Builds `index.html` and `decks/<slug>/index.html`; the `DECKS` list holds titles, audiences and descriptions shown on the home page | Yes, for the home page texts or a new deck |
| `src/render.py` | Thumbnails, covers and PDFs (Playwright) | Rarely |
| `src/tools/optimize_media.py` | Adds a photo, video or drawing to `media/`, made light for the web | Run it, don't edit media by hand |
| `src/tools/machines/` | `scene.js` draws the FAIR PLAY machine concept models in 3D (NFC colours, a dragon and the artist's words on the side panel); `render.js` turns them into the `fp/mod-*.png` cut-outs | Yes, to change a machine: edit, render, then `optimize_media.py` |
| `media/` | Every image and video the decks use, already graded and compressed | Through `optimize_media.py` |
| `assets/` | Viewer (`viewer.js`, `viewer.css`), home page style (`hub.css`), favicon | For viewer or home page changes |
| `decks/`, `index.html` | **Generated.** Never edit: rebuild instead | No |
| `decks/azul/` | **Not generated**: the AZUL scroll page (`static=True` in `DECKS`), copied as it is from `~/Projects/azul-deck-v2/site/` (brief v2, 18 Dec 2026), plus one phone-only CSS fix for the final panel. `render.py azul` makes its cover (the panel), thumbnails and PDF (one capture per screen, animations in their final state). Its 16 tiles `assets/t/a01.webp`…`a16.webp` (600 × 600) are examples drawn by Claude (generator: `~/Projects/azul-deck-v2/gen_tiles_16_palette.py`); replace one only with an artwork its artist approved | Yes, but only for this page |
| `offers/<slug>/` | The vertical partner-offer decks (catalogue + one deck per offer, 1080 × 1920): `pages/NN.jpg`, thumbnails `NN-s.jpg`, `cover.jpg`, the PDF and `pages.json`, exported from their Claude Design canvases. They are shared as **PDF only**: the home page offers one download per deck, and `index.html` in each folder (generated from `OFFERS` in `src/build_site.py`) only sends an old web link to the PDF, or to the deck that replaced it (`moved=`) | No: export the pages again from the canvas |
| `NFC Street Activations.dc.html`, root `*.mp4`, `compressed/`, `uploads/`, `_ds/`, `assets/dragons/`, `deck-stage.js`, `image-slot.js`, `support.js` | The old Street Activations v7 deck (Sept 2026), still online at its own address. Its videos load from `raw.githubusercontent.com/hs7j4yk4sz-boop/slides/main/…` | **No — never move, rename or delete** |

Deck slugs: `general-presentation` (gp), `fair-play` (fp, the FAIR PLAY season deck for labs, sponsors and press, ending on "Every deal is custom": four example deals, no prices, budgets from €20,000 to €200,000), `art-fun-fair` (aff, titled "FAIR PLAY · Build a ride": the same fair for artists and galleries, with the three offers), `kawaii-summit` (ksp, the Partners version with prices) and `kawaii-summit-artists` (ksa, the Artists version without prices; off the home page but reached from the Kawaii card), one deck in two versions in the kawaiisummit.com design, slides in `src/ksa/`. The reference is the artists deck as it was online on 11 Dec 2026 (cover with 5 booster packs and 5 photo cards); the Partners version adds two price slides before the end: the card hall of NFC (the event, 2026 in pictures, the programme, then stands, tournaments and the Kawaii Stage). Since brief v4 (13 Dec 2026): no "your card" offer (cards are the theme of the hall, not a product NFC sells), no PHANTASM or Phantasia (no authorisation), no AZUL and no "tile" (AZUL will get its own deck; the placeholder tiles `media/ks27/azul-tile-*` and `src/tools/azul_tiles/` are kept for it). Devcon week decks (brief v5, 13 Dec 2026), in their own home page group "Devcon week · Lisbon, October 2027" (`group='devcon'`): `fair-play-devcon` (fpd, FAIR PLAY · Village Underground, 14 slides) and `side-events-devcon` (sed, Your side event in Lisbon, 22 slides). Imported from their claude.ai Slides canvases as HTML (one file per slide, `order.txt`, `deck.css`); background videos in `media/devcon/` play through `img[data-video]`. Notes marked TO CHECK stay out of this public repo. Open: FAIR PLAY dates 13–17 October vs the agenda's Tue 12 October (John may move to 12–16). `azul` (AZUL · The new azulejo, a product, not a sponsorship offer; last card of the Presentations list): a vertical scroll page, not slides, so it keeps its own design (night blue, azulejo patterns). No artist's work or name without the artist's agreement. `ai-residency` (ai): built and online at its address, but off the home page while it is on hold. Still built and online at their address, but off the home page (`home=False`) and marked OLD in their viewer (`old=True`: earlier versions, not for sending): `cryptostamp-corner` (cs), `street-activations` (sa). Unpublished on 13 Dec 2026, no authorisation to show PHANTASM: the `artist-cards` and `collection-cards` decks, their sources and the PHANTASM media are gone (they stay in the git history); the old vertical `kawaii-summit` PDF now sends to the Kawaii Summit deck. Also off the home page: the vertical `branding` PDF. The vertical `containers` deck (NFC Containers 27, 6 pages: the painted containers, why a container, 2026 in pictures, your container, Book) is on the home page with the other offers. One container is from €12,000 and comes with the Gold perks, two are from €24,000 with the Platinum perks, then the options; no perks table in that deck. Container photos: only 2026 ones (the painted Tezos containers are 2025). The catalogue (15 pages) keeps two container pages (08–09), without "Why a container". The old `stands` PDF is unpublished (13 Dec 2026): its address now sends to the catalogue PDF. The old vertical `art-fun-fair` and `attractions` addresses now send to the FAIR PLAY artists' deck. Deadline on every deck: early-bird prices until 31 January 2027, then +25% from 1 February.

## Build

```bash
python3 src/build_site.py      # HTML for the home page and every deck
python3 src/render.py          # thumbnails, covers, PDFs (all decks)
python3 src/render.py street-activations   # or only the deck you touched
python3 -m http.server 8000    # preview at http://localhost:8000
```

First time on a machine: `pip3 install playwright pillow && python3 -m playwright install chromium` (and `ffmpeg` for videos: `brew install ffmpeg`).

Always run both build steps before committing: the PDFs and thumbnails must match the slides.
Pushing to `main` deploys on Vercel by itself.

## How a slide is written

Each spec calls template functions from `nfclib.py`, for example:

```python
pause_dragon(d, 'waiting', 'ringmaster-hero', 'Five ways in', 'Your wall<br>is waiting.', 'Speaker notes…', side='right', h=980)
pause_video(d, 'street', 'videos-2026/mur-crane-pixel', 'On The Wall', 'The street<br>is the gallery.', 'Notes…', 'Alt text', poster='px/courtyard-drone.jpg')
```

- The first argument is always the deck `d`, the second the slide id (unique in the deck, lowercase, hyphens). Never use an id the viewer already uses on the page, such as `stage` or `deck`: the slide then takes the viewer's styles and renders dark.
- The order of the calls is the order of the slides. Page numbers are recomputed at build time.
- Media are referenced by key, the path under `media/` (`photos-2026/scene-speaker.jpg`, `dragons-2027/dragon-parties.png`). A PNG key finds its `.webp` file automatically.
- The last text argument of most templates is the speaker note: it is what the presenter says, and what the team reads with **N** in the viewer. Details, full lists and figures go there, not on the slide.

## Design rules (from the NFC Summit 2027 design system — keep them)

Exception, on purpose: **Kawaii Summit**, both versions (`src/ksa.py` and `src/ksp.py`, slides as HTML in `src/ksa/`) follows the kawaiisummit.com 2027 design instead (Knockout and PP Neue Montreal, sky, pencil dragons, cream frames, white slides allowed), with its own `d.css` and `d.fonts`. The rules below apply to every other deck.

- **Two typefaces only**: Anton (titles, figures) and Space Grotesk (everything else). Nothing under 24 px on a 1920 × 1080 slide.
- **One idea per slide**: a label, a title, one sentence. The rest goes in the notes.
- **Slides 2 and 3** of every deck: a 2026 video full frame and one strong sentence.
- **No white slides.** A light slide is yellow (`#F6B800`) with ink text. A deck has at least three yellow slides.
- **Dragons on black.** The riso dragons are yellow: they stand out on ink `#0B0B0B`, not on yellow. Always cut by an edge of the frame, never floating, never on a photo.
- **Breathe**: about one slide in four says almost nothing — `pause_video` (a title alone on a 2026 video) or `pause_dragon` (one statement, one dragon, on black). Four to six words. One before each dense part (programme, offers, deal).
- **Offers, value first**: every priced offer shows its picture, what you get, the sponsor level and every perk of that level, then the price. Use `visual_offer` (cut-out or photo on a black panel with the price under it, three big figures, the level and its perks); the price stays small (112 px max) in the black stub at the bottom. Never a price on an offer's intro slide. No “Ask John” or “Talk to John” on a slide: end with the contact line.
- **Never grade or recolour artworks** (Polygon1993, PHANTASM cards). 2026 photos and videos are already graded in their files: never grade them twice.
- **No protected characters** (mascots, cartoon characters, brand figures) drawn or added.
- **Contact on every deck**: John Karp · john@nonfungibleconference.com · t.me/thejonnkarp. No phone number.
- **English only for anything public or shared with the team**: decks, home page, viewer labels, README, commit messages, pull requests. (Chat with John can stay in French.)

## The claude.ai copies

The vertical offer decks (`offers/`) have no Python spec: their source is a Claude Design canvas on claude.ai (links in `OFFERS` in `src/build_site.py`). Each canvas has two pages: Yellow (the one on this site) and a colour variant. To change one, change the canvas, export its pages into `offers/<slug>/`, then run `python3 src/build_site.py`.


Each deck also exists as an editable Slides artifact on claude.ai (links in `DECKS` in `src/build_site.py`, John's account), linked to the NFC Summit 2027 Design System artifact.
This repo does not update them. When a change made here should also appear there, ask Claude in the "Nfc 27" project to republish that deck from the same spec.
