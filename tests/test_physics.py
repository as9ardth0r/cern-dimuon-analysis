import math

import pytest

from dimuon_analysis.physics import FourMomentum, invariant_mass, is_opposite_charge

# Événements réels extraits du jeu de données CMS Run2010B (McCauley, T.
# (2014), CERN Open Data Portal, DOI: 10.7483/OPENDATA.CMS.CB8H.MFFA) —
# valeurs de masse invariante (colonne M) fournies par le jeu de données
# lui-même, utilisées ici comme référence pour vérifier ce module, pas
# des valeurs synthétiques inventées.

REAL_JPSI_EVENT = {
    "run": 146436, "event": 90862225,
    "p1": FourMomentum(E=12.9435, px=5.12579, py=-3.98369, pz=-11.1973),
    "p2": FourMomentum(E=11.8636, px=4.78984, py=-6.26222, pz=-8.86434),
    "q1": -1, "q2": 1,
    "reference_mass_gev": 3.10256,
}

REAL_Z_CANDIDATE_EVENT = {
    "run": 146436, "event": 91602896,
    "p1": FourMomentum(E=42.2877, px=17.6286, py=37.9225, pz=6.27366),
    "p2": FourMomentum(E=43.2511, px=-18.0261, py=-38.7869, pz=-6.42546),
    "q1": 1, "q2": -1,
    "reference_mass_gev": 85.5334,
}


def test_invariant_mass_matches_real_jpsi_event():
    m = invariant_mass(REAL_JPSI_EVENT["p1"], REAL_JPSI_EVENT["p2"])
    assert m == pytest.approx(REAL_JPSI_EVENT["reference_mass_gev"], abs=1e-3)


def test_invariant_mass_matches_real_z_candidate_event():
    m = invariant_mass(REAL_Z_CANDIDATE_EVENT["p1"], REAL_Z_CANDIDATE_EVENT["p2"])
    assert m == pytest.approx(REAL_Z_CANDIDATE_EVENT["reference_mass_gev"], abs=1e-3)


def test_jpsi_event_mass_is_near_pdg_value():
    """Au-delà de la simple cohérence numérique : la masse calculée pour
    cet événement réel doit être proche de la masse PDG du J/ψ
    (3,097 GeV) — c'est ce qui permettra de reconnaître un vrai J/ψ dans
    le spectre complet."""
    m = invariant_mass(REAL_JPSI_EVENT["p1"], REAL_JPSI_EVENT["p2"])
    assert abs(m - 3.097) < 0.05


def test_is_opposite_charge():
    assert is_opposite_charge(1, -1)
    assert is_opposite_charge(-1, 1)
    assert not is_opposite_charge(1, 1)
    assert not is_opposite_charge(-1, -1)


def test_real_events_are_opposite_charge():
    assert is_opposite_charge(REAL_JPSI_EVENT["q1"], REAL_JPSI_EVENT["q2"])
    assert is_opposite_charge(REAL_Z_CANDIDATE_EVENT["q1"], REAL_Z_CANDIDATE_EVENT["q2"])


def test_invariant_mass_returns_nan_for_unphysical_input():
    """Certains événements réels mal reconstruits donnent M² < 0 (bruit
    de détecteur, pas une exception à l'usage — rencontré sur de vraies
    données pendant le développement, voir docs/data-quality.md)."""
    p1 = FourMomentum(E=1.0, px=100.0, py=0.0, pz=0.0)  # non physique : E << |p|
    p2 = FourMomentum(E=1.0, px=0.0, py=0.0, pz=0.0)
    m = invariant_mass(p1, p2)
    assert math.isnan(m)


def test_invariant_mass_symmetric_in_particle_order():
    m_12 = invariant_mass(REAL_JPSI_EVENT["p1"], REAL_JPSI_EVENT["p2"])
    m_21 = invariant_mass(REAL_JPSI_EVENT["p2"], REAL_JPSI_EVENT["p1"])
    assert m_12 == pytest.approx(m_21)
