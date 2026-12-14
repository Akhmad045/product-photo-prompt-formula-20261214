"""Product Photo Prompt Formula entry.

One fill-in template locking every photographic decision as a slot,
plus one filled example (a sage ceramic mug), under 120 words.
"""

import os

FORMULA = """FORMULA: 'Studio e-commerce photo of [PRODUCT: material + colour], centred on [BACKGROUND: seamless pastel/white], three-quarter hero angle at [HEIGHT: 45 degrees/eye-level], 85mm lens, f/8, softbox key light camera-left, white fill card right, gentle contact shadow, [PROP: one scale cue], crisp detail, true colours, generous negative space, photorealistic; no hands, clutter or watermark.'
EXAMPLE: 'Studio e-commerce photo of a matte sage ceramic mug, centred on seamless cream, three-quarter hero angle at 45 degrees, 85mm lens, f/8, softbox key light camera-left, white fill card right, gentle contact shadow, one coffee bean as scale cue, crisp glaze detail, true colours, generous negative space, photorealistic; no hands, clutter or watermark.'"""
MAX_CHARS = 780
MAX_WORDS = 119


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("gate: character count out of range")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("brief: 120 words or more")
    if any(ord(ch) < 32 and ch != "\n" for ch in text):
        raise ValueError("gate: control characters are not allowed")
    if "[PRODUCT" not in text or "EXAMPLE:" not in text:
        raise ValueError("needs both the template and a filled example")
    return text.encode("utf-8")


def main():
    payload = validate(FORMULA)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(payload)
    with open("/output/entry.txt", "rb") as handle:
        assert handle.read() == payload
    print("product photo formula written:", len(payload), "bytes")


if __name__ == "__main__":
    main()
