import os

ENTRY = """Baccarat Rouge 540 at Home (inspired-by, 30 ml, 20%)
Buy 10% dilutions from a perfumery supplier. Concentrate 6.0 ml: ambroxan 10% (ambergris) 2.40; amberwood-type accord 1.20; jasmine absolute 10% 0.60; ethyl maltol 10% (spun sugar-cane) 0.60; Virginia cedarwood 0.36; saffron tincture 10% 0.30; fir balsam 10% 0.30; low-atranol oakmoss 10% 0.24.
Method: In glass, add oakmoss, fir, cedar, ambroxan, amberwood, then ethyl maltol, jasmine, saffron last; cap, swirl 1 min. Macerate sealed/dark 7 days, swirl daily: saffron-jasmine over radiant amber, drying to sugared cedar-fir-moss. Add to 24.0 ml perfumer's alcohol (95%) in sprayer; rest dark/cool 21-28 days, shake daily week 1. Chill 2 h; coffee-filter if cloudy.
Wear: 1-2 sprays, pulse points, don't rub—strong projection. Store upright, dark, cool.
Safety: Patch-test 24 h; stop if irritated (jasmine/oakmoss allergens). Gloves, ventilate, no flames; avoid eyes/broken skin, never ingest, keep from children."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
