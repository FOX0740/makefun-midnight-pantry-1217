"""Midnight Pantry Rescue Recipe Cards — make.fun mini entry.

Writes one structured recipe card (600-950 chars, cap 1000) to
/output/entry.txt (MAKEFUN_OUTPUT_DIR). Deterministic, stdlib only.
"""

import os

CARD = """MIDNIGHT CHILI-PEANUT NOODLES — 12 min, serves 1
Bare fridge, full cupboard: this is the rescue.

INGREDIENTS
90g dried noodles/spaghetti; 1 egg; 80g frozen peas
Sauce: 1.5 tbsp peanut butter, 1 tbsp soy sauce, 2 tsp rice vinegar/lemon, 1 tsp sugar/honey, 1-2 tsp chili crisp, 1 small garlic clove grated

METHOD
1. Boil noodles in salted water, packet time minus 1 min; add peas for last 2 min.
2. Meanwhile whisk sauce in your eating bowl until glossy. Too thick is right.
3. Fry egg in 1 tsp oil, medium-high, 2-3 min, until whites set, edges crisp.
4. Drain, saving a mug of noodle water. Toss steaming noodles+peas into sauce with 2 tbsp water; add 1 tsp at a time until it coats like silk, not soup.
5. Top with egg, more chili crisp, spring onion/sesame if you have them.

PRO TIP: Hot starchy noodle water is the emulsifier — toss 30 sec while steaming; cold water makes peanut sauce seize. No peanut butter? Tahini + 0.5 tsp sugar."""

MAX_CHARS = 1000


def main():
    if not 600 <= len(CARD) <= 950 or not CARD.strip():
        raise ValueError(f"card is {len(CARD)} chars, outside 600-950 target")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CARD)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
