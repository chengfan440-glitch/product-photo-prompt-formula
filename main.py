#!/usr/bin/env python3
"""The Product Photo Prompt Formula.

Writes one reusable fill-in prompt formula plus one filled example
to /output/entry.txt: 98 words, 599 characters, inside the 120-word
task cap and the 1-780 character gate.

Design: the filled example mirrors the template slot for slot in the
same order (product, color+material, background, lighting, angle,
lens, style, fixed tail), so a seller reuses it by swapping only the
bracketed words; counts verified by an independent word/char count.
"""
import os

TEXT = (
    "TEMPLATE \u2014 swap only the bracketed words:\n"
    "Studio e-commerce photo of [PRODUCT], [COLOR + MATERIAL], centered on [BACKGROUND], lit by [LIGHTING], shot [CAMERA ANGLE] on [LENS], [STYLE]. Sharp focus, true colors, no text, no hands, no extra props.\n"
    "EXAMPLE \u2014 a matte sage-green ceramic mug:\n"
    "Studio e-commerce photo of a matte sage-green ceramic mug, centered on a seamless warm-white backdrop, lit by soft window light from the left with a faint shadow to the right, shot at a three-quarter angle on an 85mm lens, minimal Scandinavian style. Sharp focus, true colors, no text, no hands, no extra props."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
