from pathlib import Path

import pytest

from dimuon_analysis.data_loader import load_events, parse_header
from dimuon_analysis.physics import invariant_mass

FIXTURE_PATH = Path(__file__).parent / "fixtures" / "sample_events.csv"


def test_parse_header_strips_root_type_annotations():
    header = "Run/I:Event/L:E1/D:px1/D"
    assert parse_header(header) == ["Run", "Event", "E1", "px1"]


def test_load_events_reads_real_fixture():
    events = list(load_events(FIXTURE_PATH))
    assert len(events) == 2


def test_loaded_events_reproduce_reference_masses():
    """Vérifie que le chargeur, combiné au calcul de masse invariante,
    reproduit bien les masses de référence des deux événements réels du
    fixture (J/ψ et candidat Z) — test d'intégration bout en bout du
    pipeline de lecture, pas juste du parsing isolé."""
    events = list(load_events(FIXTURE_PATH))
    masses = [invariant_mass(p1, p2) for p1, p2, q1, q2 in events]

    assert masses[0] == pytest.approx(3.10256, abs=1e-3)
    assert masses[1] == pytest.approx(85.5334, abs=1e-3)


def test_loaded_events_have_expected_charges():
    events = list(load_events(FIXTURE_PATH))
    _, _, q1_a, q2_a = events[0]
    assert (q1_a, q2_a) == (-1, 1)
