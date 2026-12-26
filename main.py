"""One-line recipe for the perfect grilled cheese sandwich.

Every guess is pinned down: thick sourdough, mayonnaise edge to edge
on the crust instead of butter, grated Gruyere over sharp cheddar,
mustard inside, low heat for 4 minutes a side. The one trick to
remember is the flip onto a pinch of cheddar in the pan, which fries
into a lacy skirt around the sandwich; a 1-minute rest and a
corner-to-corner cut finish it.
"""

import os

LINE = (
    "Mayo edge-to-edge on thick sourdough, grated Gruyere over sharp "
    "cheddar, mustard inside, cook low 4 minutes a side, flip onto a "
    "pinch of cheddar for a lacy skirt, rest 1 minute, cut "
    "corner-to-corner."
)


def check(line: str) -> None:
    # The gate allows 1..200 characters on a single line.
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    # Bread, cheese blend, crust fat and timing are all concrete.
    assert "thick sourdough" in line
    assert "Gruyere over sharp cheddar" in line
    assert "Mayo edge-to-edge" in line
    assert "cook low 4 minutes a side" in line
    # The memorable trick is named, not implied.
    assert "lacy skirt" in line
    assert "rest 1 minute" in line
    assert line.endswith("cut corner-to-corner.")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
