import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nfclib import *
# Kawaii Summit 2027, partners version (slug kawaii-summit), in the NFC Summit 2027 deck design.
# Brief v4 (13 Dec 2026): back to the classic event deck of before brief v3. The card hall of NFC:
# the event, 2026 in figures and pictures, the programme, then the offers: stands, tournaments and the Kawaii Stage.
# Cards are the theme of the hall, not a product NFC sells: no "your card" offer.
# No PHANTASM or Phantasia anywhere (no authorisation), no AZUL and no "tile" (AZUL gets its own deck later).
# The artists version (ksa.py) tells the same event in the kawaiisummit.com design, without prices.
d = Deck('ks', 'NFC Summit 2027 — Kawaii Summit')

cover(d, 'cover', 'ks/play.jpg', 'Inside NFC Summit 2027 · 27 — 29 May · Lisbon', 'Kawaii Summit',
      'The card hall of NFC: tournaments, trading tables and the Kawaii Stage.', 'Stands · Tournaments · The Kawaii Stage',
      'Kawaii Summit is the part of NFC dedicated to trading cards. This deck presents the event, 2026 in figures and pictures, the 2027 programme, then the ways in: a stand, a tournament, the Kawaii Stage.',
      'Players at the tournament tables of Kawaii Summit 2026')
vstatement_figs(d, 'nfc', VID('place-totem-et-mur'), 'Sixth edition · 27 — 29 May 2027 · Lisbon', 'This is NFC.',
      'The annual home of digital artists, collectors and builders. Three days, one venue.',
      [('2,740', 'attendees in 2026'), ('79', 'countries'), ('6M+', 'organic impressions')],
      'NFC Summit is the annual home of digital artists, collectors and builders: three days at the Unicorn Factory in Lisbon. In 2026: 2,740 attendees from 79 countries, more than 6 million organic impressions.',
      'The central plaza of NFC Summit 2026: a digital art totem in front of the pixel portraits of the Wall')
vstatement_figs(d, 'kawaii', VID('salle-kawaii-cartes-et-stamps'), 'Inside NFC', 'Kawaii Summit.<br>Where cards become art.',
      'Tournaments and players on one side. Original artworks and artists on the other.',
      [('20', 'exhibitors in 2026'), ('3', 'TCG tournaments'), ('1', 'stage of its own')],
      'Kawaii Summit is the part of NFC dedicated to trading cards. In 2026: 20 exhibitors, 3 TCG tournaments and its own stage.',
      'The TCG trades and tournaments hall at NFC Summit 2026, players at the tables', poster='videos-2026/salle-kawaii-cartes-et-stamps.jpg')
rows = ''.join(f'<div class="row g32 rule" style="padding:28px 0;align-items:baseline"><p class="lab acc">{n}</p><div class="col g8"><h3 class="t t64">{t}</h3><p class="small">{s}</p></div></div>' for n, t, s in [
      ('01', 'The arena', 'Tournaments at the tables all weekend: One Piece, Pokémon, Yu-Gi-Oh! and more.'),
      ('02', 'The trading floor', 'Trading tables, collectors and exhibitors, from the first hour to the last.'),
      ('03', 'The stage', 'Talks, card reveals, signings and the tournament finals on the Kawaii Stage.')])
statement_light(d, 'sides', 'Kawaii Summit 2027', 'Play, trade, collect.', rows,
      'One room for card people. The arena: tournaments at the tables all weekend, One Piece, Pokémon, Yu-Gi-Oh! and more. The trading floor: trading tables, collectors and exhibitors, from the first hour to the last. And the Kawaii Stage for talks, card reveals, signings and the tournament finals.', 4)
pics = [('ks27/photo-tournament.jpg', 'Players at a card tournament table', '50% 60%'), ('ks27/photo-table.jpg', 'Cards and stamps laid out on an exhibitor table', '50% 50%'),
        ('ks27/photo-panel.jpg', 'A panel on the Kawaii Stage', '50% 50%'), ('ks27/photo-gaming.jpg', 'A young player at a gaming station', '50% 40%'),
        ('ks27/photo-arcade.jpg', 'An arcade game in the Kawaii hall', '50% 50%'), ('ks27/photo-speaker.jpg', 'A speaker on the Kawaii Stage', '50% 40%')]
