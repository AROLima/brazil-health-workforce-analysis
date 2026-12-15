# Brazil Health Workforce Analysis

**Desigualdades territoriais na distribuição dos profissionais de saúde no Brasil (2008–2024)**

MVP acadêmico de análise exploratória e pré-processamento de dados, desenvolvido em Python. O projeto investiga a distribuição territorial da força de trabalho em saúde, sua evolução histórica e as diferenças entre categorias profissionais.

[![Abrir no Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AROLima/brazil-health-workforce-analysis/blob/main/notebooks/mvp.ipynb)

**[Consultar o notebook completo](notebooks/mvp.ipynb)** — relatório da pesquisa, com código, resultados, interpretações, decisões metodológicas e referências.

## Escopo

| Indicador | Cobertura |
|---|---:|
| Período | 2008–2024 |
| Municípios analisados | 5.570 |
| Categorias profissionais | 9 |
| Registros da RIPSA | 94.690 |
| Observações analíticas | 852.210 |

A unidade de observação da base analítica é a combinação de município, ano e categoria profissional. A abordagem é exploratória e descritiva, sem treinamento de modelos preditivos.

## Perguntas de investigação

| ID | Pergunta |
|---|---|
| H1 | Como a densidade profissional varia entre as cinco regiões brasileiras? |
| H2 | As capitais apresentam maiores densidades que os demais municípios? |
| H3 | As desigualdades territoriais diminuíram entre 2008 e 2024? |
| H4 | Quais categorias profissionais apresentam maior desigualdade territorial? |
| H5 | Existe associação entre população municipal e densidade profissional? |

## Fontes de dados

| Fonte | Utilização |
|---|---|
| [RIPSA — REC.1.01](https://dadosabertos.saude.gov.br/dataset/ripsa-recursos-dimensao-1-recursos-humanos/resource/ripsa003rc_csv) | Quantitativos de trabalhadores da saúde e população estimada |
| [IBGE — SIDRA, tabela 6579](https://sidra.ibge.gov.br/tabela/6579) | Identificação dos municípios e enriquecimento territorial |
| [geobr_prep_data — v2.0.0](https://github.com/ipea/geobr_prep_data/releases/tag/v2.0.0) | Malhas geográficas regionais, estaduais e municipais de 2024 |

A população utilizada no cálculo das densidades provém da RIPSA. Os valores populacionais da tabela SIDRA não são utilizados como denominador. As fontes originais devem ser consultadas quanto às respectivas condições de uso e redistribuição.

## Arquitetura e fluxo de dados

```mermaid
flowchart TD
    A[CSV RIPSA] --> C[Ingestão e validação]
    B[CSV IBGE] --> C
    C --> D[Integração territorial]
    D --> E[Harmonização ocupacional]
    E --> F[Base analítica em formato longo]
    F --> G[Persistência em Parquet]
    G --> H[Análise exploratória e hipóteses]
    I[Malhas GeoParquet] --> J[Mapas coropléticos]
    H --> J
    H --> K[Conclusões]
    J --> K
```

O pipeline separa as responsabilidades de ingestão, inspeção, transformação e armazenamento. O notebook coordena essas etapas e apresenta os resultados das análises.

```text
brazil-health-workforce-analysis/
├── data/
│   ├── raw/
│   │   ├── ripsa_health_workforce.csv
│   │   └── ibge_municipal_population.csv
│   ├── processed/                 # Gerado durante a execução
│   └── checksums.sha256
├── notebooks/
│   └── mvp.ipynb
├── src/
│   ├── ingestion.py
│   ├── profiling.py
│   ├── transformation.py
│   └── storage.py
├── tests/
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

Os principais arquivos processados são `dim_municipio.parquet`, `health_integrated.parquet` e `health_analytical.parquet`.

## Metodologia

A densidade de cada categoria profissional é calculada pela razão entre o quantitativo registrado e a população, multiplicada por 1.000. Para territórios agregados, utiliza-se a razão entre as somas dos quantitativos e das populações, equivalente à média das densidades municipais ponderada pela população.

A densidade relativa corresponde à densidade territorial dividida pela densidade nacional da mesma categoria e do mesmo ano. O valor 1 indica igualdade com a referência nacional, não suficiência assistencial.

O pré-processamento inclui validação de códigos municipais, harmonização dos numeradores médicos, identificação de registros anteriores à instalação municipal, transformação para formato longo e cálculo dos indicadores. Valores extremos são identificados pelo IQR e preservados na base principal. Análises de sensibilidade avaliam o impacto de decisões metodológicas.

A análise contempla estatísticas descritivas, séries históricas, diferenças absolutas e relativas, coeficientes de variação, correlações de Pearson e Spearman e mapas coropléticos em três escalas territoriais.

## Principais resultados

| Hipótese | Síntese das evidências |
|---|---|
| H1 | Em 2024, sete categorias apresentaram as maiores densidades no Sul ou Sudeste e seis apresentaram as menores densidades no Norte. |
| H2 | A densidade médica nas capitais foi aproximadamente 2,10 vezes a dos demais municípios em 2024. |
| H3 | Entre 2008 e 2024, a diferença absoluta regional aumentou em oito categorias, enquanto a razão entre os extremos diminuiu em sete. |
| H4 | Médicos, agentes de saúde e psicólogos e psicanalistas destacaram-se entre as categorias mais desiguais, dependendo da métrica. |
| H5 | As correlações de 2024 apresentaram baixa magnitude, sem evidência de associação positiva generalizada. |

A expansão da disponibilidade profissional não implica necessariamente uma distribuição territorial mais equilibrada. Os resultados são descritivos e não estabelecem causalidade.

## Tecnologias

Python · pandas · NumPy · Matplotlib · seaborn · GeoPandas · PyArrow · Apache Parquet · Requests · Jinja2 · pytest · Jupyter · Google Colab · Git

## Como executar

### Google Colab

1. Abra o [notebook no Colab](https://colab.research.google.com/github/AROLima/brazil-health-workforce-analysis/blob/main/notebooks/mvp.ipynb).
2. Inicie uma sessão limpa com ambiente Python.
3. Execute todas as células na ordem apresentada.

A inicialização disponibiliza os módulos do repositório, instala as dependências declaradas e configura os caminhos. Os arquivos originais são obtidos por URLs raw do GitHub e verificados por SHA-256. É necessário acesso à internet, mas não são necessárias credenciais pessoais para obter os dados públicos.

### Ambiente local (Linux)

Pré-requisitos: Git, Python com suporte a ambientes virtuais e acesso à internet. Consulte a seção 2.3 do notebook para as versões registradas na execução de referência.

```bash
git clone https://github.com/AROLima/brazil-health-workforce-analysis.git
cd brazil-health-workforce-analysis
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

Abra `notebooks/mvp.ipynb` em um editor compatível com Jupyter, como o VS Code com suas extensões de Python e Jupyter, selecione o kernel da `.venv` e execute as células em sequência.

### Testes e integridade dos arquivos

A partir da raiz do repositório, com o ambiente virtual ativo:

```bash
python -m pytest -q
sha256sum -c data/checksums.sha256
```

Os testes automatizados complementam as asserções do notebook. O manifesto SHA-256 permite verificar a integridade dos CSVs locais; as malhas geográficas também são verificadas pelo notebook.

## Reprodutibilidade

- CSVs associados à revisão `ba71e12` do repositório.
- Malhas geográficas associadas à release `v2.0.0` do `geobr_prep_data`.
- Verificação de integridade dos arquivos de origem por SHA-256.
- Registro da revisão Git e das versões das dependências durante a execução.
- Validação da estrutura e da persistência das bases processadas.

## Limitações

Os quantitativos representam registros administrativos, não necessariamente profissionais únicos. Alterações nas classificações ocupacionais podem comprometer a comparabilidade histórica, especialmente entre os agentes de saúde. A densidade mede disponibilidade registrada, não acesso efetivo ou adequação às necessidades assistenciais. Indicadores agregados podem ocultar diferenças internas aos territórios.

As referências completas, o dicionário de dados e as decisões metodológicas encontram-se no [notebook da pesquisa](notebooks/mvp.ipynb).

### Ambiente de execução validado

- Ambiente: Google Colab
- Python: 3.13.18
- Dependências: versões especificadas em `requirements.txt`
- Execução integral do notebook: concluída sem erros
- Data da validação: 15 de dezembro de 2026