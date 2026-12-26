from pathlib import Path

ENTRY = """No Sugar in the Cup — inspired-by Black Opium, 30.0 g EDP (18%)
Use ethanol-soluble cosmetic materials, not kitchen extracts. Weigh black coffee absolute 1.70 g, vanilla absolute 1.35 g, jasmine absolute 0.55 g, orange blossom absolute 0.40 g, pear accord 0.35 g, pink pepper oil 0.15 g, patchouli oil 0.45 g, cedarwood oil 0.45 g (=5.40 g concentrate). Add perfumer's alcohol 24.60 g; total 30.00 g.
1. In a clean amber bottle combine patchouli, cedar, coffee and vanilla with half the alcohol; swirl until dissolved. 2. Add jasmine, orange blossom, pear and pink pepper, then remaining alcohol; cap, shake 30 seconds. Coffee leads vanilla: bitter-dark, not dessert; florals/pear only lift the top.
Macerate 21 days in darkness, shaking daily in week 1, then weekly. Chill 48 hours, coffee-filter into a spray bottle, cure 7 days.
Patch-test one drop inside the elbow for 24 hours. Skip if itching/redness; avoid broken skin, eyes and flame. Follow any lower supplier safety limit.
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
