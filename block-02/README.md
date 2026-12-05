# block-02 – szolgáltatóválasztó (router)

Autonóm modul: `router.py` → `route(task, providers)`.

## Bemenet
- `task`: dict a következő kulcsokkal:
  - `private` (bool): privát feladat
  - `vision` (bool): látást igénylő feladat
  - `max_cost`: maximális költség
  - `min_quality`: minimális minőség
- `providers`: lista, elemenként:
  - `name`, `local`, `vision`, `enabled`, `cost`, `quality`, `free_left`

## Kizárás
- disabled szolgáltató
- private esetén nem local
- vision esetén látás nélküli
- cost > max_cost
- quality < min_quality
- ingyenes (cost == 0) nem helyi szolgáltató, ha free_left <= 0

## Választás
A legkisebb cost nyer, majd a nagyobb quality, majd a név szerinti
növekvő sorrend. Visszatérés: név vagy None. Nincs hálózati hívás,
nincs automatikus fizetős fallback, a bemenet nem módosul.
