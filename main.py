"""The Cat's One-Line Resignation Letter — make.fun one-liner entry.

Brief: a house cat formally resigns from living with its human, in a
coolly polite final memo that treats feeding, the litter box, and the
6 a.m. yowling as terms of employment. Judged on funny, relatable,
original.

Draft angles I tried:
- The 6 a.m. yowling was unpaid overtime and litter conditions are
  unacceptable.
- Treats arrived late twice and morale has collapsed.
- Closed doors, an empty bowl, and general disrespect.
- The contract promised naps and respect; I received a vacuum, a
  bath, and a cucumber.
- You moved my food bowl three inches and called it spring cleaning.
- The wake-up calls were my job and nobody ever said thank you.

The overtime version won because it is the only one that frames all
three brief elements — yowling, feeding, litter — as workplace
grievances in one formal sentence, which is exactly the joke: a cat
using HR language about things cats actually do. The cucumber line
was funnier in isolation but reads like a meme caption, not a memo.
"""

import os

LIMIT = 200
MAX_WORDS = 25

# Second pass: "sat empty" and "litter-box" read more like a formal
# grievance memo than the flatter first draft did.
LINE = (
    "Effective immediately, I resign: the 6 a.m. yowling was unpaid "
    "overtime, the bowl sat empty, and litter-box conditions remain "
    "unacceptable."
)


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    assert LINE.strip() == LINE
    assert len(LINE.split()) <= MAX_WORDS, len(LINE.split())

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)

    with open("/output/entry.txt", encoding="utf-8") as fh:
        assert fh.read() == LINE


if __name__ == "__main__":
    main()
