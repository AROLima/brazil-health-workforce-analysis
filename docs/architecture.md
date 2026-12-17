# Arquitetura

O projeto está organizado como um pipeline de dados em Python, executado de forma sequencial pelo notebook `notebooks/mvp.ipynb`. As funções reutilizáveis de ingestão, diagnóstico, transformação e persistência ficam separadas em `src/`. O notebook coordena essas funções, realiza as verificações de qualidade e apresenta as análises estatísticas e geográficas da pesquisa.

A implementação utiliza processamento em memória com pandas e persistência em Parquet. Não depende de banco de dados, servidor de aplicação ou orquestrador externo. Os dados processados podem ser reutilizados em outras análises sem repetir todas as transformações.

## 1. Fluxo de processamento

```mermaid
flowchart TD
    R[CSV RIPSA] --> V[Verificação SHA-256 e ingestão]
    I[CSV IBGE] --> V
    V --> P[Diagnóstico das fontes]
    P --> S[Análise de sensibilidade e critérios de tratamento]
    S --> D[Construção da dimensão municipal]
    D --> DP[(dim_municipio.parquet)]
    DP --> M[Integração territorial]
    S -->|Registros RIPSA| M
    M --> MP[(health_integrated.parquet)]
    MP --> W[Seleção e harmonização ocupacional - wide]
    W --> L[Transformação para long]
    L --> C[Cálculo da densidade]
    C --> AP[(health_analytical.parquet)]
    AP --> E[Análise exploratória e hipóteses H1 a H5]
    G[Malhas geográficas de 2024] --> GV[Verificação SHA-256 e leitura GeoParquet]
    GV --> GM[Integração geográfica e mapas]
    E --> GM
    E --> F[Resultados e conclusões]
    GM --> F
```

As verificações de qualidade ocorrem ao longo do processamento, e não somente ao final. Cada arquivo Parquet produzido é recuperado e comparado com o DataFrame correspondente antes da utilização nas etapas seguintes.

## 2. Organização do repositório

```text
brazil-health-workforce-analysis/
├── data/
│   ├── raw/
│   │   ├── ripsa_health_workforce.csv
│   │   └── ibge_municipal_population.csv
│   ├── processed/
│   │   ├── dim_municipio.parquet
│   │   ├── health_integrated.parquet
│   │   └── health_analytical.parquet
│   └── checksums.sha256
├── src/
│   ├── ingestion.py
│   ├── profiling.py
│   ├── transformation.py
│   └── storage.py
├── notebooks/
│   └── mvp.ipynb
├── tests/
├── docs/
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

A estrutura acima destaca os componentes relevantes ao pipeline. Os arquivos de `data/processed/` são gerados durante a execução.

| Componente | Responsabilidade |
|---|---|
| `data/raw` | Preservação dos CSVs originais. |
| `data/processed` | Persistência da dimensão municipal e das bases integrada e analítica. |
| `data/checksums.sha256` | Manifesto de integridade dos CSVs. |
| `src` | Implementação das funções reutilizáveis de processamento. |
| `notebooks` | Configuração do ambiente, execução do pipeline, diagnóstico, análise e visualizações. |
| `tests` | Testes automatizados das funções de processamento. |
| `docs` | Documentação complementar e figuras selecionadas para o relatório. |
| `requirements.txt` | Dependências de execução. |
| `requirements-dev.txt` | Dependências do ambiente de desenvolvimento. |

## 3. Módulos de processamento

| Módulo | Responsabilidade | Funções utilizadas no notebook |
|---|---|---|
| `ingestion.py` | Leitura e preparação inicial das fontes tabulares. | `load_health_data`, `load_ibge_data` |
| `profiling.py` | Perfil dos atributos e estatísticas descritivas. | `profile_columns`, `describe_numeric` |
| `transformation.py` | Construção da dimensão territorial, integração, harmonização ocupacional, mudança de granularidade e cálculo de densidade. | `build_municipality_dimension`, `merge_health_municipalities`, `build_analytical_wide`, `build_analytical_long`, `calculate_density` |
| `storage.py` | Gravação e recuperação de DataFrames em Parquet, incluindo aplicação de esquemas na leitura quando necessário. | `save_parquet`, `load_parquet` |

```mermaid
flowchart TD
    N[mvp.ipynb] --> A[ingestion.py]
    N --> B[profiling.py]
    N --> C[transformation.py]
    N --> D[storage.py]
    N --> E[Análises estatísticas e geográficas]
    A --> R[(CSV)]
    D --> P[(Parquet)]
