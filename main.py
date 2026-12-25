"""One-line ramen recipe: creamy broth, no bones, one sentence.

The memorable trick is the tare. An egg yolk whisked with Kewpie
mayo, garlic and miso emulsifies the moment hot ginger-chicken
stock hits it, turning thin stock creamy without a day of simmering
bones. Everything else is timed to stay cookable tonight: a warmed
bowl so the broth stays steaming, alkaline noodles at 90 seconds,
and a 6.5-minute egg for a jammy yolk under scallions and chili
crisp. The program writes that single line to /output/entry.txt.
"""

import os

# 199 characters, one line: tare, broth, noodles, toppings, payoff.
ENTRY = (
    "Whisk yolk, 1 tbsp Kewpie, garlic, 1 tbsp miso in warmed bowl; "
    "pour 400ml hot ginger-chicken stock over, add alkaline noodles "
    "boiled 90 sec, top 6.5-min egg, scallions, chili crisp: creamy, "
    "no bones."
)
assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
