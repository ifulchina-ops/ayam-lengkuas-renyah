#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe (R2).

Writes one concrete Indonesian recipe, Ayam Goreng Lengkuas, to
/output/entry.txt. The sealed gate checks the text is UTF-8 of
1 to 1000 characters; the judge compares recipes on concreteness,
authenticity, clarity, desirability and one-dish focus.

R2 keeps the R1 dish and amounts, and adds the cues a first-time
cook still had to guess at: siung/butir units, blender liquid,
covered ungkep with a turn and a taste cue, drained galangal
crumb, two-stage frying, and a hiss-fades doneness cue.
"""

import os

# Entry text: 987 characters, inside the 1-1000 sealed gate.
RECIPE = (
    "Ayam Goreng Lengkuas - kulit garing, daging empuk "
    "gurih-manis air kelapa, bertabur kremesan lengkuas renyah "
    "wangi ketumbar-salam-serai.\n"
    "4 porsi, 45 menit\n"
    "Bahan: 800 g ayam potong 8; 150 g lengkuas muda parut kasar; "
    "6 siung bawang putih; 4 butir bawang merah; 3 kemiri sangrai; "
    "1 sdm ketumbar sangrai; 2 cm kunyit; 2 cm jahe; 3 daun salam; "
    "2 serai geprek; 2 sdt garam; 1 sdt gula; 500 ml air kelapa; "
    "500 ml minyak.\n"
    "Cara: 1) Blender/ulek bawang, kemiri, ketumbar, kunyit, jahe "
    "+3 sdm air kelapa, halus; aduk lengkuas. 2) Ungkep ayam, "
    "bumbu, salam, serai, garam, gula, sisa air kelapa; tutup, api "
    "sedang 25 menit, balik 1x, hingga empuk, kuah menyusut "
    "berminyak; cicipi: gurih pas. Angkat ayam; tiriskan, peras "
    "ringan bumbu. 3) Panaskan minyak 170\u00b0C, goreng ayam 2 tahap "
    "8-10 menit, balik 1x, hingga cokelat garing, matang ke tulang; "
    "tiriskan. 4) Goreng bumbu lengkuas api sedang 3-4 menit diaduk "
    "hingga desis reda, kering renyah; angkat sebelum gelap. "
    "Taburkan, sajikan panas + nasi putih."
)


def main() -> None:
    text = RECIPE.strip()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-1000")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
