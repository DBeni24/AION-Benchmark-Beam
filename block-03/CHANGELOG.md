# Változásleírás – block-03

- `make_object.py`: Blender Python szkript a kék testű, kéttengelyes,
  négykerekű robotjárműhöz (body, wheel_FL/FR/RL/RR, sensor, anyag,
  kamera, fény). Generálja az `object.blend` és `object.png` fájlokat.
- `make_face.py`: Blender Python szkript a stilizált arcra (head, eye_L,
  eye_R, mouth) animált pislogással és szájmozgással (1-48 fr, 24 fps).
  Generálja a `face.blend` és `face.png` fájlokat.
- Render: Cycles CPU, hálózatmentes, újragenerálható.
