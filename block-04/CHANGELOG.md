# Változásleírás – block-04

- `ledger/report.py`: implementálva a `summarize(rows, month, vat=0.27)` függvény.
  - Szolgáltatónkénti bruttó Ft összesítés (net * (1+vat)), szolgáltatónként
    két tizedesre kerekítve (Decimal, ROUND_HALF_UP).
  - Csak a megadott YYYY-MM hónap és success/failed státusz számít.
  - Azonos id első előfordulása számít; cancelled kizárva.
  - Validáció: hiányzó kulcs, hibás dátum, nem decimális/negatív net_huf,
    negatív vat -> ValueError. Üres lista -> üres szótár.
- `ledger/export.py`: implementálva a `to_csv(summary)` függvény.
  - Fejléc `provider,gross_huf`, szolgáltatónév szerint rendezve, 2 tizedes,
    standard CSV idézőjelezés, LF sorvég.
- `ledger/__init__.py`: változatlan (public API megőrizve).
- Tesztek: `tests/test_ledger.py` (15 eset).
