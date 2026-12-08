#!/usr/bin/env python3
"""Entry for make.fun: Scene-Locked: The Milo Animation Formula.

Writes a compact, production-ready animation formula for
'Milo the Orange Cat and the Rain Lantern' to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = (
    "MILO FORMULA - scene-locked system for 'Milo the Orange Cat and the Rain Lantern'.\n"
    "LOCK (verbatim every scene): Milo, small orange tabby, cream belly, green eyes, red scarf, "
    "round paper lantern, warm amber glow. Same proportions, palette #E8833A/#FFD9A0/#FFB347 in every shot.\n"
    "TEMPLATE: [LOCK]+Scene:[action+setting]+Camera:[shot,lens,move]+Light:[source+colour]+"
    "Sound:[rain,hum,music]+Style: soft 3D, 24fps, 16:9.\n"
    "SCENES: 1 Rainy street, Milo finds lantern (wide, rain heavy, hum fades in). "
    "2 Alley, lantern lights path (tracking, amber pools). "
    "3 Rooftop, storm peaks (low angle, rain 80%, strings swell). "
    "4 Glow, Milo shelters kitten (close-up, hum warm, rain soft). "
    "5 Dawn, lantern dims, Milo carries it home (crane up, gold light).\n"
    "WORKFLOW: storyboard>seed-locked refs (seed 42)>image-to-video/scene "
    "(Runway Gen-4, 5s, 24fps, motion 5)>Topaz 4K>DaVinci LUT 'Amber Rain', rain -12dB, "
    "hum 220Hz -18dB>QC frame-match vs ref.\n"
    "SOUND: rain loop -12dB, hum 220Hz -18dB, same piano motif all scenes."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
