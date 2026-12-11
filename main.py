import os
from pathlib import Path

ENTRY = """Baccarat Rouge 540-inspired perfume (original, not commercial formula)
Perfumery materials, not kitchen spices. Neat ml: amberwood accord 1.80, sugar-cane/caramel accord 0.90, synthetic ambergris 0.60, saffron accord 0.45, jasmine absolute 0.30, fir balsam absolute 0.30, cedarwood oil 0.30. 10% in ethanol: ambroxan 0.60 (=0.06), oakmoss 0.15 (=0.015).
Pipette; warm viscous absolutes if needed. Glass bottle: base/spine first (ambroxan, amberwood, fir balsam, cedarwood, oakmoss), then ambergris + sugar-cane, jasmine, saffron last. Swirl; perfumer's ethanol 96% to 30.00 ml mark (~24.60 ml); cap. 5.40 ml materials in 30.00 ml = 18% v/v materials; neat aroma ~4.73 ml = ~16%.
Macerate sealed cool/dark 4 weeks; shake daily week 1, then weekly. Blotter-test weekly: settled when alcohol blast fades and saffron softens into amberwood/balsam.
Patch-test first; apply 1-2 sprays. Flammable; follow supplier SDS/IFRA limits; oakmoss is an allergen. Store upright cool/dark, away from children.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
