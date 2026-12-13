# Brazil Health Workforce Analysis

Desigualdades territoriais na distribuição dos profissionais de saúde no Brasil entre 2008 e 2024.

Projeto desenvolvido como parte do MVP da pós-graduação em Ciência de Dados, com foco na análise exploratória, integração e pré-processamento de dados.

## Motivação

A distribuição dos profissionais de saúde pelo território brasileiro é um problema discutido na literatura. A quantidade de trabalhadores disponíveis em determinada localidade não é necessariamente proporcional à sua população, tornando relevante investigar as diferenças entre municípios, estados e regiões.

O estudo *Demografia Médica no Brasil 2025*, coordenado por Scheffer (2025), apresenta diferenças expressivas na distribuição dos médicos entre as regiões brasileiras.

| Região | Razão de médicos por mil habitantes no interior |
|---|---:|
| Norte | 0,75 |
| Nordeste | 0,95 |
| Centro-Oeste | 1,58 |
| Sul | 2,35 |
| Sudeste | 2,64 |
| Brasil | 1,90 |

*Fonte: Scheffer (2025), Demografia Médica no Brasil 2025, Tabela 5. Dados referentes a 2024, excluindo as capitais.*

As desigualdades territoriais também foram investigadas por Campoy et al. (2020), considerando a distribuição de médicos, enfermeiros, cirurgiões-dentistas e técnicos de enfermagem no SUS e na saúde suplementar entre 2005 e 2016.

Outros trabalhos, como o de Vasconcelos, Sousa e Santos (2015), sobre a evolução do quantitativo de nutricionistas na atenção básica, e o de Carvalho et al. (2026), sobre a dinâmica da força de trabalho na atenção básica brasileira, ampliam essa discussão para além da medicina.

A partir desses estudos, surgiu o interesse em investigar se as desigualdades observadas na distribuição dos médicos também estão presentes em outras profissões da saúde e como essas diferenças evoluíram ao longo do tempo.

## Objetivo

Analisar a distribuição territorial de diferentes categorias de trabalhadores da saúde nos municípios brasileiros entre 2008 e 2024, considerando sua disponibilidade em relação à população e a evolução das desigualdades territoriais.

O trabalho possui caráter exploratório e descritivo, sem treinamento de modelos de aprendizado de máquina.

## Perguntas de investigação

- **H1:** Como a densidade de profissionais de saúde varia entre as cinco regiões brasileiras?
- **H2:** As capitais apresentam maior densidade de profissionais de saúde do que os municípios do interior?
- **H3:** As desigualdades territoriais na disponibilidade de profissionais de saúde diminuíram entre 2008 e 2024?
- **H4:** Quais categorias profissionais apresentam maior desigualdade na distribuição territorial?
- **H5:** Existe associação entre o tamanho da população municipal e a densidade de profissionais de saúde?

## Categorias profissionais

O recorte da pesquisa contempla nove categorias profissionais:

- Médicos;
- Enfermeiros;
- Técnicos e auxiliares de enfermagem;
- Cirurgiões-dentistas;
- Psicólogos e psicanalistas;
- Fisioterapeutas;
- Nutricionistas;
- Farmacêuticos;
- Agentes de saúde, conforme classificação da RIPSA.

A seleção contempla diferentes áreas de atuação, incluindo assistência clínica, saúde mental, reabilitação, alimentação e nutrição, assistência farmacêutica e saúde comunitária.

As demais categorias disponíveis na fonte original são preservadas na base integrada, mas não fazem parte do recorte principal da pesquisa.

## Fontes de dados

### RIPSA — Ministério da Saúde

A principal fonte do projeto é o indicador REC.1.01 — Trabalhadores da saúde por população, disponibilizado pela Rede Interagencial de Informações para a Saúde.

| Característica | Descrição |
|---|---|
| Indicador | REC.1.01 |
| Período | 2008–2024 |
| Registros | 94.690 |
| Atributos | 36 |
| Unidades territoriais representadas | 5.570 |
| Categorias ocupacionais originais | 31 |
| Unidade de observação | Município por ano |
| Formato original | CSV |

A base contém os quantitativos de trabalhadores por categoria ocupacional, a população estimada dos municípios e o multiplicador utilizado no cálculo dos indicadores.

