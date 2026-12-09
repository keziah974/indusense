"""Gold de la formatrice (Hugging Face) : chargement avec la cible corrigée, seuil d'alerte et bootstrap par jour.

Même traitement que les étapes 1.1 à 1.5 de b5_prediction_panne.ipynb, qui le détaille pas à pas.
"""
from pathlib import Path
from urllib.request import urlretrieve

import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score, precision_recall_curve

URL = "https://huggingface.co/datasets/dacodemaniak/indusense/resolve/main/gold_dataset_20260622-080603.parquet"
PATH = Path("data/raw/indusense_gold.parquet")
SPLITS = ["train", "validation", "test"]
HORIZON = pd.Timedelta(hours=24)


def load(path=PATH):
    """Renvoie X, y, split, meta (machine, predicted_at) ; lignes triées par machine puis par temps.

    Cible corrigée : incident strictement après l'heure observée (le label d'origine inclut l'heure en cours).
    Purge : lignes dont la fenêtre de cible déborde sur le split suivant ou au-delà des données.
    """
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        urlretrieve(URL, path)
    raw = pd.read_parquet(path).sort_values(["machine_id_std", "window_start"]).reset_index(drop=True)
    split = raw["split_set"].astype(str)
    y = ((raw["future_incident_count_24h"] - raw["incident_count_1h"]) > 0).astype(int)
    split_end = split.map({s: raw.loc[split == s, "window_end"].max() for s in SPLITS})
    keep = raw["window_start"] + HORIZON <= split_end

    leak_or_id = [c for c in raw.columns if c.startswith(("label_", "future_"))] + ["machine_id_std", "window_start", "window_end", "split_set"]
    X = raw.drop(columns=leak_or_id)
    severity = [c for c in X.columns if c.startswith("incident_max_severity")]
    X[severity] = X[severity].fillna(0)
    meta = raw[["machine_id_std", "window_end"]].astype({"machine_id_std": str}).set_axis(["machine", "predicted_at"], axis=1)

    rows = lambda obj: obj[keep].reset_index(drop=True)
    return rows(X), rows(y), rows(split), rows(meta)


def threshold_for_recall(y_true, proba, recall_target):
    """Plus haut seuil qui garde le rappel visé : le moins d'alertes possible sans descendre sous la cible."""
    precision, recall, thresholds = precision_recall_curve(y_true, proba)
    return thresholds[recall[:-1] >= recall_target].max()


def bootstrap_gap(y_true, proba_a, proba_b, days, n_boot=500, seed=42):
    """Écarts de PR-AUC (a − b) sur n_boot tirages avec remise de jours entiers."""
    y_true, proba_a, proba_b = map(np.asarray, (y_true, proba_a, proba_b))
    days = pd.Series(days).dt.normalize().to_numpy()
    rows_by_day = [np.flatnonzero(days == d) for d in np.unique(days)]
    rng = np.random.default_rng(seed)
    gaps = []
    for _ in range(n_boot):
        idx = np.concatenate([rows_by_day[i] for i in rng.integers(0, len(rows_by_day), len(rows_by_day))])
        gaps.append(average_precision_score(y_true[idx], proba_a[idx]) - average_precision_score(y_true[idx], proba_b[idx]))
    return np.array(gaps)
