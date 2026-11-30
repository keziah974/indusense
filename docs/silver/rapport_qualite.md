# Rapport de qualité Silver

Exécution `65f9088e-4f3d-4a76-abf2-cdacb4ff23ed` du 2026-11-30 07:54 UTC, règles `v1`, lot Bronze `0a0174d9-02d1-44c7-91dc-8a52f99e2a7c`.

## Rapprochement Bronze → Silver

Chaque ligne Bronze a un seul statut : Bronze = retenue + copie + conflit + quarantaine.

| table | lot | Bronze | retenue | copie | conflit | quarantaine |
|---|---|---|---|---|---|---|
| machine | 0a0174d9-02d1-44c7-91dc-8a52f99e2a7c | 15 | 15 | 0 | 0 | 0 |
| maintenance | 0a0174d9-02d1-44c7-91dc-8a52f99e2a7c | 115 | 115 | 0 | 0 | 0 |
| releves_incidents | 0a0174d9-02d1-44c7-91dc-8a52f99e2a7c | 1245 | 1245 | 0 | 0 | 0 |
| telemetry | 0a0174d9-02d1-44c7-91dc-8a52f99e2a7c | 135626 | 132940 | 0 | 2686 | 0 |

## Valeurs absentes dans le Silver

Elles ne sont pas estimées (voir le journal).

| table | colonne | vides | % vides |
|---|---|---|---|
| telemetry | temperature_c | 871 | 0.66% |
| telemetry | pressure_bar | 970 | 0.73% |
| telemetry | rotation_mean_rpm | 939 | 0.71% |
| maintenance | related_incident_id | 90 | 78.26% |

## Drapeaux

| table | lignes retenues | lignes avec au moins un drapeau |
|---|---|---|
| machine | 15 | 0 |
| releves_incidents | 1245 | 701 |
| telemetry | 132940 | 40380 |
| maintenance | 115 | 0 |

Détail par drapeau : voir `journal_transformations.md`.

## Graphiques

![Cases vides par machine](graphiques/manquants_par_machine.png)

![Conflits par machine](graphiques/conflits_par_machine.png)

![Distribution par machine](graphiques/boites_par_machine.png)

![Série temporelle](graphiques/serie_MACH-03.png)