- [Dataset original](https://dadosabertos.saude.gov.br/dataset/ripsa-recursos-dimensao-1-recursos-humanos/resource/ripsa003rc_csv)
- [Download dos dados](https://demas-dados-abertos.s3.amazonaws.com/csv/ripsa003rc.csv.zip)
- [Fichas de qualificação dos indicadores](https://doi.org/10.5281/zenodo.18272779)

### IBGE — SIDRA

A tabela 6579 do SIDRA, referente às estimativas da população residente, foi utilizada para associar os códigos municipais da RIPSA aos nomes dos municípios e seus respectivos atributos territoriais.

| Característica | Descrição |
|---|---|
| Tabela | 6579 |
| Linhas carregadas | 5.771 |
| Registros municipais | 5.571 |
| Informações complementares | 200 |
| Atributos | 16 |
| Formato original | CSV |

A população utilizada no cálculo dos indicadores é aquela disponibilizada pela própria RIPSA, preservando a referência populacional da fonte principal.

- [SIDRA — Tabela 6579](https://sidra.ibge.gov.br/tabela/6579)
- [IBGE — Códigos dos municípios](https://www.ibge.gov.br/explica/codigos-dos-municipios.php)

Informações complementares sobre os arquivos estão disponíveis em [data/README.md](data/README.md).

## Diagnóstico de qualidade

Durante a inspeção inicial, foram realizadas verificações de estrutura, tipos de dados, valores ausentes, duplicidades, identificadores municipais, cobertura temporal e estatísticas descritivas.

| Verificação | RIPSA | IBGE |
|---|---:|---:|
| Registros carregados | 94.690 | 5.771 |
| Atributos | 36 | 16 |
| Linhas duplicadas | 0 | 27 |
| Códigos no formato esperado | 94.690 | 5.571 |
| Linhas fora do formato esperado | 0 | 200 |

Na RIPSA, não foram identificadas duplicidades na combinação entre município e ano, valores populacionais ausentes, negativos ou iguais a zero.

As duplicidades encontradas na exportação do IBGE estavam presentes nas informações complementares do arquivo. Após a seleção dos registros municipais, não foram identificados códigos duplicados ou nomes ausentes.

## Transformação e integração

### Dimensão municipal

A dimensão municipal foi construída a partir dos registros do IBGE, selecionando os identificadores de sete dígitos e derivando os atributos territoriais necessários à pesquisa.

| Atributo | Descrição |
|---|---|
| `codigo_municipio` | Identificador de seis dígitos utilizado na integração |
| `codigo_ibge` | Identificador completo de sete dígitos |
| `nome_municipio` | Nome do município |
| `uf` | Unidade federativa |
| `regiao` | Grande região geográfica |
| `is_capital` | Identificação das capitais |

A dimensão contém 5.571 unidades territoriais, 27 unidades federativas, cinco regiões e 27 capitais, sem códigos duplicados ou valores ausentes.

### Integração territorial

Os códigos municipais da RIPSA possuem seis dígitos, enquanto os códigos do IBGE possuem sete.

A integração foi realizada utilizando os seis primeiros dígitos do código do IBGE como chave auxiliar, preservando o identificador original.

| Município | Código RIPSA | Código IBGE |
|---|---|---|
| Rio de Janeiro | 330455 | 3304557 |
| São Paulo | 355030 | 3550308 |
| Salvador | 292740 | 2927408 |

A relação entre a dimensão municipal e a base de saúde é de um para muitos, pois cada município possui registros correspondentes a diferentes anos.

A integração preservou todos os 94.690 registros e os 36 atributos originais da RIPSA, acrescentando seis atributos territoriais.

| Região | Unidades territoriais | Registros anuais | Capitais |
|---|---:|---:|---:|
| Norte | 450 | 7.650 | 7 |
| Nordeste | 1.794 | 30.498 | 9 |
| Centro-Oeste | 467 | 7.939 | 4 |
| Sudeste | 1.668 | 28.356 | 4 |
| Sul | 1.191 | 20.247 | 3 |
| **Total** | **5.570** | **94.690** | **27** |

Boa Esperança do Norte (MT) foi a única unidade territorial presente na dimensão municipal sem registros correspondentes na RIPSA. Não foram gerados registros artificiais para essa localidade.

## Decisões de pré-processamento

### Seleção dos registros municipais do IBGE

A exportação do SIDRA contém informações complementares, como notas metodológicas e referências à fonte dos dados.

Em vez de remover indiscriminadamente valores ausentes e duplicidades, foram selecionadas as linhas que apresentam identificadores municipais de sete dígitos.

O procedimento reduziu a quantidade de linhas de 5.771 para 5.571, sem duplicidades ou nomes ausentes entre os registros selecionados.

### Cobertura territorial histórica

Durante o diagnóstico, foram identificados 40 registros municipais anuais em que todos os numeradores profissionais originais são iguais a zero.

Entre esses registros, 25 correspondem ao período anterior à instalação administrativa de cinco municípios em 2013.

| Município | UF | Código RIPSA |
|---|---|---|
| Mojuí dos Campos | PA | 150475 |
| Pescaria Brava | SC | 421265 |
| Balneário Rincão | SC | 422000 |
| Pinto Bandeira | RS | 431454 |
| Paraíso das Águas | MS | 500627 |

Foram comparadas duas alternativas de tratamento: manter os registros originais ou excluir aqueles anteriores à instalação administrativa.

A comparação considerou os totais populacionais anuais e a densidade nacional de nutricionistas por mil habitantes.

| Ano | População desconsiderada na exclusão | Diferença relativa |
|---|---:|---:|
| 2008 | 41.612 | 0,0217% |
| 2009 | 41.993 | 0,0217% |
| 2010 | 42.516 | 0,0218% |
| 2011 | 43.295 | 0,0221% |
| 2012 | 44.334 | 0,0224% |

A maior diferença absoluta observada na densidade nacional de nutricionistas foi de aproximadamente 0,000020 trabalhadores por mil habitantes, em 2012.

Os registros foram preservados no dataset analítico e identificados pelas seguintes variáveis:

- `pre_installation`: identifica os 25 registros anteriores à instalação dos cinco municípios investigados.
- `all_zero_numerators`: identifica os 40 registros em que todos os numeradores profissionais originais são iguais a zero.

Essas variáveis permitem realizar análises de sensibilidade sem excluir permanentemente informações da base.

A comparação inicial foi realizada em escala nacional e para uma categoria profissional, não sendo suficiente para determinar o impacto em todas as análises territoriais.

### Harmonização das categorias médicas

A base da RIPSA apresenta quatro numeradores relacionados às famílias ocupacionais médicas.

| Código CBO | Família ocupacional |
|---|---|
| 2231 | Médicos — classificação geral |
| 2251 | Médicos clínicos |
| 2252 | Médicos em especialidades cirúrgicas |
| 2253 | Médicos em medicina diagnóstica e terapêutica |

A inspeção da série histórica identificou uma mudança na distribuição dos quantitativos entre essas categorias a partir de 2012.

Para construir uma variável médica agregada, foram somados os quatro numeradores.

| Ano | Classificação anterior | Quantitativo agregado |
|---|---:|---:|
| 2008 | 406.296 | 406.296 |
| 2011 | 482.273 | 482.273 |
| 2012 | 18.255 | 498.171 |
| 2024 | 45.877 | 827.799 |

A implementação foi validada mediante comparação com os resultados obtidos no diagnóstico inicial.

O quantitativo agregado não representa necessariamente indivíduos distintos, devido à possibilidade de sobreposição entre categorias ocupacionais e localidades de atuação.

## Construção do dataset analítico

A base integrada foi transformada para selecionar os atributos relevantes às perguntas de investigação.

Inicialmente, foi construída uma tabela no formato wide, mantendo uma linha por município e ano e uma coluna para cada categoria profissional.

Posteriormente, os atributos profissionais foram transformados para o formato long utilizando `pandas.melt()`.

| Etapa | Registros | Atributos |
|---|---:|---:|
| RIPSA original | 94.690 | 36 |
| Base integrada | 94.690 | 42 |
| Dataset analítico wide | 94.690 | 20 |
| Dataset analítico long | 852.210 | 13 |
| Dataset analítico com densidades | 852.210 | 14 |

A unidade de observação do dataset analítico passou a ser a combinação entre município, ano e categoria profissional.

A transformação foi validada por meio da comparação dos totais profissionais e da reconstrução da tabela wide com `pandas.pivot()`, verificando a preservação individual dos quantitativos.

### Indicador de densidade

O principal indicador utilizado na pesquisa é o quantitativo de trabalhadores por mil habitantes.

$$
D = \frac{Q}{P} \times 1000
$$

Onde:

- D: densidade profissional;
- Q: quantitativo de trabalhadores da categoria;
- P: população estimada.

Para agregações estaduais, regionais e nacionais, será utilizada a soma dos quantitativos profissionais dividida pela soma das populações correspondentes, respeitando o ano e a categoria profissional.

A média das densidades municipais também será investigada, considerando que representa uma medida diferente da densidade agregada ponderada pela população.

### Validação do dataset analítico

| Verificação | Resultado |
|---|---:|
| Registros | 852.210 |
| Atributos | 14 |
| Categorias profissionais | 9 |
| Chaves compostas duplicadas | 0 |
| Valores ausentes | 0 |
| Densidades negativas | 0 |
| Densidades infinitas | 0 |
| Densidades iguais a zero | 100.113 |
| Densidade mínima | 0 |
| Densidade máxima | 73,18142 |

Os valores extremos e as densidades iguais a zero serão investigados durante a análise exploratória, sem exclusão ou substituição automática.

O esquema dos atributos, seus tipos e regras de integridade estão documentados em [docs/data_dictionary.md](docs/data_dictionary.md).

## Arquitetura

O projeto está organizado como um pipeline de dados, separando o carregamento, diagnóstico, transformação e armazenamento em módulos Python reutilizáveis.

O notebook coordena a execução do pipeline e reúne os resultados, as visualizações e as interpretações da pesquisa.

```mermaid
flowchart TD
    A[RIPSA CSV] --> C[Ingestão]
    B[IBGE CSV] --> C
    C --> D[Diagnóstico de qualidade]
    D --> E[Dimensão municipal]
    E --> F[(dim_municipio.parquet)]
    D --> G[Integração territorial]
    F --> G
    G --> H[(health_integrated.parquet)]
    H --> I[Seleção e harmonização]
    I --> J[Dataset wide]
    J --> K[Dataset long]
    K --> L[Cálculo das densidades]
    L --> M[Validação de integridade]
    M --> N[(health_analytical.parquet)]
    N --> O[Análise exploratória]
    O --> P[Conclusões]
```

### Módulos

| Módulo | Responsabilidade |
|---|---|
| `ingestion.py` | Carregamento dos dados originais |
| `profiling.py` | Diagnóstico de qualidade e estatísticas descritivas |
| `transformation.py` | Integração, harmonização, transformação estrutural e cálculo de indicadores |
| `storage.py` | Persistência e recuperação dos dados processados |

Mais informações sobre a arquitetura estão disponíveis em [docs/architecture.md](docs/architecture.md).

## Persistência dos dados

Os principais produtos do pipeline são armazenados no formato Apache Parquet, utilizando PyArrow e compressão Snappy.

| Arquivo | Registros | Atributos | Tamanho aproximado |
|---|---:|---:|---:|
| `dim_municipio.parquet` | 5.571 | 6 | 128,15 KiB |
| `health_integrated.parquet` | 94.690 | 42 | 2,93 MiB |
| `health_analytical.parquet` | 852.210 | 14 | 12,36 MiB |

A utilização do formato Parquet permite armazenar os dados em formato colunar, preservar seus tipos e reutilizar os resultados das transformações.

Foram definidos esquemas explícitos para a dimensão municipal e o dataset analítico, garantindo a padronização dos atributos durante o processamento e a recuperação dos arquivos.

As três tabelas foram submetidas a verificações de integridade após a persistência, incluindo a comparação dos valores e tipos de dados.

Os arquivos processados são reproduzíveis a partir dos dados originais e não são versionados no Git.

## Estrutura do projeto

```text
.
├── data/
│   ├── raw/
│   │   ├── ripsa_health_workforce.csv
│   │   └── ibge_municipal_population.csv
│   ├── processed/
│   │   ├── dim_municipio.parquet
│   │   ├── health_integrated.parquet
│   │   └── health_analytical.parquet
│   └── README.md
├── docs/
│   ├── architecture.md
│   └── data_dictionary.md
├── notebooks/
│   └── mvp.ipynb
├── src/
│   ├── __init__.py
│   ├── ingestion.py
│   ├── profiling.py
│   ├── storage.py
│   └── transformation.py
├── tests/
│   ├── test_ingestion.py
│   ├── test_profiling.py
│   ├── test_storage.py
│   ├── test_transformation.py
│   └── test_analytical.py
├── .gitignore
├── .python-version
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

Os arquivos de dados apresentados na estrutura correspondem à organização local do projeto. Os arquivos processados são gerados durante a execução do pipeline.

## Ambiente de desenvolvimento

O projeto está sendo desenvolvido no Fedora Linux, utilizando Python 3.15.2, Visual Studio Code e Jupyter Notebook.

| Biblioteca | Finalidade |
|---|---|
| Pandas | Manipulação e análise de dados |
| NumPy | Operações numéricas |
| Matplotlib | Visualização de dados |
| Seaborn | Visualização estatística |
| PyArrow | Armazenamento no formato Parquet |
| Requests | Comunicação HTTP |
| Pytest | Testes automatizados |
| IPykernel | Execução do notebook |

As versões das bibliotecas utilizadas são registradas durante a execução do notebook.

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

Os arquivos originais devem estar disponíveis nos seguintes caminhos:

```text
data/raw/ripsa_health_workforce.csv
data/raw/ibge_municipal_population.csv
```

Os arquivos foram renomeados para facilitar sua identificação, sem alterações em seu conteúdo.

Abra `notebooks/mvp.ipynb`, selecione o kernel correspondente e execute as células na ordem apresentada.

Os arquivos Parquet serão gerados automaticamente na pasta `data/processed/`.

## Testes automatizados

Os testes verificam o comportamento das funções reutilizáveis do pipeline, utilizando dados sintéticos para reproduzir cenários de sucesso e falha.

| Arquivo | Cobertura |
|---|---|
| `test_ingestion.py` | Carregamento dos arquivos e preservação dos identificadores |
| `test_profiling.py` | Diagnóstico e estatísticas descritivas |
| `test_transformation.py` | Dimensão municipal, integração e integridade referencial |
| `test_storage.py` | Armazenamento e recuperação de dados |
| `test_analytical.py` | Harmonização, transformação estrutural e cálculo de densidades |

Para executar a suíte de testes:

```bash
python -m pytest -v
```

Além dos testes automatizados, o notebook realiza verificações de integridade diretamente sobre os dados reais em cada etapa do pipeline.

## Acesso ao trabalho

- [Notebook do MVP](notebooks/mvp.ipynb)
- [Documentação da arquitetura](docs/architecture.md)
- [Dicionário de dados](docs/data_dictionary.md)
- [Documentação das fontes de dados](data/README.md)
- [Código-fonte](src/)
- [Testes automatizados](tests/)

O notebook constitui o relatório principal do projeto.

A configuração para execução integral no Google Colab e a disponibilização pública dos arquivos originais ainda estão em desenvolvimento.

## Limitações

A densidade de trabalhadores por habitante não representa diretamente a capacidade de atendimento dos serviços de saúde.

Fatores como carga horária, infraestrutura disponível, especialização profissional e atendimento de pacientes provenientes de outros municípios não são diretamente considerados no indicador.

A existência de múltiplas ocupações e municípios de atuação pode produzir sobreposições nos quantitativos agregados. A soma dos numeradores médicos e as agregações territoriais não representam necessariamente contagens de indivíduos distintos.

As alterações territoriais ocorridas ao longo da série histórica também precisam ser consideradas nas comparações entre municípios.

A população estimada é repetida para cada categoria profissional no formato long, exigindo atenção à granularidade durante as agregações.

Brasília representa o Distrito Federal na base, enquanto Fernando de Noronha é um distrito estadual representado no nível municipal.

Os resultados calculados a partir da RIPSA não são necessariamente equivalentes aos apresentados em outras pesquisas, devido às diferenças metodológicas entre as fontes.

## Andamento

### Preparação e engenharia de dados

- [x] Definição do problema e das perguntas de investigação
- [x] Fundamentação bibliográfica inicial
- [x] Seleção das fontes e categorias profissionais
- [x] Configuração do ambiente
- [x] Ingestão dos dados
- [x] Diagnóstico de qualidade
- [x] Investigação da cobertura territorial histórica
- [x] Comparação inicial de alternativas de tratamento
- [x] Construção da dimensão municipal
- [x] Integração das fontes
- [x] Harmonização das categorias médicas
- [x] Construção do dataset wide
- [x] Transformação para o formato long
- [x] Cálculo dos indicadores
- [x] Definição dos esquemas analíticos
- [x] Persistência e validação dos dados processados
- [ ] Revisão final dos testes automatizados
- [ ] Revisão completa do dicionário de dados

### Análise exploratória

- [ ] Estatísticas descritivas dos indicadores
- [ ] Investigação dos valores extremos
- [ ] Análise das distribuições
- [ ] H1 — Diferenças regionais
- [ ] H2 — Capitais e interior
- [ ] H3 — Evolução das desigualdades territoriais
- [ ] H4 — Comparação entre categorias profissionais
- [ ] H5 — Associação entre população e densidade
- [ ] Análises de sensibilidade
- [ ] Consolidação das decisões de pré-processamento
- [ ] Conclusões

### Entrega

- [ ] Documentação final das versões e licenças dos dados
- [ ] Disponibilização pública dos dados necessários à reprodução
- [ ] Validação da execução no Google Colab
- [ ] Revisão dos requisitos acadêmicos
- [ ] Revisão final do notebook e do repositório

## Referências

### Fundamentação bibliográfica

CAMPOY, L. T. et al. A distribuição espacial e a tendência temporal de recursos humanos para o Sistema Único de Saúde e para a Saúde Suplementar, Brasil, 2005 a 2016. *Epidemiologia e Serviços de Saúde*, v. 29, n. 2, 2020.  
https://doi.org/10.5123/S1679-49742020000200020

CARVALHO, M. N. et al. Dinâmica da força de trabalho da atenção básica de saúde no Brasil: 2013–2023. *Ciência & Saúde Coletiva*, v. 31, n. 6, 2026.  
https://doi.org/10.1590/1413-81232026316.04882026

SCHEFFER, M. (coord.). *Demografia Médica no Brasil 2025*. Brasília, 2025.  
https://bvsms.saude.gov.br/bvs/publicacoes/demografia_medica_brasil_2025.pdf

VASCONCELOS, I. A. L.; SOUSA, M. F.; SANTOS, L. M. P. Evolução do quantitativo de nutricionistas na Atenção Básica do Brasil: a contribuição dos Núcleos de Apoio à Saúde da Família e da Estratégia Saúde da Família de 2007 a 2013. *Revista de Nutrição*, v. 28, n. 4, p. 431–450, 2015.  
https://doi.org/10.1590/1415-52732015000400009

### Dados e metodologia

MINISTÉRIO DA SAÚDE. RIPSA — REC.1.01. Trabalhadores da saúde por população.  
https://dadosabertos.saude.gov.br/dataset/ripsa-recursos-dimensao-1-recursos-humanos/resource/ripsa003rc_csv

RIPSA. Fichas de qualificação dos indicadores. 2026.  
https://doi.org/10.5281/zenodo.18272779

IBGE. SIDRA — Tabela 6579. População residente estimada.  
https://sidra.ibge.gov.br/tabela/6579

IBGE. Códigos dos municípios.  
https://www.ibge.gov.br/explica/codigos-dos-municipios.php

IBGE. Novos mapas municipais do IBGE mostram que Brasil tem agora 5.570 municípios. 2013.  
https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa/2013-agencia-de-noticias/releases/14431-asi-novos-mapas-municipais-do-ibge-mostram-que-brasil-tem-agora-5570-municipios

## Uso de inteligência artificial

Ferramentas de inteligência artificial são utilizadas como apoio à programação, à compreensão de conceitos técnicos e à revisão da documentação.

A declaração detalhada de utilização dessas ferramentas será apresentada no notebook, conforme as orientações acadêmicas do MVP.