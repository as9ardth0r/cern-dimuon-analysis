from dimuon_analysis.resonances import KNOWN_RESONANCES, count_in_window, yields_by_resonance


def test_count_in_window():
    masses = [1.0, 2.0, 3.1, 3.2, 5.0]
    assert count_in_window(masses, (3.0, 3.3)) == 2
    assert count_in_window(masses, (10.0, 20.0)) == 0


def test_yields_by_resonance_returns_all_known_resonances():
    result = yields_by_resonance([3.1, 91.2])
    assert set(result.keys()) == {r.name for r in KNOWN_RESONANCES}


def test_yields_by_resonance_counts_correctly():
    masses = [3.097, 3.1, 3.15, 91.2, 91.0, 0.1]
    result = yields_by_resonance(masses)
    assert result["J/ψ"] == 3
    assert result["Z"] == 2
