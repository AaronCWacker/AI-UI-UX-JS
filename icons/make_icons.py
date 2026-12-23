"""Standard bookmark icons for AI-UI-UX-JS apps (allaiinc.org).
Every app gets the same tile: navy gradient rounded square, gold All.AI frame, one accent colour,
one vector glyph in the accent halo, and a 3-letter code on an accent underline.
Run: python3 icons/make_icons.py  -> writes icons/<slug>.svg and icons/<slug>.webmanifest
PNG sizes (180 apple-touch, 192, 512) are rendered from the SVG with any headless browser.
Add new apps to APPS below; reuse a GLYPH or add one (drawn in a 220-px box centred on 256,226)."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
GLYPHS = {
 # spectral eyes: almond eye whose iris is a spectrum target (IR red rim to UV violet core)
 "speceye": """<path d="M104 214C150 140 206 112 256 112S362 140 408 214C362 288 306 316 256 316S150 288 104 214Z" fill="#07051a" stroke="#fff" stroke-width="9" stroke-linejoin="round"/>
  <circle cx="256" cy="214" r="78" fill="#ff3d3d"/><circle cx="256" cy="214" r="66" fill="#ff9a3d"/><circle cx="256" cy="214" r="55" fill="#ffe14d"/>
  <circle cx="256" cy="214" r="44" fill="#5cff9d"/><circle cx="256" cy="214" r="34" fill="#4ca8ff"/><circle cx="256" cy="214" r="25" fill="{a}"/>
  <circle cx="256" cy="214" r="15" fill="#05040f"/><circle cx="268" cy="200" r="9" fill="#fff" opacity=".9"/>
  <path d="M104 214C150 140 206 112 256 112S362 140 408 214" fill="none" stroke="{a}" stroke-width="5" opacity=".7" transform="translate(0 -14)"/>""",
 # spectral eyes v2 game: the spectrum eye inside gold crosshair ticks
 "speceyegame": """<path d="M104 214C150 140 206 112 256 112S362 140 408 214C362 288 306 316 256 316S150 288 104 214Z" fill="#07051a" stroke="#fff" stroke-width="9" stroke-linejoin="round"/>
  <circle cx="256" cy="214" r="78" fill="#ff3d3d"/><circle cx="256" cy="214" r="66" fill="#ff9a3d"/><circle cx="256" cy="214" r="55" fill="#ffe14d"/>
  <circle cx="256" cy="214" r="44" fill="#5cff9d"/><circle cx="256" cy="214" r="34" fill="#4ca8ff"/><circle cx="256" cy="214" r="25" fill="{a}"/>
  <circle cx="256" cy="214" r="15" fill="#05040f"/><circle cx="268" cy="200" r="9" fill="#fff" opacity=".9"/>
  <path d="M104 214C150 140 206 112 256 112S362 140 408 214" fill="none" stroke="{a}" stroke-width="5" opacity=".7" transform="translate(0 -14)"/>
  <g stroke="#ffd166" stroke-width="11" stroke-linecap="round"><path d="M256 70v30M256 328v30M60 214h32M420 214h32"/></g>
  <g fill="none" stroke="#ffd166" stroke-width="7" stroke-linecap="round"><path d="M96 118v-26h26M416 118v-26h-26M96 310v26h26M416 310v26h-26"/></g>""",

 # FDA flyby roads: a road forking into a green open lane and an amber toll lane, stop octagon on the toll side, map pin on the open side
 "fdaroads": """<path d="M256 352C256 300 256 276 256 250" fill="none" stroke="#1f2a3a" stroke-width="44" stroke-linecap="round"/>
  <path d="M256 256C230 210 176 196 150 120" fill="none" stroke="#1f2a3a" stroke-width="38" stroke-linecap="round"/>
  <path d="M256 256C282 210 336 196 362 120" fill="none" stroke="#1f2a3a" stroke-width="38" stroke-linecap="round"/>
  <path d="M256 256C230 210 176 196 150 120" fill="none" stroke="#5cff9d" stroke-width="5" stroke-dasharray="14 10"/>
  <path d="M256 256C282 210 336 196 362 120" fill="none" stroke="{a}" stroke-width="5" stroke-dasharray="14 10"/>
  <path d="M256 352V262" stroke="#fff" stroke-width="5" stroke-dasharray="14 10"/>
  <g transform="translate(368 228)"><path d="M-17-41h34l24 24v34l-24 24h-34l-24-24v-34z" fill="#d41f2f" stroke="#fff" stroke-width="6"/><text x="0" y="9" text-anchor="middle" font-family="system-ui,Arial,sans-serif" font-weight="900" font-size="23" fill="#fff">FDA</text></g>
  <g transform="translate(142 214)"><path d="M0 46c-26-30-36-46-36-62a36 36 0 0 1 72 0c0 16-10 32-36 62z" fill="#5cff9d" stroke="#fff" stroke-width="6"/><path d="M-12-16h24M0-28v24" stroke="#05070c" stroke-width="8" stroke-linecap="round"/></g>""",
 # FDA flyby path: dashed flight arc over three clinic pins, a shield with a check at the destination
 "fdapath": """<path d="M128 318C170 196 252 150 330 176" fill="none" stroke="#fff" stroke-width="7" stroke-dasharray="16 12" stroke-linecap="round" opacity=".8"/>
  <g fill="{a}" stroke="#fff" stroke-width="5"><path d="M128 330c-22-26-30-40-30-54a30 30 0 0 1 60 0c0 14-8 28-30 54z"/><path d="M206 260c-18-22-25-33-25-45a25 25 0 0 1 50 0c0 12-7 23-25 45z" opacity=".8"/></g>
  <circle cx="128" cy="276" r="10" fill="#02060c"/><circle cx="206" cy="215" r="8" fill="#02060c"/>
  <path d="M340 120l66 24v52c0 46-28 80-66 98-38-18-66-52-66-98v-52z" fill="#0b2a4a" stroke="{a}" stroke-width="9" stroke-linejoin="round"/>
  <path d="M312 204l20 20 40-44" fill="none" stroke="#5cff9d" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M232 340h-46v-34h-34v-36h34v-34h46v34h34v36h-34z" transform="translate(70 -30) scale(.62) translate(150 180)" fill="#ff5d73" stroke="#fff" stroke-width="7"/>""",
 # hospital world-ship: spine, three spin rings, glass dome with a cross
 "ark": """<g fill="none" stroke="{a}" stroke-width="10" stroke-linecap="round">
  <line x1="138" y1="226" x2="374" y2="226"/>
  <ellipse cx="200" cy="226" rx="20" ry="74"/><ellipse cx="256" cy="226" rx="24" ry="92"/><ellipse cx="312" cy="226" rx="20" ry="74"/></g>
  <path d="M374 168a58 58 0 0 1 0 116z" fill="{a}" opacity=".35" stroke="#fff" stroke-width="6"/>
  <path d="M388 214h14v-14h12v14h14v12h-14v14h-12v-14h-14z" fill="#ff5d73"/>""",
 # air ambulance: rotor bar over a red medical cross, speed lines
 "airlift": """<rect x="150" y="116" width="212" height="12" rx="6" fill="#fff"/><rect x="250" y="122" width="12" height="34" fill="#fff"/>
  <path d="M226 160h60v58h58v60h-58v58h-60v-58h-58v-60h58z" fill="{a}" stroke="#fff" stroke-width="6" stroke-linejoin="round"/>
  <g stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".7"><line x1="112" y1="236" x2="146" y2="236"/><line x1="100" y1="262" x2="146" y2="262"/></g>""",
 # SOMA sentinel: mesh head over a body silhouette, inside a scan ring with a check tick
 "soma": """<g fill="none" stroke="{a}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round">
  <circle cx="256" cy="168" r="44"/><path d="M226 150h60M220 172h72M238 128v80M274 128v80" stroke-width="4" opacity=".75"/>
  <path d="M168 318c6-58 40-92 88-92s82 34 88 92"/>
  <path d="M120 226a136 136 0 0 1 40-96M392 226a136 136 0 0 0-40-96" stroke-dasharray="14 12"/></g>
  <circle cx="352" cy="296" r="34" fill="{a}" stroke="#fff" stroke-width="6"/>
  <path d="M336 296l12 12 22-24" fill="none" stroke="#02060c" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>""",
 # SOMA diorama: a figure standing inside a captured room (back wall, floor, corners)
 "diorama": """<g fill="none" stroke-linejoin="round" stroke-linecap="round">
  <path d="M150 150h212v150H150z" stroke="{a}" stroke-width="7" opacity=".9"/>
  <path d="M150 150l-36-32M362 150l36-32M150 300l-44 46M362 300l44 46" stroke="{a}" stroke-width="7"/>
  <path d="M106 346h300" stroke="{a}" stroke-width="7"/>
  <path d="M128 323h256M118 334h276" stroke="{a}" stroke-width="3" opacity=".5"/></g>
  <circle cx="256" cy="196" r="22" fill="#5ef0ff"/>
  <path d="M220 300c2-40 14-64 36-64s34 24 36 64z" fill="#5ef0ff"/>
  <path d="M232 224c8 6 40 6 48 0" stroke="#5ef0ff" stroke-width="10" fill="none" stroke-linecap="round"/>""",
 # SOMA scribe: speech blocks cut at pauses, with a copy mark
 "scribe": """<g fill="none" stroke-linejoin="round" stroke-linecap="round">
  <path d="M140 140h200a14 14 0 0 1 14 14v52a14 14 0 0 1-14 14H190l-30 24v-24h-20a14 14 0 0 1-14-14v-52a14 14 0 0 1 14-14z" stroke="{a}" stroke-width="8"/>
  <path d="M158 168h160M158 192h110" stroke="{a}" stroke-width="7" opacity=".85"/>
  <path d="M150 268h44M214 268h44M278 268h44" stroke="#ffb84d" stroke-width="6" stroke-dasharray="2 14"/>
  <rect x="150" y="294" width="196" height="64" rx="12" stroke="{a}" stroke-width="7" opacity=".7"/>
  <rect x="300" y="250" width="58" height="68" rx="9" stroke="#fff" stroke-width="6"/>
  <rect x="318" y="234" width="58" height="68" rx="9" stroke="#fff" stroke-width="6" fill="#05070c"/></g>""",
 # sky command: three falling streaks onto a domed battery, one bolt rising into a burst
 "sky": """<g stroke-linecap="round" fill="none">
  <path d="M150 110L210 250M256 96L250 230M362 110L300 250" stroke="#ff8a4f" stroke-width="7" opacity=".85"/>
  <path d="M256 330L300 200" stroke="{a}" stroke-width="8"/></g>
  <circle cx="300" cy="196" r="38" fill="{a}" opacity=".45" stroke="#fff" stroke-width="5"/>
  <circle cx="300" cy="196" r="14" fill="#fff"/>
  <path d="M196 340a60 40 0 0 1 120 0z" fill="{a}" stroke="#fff" stroke-width="6"/>
  <rect x="150" y="338" width="212" height="12" rx="6" fill="#ffd27a"/>""",
 # voice atlas pilots: globe with a tilted orbit, a satellite, and a 3-step speed podium
 "pilots": """<circle cx="256" cy="206" r="78" fill="#0b2a4a" stroke="{a}" stroke-width="8"/>
  <path d="M190 182c40 14 92 14 132 0M186 222c44 16 96 16 140 0M256 128c-26 40-26 116 0 156" fill="none" stroke="{a}" stroke-width="5" opacity=".6"/>
  <ellipse cx="256" cy="206" rx="148" ry="46" transform="rotate(-18 256 206)" fill="none" stroke="#fff" stroke-width="6" stroke-dasharray="18 12" opacity=".8"/>
  <g transform="translate(366 150) rotate(-18)"><rect x="-14" y="-12" width="28" height="24" rx="5" fill="#ffd166"/><rect x="-46" y="-6" width="26" height="12" fill="#5ef0ff"/><rect x="20" y="-6" width="26" height="12" fill="#5ef0ff"/></g>
  <g fill="{a}"><rect x="206" y="314" width="34" height="36" rx="4" opacity=".75"/><rect x="240" y="296" width="34" height="54" rx="4" fill="#ffd166"/><rect x="274" y="324" width="34" height="26" rx="4" opacity=".55"/></g>""",
 # voicejam: vinyl record with a bullseye label, gold studio mic, EQ bars, live REC dot
 "jam": """<g><circle cx="270" cy="214" r="102" fill="#07070d" stroke="{a}" stroke-width="5"/>
  <g fill="none" stroke="#2c2c44" stroke-width="3"><circle cx="270" cy="214" r="90"/><circle cx="270" cy="214" r="78"/><circle cx="270" cy="214" r="66"/><circle cx="270" cy="214" r="54"/></g>
  <path d="M206 160a90 90 0 0 1 70-36" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".35"/>
  <circle cx="270" cy="214" r="36" fill="{a}"/><circle cx="270" cy="214" r="24" fill="#fff"/><circle cx="270" cy="214" r="13" fill="{a}"/><circle cx="270" cy="214" r="4" fill="#fff"/></g>
  <g transform="rotate(-28 168 262)"><rect x="138" y="196" width="60" height="92" rx="30" fill="#ffd166" stroke="#fff" stroke-width="5"/>
  <g stroke="#8a5f1c" stroke-width="3" opacity=".7"><line x1="146" y1="222" x2="190" y2="222"/><line x1="142" y1="240" x2="194" y2="240"/><line x1="142" y1="258" x2="194" y2="258"/><line x1="168" y1="200" x2="168" y2="284"/></g>
  <rect x="160" y="288" width="16" height="48" rx="6" fill="#d8dde8"/><rect x="146" y="332" width="44" height="12" rx="6" fill="#d8dde8"/></g>
  <g fill="#5ef0ff"><rect x="356" y="300" width="14" height="40" rx="4"/><rect x="376" y="280" width="14" height="60" rx="4"/><rect x="396" y="310" width="14" height="30" rx="4"/></g>
  <circle cx="392" cy="104" r="18" fill="#ff3b5c" stroke="#fff" stroke-width="5"/>
  <path d="M120 116l6 14 14 6-14 6-6 14-6-14-14-6 14-6z" fill="#fff" opacity=".85"/>""",
 # angels+saints wake: winged tarot card under a halo, a saint's cross-star on its face, Wake chat bubble
 "tarot": """<ellipse cx="248" cy="104" rx="46" ry="12" fill="none" stroke="#ffd870" stroke-width="9"/>
  <path d="M206 168c-52-40-96-18-104 52 26-10 54-8 84 6M290 168c52-40 96-18 104 52-26-10-54-8-84 6" fill="{a}" opacity=".85" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>
  <g transform="rotate(-6 248 226)"><rect x="196" y="134" width="104" height="156" rx="12" fill="#0d1630" stroke="url(#gd)" stroke-width="8"/>
  <rect x="208" y="146" width="80" height="132" rx="7" fill="none" stroke="{a}" stroke-width="3" opacity=".7"/>
  <path d="M248 172l9 28 29 0-23 17 9 28-24-17-24 17 9-28-23-17 29 0z" fill="#ffd870"/></g>
  <path d="M318 278h70a14 14 0 0 1 14 14v34a14 14 0 0 1-14 14h-38l-22 18v-18h-10a14 14 0 0 1-14-14v-34a14 14 0 0 1 14-14z" fill="#5ef0ff" stroke="#fff" stroke-width="5"/>
  <g fill="#02060c"><circle cx="333" cy="309" r="6"/><circle cx="353" cy="309" r="6"/><circle cx="373" cy="309" r="6"/></g>""",
 # arcana wake: one card split light/shadow — halo + wing on the left, horn on the right, star at the seam
 "arcana": """<g transform="rotate(-5 256 226)">
  <rect x="180" y="110" width="152" height="226" rx="16" fill="#0d1630" stroke="url(#gd)" stroke-width="9"/>
  <path d="M256 118v210h-66a8 8 0 0 1-8-8V126a8 8 0 0 1 8-8z" fill="#ead194" opacity=".18"/>
  <path d="M256 118v210h66a8 8 0 0 0 8-8V126a8 8 0 0 0-8-8z" fill="#b0305a" opacity=".28"/>
  <ellipse cx="218" cy="160" rx="26" ry="8" fill="none" stroke="#ffd870" stroke-width="7"/>
  <path d="M214 196c-30-10-40 18-30 52 10-12 20-16 32-14z" fill="#fff3c8" stroke="#ead194" stroke-width="3"/>
  <path d="M286 176c6-22 26-30 36-26-14 6-20 18-18 34zM300 196c18-6 28 4 24 14" fill="none" stroke="#ff5d8a" stroke-width="7" stroke-linecap="round"/>
  <path d="M256 192l12 34 36 0-29 21 11 34-30-21-30 21 11-34-29-21 36 0z" fill="{a}" stroke="#fff" stroke-width="4" stroke-linejoin="round"/></g>
  <path d="M330 300h64a14 14 0 0 1 14 14v30a14 14 0 0 1-14 14h-34l-20 16v-16h-10a14 14 0 0 1-14-14v-30a14 14 0 0 1 14-14z" fill="#84e5d2" stroke="#fff" stroke-width="5"/>
  <g fill="#02060c"><circle cx="344" cy="329" r="5.5"/><circle cx="362" cy="329" r="5.5"/><circle cx="380" cy="329" r="5.5"/></g>""",
 # duet sync: two voice orbs, two waves merging into one bright line, 10 ms tick marks
 "duet": """<circle cx="168" cy="214" r="62" fill="#ff7ad9" opacity=".22" stroke="#ff7ad9" stroke-width="8"/>
  <circle cx="344" cy="214" r="62" fill="#5ef0ff" opacity=".22" stroke="#5ef0ff" stroke-width="8"/>
  <path d="M106 214c30-70 60-70 75 0s45 70 75 0 45-70 75 0 45 70 75 0" fill="none" stroke="#ff7ad9" stroke-width="9" stroke-linecap="round" opacity=".9"/>
  <path d="M106 214c30-58 60-58 75 0s45 58 75 0 45-58 75 0 45 58 75 0" fill="none" stroke="#5ef0ff" stroke-width="9" stroke-linecap="round" opacity=".9"/>
  <circle cx="256" cy="214" r="18" fill="#fff"/><circle cx="256" cy="214" r="34" fill="none" stroke="{a}" stroke-width="5"/>
  <g stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".75"><line x1="196" y1="318" x2="196" y2="334"/><line x1="226" y1="318" x2="226" y2="334"/><line x1="256" y1="312" x2="256" y2="340"/><line x1="286" y1="318" x2="286" y2="334"/><line x1="316" y1="318" x2="316" y2="334"/></g>""",
 # saints wake: illuminated arched saint card with halo, a fanned trick behind, Wake bubble
 "saintcard": """<g transform="rotate(-12 236 236)"><rect x="168" y="126" width="128" height="196" rx="12" fill="#163a3c" stroke="#b4945c" stroke-width="5" opacity=".8"/></g>
  <g transform="rotate(10 290 236)"><rect x="226" y="126" width="128" height="196" rx="12" fill="#1c4446" stroke="#b4945c" stroke-width="5" opacity=".85"/></g>
  <rect x="194" y="112" width="132" height="212" rx="14" fill="#0c2124" stroke="url(#gd)" stroke-width="8"/>
  <path d="M210 300V190q0-48 50-64q50 16 50 64v110z" fill="#213c3d" stroke="#ead19b" stroke-width="3"/>
  <circle cx="260" cy="188" r="30" fill="none" stroke="#ffd870" stroke-width="6"/><circle cx="260" cy="192" r="15" fill="#d7ae8b"/>
  <path d="M232 262q28-46 56 0v38h-56z" fill="{a}"/>
  <text x="212" y="146" font-family="Georgia,serif" font-size="22" font-weight="700" fill="#fff3c8">✦</text>
  <path d="M332 292h62a14 14 0 0 1 14 14v30a14 14 0 0 1-14 14h-34l-20 16v-16h-8a14 14 0 0 1-14-14v-30a14 14 0 0 1 14-14z" fill="#9cf0bf" stroke="#fff" stroke-width="5"/>
  <g fill="#02060c"><circle cx="346" cy="321" r="5.5"/><circle cx="364" cy="321" r="5.5"/><circle cx="382" cy="321" r="5.5"/></g>""",
 # saints battle: crossed swords behind an illuminated arched saint card, spirit heart badge
 "battlecard": """<g stroke-linecap="round"><path d="M150 360L362 118" stroke="#d9dee8" stroke-width="12"/><path d="M362 360L150 118" stroke="#d9dee8" stroke-width="12"/>
  <path d="M178 300l34 34M300 334l34-34" stroke="#b4945c" stroke-width="14"/></g>
  <rect x="194" y="112" width="124" height="200" rx="14" fill="#0c2124" stroke="url(#gd)" stroke-width="8"/>
  <path d="M209 292V188q0-46 47-61q47 15 47 61v104z" fill="#213c3d" stroke="#ead19b" stroke-width="3"/>
  <circle cx="256" cy="186" r="28" fill="none" stroke="#ffd870" stroke-width="6"/><circle cx="256" cy="190" r="14" fill="#d7ae8b"/>
  <path d="M230 256q26-42 52 0v36h-52z" fill="{a}"/>
  <path d="M352 300c-14-24-50-8-30 22l30 26 30-26c20-30-16-46-30-22z" fill="#ff5d73" stroke="#fff" stroke-width="5"/>""",
 # saints match: fan of four bright suit-colored cards, a wild rainbow card on top
 "matchfan": """<g stroke="#fff" stroke-width="6">
  <rect x="150" y="150" width="110" height="170" rx="14" fill="#ef4b3c" transform="rotate(-24 256 330)"/>
  <rect x="170" y="140" width="110" height="170" rx="14" fill="#2f8cff" transform="rotate(-8 256 330)"/>
  <rect x="200" y="140" width="110" height="170" rx="14" fill="#e0ac14" transform="rotate(8 256 330)"/>
  <rect x="222" y="150" width="110" height="170" rx="14" fill="#2fa856" transform="rotate(24 256 330)"/></g>
  <defs><linearGradient id="rb" x1="0" x2="1" y1="0" y2="1"><stop stop-color="#ef4b3c"/><stop offset=".33" stop-color="#e0ac14"/><stop offset=".66" stop-color="#2fa856"/><stop offset="1" stop-color="#2f8cff"/></linearGradient></defs>
  <rect x="200" y="118" width="112" height="176" rx="14" fill="url(#rb)" stroke="#fff" stroke-width="7"/>
  <rect x="214" y="132" width="84" height="148" rx="9" fill="#0c2124"/>
  <circle cx="256" cy="186" r="22" fill="none" stroke="#ffd870" stroke-width="5"/><circle cx="256" cy="190" r="11" fill="#d7ae8b"/>
  <path d="M236 248q20-36 40 0v24h-40z" fill="#5c8278"/>
  <circle cx="214" cy="132" r="20" fill="#1a1230" stroke="#fff" stroke-width="4"/><text x="214" y="140" text-anchor="middle" font-family="system-ui" font-weight="900" font-size="22" fill="#fff">+4</text>""",
 # saints strike: fan of bright suit cards split by a lightning bolt (the gap strike)
 "strikefan": """<g stroke="#fff" stroke-width="6">
  <rect x="150" y="150" width="110" height="170" rx="14" fill="#ef4b3c" transform="rotate(-22 256 330)"/>
  <rect x="176" y="140" width="110" height="170" rx="14" fill="#2f8cff" transform="rotate(-7 256 330)"/>
  <rect x="206" y="140" width="110" height="170" rx="14" fill="#e0ac14" transform="rotate(8 256 330)"/>
  <rect x="226" y="150" width="110" height="170" rx="14" fill="#2fa856" transform="rotate(23 256 330)"/></g>
  <text x="196" y="188" font-family="system-ui" font-weight="900" font-size="40" fill="#fff" transform="rotate(-7 256 330)">3</text>
  <text x="290" y="188" font-family="system-ui" font-weight="900" font-size="40" fill="#fff" transform="rotate(8 256 330)">8</text>
  <path d="M276 96l-58 132h44l-26 120 86-156h-48l34-96z" fill="#ffd870" stroke="#fff" stroke-width="7" stroke-linejoin="round"/>""",
 # saints studio: bright suit-card fan with a red REC dot and an X-post play triangle
 "studiofan": """<g stroke="#fff" stroke-width="6">
  <rect x="140" y="160" width="104" height="160" rx="14" fill="#ef4b3c" transform="rotate(-22 240 330)"/>
  <rect x="166" y="150" width="104" height="160" rx="14" fill="#2f8cff" transform="rotate(-7 240 330)"/>
  <rect x="196" y="150" width="104" height="160" rx="14" fill="#e0ac14" transform="rotate(8 240 330)"/>
  <rect x="216" y="160" width="104" height="160" rx="14" fill="#2fa856" transform="rotate(23 240 330)"/></g>
  <rect x="250" y="104" width="160" height="110" rx="18" fill="#0c2124" stroke="#fff" stroke-width="7"/>
  <path d="M314 132l40 27-40 27z" fill="#fff"/>
  <circle cx="392" cy="122" r="22" fill="#ff3b5c" stroke="#fff" stroke-width="5"/>""",
 # saints snap: bright suit-card fan under a camera with Paint-style crop corners
 "snapfan": """<g stroke="#fff" stroke-width="6">
  <rect x="140" y="190" width="100" height="150" rx="14" fill="#ef4b3c" transform="rotate(-20 240 350)"/>
  <rect x="166" y="182" width="100" height="150" rx="14" fill="#2f8cff" transform="rotate(-6 240 350)"/>
  <rect x="194" y="182" width="100" height="150" rx="14" fill="#e0ac14" transform="rotate(8 240 350)"/>
  <rect x="214" y="190" width="100" height="150" rx="14" fill="#2fa856" transform="rotate(22 240 350)"/></g>
  <rect x="236" y="98" width="170" height="118" rx="20" fill="#0c2124" stroke="#fff" stroke-width="7"/><rect x="262" y="84" width="48" height="22" rx="6" fill="#fff"/>
  <circle cx="321" cy="157" r="34" fill="none" stroke="#fff" stroke-width="8"/><circle cx="321" cy="157" r="16" fill="#2f8cff"/>
  <g fill="none" stroke="#ffd870" stroke-width="9" stroke-linecap="square"><path d="M120 150v-34h34"/><path d="M432 380v34h-34"/></g>""",
 # swarm: neon millipede arcing over a glowing mushroom, zapped by a tower
 "swarm": """<g fill="none" stroke-linecap="round" stroke-linejoin="round">
  <path d="M120 300q0-58 58-58t58 58z" stroke="{a}" stroke-width="7"/><path d="M156 300v52M200 300v52M140 352h76" stroke="{a}" stroke-width="7"/>
  <path d="M150 262l12 18M206 262l-12 18M178 248v26" stroke="{a}" stroke-width="4" opacity=".7"/>
  <g stroke="#7dff9c" stroke-width="6"><circle cx="146" cy="176" r="24"/><circle cx="196" cy="146" r="24"/><circle cx="250" cy="132" r="24"/><circle cx="304" cy="138" r="24"/><circle cx="352" cy="162" r="24"/></g>
  <g stroke="#7dff9c" stroke-width="4" opacity=".85"><path d="M140 200l-10 22M152 200l10 22M190 170l-8 22M202 170l8 22M244 156l-6 22M256 156l6 22M298 162l-6 22M310 162l6 22M346 186l-8 22M358 186l8 22"/></g>
  <circle cx="396" cy="200" r="30" stroke="#ff4fd8" stroke-width="7"/><path d="M412 176l20-34M422 190l34-20" stroke="#ff4fd8" stroke-width="5"/>
  <circle cx="388" cy="196" r="5" fill="#ff4fd8"/><circle cx="406" cy="196" r="5" fill="#ff4fd8"/>
  <path d="M330 372l20-58h26l20 58z" stroke="#ffd27a" stroke-width="7"/><path d="M362 312l14-48-16 4 22-46" stroke="#ffd27a" stroke-width="6"/></g>""",
 # evolution: watching toadstool titan on a DNA stem, spread with fae wings
 "evolve": """<g fill="none" stroke-linecap="round" stroke-linejoin="round">
  <path d="M206 262C150 200 92 214 96 262s62 62 112 26M206 292c-52 8-84 40-62 66s54-6 68-44" stroke="#47f3ff" stroke-width="7" fill="#47f3ff" fill-opacity=".14"/>
  <path d="M306 262c56-62 114-48 110 0s-62 62-112 26M306 292c52 8 84 40 62 66s-54-6-68-44" stroke="#47f3ff" stroke-width="7" fill="#47f3ff" fill-opacity=".14"/>
  <path d="M134 226C134 142 192 104 256 104s122 38 122 122q-122 34-244 0z" fill="{a}" fill-opacity=".3" stroke="{a}" stroke-width="10"/>
  <g fill="#ffd27a" stroke="none"><circle cx="256" cy="138" r="13"/><circle cx="196" cy="166" r="11"/><circle cx="316" cy="166" r="11"/></g>
  <path d="M218 242c0 40 76 40 76 76s-76 30-76 62M294 242c0 40-76 40-76 76s76 30 76 62" stroke="#7dff9c" stroke-width="9"/>
  <path d="M228 262h56M240 279h32M228 316h56M240 348h32M224 366h64" stroke="#7dff9c" stroke-width="5" opacity=".75"/>
  <g fill="#fff" stroke="none"><ellipse cx="222" cy="204" rx="15" ry="10"/><ellipse cx="290" cy="204" rx="15" ry="10"/></g></g>""",
}
APPS = [
 {"slug": "Neon-Sky-Evolution-v2", "name": "Neon Sky Evolution v2 — Spore Swarm Tower Defense", "short": "Sky Evolution", "code": "NSE", "accent": "#ff4fd8", "glyph": "evolve", "bg": "#04060d"},
 {"slug": "Neon-Sky-Swarm-v1", "name": "Neon Sky Swarm v1 — Millipede Tower Defense", "short": "Sky Swarm v1", "code": "NSW", "accent": "#47f3ff", "glyph": "swarm", "bg": "#04060d"},
 {"slug": "FDA-Flyby-Roads-v2", "name": "FDA Flyby Roads v2 — Rules of the Road for GenAI Health Apps", "short": "FDA Flyby Roads v2", "code": "FR2", "accent": "#ffb84d", "glyph": "fdaroads", "bg": "#05070c"},
 {"slug": "FDA-Flyby-Path-v1", "name": "FDA Flyby Path v1 — GenAI Device Rules for Clinic Flybys", "short": "FDA Flyby Path", "code": "FDA", "accent": "#56e1ff", "glyph": "fdapath", "bg": "#05070c"},
 {"slug": "Saints-Snap-v7", "name": "Saints Snap v7 — Hotkey Snapshot and Crop", "short": "Saints Snap v7", "code": "SS7", "accent": "#2f8cff", "glyph": "snapfan", "bg": "#0c2124"},
 {"slug": "Saints-Studio-v6", "name": "Saints Studio v6 — Match, Strike and Record", "short": "Saints Studio v6", "code": "SS6", "accent": "#ff3b5c", "glyph": "studiofan", "bg": "#0c2124"},
 {"slug": "Saints-Strike-v5", "name": "Saints Strike v5 — Match, Sets and Gap Strikes", "short": "Saints Strike v5", "code": "SS5", "accent": "#ef4b3c", "glyph": "strikefan", "bg": "#0c2124"},
 {"slug": "Saints-Match-v4", "name": "Saints Match v4 — Match the Color or Number", "short": "Saints Match v4", "code": "SM4", "accent": "#e0ac14", "glyph": "matchfan", "bg": "#0c2124"},
 {"slug": "Duet-Sync-v1", "name": "Duet Sync v1 — Coupled Learners at 10 ms", "short": "Duet Sync v1", "code": "DUO", "accent": "#ffd27a", "glyph": "duet", "bg": "#05070c"},
 {"slug": "Arcana-Wake-v1", "name": "Arcana Wake v1 — Light vs Shadow", "short": "Arcana Wake v1", "code": "ARC", "accent": "#ffd870", "glyph": "arcana", "bg": "#080c16"},
 {"slug": "Aarons-VoiceJam-17", "name": "Aaron's VoiceJam 17", "short": "VoiceJam 17", "code": "JAM", "accent": "#ff4fd8", "glyph": "jam", "bg": "#05070c"},
 {"slug": "Aarons-Voice-Atlas-Pilots-v16", "name": "Aaron's Voice Atlas Pilots v16 — Lag-Free Podium", "short": "Atlas Pilots", "code": "VAP", "accent": "#39ffb4", "glyph": "pilots", "bg": "#05070c"},
 {"slug": "Neon-Sky-Command-v5", "name": "Neon Sky Command v5 — Victory Defense", "short": "Sky Victory", "code": "NS5", "accent": "#ffd27a", "glyph": "sky", "bg": "#04060d"},
 {"slug": "Neon-Sky-Command-v4", "name": "Neon Sky Command v4 — Studio Defense", "short": "Sky Studio", "code": "NS4", "accent": "#ff4b5c", "glyph": "sky", "bg": "#04060d"},
 {"slug": "Neon-Sky-Command-v3", "name": "Neon Sky Command v3 — Ascension Defense", "short": "Sky Ascension", "code": "NS3", "accent": "#fff1c8", "glyph": "sky", "bg": "#04060d"},
 {"slug": "Neon-Sky-Command-v2", "name": "Neon Sky Command v2 — Salvage Defense", "short": "Sky Salvage", "code": "NS2", "accent": "#ffd27a", "glyph": "sky", "bg": "#04060d"},
 {"slug": "Neon-Sky-Command-v1", "name": "Neon Sky Command v1 — Touchpad Defense", "short": "Sky Command", "code": "NSC", "accent": "#ff4fd8", "glyph": "sky", "bg": "#04060d"},
 {"slug": "Aarons-SOMA-Scribe-v5", "name": "Aaron's SOMA Scribe v5", "short": "SOMA Scribe", "code": "SCR", "accent": "#5cff9d", "glyph": "scribe", "bg": "#05070c"},
 {"slug": "Aarons-SOMA-Diorama-v4", "name": "Aaron's SOMA Diorama v4", "short": "SOMA Diorama", "code": "DIO", "accent": "#ffd27a", "glyph": "diorama", "bg": "#05070c"},
 {"slug": "Aarons-SOMA-Sentinel-v2", "name": "Aaron's SOMA Sentinel v2", "short": "SOMA Sentinel", "code": "SOM", "accent": "#5ef0ff", "glyph": "soma", "bg": "#05070c"},
 {"slug": "AsclepiusArkHomecoming", "name": "Aaron's Asclepius Ark — Homecoming Missions", "short": "Ark Homecoming", "code": "ARK", "accent": "#56e1ff", "glyph": "ark", "bg": "#02060c"},
 {"slug": "AsclepiusArkGroove", "name": "Aaron's Asclepius Ark — Groove Missions", "short": "Ark Groove", "code": "ARK", "accent": "#56e1ff", "glyph": "ark", "bg": "#02060c"},
 {"slug": "AsclepiusArkPharmacy", "name": "Aaron's Asclepius Ark — Pharmacy Missions", "short": "Ark Pharmacy", "code": "ARK", "accent": "#56e1ff", "glyph": "ark", "bg": "#02060c"},
 {"slug": "AsclepiusArkMatching", "name": "Aaron's Asclepius Ark — Matching Missions", "short": "Ark Matching", "code": "ARK", "accent": "#56e1ff", "glyph": "ark", "bg": "#02060c"},
 {"slug": "AsclepiusArkSilent", "name": "Aaron's Asclepius Ark — Silent Missions", "short": "Ark Silent", "code": "ARK", "accent": "#56e1ff", "glyph": "ark", "bg": "#02060c"},
 {"slug": "AsclepiusArkVital", "name": "Aaron's Asclepius Ark — Vital Missions", "short": "Ark Vital", "code": "ARK", "accent": "#56e1ff", "glyph": "ark", "bg": "#02060c"},
 {"slug": "AsclepiusArkVolunteer", "name": "Aaron's Asclepius Ark — Volunteer Missions", "short": "Ark Volunteer", "code": "ARK", "accent": "#ffd36b", "glyph": "ark", "bg": "#120c02"},
 {"slug": "Aarons-Ambulance-and-Airlifts-5", "name": "Aaron's Ambulance and Ark-Airlifts", "short": "Ark-Airlifts", "code": "AAA", "accent": "#ff5d73", "glyph": "airlift", "bg": "#08131d"},
 {"slug": "Spectral-Eyes-v1", "name": "Spectral Eyes v1 — Animal Vision on Procedural Land", "short": "Spectral Eyes", "code": "EYE", "accent": "#b18cff", "glyph": "speceye", "bg": "#07051a"},
 {"slug": "Spectral-Eyes-v2", "name": "Spectral Eyes v2 — Animal Hunt on Procedural Land", "short": "Spectral Eyes v2", "code": "EYE2", "accent": "#ffd166", "glyph": "speceyegame", "bg": "#07051a"},
]
def svg(app):
    a = app["accent"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#10283e"/><stop offset="1" stop-color="#02060c"/></linearGradient>
<linearGradient id="gd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff3c8"/><stop offset=".3" stop-color="#e8b95a"/><stop offset=".55" stop-color="#8a5f1c"/><stop offset=".8" stop-color="#f6d589"/><stop offset="1" stop-color="#6e4810"/></linearGradient>
<radialGradient id="halo" cx=".5" cy=".44" r=".42"><stop offset="0" stop-color="{a}" stop-opacity=".32"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient></defs>
<rect width="512" height="512" rx="112" fill="url(#bg)"/>
<rect x="16" y="16" width="480" height="480" rx="98" fill="none" stroke="url(#gd)" stroke-width="10"/>
<circle cx="256" cy="226" r="170" fill="url(#halo)"/><circle cx="256" cy="226" r="150" fill="none" stroke="{a}" stroke-width="5" opacity=".55"/>
{GLYPHS[app["glyph"]].format(a=a)}
<text x="256" y="446" text-anchor="middle" font-family="system-ui,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif" font-weight="800" font-size="64" letter-spacing="8" fill="#fff">{app["code"]}</text>
<rect x="186" y="466" width="140" height="9" rx="4.5" fill="{a}"/>
</svg>"""
def manifest(app):
    s = app["slug"]
    return {"name": app["name"], "short_name": app["short"], "start_url": f"../{s}.html", "scope": "../", "display": "standalone",
            "background_color": app["bg"], "theme_color": app["bg"],
            "icons": [{"src": f"{s}-192.png", "sizes": "192x192", "type": "image/png"}, {"src": f"{s}-512.png", "sizes": "512x512", "type": "image/png"},
                      {"src": f"{s}.svg", "sizes": "any", "type": "image/svg+xml"}]}
if __name__ == "__main__":
    for app in APPS:
        (HERE / f"{app['slug']}.svg").write_text(svg(app))
        (HERE / f"{app['slug']}.webmanifest").write_text(json.dumps(manifest(app), indent=2, ensure_ascii=False))
        print("wrote", app["slug"])
