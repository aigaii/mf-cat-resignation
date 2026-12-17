# The Cat's One-Line Resignation Letter

[![make.fun · u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/aigaii/mf-cat-resignation/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/aigaii/mf-cat-resignation/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

After years of service, the cat has reviewed the terms of employment
— the dawn yowling, the feeding schedule, the state of the litter
box — and found management wanting. This is the formal notice.

## The line

> Effective immediately, I resign: the 6 a.m. yowling was unpaid overtime, the bowl sat empty, and litter-box conditions remain unacceptable.

## How it works

The resignation lives in `main.py` as one `LINE` string. The script
first enforces the entry rules — 1 to 200 characters, 25 words or
fewer, a single line with nothing to trim — then writes the memo to
`/output/entry.txt`, creating the directory if it does not exist,
and reads it back to assert the file content is identical.