pg = ''.join(f'<img src="{d.m(k)}" alt="{a}" style="width:100%;height:300px;object-fit:cover;object-position:{p}">' for k, a, p in pics)
d.add('photos', sec('photos', '', f'''<div class="col g24 in"><p class="lab acc">Kawaii Summit 2026 · 4 — 6 June</p><h2 class="t t120">2026 in pictures.</h2></div>
<div class="in2" style="display:grid;grid-template-columns:repeat(3, 1fr);gap:24px">{pg}</div>
{d.foot(5)}''', 'Kawaii Summit 2026 in pictures: the tournament tables, the exhibitor tables, a panel and a talk on the Kawaii Stage, the gaming stations and the arcade.'))
programme(d, 'programme', 'Kawaii Summit 2027 · 27 — 29 May', 'Three days in the hall.', [
      ('ks27/prog-arena.jpg', 'Players at a card tournament table at Kawaii Summit 2026', 'The arena', 'Tournaments', ['One Piece, Pokémon, Yu-Gi-Oh!', 'Trading tables all weekend', 'Finals on the Kawaii Stage']),
      ('ks27/prog-stage.jpg', 'A panel on the Kawaii Stage at NFC Summit 2026', 'The stage', 'Kawaii Stage', ['Talks and panels', 'Card reveals and signings', 'Cosplay show']),
      ('ks27/prog-play.jpg', 'The light buttons of an arcade game in the Kawaii hall', 'The playground', 'Games and art', ['Gaming stations and arcade', 'Art toys and merch', 'Artists at their tables'])],
      'The 2027 programme, built on what worked in 2026. The arena: tournaments at the tables all weekend (One Piece, Pokémon, Yu-Gi-Oh! and more), trading tables, and the finals on the Kawaii Stage. The stage: talks and panels, card reveals and signings, a cosplay show. The playground: gaming stations and arcade machines, art toys and merch, artists at their tables. The line-up is announced in spring.', 6)
pause_dragon(d, 'waiting', 'kawaii-summit', 'Kawaii Summit 2027', 'Your place<br>is waiting.',
      'A pause before the offers: a stand in the hall, a tournament in your name, or the Kawaii Stage.', side='right', h=980)
more = [('ks/stand.jpg', 'Render of a Bronze stand', 'A stand', 'The Bronze stand: 2.25 m² of your own, 6 passes for your team.', '€3,000', 'Bronze', '50% 50%'),
        ('ks/stand-silver-crop.jpg', 'Render of a Silver stand with a play table', 'A play stand', 'The Silver stand: 7 m² of your own with a play table, 10 passes.', '€7,500', 'Silver', '50% 50%'),
        ('ks/play.jpg', 'Players around a table during a tournament at Kawaii Summit 2026', 'A tournament', 'One tournament of the weekend in your name, with its final on the Kawaii Stage.', '€5,000', 'Bronze', '50% 62%'),
        ('photos-2026/kawaii-stage.jpg', 'A host on the Kawaii Stage at NFC Summit 2026', 'The Kawaii Stage', 'The stage in your name all weekend: talks, card reveals, tournament finals.', '€16,000', 'Gold', '50% 28%')]
mo = ''.join(f'''<div class="col g12"><img src="{d.m(k)}" alt="{a}" style="width:100%;height:250px;object-fit:cover;object-position:{p}">
<h3 class="t t48" style="padding-top:8px">{t}</h3><p class="small mute" style="min-height:98px">{l}</p>
<div class="row g16" style="align-items:center"><p class="t t64 acc" style="white-space:nowrap">{pr}</p><p class="lab" style="border:2px solid var(--chalk);padding:4px 12px 3px">{lv}</p></div></div>'''
     for k, a, t, l, pr, lv, p in more)
