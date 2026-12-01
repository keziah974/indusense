# Questions au métier (Gold)

Exécution du 2026-12-01 08:16 UTC, règles `v1`, Silver `483d7eeb-863f-463e-86a6-3aed99261055`, Parquet md5 `f47e2da7b137eea19319f1aca48f7b3e`.

| n° | sujet | choix actuel | question | impact | à qui | statut |
|---|---|---|---|---|---|---|
| 1 | Cible | label = au moins un incident déclaré dans les 24 h | un incident déclaré est-il une panne ? toutes les gravités comptent-elles ? | le modèle apprend à prédire ce que la cible représente | Responsable maintenance | ouverte |
| 2 | Horizon | 24 h (maquette du cours) | de combien de temps l'atelier a-t-il besoin pour agir avant une panne ? | un horizon trop court est inutile, trop long est imprécis | Responsable maintenance | ouverte |
| 3 | Fuseau horaire | maintenance en UTC, télémétrie et incidents sans fuseau : traités comme la même horloge | la télémétrie est-elle en heure locale ? | décalage de 1 à 2 h sur `hours_since_maintenance` | Équipe capteurs / IoT | ouverte |
| 4 | Fin de l'extraction des incidents | dernier incident : 2026-06-08 00:29, dernière mesure : 2026-06-08 23:00 | les incidents ont-ils été extraits jusqu'à la même date que la télémétrie ? | sinon les derniers labels à 0 sont faux | Équipe données | ouverte |
| 5 | Coupures capteurs | coupures de 4 à 15 h comblées par la dernière valeur connue | la machine tournait-elle pendant la coupure ? | la valeur comblée peut être fausse si la machine était arrêtée | Équipe capteurs / IoT | ouverte |
