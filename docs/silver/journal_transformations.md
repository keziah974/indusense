# Journal des transformations

Exécution `666b2ac7-c7b7-4cd9-bd7a-28b0d484fb1c` du 2026-11-30 08:41 UTC, règles `v1`, lot Bronze `90d8eedd-4404-47c4-bc86-16046c567c38`.

## machine

- Renommages : aucun
- Colonnes non reprises : `is_active` (aucune valeur dans la source), `created_at` (aucune valeur dans la source), `updated_at` (aucune valeur dans la source)
- Lignes Bronze : 15 → retenues : 15, copies : 0, remplacées : 0, conflits : 0, quarantaine : 0
- Versions multiples d'une même clé : aucune règle, toutes les versions sortent
- Imputation : aucune

Conversions :

| colonne Silver | colonne Bronze | type | converties | vides | invalides |
|---|---|---|---|---|---|
| machine_code | machine_code | code | 15 | 0 | 0 |
| commissioning_date | commissioning_date | date | 15 | 0 | 0 |
| max_daily_capacity | max_daily_capacity | int | 15 | 0 | 0 |
| max_hourly_capacity_pieces | max_hourly_capacity_pieces | int | 15 | 0 | 0 |
| model | model | code | 15 | 0 | 0 |
| production_line | production_line | code | 15 | 0 | 0 |
| location | location | code | 15 | 0 | 0 |
| criticality | criticality | code | 15 | 0 | 0 |

Drapeaux sur les lignes retenues :

aucun

## releves_incidents

- Renommages : `date + time` → `occurred_at`, `operator_name` → `operator_name_pseudo`, `machine_id` → `machine_code`, `operator_badge` → `operator_badge_pseudo`
- Colonnes non reprises : aucune
- Lignes Bronze : 1245 → retenues : 1245, copies : 0, remplacées : 0, conflits : 0, quarantaine : 0
- Versions multiples d'une même clé : aucune règle, toutes les versions sortent
- Imputation : aucune

Conversions :

| colonne Silver | colonne Bronze | type | converties | vides | invalides |
|---|---|---|---|---|---|
| incident_id | incident_id | code | 1245 | 0 | 0 |
| occurred_at | date + time | datetime | 1245 | 0 | 0 |
| operator_name_pseudo | operator_name | code | 1245 | 0 | 0 |
| machine_code | machine_id | code | 1245 | 0 | 0 |
| severity | severity | int | 1245 | 0 | 0 |
| operator_badge_pseudo | operator_badge | code | 1245 | 0 | 0 |
| comment | comment | text | 1245 | 0 | 0 |
| shift | shift | code | 1245 | 0 | 0 |
| type_surchauffe | type_surchauffe | bool | 1245 | 0 | 0 |
| type_baisse_pression | type_baisse_pression | bool | 1245 | 0 | 0 |
| type_vibration | type_vibration | bool | 1245 | 0 | 0 |
| type_bruit_mecanique | type_bruit_mecanique | bool | 1245 | 0 | 0 |
| type_surconsommation | type_surconsommation | bool | 1245 | 0 | 0 |
| type_blocage_mecanique | type_blocage_mecanique | bool | 1245 | 0 | 0 |
| type_alarme_capteur | type_alarme_capteur | bool | 1245 | 0 | 0 |
| type_arret_urgence | type_arret_urgence | bool | 1245 | 0 | 0 |
| type_defaut_qualite | type_defaut_qualite | bool | 1245 | 0 | 0 |

Drapeaux sur les lignes retenues :

| drapeau | lignes |
|---|---|
| plusieurs_types | 15 |
| badge_partage | 698 |
| incident_simultane | 6 |

## telemetry

- Renommages : `machine_id` → `machine_code`, `timestamp` → `measured_at`
- Colonnes non reprises : aucune
- Lignes Bronze : 135626 → retenues : 134280, copies : 0, remplacées : 1346, conflits : 0, quarantaine : 0
- Versions multiples d'une même clé : garder la dernière version reçue (ordre du fichier source)
- Imputation : aucune

Conversions :

| colonne Silver | colonne Bronze | type | converties | vides | invalides |
|---|---|---|---|---|---|
| machine_code | machine_id | code | 135626 | 0 | 0 |
| measured_at | timestamp | datetime | 135626 | 0 | 0 |
| temperature_c | temperature_c | float | 134732 | 894 | 0 |
| pressure_bar | pressure_bar | float | 134631 | 995 | 0 |
| voltage_mean_v | voltage_mean_v | float | 135626 | 0 | 0 |
| rotation_mean_rpm | rotation_mean_rpm | float | 134668 | 958 | 0 |
| pieces_produced | pieces_produced | int | 135626 | 0 | 0 |

Drapeaux sur les lignes retenues :

| drapeau | lignes |
|---|---|
| temperature_c_manquant | 883 |
| pressure_bar_manquant | 982 |
| rotation_mean_rpm_manquant | 949 |
| version_la_plus_recente | 1340 |
| temperature_c_borne | 26 |
| temperature_c_atypique | 143 |
| pressure_bar_borne | 32 |
| pressure_bar_atypique | 1116 |
| voltage_mean_v_borne | 12 |
| voltage_mean_v_atypique | 595 |
| rotation_mean_rpm_borne | 119 |
| rotation_mean_rpm_atypique | 731 |
| pieces_sup_capacite | 36784 |

## maintenance

- Renommages : aucun
- Colonnes non reprises : `created_at` (aucune valeur dans la source), `updated_at` (aucune valeur dans la source)
- Lignes Bronze : 115 → retenues : 115, copies : 0, remplacées : 0, conflits : 0, quarantaine : 0
- Versions multiples d'une même clé : aucune règle, toutes les versions sortent
- Imputation : aucune

Conversions :

| colonne Silver | colonne Bronze | type | converties | vides | invalides |
|---|---|---|---|---|---|
| maintenance_id | maintenance_id | int | 115 | 0 | 0 |
| machine_code | machine_code | code | 115 | 0 | 0 |
| maintenance_at | maintenance_at | datetime_utc | 115 | 0 | 0 |
| maintenance_type | maintenance_type | code | 115 | 0 | 0 |
| action_type | action_type | code | 115 | 0 | 0 |
| component | component | text | 115 | 0 | 0 |
| description | description | text | 115 | 0 | 0 |
| related_incident_id | related_incident_id | code | 25 | 90 | 0 |
| duration_hours | duration_hours | float | 115 | 0 | 0 |

Drapeaux sur les lignes retenues :

aucun

