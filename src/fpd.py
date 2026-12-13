"""FAIR PLAY · Village Underground: the Devcon week deck (October 2027).

Source: the claude.ai Slides canvas "FAIR PLAY · Lisbon, 13–17 October 2027" (https://claude.ai/artifact/F2mfMXe3TPJ8KfH8Muzbbd),
imported as HTML into src/fpd/ (one file per slide, order in order.txt, styles in deck.css).
Media are referenced by key ({{devcon/…}}), files in media/. To change a slide, edit its HTML here.
"""
import os
from nfclib import Deck

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fpd')


def load_html_deck(folder, name, footer):
    d = Deck(name, footer)
    for sid in open(os.path.join(folder, 'order.txt')).read().split():
        d.add(sid, open(os.path.join(folder, sid + '.html'), encoding='utf-8').read())
    d.css = open(os.path.join(folder, 'deck.css'), encoding='utf-8').read()
    return d


d = load_html_deck(HERE, 'fpd', 'FAIR PLAY · Lisbon, 13 — 17 October 2027')
