# Rapport de qualité Silver

Exécution `666b2ac7-c7b7-4cd9-bd7a-28b0d484fb1c` du 2026-11-30 08:41 UTC, règles `v1`, lot Bronze `90d8eedd-4404-47c4-bc86-16046c567c38`.

## Rapprochement Bronze → Silver

Chaque ligne Bronze a un seul statut : Bronze = retenue + copie + remplacee + conflit + quarantaine.

| table | lot | Bronze | retenue | copie | remplacee | conflit | quarantaine |
|---|---|---|---|---|---|---|---|
| machine | 90d8eedd-4404-47c4-bc86-16046c567c38 | 15 | 15 | 0 | 0 | 0 | 0 |
| maintenance | 90d8eedd-4404-47c4-bc86-16046c567c38 | 115 | 115 | 0 | 0 | 0 | 0 |
| releves_incidents | 90d8eedd-4404-47c4-bc86-16046c567c38 | 1245 | 1245 | 0 | 0 | 0 | 0 |
| telemetry | 90d8eedd-4404-47c4-bc86-16046c567c38 | 135626 | 134280 | 0 | 1346 | 0 | 0 |

## Valeurs absentes dans le Silver

Elles ne sont pas estimées (voir le journal).

| table | colonne | vides | % vides |
|---|---|---|---|
| telemetry | temperature_c | 883 | 0.66% |
| telemetry | pressure_bar | 982 | 0.73% |
| telemetry | rotation_mean_rpm | 949 | 0.71% |
| maintenance | related_incident_id | 90 | 78.26% |

## Drapeaux

| table | lignes retenues | lignes avec au moins un drapeau |
|---|---|---|
| machine | 15 | 0 |
| releves_incidents | 1245 | 701 |
| telemetry | 134280 | 41718 |
| maintenance | 115 | 0 |

Détail par drapeau : voir `journal_transformations.md`.

## Graphiques

Les graphiques à jour sont dans **Grafana** (http://localhost:3000, tableau de bord « InduSense Silver »).

Images figées du premier passage (30/11/2026), non régénérées :

![Cases vides par machine](graphiques/manquants_par_machine.png)

![Conflits par machine](graphiques/conflits_par_machine.png)

![Distribution par machine](graphiques/boites_par_machine.png)

![Série temporelle MACH-03](graphiques/serie_MACH-03.png)

