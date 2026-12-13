"""Your side event in Lisbon: the Devcon week deck (October 2027), for partners who want their own side event produced by NFC.

Source: the claude.ai Slides canvas "Your side event in Lisbon · Devcon week 2027" (https://claude.ai/artifact/TSZGGm9Ef5pcH7oRkvR8UA),
imported as HTML into src/sed/ (one file per slide, order in order.txt, styles in deck.css).
Media are referenced by key ({{devcon/…}}), files in media/. To change a slide, edit its HTML here.
"""
import os
from fpd import load_html_deck

d = load_html_deck(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sed'), 'sed', 'Your side event in Lisbon · Devcon week 2027')
