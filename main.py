"""Write the one-packet noodle upgrade sentence to /output/entry.txt.

One soft egg, cracked at minute 2: the yolk becomes a golden sauce
that turns a 3-minute packet into a silky restaurant bowl.
"""

import os

LINE = "Drop in a soft egg at minute 2, crack the yolk over the noodles, and let that golden sauce turn a 3-minute packet into a silky restaurant bowl."


def main():
    # Gate: one sentence, 1-180 characters; fail loudly if a future
    # edit ever breaks the cap.
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} characters"
    assert "\n" not in LINE
    assert LINE.strip() == LINE and LINE.endswith("bowl.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
