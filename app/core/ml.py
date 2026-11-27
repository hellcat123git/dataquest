"""One-call predictive modelling that works on any table.

`train(df, target)` auto-detects classification vs regression, builds a robust sklearn
pipeline (imputation + one-hot + gradient boosting), compares against a naive baseline, and
returns permutation feature importances that are easy to explain on stage.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.ensemble import HistGradientBoostingClassifier, HistGradientBoostingRegressor
from sklearn.impute import SimpleImputer
from sklearn.inspection import permutation_importance
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    f1_score,
    mean_absolute_error,
    r2_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

from core.data import schema


@dataclass
class ModelResult:
    task: str  # "classification" | "regression"
    target: str
    features: list[str]
    pipeline: Pipeline
    metrics: dict[str, float]
    baseline: dict[str, float]
    importance: pd.DataFrame  # feature, importance
    n_train: int
    n_test: int

    @property
    def headline(self) -> str:
        if self.task == "classification":
            return (
                f"Balanced accuracy {self.metrics['balanced_accuracy']:.0%} vs "
                f"{self.baseline['balanced_accuracy']:.0%} baseline"
            )
        return f"R² {self.metrics['r2']:.2f} · MAE {self.metrics['mae']:,.2f} (baseline MAE {self.baseline['mae']:,.2f})"


def infer_task(y: pd.Series) -> str:
    if not pd.api.types.is_numeric_dtype(y) or pd.api.types.is_bool_dtype(y):
        return "classification"
    return "classification" if y.nunique() <= 10 else "regression"


def _expand_dates(X: pd.DataFrame) -> pd.DataFrame:
    X = X.copy()
    for col in X.columns:
        if pd.api.types.is_datetime64_any_dtype(X[col]):
            X[f"{col}_year"] = X[col].dt.year
            X[f"{col}_month"] = X[col].dt.month
            X[f"{col}_dow"] = X[col].dt.dayofweek
            X = X.drop(columns=col)
    return X


def candidate_features(df: pd.DataFrame, target: str) -> list[str]:
    sc = schema(df)
    return [c for c in sc.numeric + sc.categorical + sc.datetime if c != target]


def train(
    df: pd.DataFrame, target: str, features: list[str] | None = None, seed: int = 42
) -> ModelResult:
    features = features or candidate_features(df, target)
    data = df[features + [target]].dropna(subset=[target])
    if len(data) < 20:
        raise ValueError("Need at least 20 rows with a non-missing target to train a model.")

    X = _expand_dates(data[features])
    y = data[target]
    task = infer_task(y)
    if task == "classification":
        y = y.astype(str)

    num = X.select_dtypes("number").columns.tolist()
    cat = [c for c in X.columns if c not in num]
    for c in cat:
        X[c] = X[c].astype("object")
    pre = ColumnTransformer(
        [
            ("num", SimpleImputer(strategy="median"), num),
            (
                "cat",
                Pipeline(
                    [
                        ("impute", SimpleImputer(strategy="most_frequent")),
                        (
                            "onehot",
                            OneHotEncoder(
                                handle_unknown="ignore", max_categories=30, sparse_output=False
                            ),
                        ),
                    ]
                ),
                cat,
            ),
        ]
    )
    est = (
        HistGradientBoostingClassifier(random_state=seed, class_weight="balanced")
        if task == "classification"
        else HistGradientBoostingRegressor(random_state=seed)
    )
    pipe = Pipeline([("pre", pre), ("model", est)])

    stratify = y if task == "classification" and y.value_counts().min() >= 2 else None
    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=0.2, random_state=seed, stratify=stratify
    )
    pipe.fit(X_tr, y_tr)
    pred = pipe.predict(X_te)

    if task == "classification":
        dummy = DummyClassifier(strategy="most_frequent").fit(X_tr, y_tr)
        base = dummy.predict(X_te)
        metrics = {
            "accuracy": accuracy_score(y_te, pred),
            "balanced_accuracy": balanced_accuracy_score(y_te, pred),
            "f1_macro": f1_score(y_te, pred, average="macro"),
        }
        baseline = {
            "accuracy": accuracy_score(y_te, base),
            "balanced_accuracy": balanced_accuracy_score(y_te, base),
            "f1_macro": f1_score(y_te, base, average="macro"),
        }
        # Balanced accuracy is honest on imbalanced targets (plain accuracy rewards
        # always predicting the majority class).
        scoring = "balanced_accuracy"
    else:
        dummy = DummyRegressor().fit(X_tr, y_tr)
        base = dummy.predict(X_te)
        metrics = {"r2": r2_score(y_te, pred), "mae": mean_absolute_error(y_te, pred)}
        baseline = {"r2": r2_score(y_te, base), "mae": mean_absolute_error(y_te, base)}
        scoring = "r2"

    sample = min(len(X_te), 500)
    pi = permutation_importance(
        pipe,
        X_te.iloc[:sample],
        y_te.iloc[:sample],
        scoring=scoring,
        n_repeats=5,
        random_state=seed,
    )
    imp = (
        pd.DataFrame({"feature": X.columns, "importance": np.maximum(pi.importances_mean, 0)})
        .sort_values("importance", ascending=False)
        .reset_index(drop=True)
    )
    return ModelResult(task, target, features, pipe, metrics, baseline, imp, len(X_tr), len(X_te))


def predict_one(result: ModelResult, row: dict) -> tuple[str | float, dict[str, float] | None]:
    """Predict for a single what-if input. Returns (prediction, class probabilities or None)."""
    X = _expand_dates(pd.DataFrame([row])[result.features])
    for c in X.columns:
        if not pd.api.types.is_numeric_dtype(X[c]):
            X[c] = X[c].astype("object")
    pred = result.pipeline.predict(X)[0]
    proba = None
    if result.task == "classification" and hasattr(result.pipeline, "predict_proba"):
        p = result.pipeline.predict_proba(X)[0]
        proba = dict(zip(result.pipeline.classes_, p.round(3), strict=False))
    return pred, proba
