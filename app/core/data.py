"""Data loading, type inference, profiling and light cleaning.

Works on any tabular dataset. Pages should call `get_df()` and `schema(df)` rather than
guessing column types themselves.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from io import BytesIO
from pathlib import Path

import pandas as pd
import streamlit as st

from core import config

TEXT_DTYPES = ["object", "string", "category", "bool"]
SUPPORTED = (".csv", ".xlsx", ".xls", ".parquet", ".json")


# ── Loading ───────────────────────────────────────────────────────────────
def read_any(source: str | Path | BytesIO, name: str | None = None) -> pd.DataFrame:
    """Read CSV / Excel / Parquet / JSON from a path or an uploaded file buffer."""
    name = (name or str(source)).lower()
    if name.endswith(".csv"):
        return pd.read_csv(source)
    if name.endswith((".xlsx", ".xls")):
        return pd.read_excel(source)
    if name.endswith(".parquet"):
        return pd.read_parquet(source)
    if name.endswith(".json"):
        return pd.read_json(source)
    raise ValueError(f"Unsupported file type: {name}")


def available_datasets() -> dict[str, Path]:
    """All datasets on disk, cleaned first, then raw, then bundled samples."""
    found: dict[str, Path] = {}
    for folder, tag in (
        (config.CLEAN_DIR, "clean"),
        (config.DEMO_DIR, "demo"),
        (config.RAW_DIR, "raw"),
        (config.SAMPLE_DIR, "sample"),
    ):
        if folder.is_dir():
            for p in sorted(folder.iterdir()):
                if p.suffix.lower() in SUPPORTED:
                    found[f"{tag}/{p.name}"] = p
    return found


@st.cache_data(show_spinner="Loading dataset…")
def load_path(path: str) -> pd.DataFrame:
    return prepare(read_any(path))


def get_df() -> pd.DataFrame | None:
    """The active dataframe for this session (set from the sidebar picker)."""
    return st.session_state.get("df")


def set_df(df: pd.DataFrame, label: str) -> None:
    st.session_state["df"] = df
    st.session_state["df_label"] = label


# ── Preparation ───────────────────────────────────────────────────────────
def prepare(df: pd.DataFrame) -> pd.DataFrame:
    """Normalise column names, drop empty rows/cols, parse obvious date columns."""
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]
    df = df.dropna(how="all").dropna(axis=1, how="all")
    for col in df.columns:
        if df[col].dtype.kind in "OUS" or str(df[col].dtype) in ("string", "str"):
            if _looks_like_date(col, df[col]):
                parsed = pd.to_datetime(df[col], errors="coerce", format="mixed")
                if parsed.notna().mean() > 0.9:
                    df[col] = parsed
    return df


def _looks_like_date(name: str, s: pd.Series) -> bool:
    hint = any(k in name.lower() for k in ("date", "time", "day", "month", "period", "timestamp"))
    sample = s.dropna().astype(str).head(20)
    if sample.empty:
        return False
    dashy = sample.str.match(r"^\d{4}[-/]\d{1,2}([-/]\d{1,2})?").mean() > 0.8
    return hint or dashy


# ── Schema ────────────────────────────────────────────────────────────────
@dataclass
class Schema:
    numeric: list[str] = field(default_factory=list)
    categorical: list[str] = field(default_factory=list)  # low-cardinality text
    datetime: list[str] = field(default_factory=list)
    text: list[str] = field(default_factory=list)  # high-cardinality text / ids
    ids: list[str] = field(default_factory=list)


def schema(df: pd.DataFrame, max_categories: int = 50) -> Schema:
    s = Schema()
    n = max(len(df), 1)
    for col in df.columns:
        series = df[col]
        nunique = series.nunique(dropna=True)
        lname = col.lower()
        if lname == "id" or lname.endswith(("_id", " id")):
            s.ids.append(col)
        elif pd.api.types.is_datetime64_any_dtype(series):
            s.datetime.append(col)
        elif pd.api.types.is_bool_dtype(series):
            s.categorical.append(col)
        elif pd.api.types.is_numeric_dtype(series):
            if nunique == n and pd.api.types.is_integer_dtype(series) and "id" in col.lower():
                s.ids.append(col)
            else:
                s.numeric.append(col)
        elif nunique <= max_categories:
            s.categorical.append(col)
        elif nunique / n > 0.9:
            s.ids.append(col)
        else:
            s.text.append(col)
    return s


# ── Profiling ─────────────────────────────────────────────────────────────
def profile(df: pd.DataFrame) -> pd.DataFrame:
    """One row per column: type, missing %, unique count, example values."""
    rows = []
    for col in df.columns:
        s = df[col]
        rows.append(
            {
                "column": col,
                "dtype": str(s.dtype),
                "missing_%": round(s.isna().mean() * 100, 1),
                "unique": int(s.nunique(dropna=True)),
                "example": ", ".join(map(str, s.dropna().unique()[:3])),
            }
        )
    return pd.DataFrame(rows)


def llm_context(df: pd.DataFrame, max_rows: int = 15) -> str:
    """Compact, token-cheap description of a dataframe for an LLM prompt.

    Sends schema + summary statistics + a small sample instead of thousands of raw rows, so
    answers are grounded in the whole dataset rather than the first N rows.
    """
    sc = schema(df)
    parts = [f"Rows: {len(df):,}  Columns: {len(df.columns)}", "", "Column profile:"]
    parts.append(profile(df).to_string(index=False))
    if sc.numeric:
        parts += ["", "Numeric summary:", df[sc.numeric].describe().T.round(3).to_string()]
    for col in sc.categorical[:8]:
        top = df[col].value_counts().head(8)
        parts += ["", f"Top values of '{col}':", top.to_string()]
    # Group means let the model answer "which segment has the highest X" from real numbers.
    for col in sc.categorical[:4]:
        if sc.numeric and df[col].nunique() <= 15:
            means = df.groupby(col)[sc.numeric[:8]].mean().round(2)
            parts += ["", f"Mean of numeric columns by '{col}':", means.to_string()]
    for col in sc.datetime[:2]:
        parts += ["", f"'{col}' range: {df[col].min()} → {df[col].max()}"]
    parts += ["", f"Random sample of {min(max_rows, len(df))} rows:"]
    parts.append(df.sample(min(max_rows, len(df)), random_state=0).to_csv(index=False))
    return "\n".join(parts)


# ── Cleaning ──────────────────────────────────────────────────────────────
def quick_clean(df: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    """Safe default cleaning. Returns the cleaned frame and a human-readable log."""
    log: list[str] = []
    before = len(df)
    df = df.drop_duplicates()
    if (d := before - len(df)) > 0:
        log.append(f"Dropped {d:,} duplicate rows")
    sc = schema(df)
    for col in sc.numeric:
        if (m := int(df[col].isna().sum())) > 0:
            df[col] = df[col].fillna(df[col].median())
            log.append(f"Filled {m:,} missing values in '{col}' with median")
    for col in sc.categorical:
        if (m := int(df[col].isna().sum())) > 0:
            df[col] = df[col].astype("object").fillna("Unknown")
            log.append(f"Filled {m:,} missing values in '{col}' with 'Unknown'")
    if not log:
        log.append("No issues found: no duplicates or missing values")
    return df, log
