"""Loading, cleaning and filtering."""
import ast
from pathlib import Path
import numpy as np
import pandas as pd

DATA_DIR = Path(__file__).parent / "data"

def first_name(text):
    """Turn "[{'id': 18, 'name': 'Drama'}]" into "Drama" (first entry only)."""
    try:
        return ast.literal_eval(text)[0]["name"]
    except (ValueError, SyntaxError, IndexError, KeyError, TypeError):
        return np.nan

def load_data():
    files = sorted(DATA_DIR.glob("*.csv"))
    if not files:
        raise FileNotFoundError("Put your CSV file in the data/ folder.")
    return clean(pd.read_csv(files[0], low_memory=False))

def clean(df):
    df = df.drop_duplicates()
    if "id" in df:
        df = df.drop_duplicates(subset="id")
    df = df.copy()
    for col in ["budget", "revenue", "popularity", "runtime"]:
        if col in df:
            df[col] = pd.to_numeric(df[col], errors="coerce")
            df.loc[df[col] <= 0, col] = np.nan  # 0 means "unknown"
    if "release_date" in df:
        df["release_date"] = pd.to_datetime(df["release_date"], errors="coerce")
    for col, new in [("genres", "main_genre"), ("production_countries", "main_country")]:
        if col in df:
            df[new] = df[col].map(first_name)
    if "vote_count" in df:
        df.loc[df["vote_count"] < 10, "vote_average"] = np.nan
    return df.reset_index(drop=True)

def column_types(df):
    dates = list(df.select_dtypes("datetime").columns)
    nums = [c for c in df.select_dtypes("number").columns if c != "id"]
    cats = [c for c in df.columns if c not in dates + nums
            and 1 < df[c].nunique() <= 300]
    return dates, nums, cats

def apply_filters(df, date_col=None, dates=None, ranges=None, choices=None, text_col=None, text=""):
    mask = pd.Series(True, index=df.index)
    if date_col and dates:
        mask &= df[date_col].between(pd.Timestamp(dates[0]), pd.Timestamp(dates[1]))
    for col, (low, high) in (ranges or {}).items():
        mask &= df[col].between(low, high)
    for col, values in (choices or {}).items():
        if values:
            mask &= df[col].isin(values)
    if text_col and text:
        mask &= df[text_col].astype(str).str.contains(text, case=False, regex=False)
    return df[mask]
