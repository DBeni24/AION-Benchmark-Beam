# Változásleírás – block-01

- `scheduler.py`: javítva a `pick(jobs, available, remaining)`.
  - Csak queued állapotú, nem negatív egész költségű, a remaining keretbe
    beleférő (cost <= remaining) feladat választható, ha available igaz.
  - Nagyobb priority nyer, egyenlőségnél bemeneti sorrend.
  - Visszatérés: id vagy None. A bemenet nem módosul.
- Eredeti hibák: állapotszűrés hiánya, költségvalidáció hiánya, `<` helyett
  `<=`, min helyett max priority, tie-break hiánya.
- Tesztek: `tests/test_scheduler.py` (9 eset).
