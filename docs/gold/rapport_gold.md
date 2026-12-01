# Rapport Gold

Exécution du 2026-12-01 08:16 UTC, règles `v1`, Silver `483d7eeb-863f-463e-86a6-3aed99261055`, Parquet md5 `f47e2da7b137eea19319f1aca48f7b3e`.

## Du Silver au Gold

- Mesures Silver : 134280 (une par machine et par heure)
- Lignes retirées : 1425

| motif | lignes | raison |
|---|---|---|
| frontiere_split | 720 | fenêtre de la cible à cheval sur l'ensemble suivant |
| label_non_mur | 360 | fenêtre de la cible au-delà de la fin des données |
| historique_insuffisant | 345 | fenêtre de 24 h incomplète (début de série de chaque machine) |

- Lignes du Gold : 132855, variables : 56

## Ensembles

Découpage chronologique selon `predicted_at`.

| split | début | fin | lignes | label_1 | part_de_1 | part_des_lignes |
|---|---|---|---|---|---|---|
| train | 2025-06-02 | 2026-01-30 23:00:00 | 87480 | 14508 | 16.6% | 66% |
| validation | 2026-02-01 | 2026-03-30 23:00:00 | 20880 | 3319 | 15.9% | 16% |
| test | 2026-04-01 | 2026-06-08 00:00:00 | 24495 | 4535 | 18.5% | 18% |

Les classes sont déséquilibrées (environ 1 ligne sur 6 à 1) : à prendre en compte au moment du modèle (métrique adaptée, pondération sur l'entraînement), pas dans le Gold.

## Variables très corrélées (entraînement, corrélation absolue > 0,95)

Information redondante : à surveiller pour un modèle linéaire, sans effet pour un modèle à base d'arbres.

| variable 1 | variable 2 | corrélation |
|---|---|---|
| voltage_mean_v_mean_24h | voltage_mean_v_min_24h | 0.962 |

## Variables les plus liées à la cible (entraînement, corrélation absolue)

| variable | corrélation absolue avec label |
|---|---|
| incidents_24h | 0.437 |
| incidents_7d | 0.185 |
| temperature_c_max_24h | 0.161 |
| temperature_c_mean_24h | 0.16 |
| temperature_c_min_24h | 0.141 |
| voltage_mean_v_max_24h | 0.128 |
| voltage_mean_v | 0.127 |
| machine_age_days | 0.126 |
| voltage_mean_v_mean_6h | 0.121 |
| voltage_mean_v_mean_24h | 0.115 |

Une corrélation linéaire faible n'exclut pas une variable utile : elle peut agir avec d'autres ou de façon non linéaire.

## Versionnement

Empreinte MD5 du Parquet : `f47e2da7b137eea19319f1aca48f7b3e` (identique à celle de `data/gold/gold.parquet.dvc` après `dvc add`).
La version est nommée par un tag Git (`gold-v1`…) ; voir le README pour revenir à une version.
