"""Remplit aleatoirement les colonnes C a H d'un fichier CSV."""

from __future__ import annotations

import csv
import random
from pathlib import Path


DANGER_VALUES = ("1", "2", "3", "4", "5")
PROBLEM_VALUES = ("DL", "WL", "SS", "WS", "PS", "DPS", "WTS", "GS", "C")
COLUMNS_C_TO_H = (
    "Indice_Danger_BTL",
    "Indice_Danger_TL",
    "Indice_Danger_ALP",
    "Probleme_1",
    "Probleme_2",
    "Probleme_3",
)


def fill_csv(source: Path, destination: Path, seed: int = 42) -> None:
    """Create a copy of source with columns C to H filled randomly."""
    rng = random.Random(seed)

    with source.open("r", encoding="utf-8-sig", newline="") as source_file:
        reader = csv.DictReader(source_file, delimiter=";")
        if reader.fieldnames is None:
            raise ValueError("Le fichier CSV ne contient pas d'en-tetes.")

        missing_columns = [name for name in COLUMNS_C_TO_H if name not in reader.fieldnames]
        if missing_columns:
            raise ValueError(
                "Colonnes C a H introuvables : " + ", ".join(missing_columns)
            )

        with destination.open("w", encoding="utf-8", newline="") as destination_file:
            writer = csv.DictWriter(
                destination_file,
                fieldnames=reader.fieldnames,
                delimiter=";",
                lineterminator="\n",
            )
            writer.writeheader()

            for row in reader:
                for column in COLUMNS_C_TO_H[:2]:
                    row[column] = rng.choice(DANGER_VALUES)

                minimum_e = max(
                    int(row[COLUMNS_C_TO_H[0]]),
                    int(row[COLUMNS_C_TO_H[1]]),
                )
                row[COLUMNS_C_TO_H[2]] = str(
                    rng.randint(minimum_e, int(DANGER_VALUES[-1]))
                )

                for column in COLUMNS_C_TO_H[3:]:
                    row[column] = rng.choice(PROBLEM_VALUES)
                writer.writerow(row)


def main() -> None:
    repository_root = Path(__file__).resolve().parents[1]
    source = repository_root / "data" / "raw" / "Indice_Danger_Fictif.csv"
    destination = repository_root / "data" / "raw" / "Indice_Danger_Fictif_rempli.csv"
    fill_csv(source, destination)
    print(destination)


if __name__ == "__main__":
    main()