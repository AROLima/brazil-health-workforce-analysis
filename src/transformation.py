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
MEDICAL_COLUMNS = [
    "Numerador - Méd.diagn./terap",
    "Numerador - Médicos Cirurg.",
    "Numerador - Médicos clínicos",
    "Numerador - Médicos ant.clas"
]


OCCUPATION_COLUMNS = {
    "Numerador - Enfermeiros": "enfermeiros",
    "Numerador - Técn.Aux.Enferm.": "tecnicos_aux_enfermagem",
    "Numerador - Cirurg.dentistas": "dentistas",
    "Numerador - Psicólog/Psican.": "psicologos_psicanalistas",
    "Numerador - Fisioterapeutas": "fisioterapeutas",
    "Numerador - Nutricionistas": "nutricionistas",
    "Numerador - Farmacêuticos": "farmaceuticos",
    "Numerador - Agentes de Saúde": "agentes_saude"
}


OCCUPATION_NAMES = [
    "medicos",
    *OCCUPATION_COLUMNS.values()
]


MUNICIPALITIES_INSTALLED_2013 = {
    "150475",
    "421265",
    "422000",
    "431454",
    "500627"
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

def build_analytical_wide(
    df: pd.DataFrame
) -> pd.DataFrame:
    """Seleciona e harmoniza os atributos analíticos."""

    territorial_columns = list(MUNICIPALITY_SCHEMA)

    population_column = (
        "Denominador - População estimada"
    )

    selected_columns = [
        *territorial_columns,
        "ano",
        population_column,
        "Multiplicador",
        *OCCUPATION_COLUMNS.keys()
    ]

    occupational_counts = df.filter(
        like="Numerador -"
    )

    # Validação dos quantitativos profissionais
    if occupational_counts.isna().any().any():
        raise ValueError(
            "Existem quantitativos profissionais ausentes."
        )

    if occupational_counts.lt(0).any().any():
        raise ValueError(
            "Existem quantitativos profissionais negativos."
        )

    # Validação da população
    population = df[population_column]

    if population.isna().any() or population.le(0).any():
        raise ValueError(
            "Existem estimativas populacionais inválidas."
        )

    # Seleção dos atributos
    analytical = df[selected_columns].copy()

    # Padronização dos nomes
    analytical = analytical.rename(columns={
        **OCCUPATION_COLUMNS,
        population_column: "populacao_estimada",
        "Multiplicador": "multiplicador"
    })

    # Harmonização das categorias médicas
    analytical["medicos"] = (
        df[MEDICAL_COLUMNS].sum(axis=1)
    )

    # Identificação da cobertura territorial histórica
    analytical["pre_installation"] = (
        analytical["codigo_municipio"].isin(
            MUNICIPALITIES_INSTALLED_2013
        )
        & analytical["ano"].lt(2013)
    )

    # Identificação dos registros com todos os
    # numeradores originais iguais a zero
    analytical["all_zero_numerators"] = (
        occupational_counts.eq(0).all(axis=1)
    )

    # Organização dos atributos finais
    return analytical[[
        *territorial_columns,
        "ano",
        "populacao_estimada",
        "multiplicador",
        "pre_installation",
        "all_zero_numerators",
        *OCCUPATION_NAMES
    ]].reset_index(drop=True)