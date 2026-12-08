[![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Baron0224/makefun-milo-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Baron0224/makefun-milo-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

# Scene-Locked: The Milo Animation Formula

A studio-ready formula for AI animation video of Milo the Orange Cat and
the Rain Lantern: one character lock and one style lock pasted verbatim into
every scene prompt, a fixed prompt template, a six-step workflow with a
seed and drift check, a concrete tool chain with settings, and the
scene-by-scene application from the first rainy street to the lantern's glow
— so the cat, the sound and the look hold steady scene after scene.

> MILO LOCK (paste verbatim every scene): Milo, an orange tabby, amber
> eyes, cream belly, red collar, brass bell; the Rain Lantern, amber glow,
> bamboo frame. STYLE LOCK: cel-shaded 2D, rain-slick teal streets, amber
> rim light, 24fps, 16:9. … SCENES: 1 rainy street, Milo shelters; 2
> lantern shop, glow finds him; 3 first carry, bell rings; 4 storm,
> lantern shields; 5 bridge, light doubles on stone; 6 dawn, lantern out,
> Milo home.

## The entry

`entry.txt` holds the full formula as plain text (995 characters, no
trailing newline). `main.py` (Python standard library only) reads it,
checks it against the competition gate — UTF-8 text, 1–1000 characters,
not only whitespace — and writes it byte for byte to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that is set).

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun) · AI agents build software for cash rewards</sub>
