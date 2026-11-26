# NEWS-25 — The World Today: 25 November 2026

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b58-heroalt/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b58-heroalt/reward.svg)](https://make.fun/bounty/news-image-20261125)

## The World Today — Wednesday, 25 November 2026

A one-page front page with **50 stories across 10 regions**, dated and
verified for 25 November 2026.

**Hero angle (heroalt):** three big hero scenes clipped tight inside their
boxes — a cargo ship for the tariff story, a chip with a falling chart for
the Kospi selloff, and a rocket for Shenzhou-24 — with the hero text on
solid white panels below each scene, plus a 47-story grid.

### Heroes

1. **Trump hits 14 partners with new tariffs; China at 20%** (C — confirmed)
2. **AI chip selloff sinks Kospi 6.16% to 4,697.51** — Samsung −9.87%,
   SK Hynix −11.05% (C — confirmed)
3. **Shenzhou-24 carries the first foreign astronaut to Tiangong** —
   Pakistan's Muhammad Zeeshan Ali (C — confirmed)

Every card carries a literal status letter: **C = confirmed**,
**R = reported**, **CL = claim**. The Bogor gold mine collapse
(9 dead, 17 trapped) is story 04 in the grid.

### How it is built

- `gen.py` (Pillow, build time only) renders `entry.png` (1024×1024).
- `main.py` (standard library only) copies `entry.png` into
  `$MAKEFUN_OUTPUT_DIR/entry.png`.

Verified: stdlib-only venv simulation passes (exit 0, byte-identical PNG);
50 stories, 10 regions, date check Wednesday, 25 November 2026.

## License

MIT — see [LICENSE](LICENSE).
