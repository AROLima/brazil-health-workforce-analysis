import pandas as pd

from src.profiling import (
    profile_columns,
    describe_numeric
)


def test_profile_columns_counts_missing_values():
    # Arrange
    df = pd.DataFrame({
        "value": [0, 2, 2, None]
    })

    # Act
    result = profile_columns(df)

    # Assert
    assert result.loc["value", "missing"] == 1
    assert result.loc["value", "missing_pct"] == 25
    assert result.loc["value", "non_null"] == 3
    assert result.loc["value", "unique"] == 2


def test_describe_numeric_calculates_statistics():
    # Arrange
    df = pd.DataFrame({
        "value": [0, 2, 2, None]
    })

    # Act
    result = describe_numeric(df)

    # Assert
    assert result.loc["value", "min"] == 0
    assert result.loc["value", "max"] == 2
    assert result.loc["value", "median"] == 2
    assert result.loc["value", "mode"] == (2.0,)
    assert result.loc["value", "missing"] == 1
    assert result.loc["value", "zeros"] == 1