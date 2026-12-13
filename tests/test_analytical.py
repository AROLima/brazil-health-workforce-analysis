import pandas as pd
import pytest

from src.transformation import (
    MUNICIPALITY_SCHEMA,
    MEDICAL_COLUMNS,
    OCCUPATION_COLUMNS,
    OCCUPATION_NAMES,
    build_analytical_wide,
    build_analytical_long,
    calculate_density
)


@pytest.fixture
def integrated_data():
    data = {
        "codigo_municipio": ["150475", "150475"],
        "codigo_ibge": ["1504752", "1504752"],
        "nome_municipio": [
            "Mojuí dos Campos",
            "Mojuí dos Campos"
        ],
        "uf": ["PA", "PA"],
        "regiao": ["Norte", "Norte"],
        "is_capital": [False, False],
        "ano": [2012, 2013],
        "Denominador - População estimada": [
            10000, 10000
        ],
        "Multiplicador": [1000, 1000]
    }

    for column in MEDICAL_COLUMNS:
        data[column] = [0, 5]

    for column in OCCUPATION_COLUMNS:
        data[column] = [0, 10]

    return pd.DataFrame(data).astype(
        MUNICIPALITY_SCHEMA
    )


def test_build_analytical_wide(integrated_data):
    # Arrange
    original = integrated_data.copy()

    # Act
    result = build_analytical_wide(integrated_data)

    # Assert
    assert result.shape == (2, 20)
    assert result["medicos"].tolist() == [0, 20]
    assert result["nutricionistas"].tolist() == [0, 10]

    assert result["pre_installation"].tolist() == [
        True, False
    ]

    assert result["all_zero_numerators"].tolist() == [
        True, False
    ]

    pd.testing.assert_frame_equal(
        original,
        integrated_data
    )


def test_build_analytical_long(integrated_data):
    # Arrange
    wide = build_analytical_wide(integrated_data)

    # Act
    result = build_analytical_long(wide)

    # Assert
    assert result.shape == (18, 13)

    assert (
        result["categoria_profissional"].nunique()
        == len(OCCUPATION_NAMES)
    )

    assert not result.duplicated(
        subset=[
            "codigo_municipio",
            "ano",
            "categoria_profissional"
        ]
    ).any()

    assert result["quantidade"].sum() == 100


def test_calculate_density(integrated_data):
    # Arrange
    wide = build_analytical_wide(integrated_data)
    long = build_analytical_long(wide)

    # Act
    result = calculate_density(long)

    # Assert
    doctors = result.loc[
        result["categoria_profissional"] == "medicos"
    ]

    assert result.shape == (18, 14)

    assert doctors["densidade"].tolist() == [
        0.0, 2.0
    ]


def test_density_rejects_invalid_population(
    integrated_data
):
    # Arrange
    wide = build_analytical_wide(integrated_data)
    long = build_analytical_long(wide)

    long.loc[0, "populacao_estimada"] = 0

    # Act / Assert
    with pytest.raises(ValueError, match="populacionais"):
        calculate_density(long)


def test_density_rejects_invalid_multiplier(
    integrated_data
):
    # Arrange
    wide = build_analytical_wide(integrated_data)
    long = build_analytical_long(wide)

    long.loc[0, "multiplicador"] = 100

    # Act / Assert
    with pytest.raises(ValueError, match="multiplicadores"):
        calculate_density(long)