```

O diagrama representa as chamadas realizadas pelo notebook, não o grafo interno completo de dependências dos módulos. A separação permite testar e reutilizar as transformações sem depender das células responsáveis pela apresentação dos resultados. As análises específicas das hipóteses, as visualizações e o carregamento das malhas geográficas permanecem no notebook.

## 4. Integração territorial

A RIPSA identifica os municípios por códigos de seis dígitos. O IBGE utiliza identificadores de sete dígitos, incluindo o dígito verificador. A dimensão municipal construída a partir do IBGE conserva o código completo (`codigo_ibge`) e utiliza os seis primeiros dígitos como chave de integração (`codigo_municipio`).

```mermaid
erDiagram
    DIM_MUNICIPIO ||--o{ REGISTROS_RIPSA : identifica
    DIM_MUNICIPIO {
        string codigo_municipio PK
        string codigo_ibge
        string nome_municipio
        string uf
        string regiao
        boolean is_capital
    }
    REGISTROS_RIPSA {
        string codigo_municipio PK, FK
        int ano PK
        int populacao_estimada
    }
```

Representação conceitual das chaves; os nomes dos atributos originais da RIPSA não são necessariamente os mesmos utilizados nas tabelas transformadas. As tabelas são DataFrames e arquivos Parquet, não tabelas de um banco relacional.

A relação é de um para muitos da dimensão municipal para a RIPSA (ou `many_to_one` quando a integração parte dos registros de saúde). Cada código da dimensão é único, enquanto a base da RIPSA contém diversos anos para o mesmo município.

O processamento da dimensão exclui linhas que não correspondem a registros municipais válidos. Dos 5.571 municípios identificados na dimensão do IBGE, 5.570 possuem correspondência na base de saúde. Boa Esperança do Norte (MT) está presente na dimensão, mas não na série utilizada da RIPSA.

A integração preserva os 94.690 registros originais de saúde e acrescenta os atributos territoriais, sem utilizar a população do IBGE como denominador. A população estimada da RIPSA é mantida para o cálculo das densidades.

## 5. Estrutura e granularidade dos dados

| Etapa | Registros | Atributos | Unidade de observação |
|---|---:|---:|---|
| RIPSA original | 94.690 | 36 | Município e ano |
| IBGE original | 5.771 | 16 | Exportação da tabela SIDRA, incluindo linhas auxiliares |
| Dimensão municipal | 5.571 | 6 | Município |
| Base integrada | 94.690 | 42 | Município e ano |
| Base analítica wide | 94.690 | 20 | Município e ano |
| Base analítica long | 852.210 | 13 | Município, ano e categoria profissional |
| Base analítica final | 852.210 | 14 | Município, ano e categoria profissional |

Na estrutura wide, cada categoria profissional ocupa uma coluna. Na estrutura long, os quantitativos são reorganizados nas variáveis `categoria_profissional` e `quantidade`. A inclusão de `densidade` completa o esquema final.

```mermaid
flowchart LR
    A[94.690 registros municipais anuais] --> B[9 categorias profissionais]
    B --> C[852.210 registros em formato long]
    C --> D[Indicador de densidade]
```

A transformação não cria novos profissionais nem novas medições: reorganiza os quantitativos já existentes. A chave da base final é formada por `codigo_municipio`, `ano` e `categoria_profissional`.

### 5.1 Harmonização e indicadores

A transformação seleciona as nove categorias investigadas, harmoniza os numeradores médicos e mantém indicadores auxiliares para registros anteriores à instalação municipal (`pre_installation`) e registros com todos os numeradores ocupacionais iguais a zero (`all_zero_numerators`).

A densidade profissional é obtida dividindo o quantitativo registrado pela população estimada da RIPSA e multiplicando por mil. As densidades regionais, estaduais e nacionais são calculadas pela razão entre os totais de profissionais e população, para a mesma categoria e ano. A população repetida no formato long não deve ser somada entre categorias profissionais.

## 6. Persistência

| Arquivo | Conteúdo | Utilização |
|---|---|---|
| `dim_municipio.parquet` | Identificadores e atributos territoriais. | Integração com a RIPSA. |
| `health_integrated.parquet` | Registros de saúde enriquecidos com informações territoriais. | Referência para a construção da base analítica. |
| `health_analytical.parquet` | Nove categorias em formato long, com quantitativos e densidades. | Análise exploratória e reutilização em estudos posteriores. |

O Parquet permite armazenar os dados em formato colunar, com compressão e representação dos tipos de dados. A implementação utiliza PyArrow e aplica esquemas explícitos quando necessário para manter a consistência entre os DataFrames gravados e recuperados.

Os arquivos CSV originais são mantidos separados dos arquivos derivados. As tabelas wide e long intermediárias são construídas em memória; a persistência da base analítica ocorre após o cálculo da densidade.

## 7. Qualidade e integridade

As validações estão distribuídas entre as funções de processamento, os testes automatizados e as células do notebook. Entre as verificações realizadas na execução de referência estão:

- Integridade dos CSVs e das malhas geográficas por SHA-256.
- Inspeção das dimensões, dos tipos, dos valores ausentes e das duplicidades.
- Unicidade das chaves municipais e correspondência territorial.
- Preservação dos atributos e quantitativos originais durante a integração.
- Equivalência dos quantitativos antes e depois da transformação wide–long, inclusive mediante reconstrução da tabela wide.
- Comparação de valores, índices e tipos de dados após a persistência em Parquet.
- Verificação de densidades ausentes, infinitas e negativas.

Na execução de referência, a base analítica apresentou 852.210 registros, sem duplicidades na chave composta e sem densidades ausentes, infinitas ou negativas. Os 100.113 registros de densidade zero foram mantidos. Valores extremos identificados na análise exploratória também foram preservados, com avaliação de sensibilidade às decisões metodológicas.

Essas verificações asseguram a consistência das transformações observadas, mas não certificam a exatidão dos registros administrativos nas fontes originais.

## 8. Processamento geográfico

Os mapas utilizam as malhas simplificadas de regiões, unidades federativas e municípios de 2024, disponibilizadas no projeto `geobr_prep_data`, release `v2.0.0`. Os arquivos são localizados por meio da API de releases do GitHub, baixados, verificados por SHA-256 e lidos com GeoPandas.

```mermaid
flowchart TD
    A[(health_analytical.parquet)] --> B[Indicadores territoriais]
    C[GeoParquet - release v2.0.0] --> D[Leitura e validação das geometrias]
    B --> E[Correspondência territorial]
    D --> E
    E --> F[Reprojeção e mapas coropléticos]
```

A correspondência municipal utiliza os identificadores completos do IBGE. Na execução de referência, os 5.570 municípios da base analítica possuíam geometria correspondente. Três territórios da malha não possuíam dados analíticos e não foram tratados como densidade zero.

As malhas são carregadas para a análise geográfica no notebook e não integram os três arquivos Parquet do pipeline tabular.

## 9. Execução e reprodutibilidade

O notebook pode ser executado em ambiente local ou no Google Colab. No Colab, a inicialização clona ou atualiza o repositório, instala as dependências de execução e disponibiliza os módulos Python. No ambiente local, a execução parte da estrutura existente do projeto e do ambiente virtual configurado.

Os CSVs são obtidos a partir da revisão fixa `ba71e12c2467943bd0b676ac9d6693ec88f850b7`. A integridade é conferida pelo manifesto SHA-256; arquivos locais divergentes não são sobrescritos silenciosamente. A revisão do código em execução e as versões das bibliotecas são registradas no notebook. As dependências declaradas estão em `requirements.txt`.

A versão dos dados está fixada, mas o notebook do Colab utiliza o código da revisão atual do repositório clonado ou atualizado. Para repetir uma execução histórica, é necessário considerar também a revisão do código e o ambiente Python correspondente.

Os testes podem ser executados a partir da raiz do projeto com `python -m pytest -q`. Para instruções de instalação e execução, consultar [Reprodutibilidade](reproducibility.md).

## 10. Escopo da arquitetura

A arquitetura atual atende ao objetivo de análise exploratória e pré-processamento. O notebook é o ponto de entrada do pipeline, e a separação dos módulos permite reutilizar as etapas de transformação e persistência em estudos posteriores.

Não há treinamento de modelos de Machine Learning, serviço de inferência, API ou atualização automatizada das fontes nesta versão. Uma futura etapa de modelagem poderá consumir `health_analytical.parquet`, acrescentando transformações específicas, definição de atributos e estratégias de validação adequadas ao problema escolhido.

Para os resultados e a discussão da pesquisa, consultar o [README](../README.md). Para os detalhes metodológicos e as evidências computacionais, consultar as seções 2 a 8 e 9 a 13 do [notebook do MVP](../notebooks/mvp.ipynb).