import pandas as pd

from src.ingestion import (
    load_health_data,
    load_ibge_data
)


def test_load_health_data(tmp_path):
    # Arrange
    file = tmp_path / "ripsa_health_workforce.csv"

    file.write_text(
        "Municipio,ano\n110001,2008\n",
        encoding="utf-8"
    )

    # Act
    result = load_health_data(file)

    # Assert
    assert result.shape == (1, 2)
    assert result.loc[0, "Municipio"] == "110001"
    assert isinstance(
        result["Municipio"].dtype,
        pd.StringDtype
    )


def test_load_ibge_data(tmp_path):
    # Arrange
    file = tmp_path / "ibge_municipal_population.csv"

    file.write_text(
        "Tabela 6579\n"
        "Variável - População\n"
        "Cód.;Município;Ano\n"
        "Cód.;Município;2008\n"
        "1100015;Alta Floresta D'Oeste;24577\n",
        encoding="utf-8-sig"
    )

    # Act
    result = load_ibge_data(file)

    # Assert
    assert result.shape == (1, 3)
    assert result.loc[0, "Cód."] == "1100015"
    assert isinstance(
        result["Cód."].dtype,
        pd.StringDtype
    )