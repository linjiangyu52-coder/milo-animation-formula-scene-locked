#!/usr/bin/env python3
"""Milo Animation Formula: write the scene-locked formula to /output/entry.txt.

The formula is a studio-handable prompt template + workflow + tool chain
that holds Milo the Orange Cat, the rain lantern, the sound and the look
steady across every scene of "Milo the Orange Cat and the Rain Lantern".
Standard library only. Deterministic.
"""

FORMULA = (
    "MILO FORMULA - Scene-Locked\n"
    "LOCK (every shot, verbatim): Milo, small orange tabby kitten, cream "
    "chest/muzzle, amber eyes, striped tail, red scarf; round "
    "paper lantern, warm amber glow, wooden handle. Soft 3D Pixar-like, "
    "teal rainy night, amber light, 16:9, 24fps.\n"
    "TEMPLATE: [LOCK]+Scene:<one action>+Camera:<shot/lens/move>+Light:"
    "<lantern key, rain rim>+Sound:<rain bed+cue>+Motion:<speed/holds>.\n"
    "FLOW: 1 Lock-sheet keyframe, seed 1234. 2 Storyboard 5 scenes. "
    "3 Stills: MJ v6, --ar 16:9 --style raw --seed 1234. 4 Animate: Kling "
    "2.1, 5s clips, camera-locked, motion 4/10. 5 Grade: DaVinci, teal "
    "shadows, amber mids, +10 sat. 6 Mix: rain -18dB bed, lantern hum "
    "220Hz, 60bpm piano. 7 QC: same cat? same lantern? same rain? Reshoot "
    "drift.\n"
    "SCENES: S1 Rainy street: Milo walks, lantern swings, wide tracking. "
    "S2 Puddle: reflection doubles glow, low angle. S3 Awning: shelter, "
    "close-up eyes. S4 Lantern lights: glow spreads, slow push-in. "
    "S5 Finale: Milo lifts lantern, rain stops, warm wide, hum swells."
)


def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate is 1-1000"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
