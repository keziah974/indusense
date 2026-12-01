# Dictionnaire Gold

Exécution du 2026-12-01 08:16 UTC, règles `v1`, Silver `483d7eeb-863f-463e-86a6-3aed99261055`, Parquet md5 `f47e2da7b137eea19319f1aca48f7b3e`.

Fichier : `data/gold/gold.parquet`, une ligne par machine et par heure. Clé : `machine_code` + `predicted_at`.

Valeurs dans leurs unités d'origine (pas de mise à l'échelle) : la moyenne et l'écart-type sur l'entraînement montrent les écarts d'échelle.

| colonne | type | rôle | description | moyenne train | écart-type train |
|---|---|---|---|---|---|
| `machine_code` | str | clé / découpage | identifiant de la machine (pas une variable du modèle) |  |  |
| `predicted_at` | datetime64[us] | clé / découpage | instant de prédiction : fin de l'heure mesurée |  |  |
| `temperature_c` | float64 | variable | valeur de l'heure (comblée par la dernière valeur connue si vide) | 49.1 | 5.17 |
| `pressure_bar` | float64 | variable | valeur de l'heure (comblée par la dernière valeur connue si vide) | 200 | 2.33 |
| `voltage_mean_v` | float64 | variable | valeur de l'heure (comblée par la dernière valeur connue si vide) | 228 | 2.31 |
| `rotation_mean_rpm` | float64 | variable | valeur de l'heure (comblée par la dernière valeur connue si vide) | 1.59e+03 | 45.5 |
| `temperature_c_was_missing` | int8 | variable | 1 si la valeur de l'heure a été comblée (dernière valeur connue) | 0.00665 | 0.0813 |
| `pressure_bar_was_missing` | int8 | variable | 1 si la valeur de l'heure a été comblée (dernière valeur connue) | 0.00657 | 0.0808 |
| `voltage_mean_v_was_missing` | int8 | variable | 1 si la valeur de l'heure a été comblée (dernière valeur connue) | 0 | 0 |
| `rotation_mean_rpm_was_missing` | int8 | variable | 1 si la valeur de l'heure a été comblée (dernière valeur connue) | 0.00736 | 0.0855 |
| `temperature_c_delta_1h` | float64 | variable | valeur − valeur de l'heure précédente | 0.000202 | 1.94 |
| `temperature_c_mean_6h` | float64 | variable | moyenne des 6 dernières heures | 49.1 | 4.72 |
| `temperature_c_std_6h` | float64 | variable | écart-type des 6 dernières heures | 2.11 | 0.957 |
| `temperature_c_mean_24h` | float64 | variable | moyenne des 24 dernières heures | 49 | 2.83 |
| `temperature_c_std_24h` | float64 | variable | écart-type des 24 dernières heures | 4.31 | 0.981 |
| `temperature_c_min_24h` | float64 | variable | minimum des 24 dernières heures | 42.2 | 3.07 |
| `temperature_c_max_24h` | float64 | variable | maximum des 24 dernières heures | 55.9 | 3.34 |
| `pressure_bar_delta_1h` | float64 | variable | valeur − valeur de l'heure précédente | 0.00012 | 1.55 |
| `pressure_bar_mean_6h` | float64 | variable | moyenne des 6 dernières heures | 200 | 1.98 |
| `pressure_bar_std_6h` | float64 | variable | écart-type des 6 dernières heures | 1.15 | 0.678 |
| `pressure_bar_mean_24h` | float64 | variable | moyenne des 24 dernières heures | 200 | 1.28 |
| `pressure_bar_std_24h` | float64 | variable | écart-type des 24 dernières heures | 1.79 | 0.861 |
| `pressure_bar_min_24h` | float64 | variable | minimum des 24 dernières heures | 196 | 2.72 |
| `pressure_bar_max_24h` | float64 | variable | maximum des 24 dernières heures | 203 | 1.14 |
| `voltage_mean_v_delta_1h` | float64 | variable | valeur − valeur de l'heure précédente | 4.82e-05 | 0.909 |
| `voltage_mean_v_mean_6h` | float64 | variable | moyenne des 6 dernières heures | 228 | 2.2 |
| `voltage_mean_v_std_6h` | float64 | variable | écart-type des 6 dernières heures | 0.728 | 0.327 |
| `voltage_mean_v_mean_24h` | float64 | variable | moyenne des 24 dernières heures | 228 | 1.99 |
| `voltage_mean_v_std_24h` | float64 | variable | écart-type des 24 dernières heures | 1.16 | 0.344 |
| `voltage_mean_v_min_24h` | float64 | variable | minimum des 24 dernières heures | 226 | 2.07 |
| `voltage_mean_v_max_24h` | float64 | variable | maximum des 24 dernières heures | 230 | 2.23 |
| `rotation_mean_rpm_delta_1h` | float64 | variable | valeur − valeur de l'heure précédente | 0.00468 | 32.6 |
| `rotation_mean_rpm_mean_6h` | float64 | variable | moyenne des 6 dernières heures | 1.59e+03 | 38.3 |
| `rotation_mean_rpm_std_6h` | float64 | variable | écart-type des 6 dernières heures | 23.8 | 12.7 |
| `rotation_mean_rpm_mean_24h` | float64 | variable | moyenne des 24 dernières heures | 1.59e+03 | 27.5 |
| `rotation_mean_rpm_std_24h` | float64 | variable | écart-type des 24 dernières heures | 34.8 | 12.8 |
| `rotation_mean_rpm_min_24h` | float64 | variable | minimum des 24 dernières heures | 1.52e+03 | 42.7 |
| `rotation_mean_rpm_max_24h` | float64 | variable | maximum des 24 dernières heures | 1.65e+03 | 36.7 |
| `pieces_produced` | int64 | variable | pièces produites sur l'heure | 49.7 | 24.5 |
| `production_rate` | float64 | variable | pièces produites / capacité horaire de la machine | 0.755 | 0.322 |
| `hours_since_maintenance` | float64 | variable | heures depuis la dernière maintenance (sinon depuis la mise en service) | 1.95e+03 | 6.46e+03 |
| `hours_since_incident` | float64 | variable | heures depuis le dernier incident (sinon depuis la mise en service) | 939 | 4.37e+03 |
| `incidents_24h` | int64 | variable | incidents de la machine sur les 24 h passées | 0.221 | 0.557 |
| `incidents_7d` | int64 | variable | incidents de la machine sur les 7 jours passés | 1.52 | 2.22 |
| `machine_age_days` | float64 | variable | jours depuis la mise en service | 1.15e+03 | 596 |
| `hour` | int8 | variable | heure de la mesure (0-23) | 11.5 | 6.92 |
| `day_of_week` | int8 | variable | jour de la mesure (0 = lundi) | 2.98 | 2 |
| `criticality` | int8 | variable | criticité : LOW = 0, MEDIUM = 1, HIGH = 2 | 0.867 | 0.718 |
| `model_InduPress-X1` | int8 | variable | 1 si model = InduPress-X1 (one-hot) | 0.133 | 0.34 |
| `model_InduPress-X2` | int8 | variable | 1 si model = InduPress-X2 (one-hot) | 0.467 | 0.499 |
| `model_InduPress-X3` | int8 | variable | 1 si model = InduPress-X3 (one-hot) | 0.2 | 0.4 |
| `model_InduPress-Z1` | int8 | variable | 1 si model = InduPress-Z1 (one-hot) | 0.2 | 0.4 |
| `production_line_Ligne-A` | int8 | variable | 1 si production_line = Ligne-A (one-hot) | 0.467 | 0.499 |
| `production_line_Ligne-B` | int8 | variable | 1 si production_line = Ligne-B (one-hot) | 0.333 | 0.471 |
| `production_line_Ligne-C` | int8 | variable | 1 si production_line = Ligne-C (one-hot) | 0.2 | 0.4 |
| `location_Atelier-1` | int8 | variable | 1 si location = Atelier-1 (one-hot) | 0.333 | 0.471 |
| `location_Atelier-2` | int8 | variable | 1 si location = Atelier-2 (one-hot) | 0.2 | 0.4 |
| `location_Atelier-3` | int8 | variable | 1 si location = Atelier-3 (one-hot) | 0.467 | 0.499 |
| `label` | int8 | cible | cible : 1 si au moins un incident dans les 24 h après predicted_at | 0.166 | 0.372 |
| `split` | string | clé / découpage | ensemble : train, validation ou test |  |  |
