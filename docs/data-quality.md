# Qualité des données et validation

## Validation de la formule de masse invariante

Le fichier de données fournit déjà une colonne `M` (masse invariante),
calculée par les auteurs originaux du jeu de données. Avant de construire
quoi que ce soit dessus, `physics.invariant_mass()` a été comparé à cette
colonne de référence sur les 100 000 événements :

| Statistique | Écart |Ma calculée − M fournie| (GeV) |
|---|---|
| Médiane | 5,1×10⁻⁵ |
| 99ᵉ percentile | 1,7×10⁻³ |
| 99,9ᵉ percentile | 1,4×10⁻² |
| Maximum | 2,29 |

La formule est donc correcte pour l'écrasante majorité des événements
(accord à la précision flottante près). Les 10 événements avec un écart
>0,1 GeV ne sont pas des bugs — ce sont des muons mal reconstruits dans les
vraies données (voir ci-dessous), où le calcul de masse devient
numériquement instable par construction (différence de deux grands nombres
proches).

## Anomalie identifiée : muon à énergie aberrante

L'événement Run 146514 / Event 147609488 a un muon avec **E1 = 3384 GeV** —
physiquement absurde pour un run LHC 2010 (énergie de faisceau bien
inférieure à ça par particule). C'est presque certainement une trace mal
reconstruite (traceur qui confond un muon de basse énergie avec une
trajectoire à très haute impulsion, un artefact connu de la reconstruction
de trajectoires courbes dans un champ magnétique). Ce n'est pas filtré dans
ce dépôt — signalé ici plutôt que masqué, pour qu'un usage plus poussé du
jeu de données sache que ce genre d'événement existe et doit être traité
(coupures de qualité additionnelles, non implémentées ici).

## Pourquoi certaines résonances attendues sont absentes

Le spectre publié par CMS pour ce type d'analyse couvre typiquement de
~0,5 GeV (méson η) jusqu'au Z. Dans ce jeu de données précis, la masse
minimale observée est **~2,0 GeV** — aucun événement en dessous. Ce n'est
pas un bug de ce dépôt : le jeu de données `MuRun2010B.csv` a manifestement
déjà une coupure de masse minimale appliquée en amont (probablement liée à
la sélection/skim utilisée pour produire ce fichier dérivé). Résultat : les
résonances η, ρ/ω et φ (toutes sous 2 GeV) ne peuvent pas apparaître ici,
quelle que soit la qualité de l'analyse — voir `README.md` pour ce qui est
réellement observé.

## Rendements réels observés (100 000 événements, coupure charges opposées)

| Résonance | Fenêtre de recherche | Événements observés |
|---|---|---|
| η | 0,4-0,7 GeV | 0 (hors plage du jeu de données) |
| ρ/ω | 0,6-0,9 GeV | 0 (hors plage du jeu de données) |
| φ | 0,95-1,1 GeV | 0 (hors plage du jeu de données) |
| J/ψ | 2,9-3,3 GeV | **10 802** |
| ψ' | 3,6-3,8 GeV | **1 109** |
| Υ(1S,2S,3S) | 9,2-10,6 GeV | **5 926** |
| Z | 70-110 GeV | **547** |

Ces chiffres proviennent d'une exécution réelle de `scripts/run_analysis.py`
sur le jeu de données réel — pas une estimation.
