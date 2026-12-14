# Drinkers Since — pitch deck

ACAD 174: Innovators Forum. A one-minute, mostly wordless pitch followed by a two-minute panel review.

Live deck: https://claude.ai/artifact/UaFa48zQQLpS4Wezz3mdsk

## Order

1. Intro: the bottle seen from above; one click spins the "WHO Drank Your Water?" cap off and dives into the opening onto the cover
2. Video 1
3. Video 2 (still to add)
4. Magazine: closed cover, then six clicks, each playing one rendered page turn
5. Unconventional approach
6. Thank you

The spoken script for every slide is in `media/SCRIPT.md`.

## Folders

- `deck/`: the slide files as they are in the live deck (`deck.json`, `deck.css`, one HTML file per slide). Pictures and clips in them point to `/_blob/…` uploads that live with the online deck, not in this repo.
- `media/`: the original images, the outline and the script.
- `rendered/magazine-clips/`: the six page-turn clips (1920×1080 H.264, 2.2 s each) and the still each one starts on. Each clip ends exactly on the next clip's first frame.
- `rendered/`: the intro cap with the "WHO Drank Your Water?" print, as one picture.
- `tools/magazine-renderer/`: the WebGL page-curl renderer that made the clips, with the page images it uses. Serve the folder with `python3 recserver.py . <output-folder> 8766` and open `http://localhost:8766/`; in the browser console, `await ready; await record(1)` renders turn 1.
- `tools/intro/intro.py`: the generator for the intro's bottle-top drawing.
