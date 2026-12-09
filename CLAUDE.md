# CLAUDE.md — InduSense

Projet pédagogique (formation « Concevoir et implémenter une solution d'IA »). InduSense 4.0 :
données industrielles (télémétrie machines, relevés d'incidents, référentiel machines).

## Stack
- Python **3.15** géré par **uv** (`.python-version`, `pyproject.toml`)
- pandas, Jupyter (ipykernel en dépendance dev), notebooks ouverts dans VS Code
- Ajouter une dépendance : `uv add <pkg>` (dev : `uv add --dev <pkg>`). Jamais `pip install`.
- Lancer du code : `uv run python ...`
- PostgreSQL 15 + pgAdmin via `docker compose up -d db admin` (seuls services utilisés ;
  Prometheus/Grafana du compose ne sont pas lancés). Base sur `localhost:5434`, pgAdmin sur `localhost:8081`.
- Connexion Python : SQLAlchemy + psycopg 3, variables lues dans `.env` avec python-dotenv.
- Grafana : `docker compose up -d --no-deps grafana` (sans Prometheus). Provisioning versionné dans `monitoring/grafana/`
  (datasource PostgreSQL + tableau de bord JSON). Compte `grafana_reader` en lecture seule sur `silver`,
  créé par `silver_transformation.ipynb` ; seules `DB_NAME`, `GRAFANA_DB_USER`, `GRAFANA_DB_PASSWORD` sont passées au conteneur.
- Gold : `data/gold/gold.parquet` écrit par `gold_dataset.ipynb` (pyarrow), versionné par **DVC** (`uv run dvc ...`),
  réserve locale `../dvc_gold_store` déclarée en chemin relatif dans `.dvc/config.local` (non versionné ; un chemin absolu
  avec accents fait planter DVC). Versions nommées par tags Git `gold-vN`.
- B5 : `b5_prediction_panne.ipynb` (scikit-learn, XGBoost, matplotlib ; macOS : `brew install libomp`), Gold de la formatrice seul, dans
  `data/raw/` (ignoré par Git). Sa cible `label_failure_next_*` inclut l'heure en cours (fuite) : cible corrigée
  `future_incident_count_24h − incident_count_1h > 0` + purge des lignes à cheval sur deux splits.
- Optimisation : `optimisation_hyperparametres.ipynb` (Optuna, MLflow en base locale `sqlite:///mlflow.db` + `mlruns/`, non versionnés).
  Chargement du Gold de la formatrice partagé dans `src/indusense/trainer_gold.py` (même correction que le B5, qui la détaille pas à pas).
- Grafana lit aussi `gold.dataset` (copie du Parquet, écrite par `gold_dataset.ipynb`) et `ml.scores` / `ml.predictions`
  (écrits par `b5_prediction_panne.ipynb`). Lecture accordée par `grant_read(engine, schema)` de `src/indusense/db.py`.
  Tableaux de bord `indusense_gold.json` et `indusense_b5.json` dans `monitoring/grafana/dashboards/`.
- `.env` (créé depuis `env.sample`) contient le sel `ANONYMISATION_SALT` : **jamais versionné**, jamais affiché.

## Structure
- `datas/` : fichiers sources (CSV, SQL), **couche Bronze : données brutes immuables**.
  Lecture seule : ne jamais modifier, nettoyer, renommer ni réécrire ces fichiers.
  Tout résultat va dans `artifacts/`. **Versionné** : le formateur clone et relance le notebook.
- `*.ipynb` : notebooks à la racine, au même niveau que `datas/`
- `src/indusense/profiling.py` : fonctions de lecture et de typage partagées par les notebooks
  (`detect_charset`, `detect_separator`, `infer_type`, `sql_column_type`, `raw_sql_value`, `parse_sql_tables`).
- `src/indusense/db.py` : `get_engine(schema)`, connexion PostgreSQL partagée (Bronze, Silver, Gold, ml) ;
  `grant_read(engine, schema)`, lecture seule pour `grafana_reader`.
  Installé en mode éditable par `uv sync` : après une modification, redémarrer le kernel du notebook.
- `docs/silver/` : documents de suivi du Silver (dictionnaire, journal, registres, questions métier, rapport, graphiques),
  **versionnés** (demandé par le formateur), régénérés par `silver_transformation.ipynb`.
- `docs/gold/` : dictionnaire, rapport et questions métier du Gold, **versionnés**, régénérés par `gold_dataset.ipynb`.
- `artifacts/ingestion/identities/AAAAMMJJ/<fichier>_HHMMSS.md` : cartes d'identité générées
  (**non versionné**, recréé par le notebook)

## Sprint 1 — cartes d'identité des CSV
Pour chaque CSV : source, taille (Ko/Mo), ProcessBeginAt/EndAt, charset, nb lignes/colonnes,
tableau colonnes + type inféré, et min/max (+ mean/median si numérique) pour colonnes numériques et dates.
- Le séparateur n'est pas toujours `,` (`;`, `\t`) → le détecter.
- Le script SQL (`machine.sql.txt`) est lu avec **sqlglot** (dialecte postgres, jamais exécuté) :
  une seule carte pour le fichier, une section par table (types déclarés du CREATE TABLE, valeurs des INSERT).

## Conventions
- Ne pas faire plus que ce qui est demandé, mais pas moins.
- Code factorisé en fonctions dans le notebook ; ce qui sert à plusieurs notebooks va dans `src/indusense/`.
- Git : jamais de travail direct sur `main`. Une branche par incrément (`feat/...`),
  commits fréquents avec messages explicites, merge dans `main` puis push de `main`.
- Commits au nom de l'utilisateur uniquement : pas de ligne `Co-Authored-By`.
