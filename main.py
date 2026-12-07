#!/usr/bin/env python3
"""Ayam Goreng Lengkuas, one perfect Indonesian dish.

Round 2 entry for make.fun's Indonesian Recipe bounty. Running this
program emits the recipe text the sealed gate measures (UTF-8,
1-1000 characters) and the judge scores on concreteness,
authenticity, clarity, desirability and single-dish focus.

What changed from round 1: every step a first-time cook would have
to guess at now carries its cue inline -- counted units for the
shallots and garlic, the splash of coconut water that lets the
paste blend, a covered braise with one turn and a taste check,
galangal crumb squeezed before frying, chicken fried in two
batches, and the hiss-fades signal for crisp crumbs.
"""

import os

HEADLINE = (
    "Ayam Goreng Lengkuas - kulit garing, daging empuk gurih-manis "
    "air kelapa, bertabur kremesan lengkuas renyah wangi "
    "ketumbar-salam-serai."
)

SERVING = "4 porsi, 45 menit"

INGREDIENTS = "; ".join(
    [
        "800 g ayam potong 8",
        "150 g lengkuas muda parut kasar",
        "6 siung bawang putih",
        "4 butir bawang merah",
        "3 kemiri sangrai",
        "1 sdm ketumbar sangrai",
        "2 cm kunyit",
        "2 cm jahe",
        "3 daun salam",
        "2 serai geprek",
        "2 sdt garam",
        "1 sdt gula",
        "500 ml air kelapa",
        "500 ml minyak",
    ]
)

STEPS = " ".join(
    [
        "1) Blender/ulek bawang, kemiri, ketumbar, kunyit, jahe "
        "+3 sdm air kelapa, halus; aduk lengkuas.",
        "2) Ungkep ayam, bumbu, salam, serai, garam, gula, sisa air "
        "kelapa; tutup, api sedang 25 menit, balik 1x, hingga empuk, "
        "kuah menyusut berminyak; cicipi: gurih pas. Angkat ayam; "
        "tiriskan, peras ringan bumbu.",
        "3) Panaskan minyak 170\u00b0C, goreng ayam 2 tahap 8-10 "
        "menit, balik 1x, hingga cokelat garing, matang ke tulang; "
        "tiriskan.",
        "4) Goreng bumbu lengkuas api sedang 3-4 menit diaduk hingga "
        "desis reda, kering renyah; angkat sebelum gelap. Taburkan, "
        "sajikan panas + nasi putih.",
    ]
)


def build_entry() -> str:
    parts = [HEADLINE, SERVING, "Bahan: " + INGREDIENTS + ".", "Cara: " + STEPS]
    return "\n".join(parts)


def main() -> None:
    entry = build_entry()
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry length {len(entry)} outside gate 1-1000")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
