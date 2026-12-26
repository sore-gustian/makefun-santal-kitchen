"""Beginner kitchen-table perfume recipe inspired by Santal 33 notes."""

import os

ENTRY_TEXT = (
    "Kitchen-Table Santal 33 (100g): perfumer's alcohol 76.0g, sandalwood oil 5.0g, "
    "Iso E Super 4.0g, cedarwood 3.0g, ambroxan 10% in DPG 2.5g, cypriol (papyrus) 1.5g, "
    "leather accord 1.5g, cardamom oil 0.8g, orris butter 0.6g, violet leaf absolute 0.4g, "
    "DPG 4.7g (total 100.0g). Use a 0.1g scale, 120ml glass bottle, no flames. "
    "Weigh DPG, Iso E Super, sandalwood, cedarwood, ambroxan, cypriol (papyrus) and "
    "leather first for the dry woody base. Stir in orris and violet leaf for the "
    "iris heart, cardamom last so its spice stays bright. Top up with alcohol, "
    "cap, shake 30 seconds. Macerate in a dark cupboard 28 days, shaking 10 seconds "
    "daily in week one, then twice a week; rest 14 more days (42 total), chill "
    "overnight, decant through a coffee filter into a spray bottle. Two sprays last "
    "6-8 hours: sandalwood/cedar first, iris/violet midway, ambrox/leather last. "
    "Inspired-by, not the original. Patch test first: dab one drop on the inner "
    "elbow, wait 24 hours, do not wear if skin reddens or itches."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
