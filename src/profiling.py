import pandas as pd


def profile_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Retorna um diagnóstico dos atributos do DataFrame."""
    return pd.DataFrame({
        "dtype": df.dtypes.astype(str),
        "non_null": df.notna().sum(),
        "missing": df.isna().sum(),
        "missing_pct": df.isna().mean() * 100,
        "unique": df.nunique()
    })


def describe_numeric(df: pd.DataFrame) -> pd.DataFrame:
    """Calcula estatísticas descritivas dos atributos numéricos."""
    records = []

    for name, series in df.items():
        records.append({
            "attribute": name,
            "min": series.min(),
            "max": series.max(),
            "mean": series.mean(),
            "median": series.median(),
            "mode": tuple(series.mode().tolist()),
            "std": series.std(),
            "missing": series.isna().sum(),
            "zeros": series.eq(0).sum()
        })

    return pd.DataFrame(records).set_index("attribute")