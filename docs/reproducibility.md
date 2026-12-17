# Implementação e reprodutibilidade

[Voltar ao relatório](../README.md) · [Notebook completo](../notebooks/mvp.ipynb)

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

O pipeline separa a ingestão, inspeção, transformação e persistência dos dados. O notebook coordena as etapas e reúne as evidências computacionais e interpretações.

```text
brazil-health-workforce-analysis/
├── data/
│   ├── raw/
│   │   ├── ripsa_health_workforce.csv
│   │   └── ibge_municipal_population.csv
│   ├── processed/                 # Gerado durante a execução
│   └── checksums.sha256
├── docs/
│   ├── figures/                   # Figuras selecionadas do notebook
│   └── reproducibility.md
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

Principais arquivos processados: `dim_municipio.parquet`, `health_integrated.parquet` e `health_analytical.parquet`. A estrutura apresentada contempla os arquivos centrais do projeto, não a totalidade dos arquivos do repositório.

## Ambiente de execução

Python · pandas · NumPy · Matplotlib · seaborn · GeoPandas · PyArrow · Apache Parquet · Requests · Jinja2 · pytest · Jupyter · Google Colab · Git

Versões registradas na execução de referência do notebook (seção 2.3):

| Dependência | Versão |
|---|---|
| Python | 3.13.18 |
| pandas | 2.2.3 |
| numpy | 2.4.6 |
| matplotlib | 3.10.0 |
| seaborn | 0.13.2 |
| pyarrow | 23.0.1 |
| requests | 2.34.2 |
| geopandas | 1.2.1 |
| jinja2 | 3.1.6 |

As dependências são declaradas em `requirements.txt` e `requirements-dev.txt`. Consulte esses arquivos para a instalação, em vez de copiar manualmente a tabela.

## Google Colab

1. Abra o [notebook no Colab](https://colab.research.google.com/github/AROLima/brazil-health-workforce-analysis/blob/main/notebooks/mvp.ipynb).
2. Inicie uma sessão limpa com ambiente Python.
3. Execute as células na ordem apresentada.

A inicialização disponibiliza os módulos do repositório, instala as dependências declaradas e configura os caminhos. Os arquivos originais são obtidos por URLs raw do GitHub e verificados por SHA-256. É necessário acesso à internet, mas não são necessárias credenciais pessoais para obter os dados públicos.

## Ambiente local (Linux)

Pré-requisitos: Git, Python compatível com as dependências fixadas, suporte a ambientes virtuais e acesso à internet.

```bash
git clone https://github.com/AROLima/brazil-health-workforce-analysis.git
cd brazil-health-workforce-analysis
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

Abra `notebooks/mvp.ipynb` em um editor compatível com Jupyter, como o VS Code com as extensões Python e Jupyter, selecione o kernel da `.venv` e execute as células em sequência.

## Testes e integridade dos arquivos

A partir da raiz do repositório, com o ambiente virtual ativo:

```bash
python -m pytest -q
sha256sum -c data/checksums.sha256
```

Os testes automatizados complementam as asserções do notebook. O manifesto SHA-256 permite verificar a integridade dos CSVs locais; as malhas geográficas também são verificadas pelo notebook.

## Rastreabilidade

- CSVs associados à revisão [`ba71e12c2467943bd0b676ac9d6693ec88f850b7`](https://github.com/AROLima/brazil-health-workforce-analysis/tree/ba71e12c2467943bd0b676ac9d6693ec88f850b7/data/raw).
- Malhas geográficas de 2024 associadas à [release v2.0.0 do geobr_prep_data](https://github.com/ipea/geobr_prep_data/releases/tag/v2.0.0).
- Verificação dos arquivos de origem por SHA-256.
- Registro da revisão Git e das versões das dependências durante a execução.
- Validação da integração territorial, granularidade, consistência numérica e persistência em Parquet.

A verificação estrutural e computacional não substitui a avaliação das limitações dos dados de origem. As condições de uso e a documentação completa das fontes estão na seção 16 do notebook.

## Figuras do relatório

As sete imagens em `docs/figures/` foram extraídas das saídas PNG armazenadas no notebook revisado com execução completa, sem geração de novos resultados ou alteração visual. As respectivas seções de origem estão identificadas nas legendas do relatório. A versão acadêmica do notebook não foi modificada para a preparação desta documentação.
