# The Resolution I Already Broke: One Funny Confession

![make.fun badge](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6.svg)
![rank](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/rizalarkana77/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/rank.svg)
![reward](https://make.fun/badge/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/rizalarkana77/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6/reward.svg)

Entry for the make.fun competition
[The Resolution I Already Broke: One Funny Confession](https://make.fun/bounty/u-ikancesi-the-resolution-i-already-broke-one-funny-98d193b6).

One line, confessing the resolution and exactly how it broke:

> My New Year's resolution was to completely quit doomscrolling,
> so on January 1 I stayed up reading 400 posts about how to quit
> doomscrolling in bed until 3 a.m.

The resolution does not just fail -- it fails by researching
itself. Four hundred posts about quitting, read in the exact
place and at the exact hour the habit lives, and the punch is
saved for the last words.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) validates the line --
single line, at most 160 characters, every beat intact, punch in
the last words -- then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(falling back to `/output`). Deterministic: identical bytes every
run.

## License

MIT -- see [LICENSE](LICENSE).
