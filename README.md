[![make.fun](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/Supa24/makefun-astral-age/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/Supa24/makefun-astral-age/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

# Astral Age Sprint: One Minute of Star Magic

An original 64-second vertical (720x1280) pilot for an 80s New Age space magic fantasy series, generated entirely procedurally in Python — no external video, images, or audio samples.

## Story

Lyra the Astral Keeper, a young hooded star-cartographer with a glowing star-map scroll and a floating crystal orb companion, opens her map on a crystal cliff beneath a ringed planet and twin moons. A dragon constellation winks alive, descends as light-ribbons around a floating crystal temple, and Lyra rides a comet skyship across a magenta nebula sea. Inside the temple she raises her staff before a giant orrery, meets a star-whale carrying lantern stars through aurora clouds, and opens a portal of sacred geometry where newborn stars pour out into a spiral galaxy. She returns to the same cliff at dawn, hood down and smiling, as the completed map folds into a glowing star.

Scenes (8 x 8s): 1) Cliff opening with ringed planet, 2) Star map / dragon constellation, 3) Light-ribbon dragon and crystal temple, 4) Comet ride over nebula sea, 5) Crystal temple orrery, 6) Star-whale in aurora, 7) Sacred-geometry portal and galaxy, 8) Dawn return.

## How the video is generated

`make_video.py` uses PIL and numpy to draw every frame (gradients, starfields, stylised characters, sacred geometry), synthesises an original 80s New Age score with numpy (D major/add9 pads, bell arpeggios, shimmer — stereo 44.1 kHz), and pipes frames to ffmpeg for H.264 + AAC encoding.

## Regeneration

```bash
pip install pillow numpy
# ffmpeg / ffprobe must be on PATH
python3 make_video.py   # writes video.mp4 (~64s, 720x1280)
```

Keyframes sheet (8 stills sampled at each scene centre):

```bash
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video.mp4)
for i in 0 1 2 3 4 5 6 7; do T=$(awk -v i=$i -v d="$D" 'BEGIN { printf "%.3f", (i + 0.5) * d / 8 }'); ffmpeg -v error -y -ss "$T" -i video.mp4 -frames:v 1 -vf "scale=248:441:force_original_aspect_ratio=decrease,pad=248:441:(ow-iw)/2:(oh-ih)/2:black" still-$i.png; done
ffmpeg -v error -y -i still-%d.png -vf "tile=4x2:padding=4:color=black" -frames:v 1 -q:v 3 keyframes.jpg
rm still-*.png
python3 main.py  # copies keyframes.jpg to $MAKEFUN_OUTPUT_DIR/entry.png (default /output)
```

## Files

- `video.mp4` — the 64s vertical pilot (H.264 + AAC)
- `make_video.py` — procedural video + synth score generator
- `keyframes.jpg` — 1004x886 sheet of 8 centre-of-scene stills (what the judge sees)
- `main.py` — stdlib-only entry point copying `keyframes.jpg` to the output `entry.png`
