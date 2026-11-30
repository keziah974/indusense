# Dictionnaire Silver

Exécution `483d7eeb-863f-463e-86a6-3aed99261055` du 2026-11-30 09:18 UTC, règles `v1`, lot Bronze `5df6887d-8895-44a4-8121-5c0506367a60`.

## silver.machine

Clé : `machine_code`

| colonne | colonne Bronze | type | unité | description | case vide |
|---|---|---|---|---|---|
| `machine_code` | `machine_code` | code |  | Code de la machine | drapeau `_manquant` |
| `commissioning_date` | `commissioning_date` | date |  | Date de mise en service | drapeau `_manquant` |
| `max_daily_capacity` | `max_daily_capacity` | int | pièces/jour | Capacité maximale par jour | drapeau `_manquant` |
| `max_hourly_capacity_pieces` | `max_hourly_capacity_pieces` | int | pièces/heure | Capacité maximale par heure | drapeau `_manquant` |
| `model` | `model` | code |  | Modèle de la machine | drapeau `_manquant` |
| `production_line` | `production_line` | code |  | Ligne de production | drapeau `_manquant` |
| `location` | `location` | code |  | Atelier | drapeau `_manquant` |
| `criticality` | `criticality` | code |  | Criticité : LOW, MEDIUM, HIGH | drapeau `_manquant` |

## silver.releves_incidents

Clé : `incident_id`

| colonne | colonne Bronze | type | unité | description | case vide |
|---|---|---|---|---|---|
| `incident_id` | `incident_id` | code |  | Identifiant de l'incident | drapeau `_manquant` |
| `occurred_at` | `date` + `time` | datetime |  | Date et heure de l'incident (source sans fuseau) | drapeau `_manquant` |
| `operator_name_pseudo` | `operator_name` | code |  | Nom de l'opérateur, pseudonymisé au Bronze (sha256 + sel) | drapeau `_manquant` |
| `machine_code` | `machine_id` | code |  | Code de la machine | drapeau `_manquant` |
| `severity` | `severity` | int |  | Gravité de l'incident | drapeau `_manquant` |
| `operator_badge_pseudo` | `operator_badge` | code |  | Badge de l'opérateur, pseudonymisé au Bronze (sha256 + sel) | drapeau `_manquant` |
| `comment` | `comment` | text |  | Commentaire libre | drapeau `_manquant` |
| `shift` | `shift` | code |  | Équipe : matin, apres-midi, nuit | drapeau `_manquant` |
| `type_surchauffe` | `type_surchauffe` | bool |  | Incident de type « surchauffe » | drapeau `_manquant` |
| `type_baisse_pression` | `type_baisse_pression` | bool |  | Incident de type « baisse pression » | drapeau `_manquant` |
| `type_vibration` | `type_vibration` | bool |  | Incident de type « vibration » | drapeau `_manquant` |
| `type_bruit_mecanique` | `type_bruit_mecanique` | bool |  | Incident de type « bruit mecanique » | drapeau `_manquant` |
| `type_surconsommation` | `type_surconsommation` | bool |  | Incident de type « surconsommation » | drapeau `_manquant` |
| `type_blocage_mecanique` | `type_blocage_mecanique` | bool |  | Incident de type « blocage mecanique » | drapeau `_manquant` |
| `type_alarme_capteur` | `type_alarme_capteur` | bool |  | Incident de type « alarme capteur » | drapeau `_manquant` |
| `type_arret_urgence` | `type_arret_urgence` | bool |  | Incident de type « arret urgence » | drapeau `_manquant` |
| `type_defaut_qualite` | `type_defaut_qualite` | bool |  | Incident de type « defaut qualite » | drapeau `_manquant` |

## silver.telemetry

Clé : `machine_code` + `measured_at`

| colonne | colonne Bronze | type | unité | description | case vide |
|---|---|---|---|---|---|
| `machine_code` | `machine_id` | code |  | Code de la machine | drapeau `_manquant` |
| `measured_at` | `timestamp` | datetime |  | Heure de la mesure (source sans fuseau) | drapeau `_manquant` |
| `temperature_c` | `temperature_c` | float | °C | Température | drapeau `_manquant` |
| `pressure_bar` | `pressure_bar` | float | bar | Pression | drapeau `_manquant` |
| `voltage_mean_v` | `voltage_mean_v` | float | V | Tension moyenne sur l'heure | drapeau `_manquant` |
| `rotation_mean_rpm` | `rotation_mean_rpm` | float | tr/min | Vitesse de rotation moyenne sur l'heure | drapeau `_manquant` |
| `pieces_produced` | `pieces_produced` | int | pièces | Pièces produites sur l'heure | drapeau `_manquant` |

## silver.maintenance

Clé : `maintenance_id`

| colonne | colonne Bronze | type | unité | description | case vide |
|---|---|---|---|---|---|
| `maintenance_id` | `maintenance_id` | int |  | Identifiant de l'intervention | drapeau `_manquant` |
| `machine_code` | `machine_code` | code |  | Code de la machine | drapeau `_manquant` |
| `maintenance_at` | `maintenance_at` | datetime_utc |  | Date et heure de l'intervention (UTC dans la source) | drapeau `_manquant` |
| `maintenance_type` | `maintenance_type` | code |  | Type : proactive, reactive | drapeau `_manquant` |
| `action_type` | `action_type` | code |  | Action réalisée | drapeau `_manquant` |
| `component` | `component` | text |  | Composant concerné | drapeau `_manquant` |
| `description` | `description` | text |  | Description de l'intervention | drapeau `_manquant` |
| `related_incident_id` | `related_incident_id` | code |  | Incident à l'origine de l'intervention (vide : aucun) | normale |
| `duration_hours` | `duration_hours` | float | h | Durée de l'intervention | drapeau `_manquant` |

## Colonnes techniques (toutes les tables)

- `bronze_hash` : hash de la ligne Bronze d'origine (lien vers `bronze.raw_*`)
- `bronze_batch_id` : lot Bronze d'origine
- `quality_flags` : drapeaux de qualité, séparés par `;` (vide : aucun)
- `_run_id` : exécution du Silver qui a produit la ligne

## Drapeaux

Un drapeau qui commence par `_` est précédé du nom de la colonne (ex. `temperature_c_manquant`).

| drapeau | table(s) | règle |
|---|---|---|
| `_manquant` | machine, releves_incidents, telemetry, maintenance | case vide dans la source |
| `_invalide` | machine, releves_incidents, telemetry, maintenance | texte non convertible dans le type du contrat |
| `_borne` | telemetry | valeur égale au min ou au max observé de la colonne, présente au moins 2 fois |
| `_atypique` | telemetry | écart à la médiane de la machine > 3.5 MAD |
| `pieces_sup_capacite` | telemetry | pièces produites > max_hourly_capacity_pieces de la machine |
| `machine_inconnue` | releves_incidents, telemetry, maintenance | machine_code absent du référentiel machine |
| `plusieurs_types` | releves_incidents | incident avec plusieurs types |
| `aucun_type` | releves_incidents | incident sans type |
| `badge_partage` | releves_incidents | badge associé à plusieurs noms d'opérateur |
| `incident_simultane` | releves_incidents | incident sur la même machine et à la même minute qu'un autre |
| `version_la_plus_recente` | telemetry | ligne gardée parmi plusieurs versions de la même clé (règle métier : la dernière reçue) |
| `incident_lie_inconnu` | maintenance | related_incident_id absent des incidents |
