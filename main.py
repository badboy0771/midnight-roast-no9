ENTRY = """Midnight Roast No.9 — 30 g batch, inspired by Black Opium's notes, not its formula.
Weigh (0.01 g scale): coffee CO2 extract 2.40 g; vanilla absolute 10% in DPG 3.60 g; jasmine absolute 10% 0.90 g; orange blossom absolute 10% 0.60 g; pear accord 0.45 g; pink pepper oil 0.18 g; dark patchouli oil 0.72 g; Atlas cedar oil 0.55 g; perfumer's alcohol to 30.00 g.
Balance: bitter coffee leads — 2.40 g roast against just 0.36 g vanilla solids, so it stays dark gourmand, never cafe latte or dessert. Pear/pink pepper spark briefly; patchouli and cedar anchor the base.
Mix: dissolve vanilla, patchouli, cedar in half the alcohol; stir in coffee till clear; add florals, pear, pepper last; top up, shake 1 min.
Macerate sealed and dark 14 days, shaking daily; chill 48 h, paper-filter, then cure 7 days before bottling.
Patch test: 1 drop, inner elbow, 24 h; skip if red or itchy. Avoid broken skin, eyes, flame; not for children/pregnancy."""


def main() -> None:
    import os

    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod("/output/entry.txt", 0o644)
    print(text)


if __name__ == "__main__":
    main()
