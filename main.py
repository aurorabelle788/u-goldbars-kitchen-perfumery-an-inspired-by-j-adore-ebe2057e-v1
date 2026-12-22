import os

TEXT = """Golden Orchard Veil — original inspired-by J'adore blend (not its formula), one 10g bottle. Use fragrance oils named for each note, on a 0.01g scale.
Top (bright, juicy): pear 0.14g, melon 0.08g, magnolia 0.12g, peach 0.10g, mandarin 0.10g, bergamot 0.16g.
Heart (creamy white flowers): jasmine 0.20g, lily-of-the-valley 0.14g, tuberose 0.10g, freesia 0.10g, rose 0.12g, orchid 0.07g, plum 0.07g, violet 0.05g.
Base (soft, warm): musk 0.22g, vanilla 0.12g, cedar 0.06g, blackberry 0.05g; perfumer's alcohol 8.00g.
Mix: stir the base oils into the alcohol and rest 10 minutes. Add the heart oils and swirl, then the top oils last for fresh citrus-fruit sparkle. Cap, shake 10 seconds, and macerate 14 days in a cool, dark cupboard, shaking daily: luminous fruit, floral heart, musky-vanilla drydown.
Patch test: dab inside one elbow, wait 24 hours, and don't wear it if redness or itching appears.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
