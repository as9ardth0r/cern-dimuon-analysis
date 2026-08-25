#!/usr/bin/env python3
"""Télécharge le jeu de données CMS Run2010B (100 000 événements dimuon
réels). Fichier volontairement non versionné dans le dépôt (15 Mo) —
récupéré depuis sa source faisant autorité à chaque usage.

Provenance : McCauley, T. (2014). Dimuon event information derived from
the Run2010B public Mu dataset. CERN Open Data Portal.
DOI: 10.7483/OPENDATA.CMS.CB8H.MFFA
Miroir utilisé ici : dépôt GitHub officiel des exemples SWAN du CERN
(swanExamples), qui héberge ce même fichier pour les tutoriels publics.
"""
from __future__ import annotations

import sys
from pathlib import Path
from urllib.request import urlretrieve

DATA_URL = "https://raw.githubusercontent.com/dpiparo/swanExamples/master/notebooks/MuRun2010B.csv"
REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUTPUT = REPO_ROOT / "data" / "MuRun2010B.csv"


def download(output_path: Path = DEFAULT_OUTPUT) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if output_path.exists():
        print(f"[download_data] {output_path} existe déjà, rien à faire.")
        return

    print(f"[download_data] téléchargement depuis {DATA_URL} ...")
    urlretrieve(DATA_URL, output_path)
    size_mb = output_path.stat().st_size / 1_000_000
    print(f"[download_data] terminé : {output_path} ({size_mb:.1f} Mo)")


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUTPUT
    download(out)
