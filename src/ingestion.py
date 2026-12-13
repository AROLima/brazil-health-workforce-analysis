from pathlib import Path

import pandas as pd


def load_health_data(path: Path) -> pd.DataFrame:
    """Carrega os dados de saúde da RIPSA."""
    return pd.read_csv(
        path,
        sep=",",
        encoding="utf-8",
        dtype={"Municipio": "string"}
    )


def load_ibge_data(path: Path) -> pd.DataFrame:
    """Carrega os dados municipais do IBGE."""
    return pd.read_csv(
        path,
        sep=";",
        encoding="utf-8-sig",
        skiprows=3,
        dtype={"Cód.": "string"}
    )