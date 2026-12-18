"""Thumbnails, covers and PDFs for every deck of the website.

    python3 src/render.py                       # all decks
    python3 src/render.py street-activations    # one deck

Run after build_site.py. Needs Playwright for Python with Chromium
(pip install playwright pillow && python3 -m playwright install chromium) and an internet
connection for the Google fonts (Anton, Space Grotesk).
Writes, per deck: decks/<slug>/thumbs/NN.jpg (480 x 270), decks/<slug>/cover.jpg (1280 x 720)
and decks/<slug>/<slug>.pdf (one 1920 x 1080 page per slide, from 1920 x 1080 captures).
A static scroll page (static=True in build_site.py, e.g. azul) gets one capture per screen, each pinned
animation in its final state; its card picture is the panel (assets/panel16.webp), not the first screen.
"""
import io, json, os, sys
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def render(page, slug):
    folder = os.path.join(ROOT, 'decks', slug)
    page.goto('file://' + os.path.join(folder, 'index.html') + '?print')
    page.wait_for_load_state('load')
    page.evaluate('document.fonts.ready.then(() => true)')
    # only the slides' own images: the overview thumbnails are lazy and may not exist yet
    page.evaluate('''Promise.all([...document.querySelectorAll('#deck img')].map(i => i.complete ? 1 : new Promise(r => { i.onload = i.onerror = r; })))''')
    page.wait_for_timeout(400)
    os.makedirs(os.path.join(folder, 'thumbs'), exist_ok=True)
    pages = []
    for i, sec in enumerate(page.query_selector_all('#deck > section'), 1):
        im = Image.open(io.BytesIO(sec.screenshot(type='png'))).convert('RGB')
        im.resize((480, 270), Image.LANCZOS).save(os.path.join(folder, 'thumbs', f'{i:02d}.jpg'), 'JPEG', quality=80, optimize=True)
        if i == 1:
            im.resize((1280, 720), Image.LANCZOS).save(os.path.join(folder, 'cover.jpg'), 'JPEG', quality=84, optimize=True)
        pages.append(im)
    pdf = os.path.join(folder, slug + '.pdf')
    # captured pages keep the look exactly (videos show their still frame); JPEG keeps the file light enough to email
    buf = []
    for im in pages:
        b = io.BytesIO(); im.save(b, 'JPEG', quality=82, optimize=True); buf.append(Image.open(b))
    buf[0].save(pdf, 'PDF', save_all=True, append_images=buf[1:], resolution=144)
    print(f'decks/{slug}/  {len(pages)} slides  PDF {os.path.getsize(pdf) / 1e6:.1f} MB')


# For a scroll page: where to stop. Each pinned run (#heroRun, #cutRun, #wallRun) is captured at the end of its
# animation (the cut-open run also once at the reveal, tile front up); every other section once, fully shown.
SCREENS_JS = """() => {
  const vh = innerHeight, out = [];
  for (const e of document.body.children) {
    if (e.id === 'heroRun' || e.id === 'wallRun') out.push(e.offsetTop + e.offsetHeight - vh);
    else if (e.id === 'cutRun') { out.push(Math.round(e.offsetTop + (e.offsetHeight - vh) * 0.64)); out.push(e.offsetTop + e.offsetHeight - vh); }
    else if (e.tagName === 'SECTION') out.push(e.offsetTop);
  }
  return out;
}"""
IMAGES_JS = "Promise.all([...document.images].map(i => i.complete ? 1 : new Promise(r => { i.onload = i.onerror = r; })))"


def render_scroll(page, slug):
    folder = os.path.join(ROOT, 'decks', slug)
    page.goto('file://' + os.path.join(folder, 'index.html'))
    page.wait_for_load_state('load')
    page.evaluate('document.fonts.ready.then(() => true)')
    # no transitions and no smooth scrolling: every jump lands at once, every reveal shows in its final state
    page.add_style_tag(content='*,*:before,*:after{transition:none !important}html{scroll-behavior:auto !important}')
    page.evaluate("document.querySelectorAll('.slide').forEach(s => s.classList.add('in'))")
    page.evaluate(IMAGES_JS)
    thumbs = os.path.join(folder, 'thumbs')
    os.makedirs(thumbs, exist_ok=True)
    for f in os.listdir(thumbs):
        os.remove(os.path.join(thumbs, f))
    pages = []
    for i, y in enumerate(page.evaluate(SCREENS_JS), 1):
        page.evaluate(f"window.scrollTo({{top: {y}, behavior: 'instant'}})")
        assert abs(page.evaluate('scrollY') - y) < 2, (slug, i, y)
        page.wait_for_timeout(500)   # a few animation frames: the page draws its pinned scenes from the scroll position
        im = Image.open(io.BytesIO(page.screenshot(type='png'))).convert('RGB')
        im.resize((480, 270), Image.LANCZOS).save(os.path.join(thumbs, f'{i:02d}.jpg'), 'JPEG', quality=80, optimize=True)
        pages.append(im)
    # the home page card shows the great panel, on the page's night blue
    panel = Image.open(os.path.join(folder, 'assets', 'panel16.webp')).convert('RGB').resize((620, 620), Image.LANCZOS)
    cover = Image.new('RGB', (1280, 720), (14, 42, 110))
    cover.paste(panel, ((1280 - 620) // 2, 50))
    cover.save(os.path.join(folder, 'cover.jpg'), 'JPEG', quality=86, optimize=True)
    pdf = os.path.join(folder, slug + '.pdf')
    buf = []
    for im in pages:
        b = io.BytesIO(); im.save(b, 'JPEG', quality=82, optimize=True); buf.append(Image.open(b))
    buf[0].save(pdf, 'PDF', save_all=True, append_images=buf[1:], resolution=144)
    print(f'decks/{slug}/  scroll page, {len(pages)} screens  PDF {os.path.getsize(pdf) / 1e6:.1f} MB')


def main():
    decks = json.load(open(os.path.join(ROOT, 'decks', 'decks.json')))
    only = set(sys.argv[1:])
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={'width': 1920, 'height': 1080})
        for dk in decks:
            if not only or dk['slug'] in only:
                (render_scroll if dk.get('static') else render)(page, dk['slug'])
        browser.close()


if __name__ == '__main__':
    main()
