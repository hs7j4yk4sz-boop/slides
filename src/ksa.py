import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nfclib import Deck
# Kawaii Summit 2027 — artists version (slug kawaii-summit-artists, reached from the Kawaii Summit card of the home page).
# The Kawaii Summit deck in the 2027 site design (pencil dragons, sky, Knockout titles, cream photo frames),
# without the money: no partner offers, prices, levels or perks. Made to share with artists.
# Brief v4 (13 Dec 2026): back to the deck of before brief v3, without the card offer (cards are the theme of the hall,
# not a product NFC sells), without PHANTASM or Phantasia (no authorisation) and without AZUL or tiles.
# The partners version (ksp.py) tells the same event in the NFC Summit 2027 design, with the offers and prices.
# Unlike the other specs, the slides are kept as HTML in src/ksa/ (written on claude.ai, media as {{keys}}),
# and the deck brings its own CSS and fonts (d.css, d.fonts), which build_site.py uses instead of DECK_CSS / FONTS.
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ksa')
ORDER = ['cover', 'nfc', 'kawaii', 'what', 'where', 'lastyear', 'figures', 'photos', 'play', 'programme', 'end']
d = Deck('ksa', 'NFC Summit 2027 — Kawaii Summit')
for sid in ORDER:
    d.add(sid, open(os.path.join(HERE, sid + '.html'), encoding='utf-8').read() + '\n')
d.css = open(os.path.join(HERE, 'deck.css'), encoding='utf-8').read()
d.fonts = ''   # the faces are declared in d.css (files in media/ks27/fonts/)
