# Brazil Health Workforce Analysis

Desigualdades territoriais na distribuição dos profissionais de saúde no Brasil entre 2008 e 2024.

Projeto desenvolvido como parte do MVP da pós-graduação em Ciência de Dados, com foco na análise exploratória e no pré-processamento de dados.

## Motivação

A distribuição dos profissionais de saúde pelo território brasileiro é um problema já discutido na literatura. Embora a quantidade de trabalhadores da saúde tenha aumentado ao longo dos anos, sua distribuição entre os municípios e regiões não é necessariamente proporcional à população.

O estudo *Demografia Médica no Brasil 2025*, coordenado por Scheffer (2025), apresenta diferenças na distribuição dos médicos entre as regiões brasileiras. Em 2024, os municípios do interior da Região Sudeste apresentavam uma razão de 2,64 registros médicos por mil habitantes, enquanto no interior da Região Norte essa razão era de 0,75.

| Região | Registros médicos por mil habitantes no interior |
|---|---:|
| Norte | 0,75 |
| Nordeste | 0,95 |
| Centro-Oeste | 1,58 |
| Sul | 2,35 |
| Sudeste | 2,64 |
| Brasil | 1,90 |

*Fonte: Scheffer (2025), Demografia Médica no Brasil 2025, Tabela 5. Dados de 2024, excluindo as capitais.*

Essas diferenças também foram investigadas por Campoy et al. (2020), considerando médicos, enfermeiros, cirurgiões-dentistas e técnicos de enfermagem no SUS e na saúde suplementar.

Outros trabalhos, como o de Vasconcelos, Sousa e Santos (2015), sobre a distribuição de nutricionistas na atenção básica, e o de Carvalho et al. (2026), sobre a evolução da força de trabalho na atenção básica brasileira, ampliam a discussão para além da medicina.

A partir desses estudos, surgiu o interesse em investigar se as desigualdades territoriais observadas na distribuição dos médicos também estão presentes em outras profissões da saúde e como essas diferenças evoluíram ao longo do tempo.

## Objetivo

Analisar a distribuição de diferentes categorias de trabalhadores da saúde nos municípios brasileiros entre 2008 e 2024, considerando a disponibilidade desses profissionais em relação à população e a evolução das diferenças territoriais.

O trabalho possui caráter exploratório e descritivo, sem treinamento de modelos de aprendizado de máquina.

## Perguntas de investigação

- **H1:** Como a densidade de profissionais de saúde varia entre as cinco regiões brasileiras?
- **H2:** As capitais apresentam maior densidade de profissionais de saúde do que os municípios do interior?
- **H3:** As desigualdades territoriais na disponibilidade de profissionais de saúde diminuíram entre 2008 e 2024?
- **H4:** Quais categorias profissionais apresentam maior desigualdade na distribuição territorial?
- **H5:** Existe associação entre o tamanho da população municipal e a densidade de profissionais de saúde?

## Categorias profissionais

A análise será realizada sobre nove grupos de trabalhadores da saúde:

- Médicos;
- Enfermeiros;
- Técnicos e auxiliares de enfermagem;
- Cirurgiões-dentistas;
- Psicólogos e psicanalistas;
- Fisioterapeutas;
- Nutricionistas;
- Farmacêuticos;
- Agentes de saúde.

A seleção busca contemplar diferentes áreas de atuação, permitindo comparar seus padrões de distribuição territorial.

A composição do grupo de médicos será definida após a análise da metodologia de contabilização das categorias médicas na RIPSA.

## Fontes de dados

### RIPSA — Ministério da Saúde

A principal fonte do projeto é o indicador REC.1.01 — Trabalhadores da saúde por população, disponibilizado pela Rede Interagencial de Informações para a Saúde.

| Característica | Descrição |
|---|---|
| Período | 2008–2024 |
| Registros | 94.690 |
| Atributos | 36 |
| Municípios | 5.570 |
| Unidade de observação | Município por ano |
| Formato | CSV |

