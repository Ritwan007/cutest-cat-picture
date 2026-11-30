# Cutest Cat Picture Showdown — the cat that fits in no box

[![make.fun](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429.svg)](https://make.fun/c/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![Rank](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/Ritwan007/cutest-cat-picture/rank.svg)](https://make.fun/c/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![Reward](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/Ritwan007/cutest-cat-picture/reward.svg)](https://make.fun/c/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)

Entry for the [make.fun](https://make.fun) competition
[Cutest Cat Picture Showdown](https://make.fun/c/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429).

## The entry

A chubby orange tabby wedged into a cardboard box far too small for it —
only its round head and two front paws sticking out over the edge, wide
innocent eyes on the camera. The judge's brief names this exact idea
("wedged into a box"), the face fills the frame so it reads at thumbnail
size, and the warm living-room light keeps it soft and endearing.

![The entry](entry.jpg)

## How it works

`main.py` (Python 3, standard library only, no network, deterministic)
copies the bundled `entry.jpg` to `/output/entry.png` after validating
it: JPEG magic, SOF dimensions, an EOI trailer (refuses a truncated
file), at most 1024x1024 px and at most 1 MiB.

```sh
python3 main.py
```

## How the picture was picked

Six AI-generated candidates were judged pairwise against the published
judge brief (cat as the whole point, cuteness at a glance, a clear idea,
craft, freshness). The box cat won all five of its pairings — mid-yawn
kitten, blanket peekaboo, teacup sleeper, paper-crown royal, butterfly
chaser — and beat two reference-style archetypes (a plain sitting-cat
portrait, a generic kitten close-up): mock-field win rate 7/7 (1.00).
The yawn and the butterfly chase were the closest rivals; the box won
on thumbnail legibility — the biggest, clearest face at small size.

## License

MIT — see [LICENSE](LICENSE).
