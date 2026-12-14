"""Write the product photo prompt formula to /output/entry.txt."""

import os

ENTRY = """Swap only [PRODUCT] and [FINISH: matte/gloss/clear]; keep every lock: Photorealistic studio e-commerce photo of [PRODUCT], [FINISH] finish, on matte white acrylic, seamless white sweep, camera 30° above, front three-quarter, 85mm f/8, focus on front label, softbox upper-left 45°, 5500K, white bounce right, soft shadow lower-right, label sharp and readable, true colors, minimal catalog style, square crop, product fills 80% of frame, no hands, props, added text, watermark. Finish: matte diffused; gloss one vertical highlight, no hotspots; clear backlit edges.
Example: clear glass serum bottle, clear finish, white acrylic, white sweep, 30° front three-quarter, 85mm f/8, softbox upper-left, backlit edges, label sharp, square, fills 80%."""


def main() -> None:
    if not ENTRY.strip() or len(ENTRY) > 780 or len(ENTRY.split()) >= 120:
        raise SystemExit("entry outside the 780-character / 120-word gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
