# Questions au métier

Exécution `483d7eeb-863f-463e-86a6-3aed99261055` du 2026-11-30 09:18 UTC, règles `v1`, lot Bronze `5df6887d-8895-44a4-8121-5c0506367a60`.

| n° | sujet | constat | exemple ou question | impact | à qui | statut |
|---|---|---|---|---|---|---|
| 1 | Mesures en conflit | 2686 lignes de télémétrie ont la même machine et la même heure qu'une autre, avec des mesures différentes | MACH-01 à 2025-08-31 23:00 : 49.142 °C et 49.191 °C | laquelle garder ? | Équipe capteurs / IoT | répondue : garder la dernière version reçue (appliquée) |
| 2 | Fuseau horaire | télémétrie et incidents sans fuseau, maintenance en UTC | `2025-06-01 00:00:00` / `2025-06-15 10:00:00+00` | décalage possible entre mesures et maintenances | Équipe capteurs / IoT | ouverte |
| 3 | Cases vides des capteurs | temperature_c : 894; pressure_bar : 995; rotation_mean_rpm : 958 | capteur muet, transmission perdue ou machine arrêtée ? | choix d'une éventuelle estimation au Gold | Équipe capteurs / IoT | ouverte |
| 4 | Valeurs aux extrêmes | temperature_c : [32.0, 80.0]; pressure_bar : [160.0]; voltage_mean_v : [242.0]; rotation_mean_rpm : [1100.0, 1900.0] | capteur qui sature ? | valeurs possiblement fausses aux extrêmes | Équipe capteurs / IoT | ouverte |
| 5 | Unités | unités déduites du nom des colonnes (°C, bar, V, tr/min) | pression absolue ou relative ? | comparaisons et seuils faussés si l'unité est différente | Responsable maintenance | ouverte |
| 6 | Capacité horaire | 36784 mesures dépassent `max_hourly_capacity_pieces` | que mesure exactement cette capacité ? | drapeau inutile ou vraie anomalie de production | Responsable production | ouverte |
| 7 | Badges partagés | 698 incidents ont un badge associé à plusieurs noms | 5 badges partagés entre plusieurs noms | attribution des incidents aux opérateurs | Responsable production | ouverte |
| 8 | Incidents simultanés | 6 incidents ont la même machine et la même minute qu'un autre | INC-000986 et INC-000987 : MACH-13, 2026-03-26 15:11, même commentaire, deux opérateurs | une panne comptée deux fois ? | Responsable maintenance | ouverte |
| 9 | Incidents à plusieurs types | 15 incidents ont 2 types cochés | normal ou erreur de saisie ? | comptage des incidents par type | Responsable maintenance | ouverte |
| 10 | Maintenance sans incident | 90 interventions sans `related_incident_id` | vide = aucune panne à l'origine ? | lien entre incidents et maintenances | Responsable maintenance | ouverte |
| 11 | Colonnes jamais remplies | `is_active`, `created_at`, `updated_at` sans valeur | une machine peut-elle être inactive ? | machines hors service non repérables | Responsable production | ouverte |
