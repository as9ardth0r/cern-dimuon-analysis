# cern-dimuon-analysis

### Redécouvrir le J/ψ, le ψ', l'Upsilon et le boson Z dans de vraies données CMS

Pas une simulation : 100 000 événements dimuon réels, enregistrés par le
détecteur CMS au LHC en 2010 (Run2010B), publiés en accès libre par le CERN
Open Data Portal. Reconstruction de la masse invariante, sélection en
charges opposées, et le spectre qui en sort montre les mêmes résonances que
les publications officielles CMS.

## Le résultat

![Spectre de masse dimuon](figures/dimuon_spectrum.png)

*Généré par une exécution réelle de `scripts/run_analysis.py` sur les
100 000 événements — pas une image d'exemple retouchée.*

| Résonance | Événements observés |
|---|---|
| J/ψ (3,10 GeV) | **10 802** |
| ψ' (3,69 GeV) | **1 109** |
| Υ(1S,2S,3S) (~9,5-10,5 GeV) | **5 926** |
| **Z (91,2 GeV)** | **547** |

Le boson Z — découvert en 1983 au CERN, une des pierres angulaires du
Modèle Standard — apparaît clairement dans 100 000 événements de collisions
publiques, retraités avec moins de 200 lignes de code Python.

## Ce qui est réel et vérifié (14 tests)

| Brique | Vérifié comment |
|---|---|
| **Formule de masse invariante** | Comparée à la colonne de référence du jeu de données sur les 100 000 événements : écart médian de 5,1×10⁻⁵ GeV. Testée unitairement contre **deux vrais événements CMS** (un J/ψ, un candidat Z) extraits du jeu de données — pas des valeurs synthétiques |
| **Anomalie de données identifiée** | Un événement avec un muon à 3384 GeV (physiquement absurde pour ce run) — probable mauvaise reconstruction de trajectoire, documentée plutôt que masquée, voir `docs/data-quality.md` |
| **Sélection en charges opposées** | Testée, réduit 100 000 événements à 63 946 |
| **Comptage par résonance** | Testé sur cas simples avant d'être appliqué aux vraies données |
| **Chargeur CSV** | Gère le format d'en-tête non standard (style ROOT TTree) du fichier réel, testé sur un extrait authentique |

## Ce qui n'est pas fait

- **Pas d'ajustement (fit) des pics** — les résonances sont comptées dans
  des fenêtres de masse fixes, pas ajustées par une gaussienne + fond pour
  extraire une masse et une largeur avec incertitude. Amélioration
  naturelle pour qui veut aller plus loin.
- **Aucune coupure de qualité additionnelle** au-delà de la charge opposée
  — l'anomalie documentée dans `docs/data-quality.md` n'est pas filtrée.
- **Un seul jeu de données** (Run2010B, ~100k événements) — les publications
  CMS officielles utilisent des luminosités bien plus grandes.

## Structure du dépôt

```
src/dimuon_analysis/
├── physics.py          # masse invariante, sélection charges opposées
├── resonances.py         # références PDG, comptage par fenêtre
└── data_loader.py          # lecture du CSV (format d'en-tête non standard)
scripts/
├── download_data.py         # récupère le vrai jeu de données (15 Mo, non versionné)
└── run_analysis.py            # analyse complète + génère le spectre
tests/
├── test_physics.py              # validé contre 2 vrais événements CMS
├── test_data_loader.py            # fixture avec de vraies lignes de données
└── test_resonances.py
data/README.md                     # provenance et licence des données (CC0)
docs/data-quality.md                 # validation de la formule, anomalies identifiées
figures/dimuon_spectrum.png            # le spectre réel généré
.github/workflows/build.yml              # CI : tests + régénère le spectre
```

## Installation et usage

```bash
pip install -e . -r requirements.txt
pytest tests/ -v                        # 14 tests, rapide (pas besoin des données)

python scripts/download_data.py         # télécharge les 100k événements réels (~15 Mo)
python scripts/run_analysis.py          # reproduit le spectre ci-dessus
```

## Licence

MIT pour le code — voir `LICENSE`. Données CC0 (CERN Open Data), voir
`data/README.md` pour la provenance complète et la citation.
