"""Chargement du fichier de données dimuon (format CSV avec en-tête au
style ROOT TTree : "NomChamp/Type" séparés par ':', pas un CSV standard
— voir data/README.md pour la provenance du fichier).
"""
from __future__ import annotations

from pathlib import Path

from .physics import FourMomentum


def parse_header(header_line: str) -> list[str]:
    """L'en-tête ROOT TTree encode nom ET type ("E1/D" = champ E1, type
    double) séparés par ':' plutôt que ',' — différent du reste du
    fichier (données séparées par virgules). Cette fonction ne garde
    que les noms de champs."""
    return [token.split("/")[0] for token in header_line.strip().split(":")]


def load_events(csv_path: Path):
    """Générateur : lit le fichier ligne par ligne (100k lignes, pas de
    raison de tout charger en mémoire d'un coup) et retourne
    (FourMomentum muon 1, FourMomentum muon 2, charge 1, charge 2) par
    événement."""
    with open(csv_path) as f:
        columns = parse_header(f.readline())
        idx = {name: i for i, name in enumerate(columns)}

        for line in f:
            vals = line.strip().split(",")
            if len(vals) != len(columns):
                continue  # ligne corrompue/tronquée — ignorée plutôt que fatale

            p1 = FourMomentum(
                E=float(vals[idx["E1"]]), px=float(vals[idx["px1"]]),
                py=float(vals[idx["py1"]]), pz=float(vals[idx["pz1"]]),
            )
            p2 = FourMomentum(
                E=float(vals[idx["E2"]]), px=float(vals[idx["px2"]]),
                py=float(vals[idx["py2"]]), pz=float(vals[idx["pz2"]]),
            )
            q1 = int(vals[idx["Q1"]])
            q2 = int(vals[idx["Q2"]])
            yield p1, p2, q1, q2
