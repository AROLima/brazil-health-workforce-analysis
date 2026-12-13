# Brazil Health Workforce Analysis

Análise exploratória da distribuição de profissionais de saúde nos municípios brasileiros entre 2008 e 2024.

O projeto foi iniciado como parte do MVP acadêmico da pós-graduação em Ciência de Dados e busca investigar as diferenças na disponibilidade de profissionais de saúde entre municípios, estados e regiões do Brasil, considerando suas respectivas populações.

## Objetivos

- Analisar a distribuição geográfica dos profissionais de saúde.
- Comparar a disponibilidade de profissionais em relação à população.
- Investigar a evolução das desigualdades territoriais entre 2008 e 2024.

## Dados

O projeto utiliza duas fontes públicas:

- [RIPSA — Ministério da Saúde](https://dadosabertos.saude.gov.br/): quantitativos de profissionais de saúde e estimativas populacionais.
- [IBGE — SIDRA](https://sidra.ibge.gov.br/tabela/6579): códigos e nomes dos municípios brasileiros.

A população utilizada no cálculo dos indicadores será a disponibilizada pela própria RIPSA. Os dados do IBGE serão utilizados para complementar a identificação dos municípios.

## Estrutura do projeto

```text
.
├── data/
│   ├── raw/
│   └── processed/
├── docs/
├── notebooks/
├── src/
├── tests/
├── .gitignore
└── README.md
```

Os dados originais são mantidos separados dos dados processados. As funções de processamento e validação serão desenvolvidas em `src/`, enquanto o notebook concentrará a análise e a apresentação dos resultados.

## Tecnologias

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Pytest
- Jupyter Notebook

## Documentação

- [Arquitetura do projeto](docs/architecture.md)

## Ambiente de desenvolvimento

- Python 3.15.2
- Fedora Linux
- Visual Studio Code
- Jupyter Notebook

## Status

Em desenvolvimento.