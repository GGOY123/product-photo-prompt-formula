"""Write the product photo prompt formula to /output/entry.txt."""

import os

ENTRY = """Swap two slots only: [PRODUCT] and [FINISH: matte / gloss / clear]; all else locked for every SKU. Prompt: Photorealistic studio e-commerce photo of [PRODUCT], [FINISH] surface, on matte white acrylic, seamless warm-white sweep, camera 30° above front three-quarter, 85mm lens f/8, focus on the label, softbox upper-left at 45°, 5500K, bounce card right, soft shadow falling lower-right, label crisp, true colors, dust cleaned, style: clean minimal catalog, square crop, product fills 80% of frame, no hands, props, text, or watermark. Finish rules: matte keeps diffused light; gloss adds a polarizer against hotspots; clear adds backlight so edges glow.
Example: clear glass serum bottle, gloss cap, white acrylic, warm-white sweep."""


def main() -> None:
    if not ENTRY.strip() or len(ENTRY) > 780 or len(ENTRY.split()) >= 120:
        raise SystemExit("entry outside the 780-character / 120-word gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
