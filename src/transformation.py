import pandas as pd


REGION_CODES = {
    "1": "Norte",
    "2": "Nordeste",
    "3": "Sudeste",
    "4": "Sul",
    "5": "Centro-Oeste"
}


CAPITAL_CODES = {
    # Norte
    "110020", "120040", "130260", "140010",
    "150140", "160030", "172100",

    # Nordeste
    "211130", "221100", "230440", "240810",
    "250750", "261160", "270430", "280030",
    "292740",

    # Sudeste
    "310620", "320530", "330455", "355030",

    # Sul
    "410690", "420540", "431490",

    # Centro-Oeste
    "500270", "510340", "520870", "530010"
}


MUNICIPALITY_SCHEMA = {
    "codigo_municipio": "string",
    "codigo_ibge": "string",
    "nome_municipio": "string",
    "uf": "string",
    "regiao": "string",
    "is_capital": "bool"
}


def build_municipality_dimension(
    df: pd.DataFrame
) -> pd.DataFrame:
    """Constrói a dimensão territorial a partir do IBGE."""

    # Identifica os registros municipais válidos
    valid_codes = df["Cód."].str.fullmatch(
        r"[0-9]{7}",
        na=False
    )

    # Seleciona os atributos necessários
    dimension = df.loc[
        valid_codes,
        ["Cód.", "Município"]
    ].copy()

    # Padroniza os nomes dos atributos
    dimension = dimension.rename(columns={
        "Cód.": "codigo_ibge",
        "Município": "nome_original"
    })

    # Cria a chave de integração com a RIPSA
    dimension["codigo_municipio"] = (
        dimension["codigo_ibge"].str[:6]
    )

    # Separa o nome do município e a UF
    dimension[["nome_municipio", "uf"]] = (
        dimension["nome_original"]
        .str.extract(r"^(.+) \(([A-Z]{2})\)$")
    )

    # Identifica a região geográfica
    dimension["regiao"] = (
        dimension["codigo_ibge"]
        .str[0]
        .map(REGION_CODES)
    )

    # Identifica as capitais
    dimension["is_capital"] = (
        dimension["codigo_municipio"]
        .isin(CAPITAL_CODES)
    )

    # Seleciona e organiza os atributos finais
    dimension = dimension[[
        "codigo_municipio",
        "codigo_ibge",
        "nome_municipio",
        "uf",
        "regiao",
        "is_capital"
    ]]

    # Valida a unicidade dos identificadores
    if dimension["codigo_municipio"].duplicated().any():
        raise ValueError(
            "A dimensão possui códigos municipais duplicados."
        )

    # Valida a completude dos atributos
    if dimension.isna().any().any():
        raise ValueError(
            "A dimensão possui atributos territoriais ausentes."
        )

    # Aplica o esquema e reorganiza o índice
    return (
        dimension
        .astype(MUNICIPALITY_SCHEMA)
        .reset_index(drop=True)
    )


def merge_health_municipalities(
    health: pd.DataFrame,
    municipalities: pd.DataFrame
) -> pd.DataFrame:
    """Associa os registros de saúde à dimensão municipal."""

    # Integra as bases com cardinalidade muitos para um
    integrated = health.merge(
        municipalities,
        left_on="Municipio",
        right_on="codigo_municipio",
        how="left",
        validate="many_to_one",
        indicator=True
    )

    # Identifica registros sem correspondência territorial
    unmatched = integrated["_merge"].ne("both")

    if unmatched.any():
        raise ValueError(
            f"{unmatched.sum()} registros "
            "sem identificação municipal."
        )

    # Remove o atributo auxiliar de integração
    return integrated.drop(columns="_merge")