A base contém os quantitativos de trabalhadores por categoria profissional e as estimativas populacionais utilizadas no cálculo dos indicadores.

- [Dataset original](https://dadosabertos.saude.gov.br/dataset/ripsa-recursos-dimensao-1-recursos-humanos/resource/ripsa003rc_csv)

### IBGE — SIDRA

A tabela 6579 do SIDRA, referente às estimativas da população residente, será utilizada principalmente para associar os códigos municipais da RIPSA aos nomes dos municípios brasileiros.

A população utilizada na análise será a disponibilizada pela própria RIPSA, mantendo a referência populacional da fonte principal e a continuidade da série histórica.

- [Tabela 6579](https://sidra.ibge.gov.br/tabela/6579)

Informações sobre os arquivos, formatos e obtenção dos dados estão disponíveis em [data/README.md](data/README.md).

## Integração dos dados

Os códigos municipais da RIPSA possuem seis dígitos, enquanto os códigos do IBGE possuem sete.

A integração será realizada utilizando os seis primeiros dígitos do código do IBGE como chave auxiliar, preservando o identificador original.

| Município | IBGE | RIPSA |
|---|---|---|
| Rio de Janeiro | 3304557 | 330455 |
| São Paulo | 3550308 | 355030 |
| Salvador | 2927408 | 292740 |

A relação entre as bases é de um para muitos, pois cada município possui vários registros anuais na RIPSA.

Durante a integração serão verificadas a unicidade dos identificadores, a correspondência entre os municípios e a preservação dos registros da base principal.

## Indicadores

O principal indicador utilizado na análise será a quantidade de trabalhadores de determinada categoria por mil habitantes.

$$
D = \frac{Q}{P} \times 1000
$$

Onde:

- D: densidade de trabalhadores;
- Q: quantidade de trabalhadores da categoria;
- P: população estimada do município.

Para calcular a densidade de uma região, serão utilizadas as somas dos quantitativos de trabalhadores e das populações dos municípios, considerando o mesmo ano e categoria profissional.

Também serão comparadas a densidade regional e a média das densidades municipais, uma vez que essas medidas atribuem pesos diferentes aos municípios.

Outras medidas estatísticas serão definidas durante a análise exploratória.

## Arquitetura

O projeto está organizado como um pipeline de dados. As funções de leitura, transformação e validação são mantidas em módulos Python, enquanto o notebook reúne a análise e a apresentação dos resultados.

```mermaid
flowchart TD
    A[RIPSA] --> C[Ingestão]
    B[IBGE] --> C
    C --> D[Diagnóstico]
    D --> E[Limpeza e integração]
    E --> F[Validação]
    F --> G[Dataset analítico]
    G --> H[Análise exploratória]
    H --> I[Pré-processamento final]
    I --> J[Relatório]
```

Os arquivos originais são preservados, permitindo comparar os dados antes e depois das transformações. As verificações de qualidade acontecem ao longo do processamento.

Mais detalhes em [docs/architecture.md](docs/architecture.md).

## Estrutura do projeto

```text
.
├── data/
│   ├── raw/
│   ├── processed/
│   └── README.md
├── docs/
│   └── architecture.md
├── notebooks/
│   └── mvp.ipynb
├── src/
│   ├── __init__.py
│   └── ingestion.py
├── tests/
│   └── test_ingestion.py
├── .gitignore
├── .python-version
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## Acesso ao trabalho

- [Notebook do MVP](notebooks/mvp.ipynb)
- [Documentação da arquitetura](docs/architecture.md)
- [Documentação dos dados](data/README.md)
- [Código-fonte](src/)
- [Testes automatizados](tests/)

O notebook contém o relatório principal do projeto. O link para execução no Google Colab será disponibilizado após a validação nesse ambiente.

## Ambiente de desenvolvimento

O projeto está sendo desenvolvido no Fedora Linux, utilizando Python 3.15.2 e Visual Studio Code.

Principais bibliotecas:

- Pandas;
- NumPy;
- Matplotlib;
- Seaborn;
- Pytest;
- Requests.

As versões das dependências utilizadas serão registradas no notebook.

## Execução local

Crie e ative um ambiente virtual na raiz do projeto:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instale as dependências:

```bash
python -m pip install -r requirements-dev.txt
```

Registre o kernel do Jupyter:

```bash
python -m ipykernel install --user \
    --name brazil-health-workforce \
    --display-name "Python (Brazil Health Workforce)"
```

Os arquivos de origem devem estar localizados em:

```text
data/raw/ripsa_health_workforce.csv
data/raw/ibge_municipal_population.csv
```

Abra o arquivo `notebooks/mvp.ipynb`, selecione o kernel correspondente e execute as células na ordem apresentada.

A disponibilização pública dos arquivos e a configuração da execução no Google Colab ainda estão em desenvolvimento.

## Testes

Os testes automatizados podem ser executados na raiz do projeto:

```bash
python -m pytest -v
```

Os testes verificam o comportamento das funções de processamento. Também serão realizadas verificações de integridade sobre os dados durante a execução do notebook.

## Limitações

A quantidade de trabalhadores por habitante não representa diretamente a capacidade de atendimento dos serviços de saúde.

É necessário considerar fatores como a carga horária dos profissionais, os critérios de contabilização dos trabalhadores, a infraestrutura disponível e o atendimento de pacientes provenientes de outros municípios.

As alterações territoriais ocorridas entre 2008 e 2024 também precisam ser consideradas nas comparações históricas.

Os resultados obtidos a partir da RIPSA não serão necessariamente equivalentes aos apresentados na Demografia Médica, devido às diferenças entre as fontes e suas metodologias.

## Andamento

- [x] Definição do problema e das perguntas de investigação
- [x] Seleção das fontes de dados
- [x] Fundamentação bibliográfica inicial
- [x] Configuração do ambiente de desenvolvimento
- [ ] Ingestão dos dados
- [ ] Diagnóstico e dicionário de dados
- [ ] Limpeza e integração
- [ ] Análise exploratória
- [ ] Pré-processamento e validação
- [ ] Conclusões
- [ ] Validação no Google Colab

## Referências

### Fundamentação

CAMPOY, L. T. et al. A distribuição espacial e a tendência temporal de recursos humanos para o Sistema Único de Saúde e para a Saúde Suplementar, Brasil, 2005 a 2016. *Epidemiologia e Serviços de Saúde*, v. 29, n. 2, 2020.  
https://doi.org/10.5123/S1679-49742020000200020

CARVALHO, M. N. et al. Dinâmica da força de trabalho da atenção básica de saúde no Brasil: 2013–2023. *Ciência & Saúde Coletiva*, v. 31, n. 6, 2026.  
https://doi.org/10.1590/1413-81232026316.04882026

SCHEFFER, M. (coord.). *Demografia Médica no Brasil 2025*. Brasília: Ministério da Saúde, Faculdade de Medicina da Universidade de São Paulo e Associação Médica Brasileira, 2025. 446 p.  
https://bvsms.saude.gov.br/bvs/publicacoes/demografia_medica_brasil_2025.pdf

VASCONCELOS, I. A. L.; SOUSA, M. F.; SANTOS, L. M. P. Evolução do quantitativo de nutricionistas na Atenção Básica do Brasil: a contribuição dos Núcleos de Apoio à Saúde da Família e da Estratégia Saúde da Família de 2007 a 2013. *Revista de Nutrição*, v. 28, n. 4, p. 431–450, 2015.  
https://doi.org/10.1590/1415-52732015000400009

### Dados

MINISTÉRIO DA SAÚDE. RIPSA — REC.1.01. Trabalhadores da saúde por população.  
https://dadosabertos.saude.gov.br/dataset/ripsa-recursos-dimensao-1-recursos-humanos/resource/ripsa003rc_csv

IBGE. SIDRA — Tabela 6579. População residente estimada.  
https://sidra.ibge.gov.br/tabela/6579

