# Portrait du Bronze

Produit le 2026-11-30 07:54 UTC (exécution `65f9088e-4f3d-4a76-abf2-cdacb4ff23ed`), avant toute transformation.

## machine

- Fichier source : `machine.sql.txt`
- Lots (`_batch_id`) : `0a0174d9-02d1-44c7-91dc-8a52f99e2a7c` (15 lignes)
- Lignes : 15
- Hash répétés (copies exactes) : 0

| Colonne | Type inféré | Exemple brut | Cases vides | % vides |
|---|---|---|---|---|
| `machine_code` | IDENTITY | `MACH-01` | 0 | 0.00% |
| `commissioning_date` | DATE | `2021-05-12` | 0 | 0.00% |
| `max_daily_capacity` | INTEGER | `770` | 0 | 0.00% |
| `max_hourly_capacity_pieces` | INTEGER | `48` | 0 | 0.00% |
| `model` | TEXT | `InduPress-X2` | 0 | 0.00% |
| `production_line` | TEXT | `Ligne-A` | 0 | 0.00% |
| `location` | TEXT | `Atelier-2` | 0 | 0.00% |
| `criticality` | TEXT | `MEDIUM` | 0 | 0.00% |
| `is_active` | BOOLEAN | `` | 15 | 100.00% |
| `created_at` | DATETIME | `` | 15 | 100.00% |
| `updated_at` | DATETIME | `` | 15 | 100.00% |

## releves_incidents

- Fichier source : `releves_incidents.csv`
- Lots (`_batch_id`) : `0a0174d9-02d1-44c7-91dc-8a52f99e2a7c` (1245 lignes)
- Lignes : 1245
- Hash répétés (copies exactes) : 0

| Colonne | Type inféré | Exemple brut | Cases vides | % vides |
|---|---|---|---|---|
| `incident_id` | IDENTITY | `INC-000001` | 0 | 0.00% |
| `date` | DATE | `2025-06-01` | 0 | 0.00% |
| `time` | TIME | `05:42` | 0 | 0.00% |
| `operator_name` | TEXT | `6dcb3237bfceaad732674543060c6b` | 0 | 0.00% |
| `machine_id` | IDENTITY | `MACH-06` | 0 | 0.00% |
| `severity` | INTEGER | `4` | 0 | 0.00% |
| `operator_badge` | TEXT | `8faffef81eb265b0dfb12a0e24965b` | 0 | 0.00% |
| `comment` | TEXT | `chauffe anormale` | 0 | 0.00% |
| `shift` | TEXT | `nuit` | 0 | 0.00% |
| `type_surchauffe` | BOOLEAN | `1` | 0 | 0.00% |
| `type_baisse_pression` | BOOLEAN | `0` | 0 | 0.00% |
| `type_vibration` | BOOLEAN | `0` | 0 | 0.00% |
| `type_bruit_mecanique` | BOOLEAN | `0` | 0 | 0.00% |
| `type_surconsommation` | BOOLEAN | `0` | 0 | 0.00% |
| `type_blocage_mecanique` | BOOLEAN | `0` | 0 | 0.00% |
| `type_alarme_capteur` | BOOLEAN | `0` | 0 | 0.00% |
| `type_arret_urgence` | BOOLEAN | `0` | 0 | 0.00% |
| `type_defaut_qualite` | BOOLEAN | `0` | 0 | 0.00% |

## telemetry

- Fichier source : `telemetry.csv`
- Lots (`_batch_id`) : `0a0174d9-02d1-44c7-91dc-8a52f99e2a7c` (135626 lignes)
- Lignes : 135626
- Hash répétés (copies exactes) : 0

| Colonne | Type inféré | Exemple brut | Cases vides | % vides |
|---|---|---|---|---|
| `machine_id` | IDENTITY | `MACH-01` | 0 | 0.00% |
| `timestamp` | DATETIME | `2025-06-01 00:00:00` | 0 | 0.00% |
| `temperature_c` | FLOAT | `46.348` | 894 | 0.66% |
| `pressure_bar` | FLOAT | `198.203` | 995 | 0.73% |
| `voltage_mean_v` | FLOAT | `227.568` | 0 | 0.00% |
| `rotation_mean_rpm` | FLOAT | `1541.787` | 958 | 0.71% |
| `pieces_produced` | INTEGER | `4` | 0 | 0.00% |

## maintenance

- Fichier source : `machine.sql.txt`
- Lots (`_batch_id`) : `0a0174d9-02d1-44c7-91dc-8a52f99e2a7c` (115 lignes)
- Lignes : 115
- Hash répétés (copies exactes) : 0

| Colonne | Type inféré | Exemple brut | Cases vides | % vides |
|---|---|---|---|---|
| `maintenance_id` | IDENTITY | `1` | 0 | 0.00% |
| `machine_code` | IDENTITY | `MACH-01` | 0 | 0.00% |
| `maintenance_at` | DATETIME | `2025-06-15 10:00:00+00` | 0 | 0.00% |
| `maintenance_type` | TEXT | `proactive` | 0 | 0.00% |
| `action_type` | TEXT | `changement_programme` | 0 | 0.00% |
| `component` | TEXT | `capteur température` | 0 | 0.00% |
| `description` | TEXT | `Remplacement programmé capteur` | 0 | 0.00% |
| `related_incident_id` | IDENTITY | `INC-000037` | 90 | 78.26% |
| `duration_hours` | FLOAT | `2.24` | 0 | 0.00% |
| `created_at` | DATETIME | `` | 115 | 100.00% |
| `updated_at` | DATETIME | `` | 115 | 100.00% |

## Télémétrie : cases vides par machine

| machine_id | temperature_c | pressure_bar | voltage_mean_v | rotation_mean_rpm | pieces_produced |
|---|---|---|---|---|---|
| MACH-01 | 44 | 66 | 0 | 77 | 0 |
| MACH-02 | 75 | 43 | 0 | 53 | 0 |
| MACH-03 | 55 | 52 | 0 | 80 | 0 |
| MACH-04 | 49 | 53 | 0 | 105 | 0 |
| MACH-05 | 62 | 56 | 0 | 54 | 0 |
| MACH-06 | 43 | 72 | 0 | 71 | 0 |
| MACH-07 | 51 | 92 | 0 | 63 | 0 |
| MACH-08 | 76 | 29 | 0 | 69 | 0 |
| MACH-09 | 65 | 114 | 0 | 39 | 0 |
| MACH-10 | 25 | 85 | 0 | 99 | 0 |
| MACH-11 | 110 | 56 | 0 | 39 | 0 |
| MACH-12 | 58 | 58 | 0 | 34 | 0 |
| MACH-13 | 61 | 109 | 0 | 37 | 0 |
| MACH-14 | 57 | 53 | 0 | 53 | 0 |
| MACH-15 | 63 | 57 | 0 | 85 | 0 |

![Cases vides par machine](graphiques/manquants_par_machine.png)

## Télémétrie : clés (machine, heure) en double

- Couples (machine, heure) présents plusieurs fois : 1340
- Lignes concernées : 2686
- Répartition : 1334 couples × 2 lignes, 6 couples × 3 lignes
