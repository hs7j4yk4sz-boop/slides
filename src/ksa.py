import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nfclib import Deck
# Kawaii Summit 2027: one deck in two versions, in the kawaiisummit.com 2027 design (pencil dragons, sky, Knockout titles,
# cream photo frames). The reference is the artists deck as it was online on 11 Dec 2026 (commit b845712).
# Artists version (this file, slug kawaii-summit-artists): the event, 2026, the programme. No prices.
# Partners version (ksp.py, slug kawaii-summit): the same slides plus two price slides before "See you in Lisbon":
# stands and your container (offer-hall), your tournament and the Kawaii Stage (offer-stage).
# Brief v4 (13 Dec 2026): no "your card" offer (cards are the theme of the hall, not a product NFC sells),
# no PHANTASM or Phantasia (no authorisation), no AZUL and no "tile" (AZUL will get its own deck).
# The slides are kept as HTML in src/ksa/ (media as {{keys}}); the deck brings its own CSS and fonts (d.css, d.fonts).
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ksa')
STORY = ['cover', 'nfc', 'kawaii', 'what', 'where', 'lastyear', 'figures', 'photos', 'play', 'programme']
PRICES = ['offer-hall', 'offer-stage']


def make(name, order, line='The event · 2026 in pictures · the programme'):
    d = Deck(name, 'NFC Summit 2027 — Kawaii Summit')
    for sid in order:
        html = open(os.path.join(HERE, sid + '.html'), encoding='utf-8').read()
        d.add(sid, html.replace('The event · 2026 in pictures · the programme', line) + '\n')
    d.css = open(os.path.join(HERE, 'deck.css'), encoding='utf-8').read()
    d.fonts = ''   # the faces are declared in d.css (files in media/ks27/fonts/)
    return d


d = make('ksa', STORY + ['end'])
