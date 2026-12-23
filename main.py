"""One-egg upgraded breakfast entry.

Mechanism: a single addition -- Parmesan scattered in a dry pan --
does double duty. It fries into a shattering, salty cheese skirt
around the egg while the lid traps just enough heat to set the
white and leave the yolk molten. The deep-gold cue is the done
check: pull then, before the cheese turns bitter.

Revision: entrypoint creates the output directory if missing;
the ENTRY text itself is unchanged.
"""

import os

__all__ = ["ENTRY", "main"]

ENTRY: str = "Scatter 1/4 cup Parmesan in a hot dry pan, crack one egg in the center, cover 90 seconds: shattering salty cheese skirt, molten yolk—pull at deep gold, before it bitters."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
