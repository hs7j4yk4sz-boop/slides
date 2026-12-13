import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ksa import make, STORY, PRICES
# Kawaii Summit 2027, partners version: the artists deck (ksa.py) plus the price slides before "See you in Lisbon".
d = make('ksp', STORY + PRICES + ['end'], 'The event · 2026 in pictures · the programme · your place')
