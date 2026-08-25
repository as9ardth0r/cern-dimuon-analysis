"""Cinématique relativiste : masse invariante d'un système à deux
corps à partir de leurs quadri-impulsions (E, px, py, pz). Formule
standard de relativité restreinte — E² = p²c² + m²c⁴ appliqué au
système combiné, en unités naturelles (c=1, GeV) comme c'est l'usage
en physique des particules.
"""
from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass
class FourMomentum:
    E: float
    px: float
    py: float
    pz: float


def invariant_mass(p1: FourMomentum, p2: FourMomentum) -> float:
    """Masse invariante du système {p1, p2} : M² = (E1+E2)² - |p1+p2|².
    Retourne NaN si M² < 0 (peut arriver sur des événements mal
    reconstruits dans de vraies données — voir tests/, où ce cas est
    rencontré sur de vrais événements CMS plutôt que supposé en théorie)."""
    E = p1.E + p2.E
    px = p1.px + p2.px
    py = p1.py + p2.py
    pz = p1.pz + p2.pz
    m2 = E * E - (px * px + py * py + pz * pz)
    if m2 < 0:
        return float("nan")
    return math.sqrt(m2)


def is_opposite_charge(q1: int, q2: int) -> bool:
    """Sélection standard pour un vrai dimuon issu d'une résonance :
    charges opposées. Les paires de même signe sont dominées par le
    bruit combinatoire (deux muons indépendants mal appariés), pas par
    une vraie désintégration."""
    return q1 * q2 == -1
