from pathlib import Path

import pandas as pd


def save_parquet(
    df: pd.DataFrame,
    path: Path
) -> None:
    """Persiste um DataFrame no formato Parquet."""

    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_parquet(
        path,
        engine="pyarrow",
        compression="snappy",
        index=False
    )


def load_parquet(path: Path) -> pd.DataFrame:
    """Carrega um arquivo Parquet."""

    return pd.read_parquet(
        path,
        engine="pyarrow"
    )