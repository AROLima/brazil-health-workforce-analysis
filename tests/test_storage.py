import pandas as pd

from src.storage import save_parquet, load_parquet


def test_parquet_roundtrip(tmp_path):
    # Arrange
    df = pd.DataFrame({
        "codigo_municipio": ["330455", "355030"],
        "nome_municipio": ["Rio de Janeiro", "São Paulo"],
        "is_capital": [True, True]
    })

    path = tmp_path / "processed" / "municipios.parquet"

    # Act
    save_parquet(df, path)

    result = load_parquet(path)

    # Assert
    assert path.exists()

    pd.testing.assert_frame_equal(df, result)