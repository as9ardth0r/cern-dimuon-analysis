#!/usr/bin/env python3
"""Analyse complète : charge le jeu de données réel, calcule la masse
invariante de chaque paire dimuon opposée en charge, produit le spectre
et rapporte les résonances observées.

Usage :
    python scripts/run_analysis.py [--data data/MuRun2010B.csv]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from dimuon_analysis.data_loader import load_events  # noqa: E402
from dimuon_analysis.physics import invariant_mass, is_opposite_charge  # noqa: E402
from dimuon_analysis.resonances import yields_by_resonance  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent


def run(data_path: Path, figure_path: Path) -> None:
    import math

    n_total = 0
    n_opposite_charge = 0
    n_unphysical = 0
    masses: list[float] = []

    for p1, p2, q1, q2 in load_events(data_path):
        n_total += 1
        if not is_opposite_charge(q1, q2):
            continue
        n_opposite_charge += 1
        m = invariant_mass(p1, p2)
        if math.isnan(m):
            n_unphysical += 1
            continue
        masses.append(m)

    print(f"[run_analysis] {n_total} événements chargés")
    print(f"[run_analysis] {n_opposite_charge} à charges opposées")
    print(f"[run_analysis] {n_unphysical} événements non physiques (M² < 0) écartés")
    print(f"[run_analysis] {len(masses)} masses valides retenues")
    print()

    yields = yields_by_resonance(masses)
    print("Résonances observées :")
    for name, count in yields.items():
        print(f"  {name:20s} : {count:6d} événements")

    _plot_spectrum(masses, figure_path)
    print(f"\n[run_analysis] spectre sauvegardé -> {figure_path}")


def _plot_spectrum(masses: list[float], figure_path: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    figure_path.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(10, 6))
    bins = np.logspace(np.log10(min(masses)), np.log10(max(masses)), 300)
    ax.hist(masses, bins=bins, histtype="stepfilled", color="#3B82C4", alpha=0.85)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Masse invariante dimuon (GeV)")
    ax.set_ylabel("Événements / bin")
    ax.set_title("Spectre de masse dimuon — CMS Run2010B (données réelles)")

    from dimuon_analysis.resonances import KNOWN_RESONANCES
    for r in KNOWN_RESONANCES:
        if min(masses) <= r.pdg_mass_gev <= max(masses):
            ax.axvline(r.pdg_mass_gev, color="#E4572E", linestyle="--", alpha=0.4, linewidth=0.8)
            ax.text(r.pdg_mass_gev, ax.get_ylim()[1] * 0.7, r.name,
                    rotation=90, fontsize=8, color="#E4572E", ha="right")

    fig.tight_layout()
    fig.savefig(figure_path, dpi=150)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=REPO_ROOT / "data" / "MuRun2010B.csv")
    parser.add_argument("--figure", type=Path, default=REPO_ROOT / "figures" / "dimuon_spectrum.png")
    args = parser.parse_args()

    if not args.data.exists():
        print(f"[run_analysis] {args.data} introuvable — lancez d'abord scripts/download_data.py")
        raise SystemExit(1)

    run(args.data, args.figure)


if __name__ == "__main__":
    main()
