# The World in One Day — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b75-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b75-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image summing up the world's news of **Thursday 26 November 2026**:
50 stories across 10 regions — 3 heroes, 10 cards, 37 more in ALSO,
a 12-pin world map, a vertical timeline rail and a two-line DATE CHECK.

Layout V73: masthead, then DATE CHECK; left 58% holds the 2×5 card
grid on top, the map strip under the cards, and ALSO in two columns
under the map; right 42% stacks the 3 hero cards vertically (90 px
art on top of each), with the vertical timeline rail under the heroes;
footer runs full width.

## The day in three heroes

1. **Macy's 100th Thanksgiving Parade postponed** — first weather
   postponement in the parade's history; gusts to 60 mph, rescheduled
   to Saturday 28 Nov, 08:30 ET. [C]
2. **IRGC claims 2 tankers hit by mines in the Strait of Hormuz** —
   a supertanker carrying 2M barrels among them; the claim is
   unverified, UKMTO confirms a separate blast off Dubai. [CL]
3. **Trump tariffs: markets rebound** — STOXX 600 +1.6% as the salvo
   on 14 partners (China 20%) looks milder than feared. [C]

## Tags

- `[C]` confirmed · `[R]` reported · `[CL]` claim / 25 Nov event.
- The DATE CHECK on the image is honest: items marked `[CL] 25 NOV`
  happened on 25 November; everything else happened on 26 November.
  COP31's failure (22 Nov), Shenzhou-24 (25 Nov), the Cairo tanker
  (25 Nov) and the Cartagena hostages (25 Nov) are listed as left out.

## Files

- `entry.png` — the rendered front page (1024×1024, under 1 MiB)
- `gen.py` — build-time renderer (Pillow; run once to make `entry.png`)
- `main.py` — the graded program: stdlib-only, copies `entry.png` to
  `MAKEFUN_OUTPUT_DIR/entry.png` (default `out/entry.png`)
- `LICENSE` — MIT

## Verify

```sh
python3 gen.py                 # rebuild entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
sha256sum out/entry.png entry.png   # hashes must match
```

## Verification

- Canvas: 1024×1024, PNG, 200,386 bytes (under 1 MiB)
- SHA256: `9a23162a670a41be9d4e94d400458b4d8cd6abe6ff7bde8190d545ae91c5914e`
- Stdlib-venv sim: PASS (venv without Pillow, different cwd, empty
  out dir, read-only repo copy — exit 0, output sha matches entry.png)
- Re-render determinism: second `python3 gen.py` run gives the same sha
- Stories: 3 heroes + 10 cards + 37 ALSO = 50
- Map: 12 pins at real lon/lat (New York, Khasab, Kyiv, Bogor,
  Jerusalem, Pyongyang, London, Moscow, Bangkok, Cologne, Jazan,
  Beijing), closest pair 18.21 px apart (Kyiv–Jerusalem); Beijing–
  Pyongyang 24.28 px
- Entry: `news-image-20261126`, repo `akbare12/news-26-b75-numbers`
