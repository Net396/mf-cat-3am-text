"""Entry: the funniest one-line text from your cat at 3 A.M.

One line, at most 120 characters, written to entry.txt in
the output directory. The joke rests on two very real cat
behaviours: appointing the human to investigate hallway
noises, and treating a nearly full bowl as an emergency.
"""
import os

# Revised after a length check: 118 characters, inside the cap.
TEXT = (
    "wake up. the hallway made a noise, so i've appointed you "
    "tribute. also my bowl is 4% empty, which is legally a famine."
)


def main():
    assert "\n" not in TEXT and len(TEXT) <= 120, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
