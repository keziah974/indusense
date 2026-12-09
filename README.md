# InduSense

Pipeline de données pour la maintenance prédictive (architecture Bronze → Silver → Gold).

- `identity_cards.ipynb` : cartes d'identité des fichiers sources (`datas/`)
- `bronze_ingestion.ipynb` : ingestion des données brutes dans PostgreSQL (couche Bronze)
- `silver_transformation.ipynb` : passage du Bronze au Silver (typage, doublons, qualité), documents de suivi dans `docs/silver/`
- `gold_dataset.ipynb` : passage du Silver au Gold (variables, cible, découpage), export `data/gold/gold.parquet` versionné par DVC,
  documents de suivi dans `docs/gold/`
- `b5_prediction_panne.ipynb` : prédiction de panne, baseline logistique et deux modèles alternatifs (forêt aléatoire, XGBoost), référence au hasard,
  sur le Gold de la formatrice (`data/raw/indusense_gold.parquet`, téléchargé depuis Hugging Face si absent, non versionné) ; plan aligné sur la trame de la séance
- `optimisation_hyperparametres.ipynb` : optimisation des hyperparamètres de la forêt aléatoire et de XGBoost avec Optuna
  (validation croisée temporelle sur le train), comparaison avant / après, suivi des essais dans MLflow ; synthèse dans `docs/optimisation/synthese.md`

## Prérequis

- [uv](https://docs.astral.sh/uv/)
- [Docker](https://docs.docker.com/get-docker/) avec Docker Compose
- VS Code avec les extensions Python et Jupyter
- macOS : `brew install libomp` (bibliothèque OpenMP nécessaire à XGBoost)

## Installation

### 1. Cloner le projet et installer l'environnement Python

```shell
git clone https://github.com/keziah974/indusense.git
cd indusense
uv sync
```

`uv sync` installe Python 3.15 si besoin, puis toutes les dépendances du projet.

### 2. Créer le fichier `.env`

```shell
cp env.sample .env
```

Remplacer ensuite le sel d'anonymisation de l'exemple par une valeur secrète. Générer une valeur :

```shell
openssl rand -hex 32
```

et la coller dans `.env` :

```
ANONYMISATION_SALT=<valeur générée>
```

Faire de même pour le mot de passe du compte de lecture de Grafana (`GRAFANA_DB_PASSWORD`).

Le `.env` n'est jamais versionné (il est dans le `.gitignore`). Si les ports `5434` (PostgreSQL), `8081` (pgAdmin)
ou `3000` (Grafana) sont déjà utilisés sur la machine, modifier `DB_PORT`, `GUI_PORT` ou `GRAFANA_PORT` dans le `.env`.

### 3. Lancer PostgreSQL et pgAdmin

```shell
docker compose up -d --wait db admin
```

Seuls les services `db` (PostgreSQL) et `admin` (pgAdmin) sont lancés à cette étape ; Grafana est lancé à l'étape 6,
les autres services du `docker-compose.yml` (Prometheus, Alertmanager…) ne sont pas utilisés.

Vérifier que la base répond :

```shell
docker compose ps
docker compose exec db psql -U indusense_user -d indusense_db -c "select version();"
```

### 4. Se connecter à pgAdmin (optionnel)

1. Ouvrir http://localhost:8081 et se connecter avec `GUI_EMAIL` / `GUI_PASSWORD` du `.env`.
2. Clic droit sur **Servers** → **Register** → **Server** :
   - **General** → Name : `indusense`
   - **Connection** → Host : `db`, Port : `5432`, Database : `indusense_db`,
     Username : `DB_USER`, Password : `DB_PASSWORD` (valeurs du `.env`)

> L'hôte est `db` et le port `5432` (et non `localhost:5434`) : pgAdmin tourne dans Docker, sur le même réseau que la base.

### 5. Lancer les notebooks

Ouvrir le projet dans VS Code (`code .`), ouvrir un notebook, sélectionner le kernel `.venv` puis **Run All**.
PostgreSQL doit tourner pour tous les notebooks sauf `identity_cards.ipynb`.
Ordre : `bronze_ingestion.ipynb`, `silver_transformation.ipynb` puis `gold_dataset.ipynb` (chaque couche lit la précédente),
enfin `b5_prediction_panne.ipynb` (lit le Gold de la formatrice, indépendant de nos couches),
puis `optimisation_hyperparametres.ipynb` (même Gold, sans PostgreSQL ; environ 20 minutes de calcul).

Voir les essais dans MLflow après l'optimisation : `uv run mlflow ui --backend-store-uri sqlite:///mlflow.db --port 5001`, puis http://localhost:5001 (le port 5000 est pris par AirPlay sur macOS)
(base locale `mlflow.db` et dossier `mlruns/`, non versionnés).

### 6. Lancer Grafana (graphiques du Silver, du Gold et des modèles)

Après avoir exécuté `silver_transformation.ipynb` (il crée le compte `grafana_reader`, en lecture seule sur le schéma `silver`).
`gold_dataset.ipynb` copie le Gold dans `gold.dataset` et `b5_prediction_panne.ipynb` écrit `ml.scores` et `ml.predictions` ;
chacun donne à `grafana_reader` la lecture seule de son schéma (jamais du Bronze).

```shell
docker compose up -d --no-deps --wait grafana
```

`--no-deps` lance Grafana seul, sans Prometheus. Ouvrir http://localhost:3000 (ou le `GRAFANA_PORT` du `.env`),
se connecter avec `GRAFANA_ADMIN_USER` / `GRAFANA_ADMIN_PASSWORD`, puis **Dashboards → InduSense** :

| Tableau de bord | Contenu |
|---|---|
| InduSense Silver | mesures par machine, qualité du Silver |
| InduSense Gold | lignes et taux de panne par ensemble et par machine, variables selon la cible, variables et cible heure par heure |
| InduSense B5 — modèles | PR-AUC par modèle, rappel et précision, matrice de confusion, probabilité de panne heure par heure face aux incidents réels |

La connexion à la base et le tableau de bord sont créés automatiquement à partir de `monitoring/grafana/` (versionné).

### 7. Versionner le Gold avec DVC

Le Parquet (`data/gold/gold.parquet`) n'est pas dans Git : Git garde le pointeur `data/gold/gold.parquet.dvc` (empreinte MD5),
DVC garde le fichier dans son cache et dans une réserve locale `../dvc_gold_store` (à côté du dépôt).

Première fois après un clone, déclarer la réserve (configuration propre à la machine, non versionnée) :

```shell
mkdir -p ../dvc_gold_store
uv run dvc remote add --local -d reserve_locale ../dvc_gold_store
```

Après une exécution de `gold_dataset.ipynb` qui change le Parquet :

```shell
uv run dvc add data/gold/gold.parquet
uv run dvc push
git add data/gold/gold.parquet.dvc docs/gold
git commit -m "Gold : <ce qui a changé et pourquoi>"
git tag gold-v2
```

Revenir à une version puis à la dernière :

```shell
git switch --detach gold-v1
uv run dvc checkout      # ou dvc pull si le cache ne l'a plus
git switch main
uv run dvc checkout
```

La réserve est sur le même disque : c'est une démonstration locale, pas une sauvegarde. Sur une autre machine,
la réserve est vide : relancer les notebooks recrée le même Parquet (même empreinte MD5).

## Arrêter et nettoyer

```shell
docker compose stop db admin grafana  # arrêter (les données sont conservées)
docker compose down                   # supprimer les conteneurs (les données sont conservées)
docker compose down -v                # supprimer aussi les volumes : la base est effacée
```
