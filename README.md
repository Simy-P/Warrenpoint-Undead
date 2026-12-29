# Warrenpoint of No Return · Arcade Co-op

*Come for the views, Run for your life!* A SimyP Productions zombie survival game set on the real streets of Warrenpoint, Co. Down. Play it on desktop, phone or tablet, or in VR on a Meta Quest or other WebXR headset.

They pulled something out of the lough this afternoon. Now the dead are walking up Church Street. Pick a route, keep your laser cool and get to the helicopter.

- **Nightfall:** six story chapters, or the original escapes
- **Co-op:** 2–4 players online, through the public lobby or a private squad code (Hunt mode lets the first guest play a monster)
- **Buildings you can enter:** 15 marked ones, and the zombies can follow you inside
- **The regulars:** groups of locals at their tables, chatting away until you interrupt them, and a live band playing a gig at the Municipal Park bandstand
- **Driving:** press V to get in a car. W/S drives and A/D steers. Hold Space while steering to drift, then let go for a boost. A zombie is worth 5 points on foot and 1 if you run it over (V gets you out)
- **Headlights:** the car you drive lights the road, with glowing headlamps, soft beams in the rain and red tail lights that brighten when you brake
- **A real sky:** the sun and moon sit where they really are over Warrenpoint today, from the town's latitude and longitude. In *Dusk to dawn* the sun sets in the south-west, the moon crosses the sky in its true phase, and the sun rises in the south-east. They stay put when you turn
- **Car radio:** real internet radio as soon as you get in a car. With Christmas mode on it plays Christmas songs (SomaFM Jolly Ol' Soul, Christmas Rocks!, Christmas Lounge and Xmas in Frisko, BOB! Christmas Rock, Christmas FM Classic and 181.FM Christmas Blender). With it off it turns ghoulish: SomaFM Doomed and Dark Zone, plus Halloween stations found through Radio Browser. Y skips to the next station
- **The Cure, barricades (Q) and shock traps (F)**, plus revives in co-op, the lab's upgrades, the helicopter bonus round, Mr Toasty and a Christmas mode

**Play:** open `index.html` from any web server; it holds the whole game in one file. With GitHub Pages on (Settings → Pages → Deploy from a branch → `main`, root), it runs at <https://simy-p.github.io/Warrenpoint-Undead/>. VR needs HTTPS, which Pages provides.

Online play connects through public MQTT relays (`broker.emqx.io`, `broker.hivemq.com`). The live score board is optional, and its scores are unverified.

## What's in the repo

| Path | What it is |
|---|---|
| `index.html` | The complete game, ready to play |
| `src/page.html` | The page: HUD, menus, title screen and credits |
| `src/style.css` | Main styles |
| `src/boot.js` | WebGL check at start-up |
| `src/game.js` | The game itself |
| `src/vendor/three-r160.js` | three.js r160 (MIT licence), bundled |
| `assets/audio/` | Music and sound: *Rotor Rumble*, the coast theme, the horde wave, the band's songs, the park chorus, the regulars' banter, the chip-shop call, the Point FM DJ links, radio, FX |
| `assets/images/` | Pictures used inside the buildings (menus, boards, posters) and the cover sheet of invented films on the REWIND VIDEO shelves |
| `assets/fonts/` | Creepster and Special Elite (SIL Open Font Licence) |
| `assets/data/` | Map data: buildings and terrain |
| `src/assets.json` | Which asset goes where in the page |

## Building

`index.html` is put together from `src/` and `assets/`:

```sh
python3 build.py            # writes index.html
```

Edit the files in `src/` or swap an asset (same name), then rebuild. `tools/split.py` does the reverse: it takes a one-file build and splits it back into `src/` and `assets/`.

The previous version (the first *Warrenpoint of No Return*, with its separate three.js and sound files) is in the git history.

© SimyP Productions
