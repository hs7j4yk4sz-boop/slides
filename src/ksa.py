import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nfclib import Deck
# Kawaii Summit 2027: ONE deck in two versions (13 Dec 2026).
# The kawaiisummit.com 2027 design (pencil dragons, sky, Knockout titles, cream photo frames).
# Artists version (this file, slug kawaii-summit-artists): the event, 2026, the programme, then the AZUL tile, no prices.
# Partners version (ksp.py, slug kawaii-summit): the same slides plus the price slides before "See you in Lisbon".
# The product is an AZUL tile (a ceramic tile in a limited series, made by NFC and AZUL): always "tile", never "card".
# "Card" only for the games played in the hall. No PHANTASM or Phantasia on any slide.
# The tiles (media/ks27/azul-tile-N) are placeholders drawn by src/tools/azul_tiles/ until the AZUL visuals arrive.
# The slides are kept as HTML in src/ksa/ (media as {{keys}}); the deck brings its own CSS and fonts (d.css, d.fonts).
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ksa')
STORY = ['cover', 'nfc', 'kawaii', 'what', 'where', 'lastyear', 'figures', 'photos', 'play', 'programme', 'idea', 'lives', 'timeline']
PRICES = ['offer-tile', 'offer-hall', 'offer-stage']


def make(name, order, kicker):
    d = Deck(name, 'NFC Summit 2027 — Kawaii Summit')
    for sid in order:
        d.add(sid, open(os.path.join(HERE, sid + '.html'), encoding='utf-8').read().replace('<!--kicker-->', kicker) + '\n')
    d.css = open(os.path.join(HERE, 'deck.css'), encoding='utf-8').read()
    d.fonts = ''   # the faces are declared in d.css (files in media/ks27/fonts/)
    return d


d = make('ksa', STORY + ['end'], 'Draw a tile with us. We make it, we sell it, together.')
