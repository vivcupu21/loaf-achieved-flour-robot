# Loaf Achieved: A Flour-Dusted Robot's First Sourdough

[![make.fun bounty](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=loaf-achieved-flour-robot)
[![rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/vivcupu21/loaf-achieved-flour-robot/rank.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=loaf-achieved-flour-robot)
[![reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/vivcupu21/loaf-achieved-flour-robot/reward.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=loaf-achieved-flour-robot)

Entry for the make.fun bounty
[Loaf Achieved: A Flour-Dusted Robot's First Sourdough](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=loaf-achieved-flour-robot).

One picture: a tiny kitchen robot, apron and face dusted white after losing a
fight with a bag of flour, one glowing eye squinting with pride while both
arms hoist a hilariously lopsided sourdough loaf that sags over the edge of
its board like it might slide off at any second. Warm kitchen, hopeful face,
sagging loaf — the whole joke at a glance.

## How it runs

`main.py` is stdlib-only. It verifies the shipped picture
(`assets/loaf-achieved.png`, 1024×1024, under the 1 MiB gate) and copies it
to `entry.png` in `$MAKEFUN_OUTPUT_DIR` (default `/output`).

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
