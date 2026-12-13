import pandas as pd


# ============================================================
# Configurações territoriais
# ============================================================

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


MUNICIPALITIES_INSTALLED_2013 = {
    "150475",
    "421265",
    "422000",
    "431454",
    "500627"
}


# ============================================================
# Configurações das categorias profissionais
# ============================================================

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


# ============================================================
# Esquemas de dados
# ============================================================

MUNICIPALITY_SCHEMA = {
    "codigo_municipio": "string",
    "codigo_ibge": "string",
    "nome_municipio": "string",
    "uf": "string",
    "regiao": "string",
    "is_capital": "bool"
}


ANALYTICAL_ID_COLUMNS = [
    *MUNICIPALITY_SCHEMA.keys(),
    "ano",
    "populacao_estimada",
    "multiplicador",
    "pre_installation",
    "all_zero_numerators"
]


ANALYTICAL_SCHEMA = {
    **MUNICIPALITY_SCHEMA,
    "ano": "int64",
    "populacao_estimada": "int64",
    "multiplicador": "int64",
    "pre_installation": "bool",
    "all_zero_numerators": "bool",
    "categoria_profissional": "string",
    "quantidade": "int64",
    "densidade": "float64"
}


# ============================================================
# Transformação territorial
# ============================================================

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

    # Organiza os atributos finais
    dimension = dimension[
        list(MUNICIPALITY_SCHEMA)
    ]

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


# ============================================================
# Integração das fontes de dados
# ============================================================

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


# ============================================================
# Construção do dataset analítico wide
# ============================================================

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

    # Valida os quantitativos profissionais
    if occupational_counts.isna().any().any():
        raise ValueError(
            "Existem quantitativos profissionais ausentes."
        )

    if occupational_counts.lt(0).any().any():
        raise ValueError(
            "Existem quantitativos profissionais negativos."
        )

    # Valida as estimativas populacionais
    population = df[population_column]

    if population.isna().any() or population.le(0).any():
        raise ValueError(
            "Existem estimativas populacionais inválidas."
        )

    # Seleciona os atributos sem modificar a base original
    analytical = df[selected_columns].copy()

    # Padroniza os nomes dos atributos
    analytical = analytical.rename(columns={
        **OCCUPATION_COLUMNS,
        population_column: "populacao_estimada",
        "Multiplicador": "multiplicador"
    })

    # Harmoniza as categorias médicas
    # A soma não representa necessariamente médicos distintos
    analytical["medicos"] = (
        df[MEDICAL_COLUMNS].sum(axis=1)
    )

    # Identifica os registros anteriores à instalação
    # administrativa dos cinco municípios
    analytical["pre_installation"] = (
        analytical["codigo_municipio"].isin(
            MUNICIPALITIES_INSTALLED_2013
        )
        & analytical["ano"].lt(2013)
    )

    # Identifica registros com todos os numeradores
    # profissionais originais iguais a zero
    analytical["all_zero_numerators"] = (
        occupational_counts.eq(0).all(axis=1)
    )

    # Organiza os atributos finais
    return analytical[[
        *ANALYTICAL_ID_COLUMNS,
        *OCCUPATION_NAMES
    ]].reset_index(drop=True)


# ============================================================
# Transformação do formato wide para long
# ============================================================

def build_analytical_long(
    df: pd.DataFrame
) -> pd.DataFrame:
    """Transforma as categorias profissionais para o formato long."""

    analytical = df.melt(
        id_vars=ANALYTICAL_ID_COLUMNS,
        value_vars=OCCUPATION_NAMES,
        var_name="categoria_profissional",
        value_name="quantidade",
        ignore_index=True
    )

    # Padroniza o tipo da variável categórica
    analytical["categoria_profissional"] = (
        analytical["categoria_profissional"]
        .astype("string")
    )

    return analytical


# ============================================================
# Cálculo dos indicadores
# ============================================================

def calculate_density(
    df: pd.DataFrame
) -> pd.DataFrame:
    """Calcula a densidade de trabalhadores por mil habitantes."""

    analytical = df.copy()

    population = analytical["populacao_estimada"]
    multiplier = analytical["multiplicador"]
    quantity = analytical["quantidade"]

    # Valida o denominador
    if population.isna().any() or population.le(0).any():
        raise ValueError(
            "Existem estimativas populacionais inválidas."
        )

    # Valida o multiplicador do indicador
    if multiplier.isna().any() or not multiplier.eq(1000).all():
        raise ValueError(
            "Existem multiplicadores incompatíveis com o indicador."
        )

    # Valida o numerador
    if quantity.isna().any() or quantity.lt(0).any():
        raise ValueError(
            "Existem quantitativos profissionais inválidos."
        )

    # Calcula a densidade sem arredondamento
    analytical["densidade"] = (
        quantity / population
    ) * multiplier

    # Aplica o esquema definitivo do dataset analítico
    return analytical.astype(ANALYTICAL_SCHEMA)