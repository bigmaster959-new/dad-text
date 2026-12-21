#!/usr/bin/env python3
"""Text From Dad.

Writes one original dad-to-kid text message (<=160 chars) to
/output/entry.txt, falling back to ./output/entry.txt locally.
Pure standard library. Caps-lock pride, unsolicited maintenance
advice, and a mother who must be called: a dad with a phone.
The joke lands in one glance: he is thrilled, he cannot work the
keyboard, he is already budgeting the raise, the car needs oil,
and the real boss of the family is crying by the landline.
Signed "- Dad", because of course he signs his text messages.
"""
import os

TEXT = (
    "PROUD OF YOU. Sorry, caps lock was on. Now save half the raise, "
    "check your oil, and call your mother. She's already crying. - Dad"
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(TEXT + "\n")
            print(TEXT)
            print(len(TEXT))
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
