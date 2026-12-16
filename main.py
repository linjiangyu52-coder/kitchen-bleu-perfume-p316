"""Kitchen Bleu: a 30 g inspired-by Bleu de Chanel perfume recipe.

Writes the recipe text to /output/entry.txt (the competition artifact).
The blend is 20% fragrance oils in perfumer's alcohol, weighed in grams
on a 0.1 g kitchen scale: citrus and mint on top, grapefruit and ginger
in the heart, and a woody cedarwood / sandalwood / incense base that
makes up half the oils so the scent actually lasts on skin.
"""

import os

# Fragrance oils in grams, grouped by pyramid layer.
TOP = [
    ("lemon oil", 1.2),
    ("mint oil", 0.3),
]
HEART = [
    ("grapefruit oil", 1.0),
    ("ginger oil", 0.5),
]
BASE = [
    ("cedarwood oil", 1.4),
    ("sandalwood oil", 1.0),
    ("incense oil", 0.6),
]
ALCOHOL_G = 24.0  # perfumer's alcohol (or plain 95% ethanol)


def layer_line(name, notes):
    parts = ", ".join(f"{note} {grams:.1f} g" for note, grams in notes)
    return f"{name}: {parts}."


def check_blend():
    """The gram weights must add up and keep the pyramid balanced."""
    top = sum(g for _, g in TOP)
    heart = sum(g for _, g in HEART)
    base = sum(g for _, g in BASE)
    oils = top + heart + base
    assert abs(oils - 6.0) < 1e-9, oils
    assert abs(oils + ALCOHOL_G - 30.0) < 1e-9
    assert abs(oils / 30.0 - 0.20) < 1e-9  # 20% concentration
    # Base is half the oils: enough wood and incense to anchor it.
    assert abs(base / oils - 0.50) < 1e-9
    assert top == heart == 1.5  # bright opening, spicy-citrus heart
    # Every weight is measurable on a 0.1 g kitchen scale.
    for _, grams in TOP + HEART + BASE:
        assert abs(grams * 10 - round(grams * 10)) < 1e-9
    return oils


def build_recipe():
    oils = check_blend()
    lines = [
        "Kitchen Bleu, 30 g bottle (20% oils), weighed in grams on a "
        "0.1 g scale.",
        layer_line("Top", TOP),
        layer_line("Heart", HEART),
        layer_line("Base", BASE),
        f"Plus perfumer's alcohol {ALCOHOL_G:.1f} g (oils {oils:.1f} g total).",
        "Mix: tare a clean amber bottle on the scale, drop in base oils "
        "first, then heart, then top so the citrus goes in last. Add "
        "alcohol, cap, shake gently 30 seconds.",
        "Macerate: rest 14 days in a cool dark cupboard, shaking daily "
        "the first week, then leave still, capped away from sunlight. "
        "Sharp at first, it rounds into citrus over warm wood.",
        "Patch test: dab a drop of the finished perfume on your inner "
        "forearm, wait 24 hours, and only wear it if there is no itching "
        "or redness; keep away from eyes and broken skin.",
    ]
    return "\n".join(lines)


def main():
    text = build_recipe()
    assert 1 <= len(text) <= 800, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"--- {len(text)} characters ---")


if __name__ == "__main__":
    main()
