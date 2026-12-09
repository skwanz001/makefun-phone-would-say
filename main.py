"""The Funniest Thing Your Phone Would Say — make.fun entry.

Writes one line, in the phone's own voice, to /output/entry.txt.
Python 3.13, standard library only; the grading sandbox installs nothing.

The joke, in one idea: the phone is blamed for never smiling in photos,
but it IS the camera — it can never be in the picture. Setup leans on
concrete phone life (dropped, cracked screen, photos); the punchline
flips the expectation in four words.
"""

import os

LINE = "You dropped me, cracked my screen, and still ask why I never smile in photos. I AM the camera."
# Gate: /output/entry.txt must be UTF-8 text of 1-200 characters.
# This line is 94 characters, one line, no trailing spaces.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