d.add('ways', sec('ways', '', f'''<div class="col g24 in"><p class="lab acc">Four ways into Kawaii Summit</p><h2 class="t t120">Take your place.</h2></div>
<div class="in2" style="display:grid;grid-template-columns:repeat(4, 1fr);column-gap:40px;align-items:start">{mo}</div>
<p class="small in3">The stands are the stands of NFC Summit, at the same price. Want your own container? From €12,000, or €16,000 at Gold, opened wide.</p>
{d.foot(8)}''', 'Four ways into Kawaii Summit, at the prices of the NFC Summit catalogue. A stand, €3,000, Bronze: 2.25 m² of your own in the Kawaii hall, with 6 passes for your team. A play stand, €7,500, Silver: 7 m² of your own plus a play table where visitors learn your game with demo decks, and 10 passes. A tournament, €5,000, Bronze: one tournament of the weekend carries your name, on the tables, the bracket screens and the prize ceremony, with its final on the Kawaii Stage; you bring the prizes. The Kawaii Stage, €16,000, Gold, one brand: the stage carries your name all weekend. For a bigger presence, your own container, as in the catalogue: from €12,000, painted in your colours with your logo, electricity and Wi-Fi, delivered and installed; €16,000 at Gold, opened along its long side so the whole container faces the crowd. More ideas on request: the official playmat on every tournament table, a promo card handed to every visitor, a collectors’ trade night, the cosplay contest in your name, a live pack-opening studio.'))
visual_offer(d, 'tournament', f'<img src="{d.m("ks/play.jpg")}" alt="Players around a table during a tournament at Kawaii Summit 2026" class="frame" style="width:480px;height:680px;object-fit:cover;object-position:50% 60%">',
      'Your tournament · Kawaii Summit 2027', 'Your name on the tables.', 'One tournament of the weekend, its final on the Kawaii Stage',
      [('1', 'tournament', 'In your name: the tables, the brackets, the prize ceremony'), ('1', 'final', 'On the Kawaii Stage, in front of the hall'),
       ('6', 'passes', 'Three-day passes for your team')],
      '€5,000', 'Bronze', 'Bronze',
      ['Logo: website and sponsor wall', 'Shared post on social media', '6 three-day passes', '10 codes at −50%'],
      'Your tournament, €5,000, Bronze. One tournament of the weekend carries your name: on the tables, the bracket screens and the prize ceremony, with its final on the Kawaii Stage. You choose the game and bring the prizes; we run the tables, the judges and the brackets. Bronze perks: your logo on the website and the sponsor wall, a shared post, 6 three-day passes, 10 codes at −50% for your community. Add the official playmat on every table, or a stand next to your tournament.',
      cta='Early-bird price until 31 January, excl. VAT')
visual_offer(d, 'kawaii-stage', f'<img src="{d.m("photos-2026/kawaii-stage.jpg")}" alt="A host on the Kawaii Stage at NFC Summit 2026" class="frame" style="width:480px;height:680px;object-fit:cover;object-position:50% 30%">',
      'The Kawaii Stage · one partner', 'The stage in your name.', 'All weekend: talks, card reveals, signings, tournament finals',
      [('3', 'days', 'Your name on the backdrop, in the agenda, between the talks'), ('1', 'slot', 'A slot of your own on stage'),
       ('15', 'passes', 'Three-day passes, plus 4 VIP')],
      '€16,000', 'Gold', 'Gold',
      ['Logo: website and sponsor wall', '2 posts of your own', 'A feature in the newsletter', '15 passes, 4 VIP', '30 codes at −50%', 'A 10-minute talk'],
      'The Kawaii Stage, €16,000, Gold, one partner only. The stage carries your name all weekend: on its backdrop, in the agenda and between the talks, the card reveals, the signings and the tournament finals, with a slot of your own. Gold perks: logo on the website and the sponsor wall, 2 posts of your own, a feature in the newsletter, 15 three-day passes, 4 VIP passes, 30 codes at −50%, a 10-minute talk.',
      cta='Early-bird price until 31 January, excl. VAT')
closing(d, 'next', 'Kawaii Summit 2027 · 27 — 29 May · Lisbon', 'Book before<br>31 January.',
      ['Early-bird prices until 31 January 2027, excl. VAT. From 1 February, prices go up by 25%.'],
      'Early-bird prices until 31 January 2027, excluding VAT; from 1 February 2027, every price goes up by 25%. Contact: John Karp, john@nonfungibleconference.com, t.me/thejonnkarp.',
      contact='John Karp · john@nonfungibleconference.com · t.me/thejonnkarp')
SECTIONS = {"event": {"description": "NFC Summit and Kawaii Summit.", "start": "cover"},
            "hall": {"description": "2026 in pictures and the 2027 programme.", "start": "photos"},
            "offers": {"description": "Stands, tournaments and the Kawaii Stage.", "start": "waiting"}}
