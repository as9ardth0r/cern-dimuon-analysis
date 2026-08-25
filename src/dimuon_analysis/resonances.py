"""Masses de résonances connues (Particle Data Group) utilisées comme
référence pour comparer le spectre mesuré — pas des valeurs mesurées
par ce dépôt, des valeurs de référence externes établies.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Resonance:
    name: str
    pdg_mass_gev: float
    search_window_gev: tuple[float, float]


KNOWN_RESONANCES = [
    Resonance("η (eta meson)", 0.548, (0.4, 0.7)),
    Resonance("ρ/ω", 0.775, (0.6, 0.9)),
    Resonance("φ (phi)", 1.019, (0.95, 1.1)),
    Resonance("J/ψ", 3.097, (2.9, 3.3)),
    Resonance("ψ'", 3.686, (3.6, 3.8)),
    Resonance("Υ(1S,2S,3S)", 9.8, (9.2, 10.6)),
    Resonance("Z", 91.19, (70.0, 110.0)),
]


def count_in_window(masses: list[float], window: tuple[float, float]) -> int:
    lo, hi = window
    return sum(1 for m in masses if lo <= m <= hi)


def yields_by_resonance(masses: list[float]) -> dict[str, int]:
    """Compte les événements dans la fenêtre de chaque résonance connue.
    Un résultat à 0 est légitime (ex. une résonance sous la coupure de
    masse minimale du jeu de données) — pas une erreur en soi, voir
    README pour ce qui a vraiment été observé dans ce jeu de données
    précis."""
    return {r.name: count_in_window(masses, r.search_window_gev) for r in KNOWN_RESONANCES}
