import pandas as pd
import pytest

from src.transformation import (
    MUNICIPALITY_SCHEMA,
    build_municipality_dimension,
    merge_health_municipalities
)


def test_build_municipality_dimension():
    # Arrange
    df = pd.DataFrame({
        "Cód.": [
            "3304557",
            "1100023",
            "Notas"
        ],
        "Município": [
            "Rio de Janeiro (RJ)",
            "Ariquemes (RO)",
            None
        ]
    })

    expected = pd.DataFrame({
        "codigo_municipio": ["330455", "110002"],
        "codigo_ibge": ["3304557", "1100023"],
        "nome_municipio": ["Rio de Janeiro", "Ariquemes"],
        "uf": ["RJ", "RO"],
        "regiao": ["Sudeste", "Norte"],
        "is_capital": [True, False]
    }).astype(MUNICIPALITY_SCHEMA)

    # Act
    result = build_municipality_dimension(df)

    # Assert
    pd.testing.assert_frame_equal(expected, result)


def test_dimension_rejects_duplicated_codes():
    # Arrange
    df = pd.DataFrame({
        "Cód.": ["3304557", "3304557"],
        "Município": [
            "Rio de Janeiro (RJ)",
            "Rio de Janeiro (RJ)"
        ]
    })

    # Act / Assert
    with pytest.raises(ValueError, match="duplicados"):
        build_municipality_dimension(df)


def test_dimension_rejects_missing_attributes():
    # Arrange
    df = pd.DataFrame({
        "Cód.": ["3304557"],
        "Município": [None]
    })

    df["Município"] = df["Município"].astype("string")

    # Act / Assert
    with pytest.raises(ValueError, match="ausentes"):
        build_municipality_dimension(df)


def test_merge_preserves_health_records():
    # Arrange
    health = pd.DataFrame({
        "Municipio": ["330455", "330455"],
        "ano": [2023, 2024],
        "quantidade": [100, 120]
    })

    municipalities = pd.DataFrame({
        "codigo_municipio": ["330455"],
        "nome_municipio": ["Rio de Janeiro"]
    })

    # Act
    result = merge_health_municipalities(
        health,
        municipalities
    )

    # Assert
    assert len(result) == len(health)

    pd.testing.assert_frame_equal(
        health,
        result[health.columns]
    )

    assert result["nome_municipio"].tolist() == [
        "Rio de Janeiro",
        "Rio de Janeiro"
    ]


def test_merge_rejects_unmatched_codes():
    # Arrange
    health = pd.DataFrame({
        "Municipio": ["999999"],
        "ano": [2024]
    })

    municipalities = pd.DataFrame({
        "codigo_municipio": ["330455"],
        "nome_municipio": ["Rio de Janeiro"]
    })

    # Act / Assert
    with pytest.raises(ValueError, match="sem identificação"):
        merge_health_municipalities(
            health,
            municipalities
        )


def test_merge_rejects_invalid_cardinality():
    # Arrange
    health = pd.DataFrame({
        "Municipio": ["330455"],
        "ano": [2024]
    })

    municipalities = pd.DataFrame({
        "codigo_municipio": ["330455", "330455"]
    })

    # Act / Assert
    with pytest.raises(pd.errors.MergeError):
        merge_health_municipalities(
            health,
            municipalities
        )