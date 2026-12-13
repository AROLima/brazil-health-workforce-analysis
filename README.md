# Brazil Health Workforce Analysis

Desigualdades territoriais na distribuição dos profissionais de saúde no Brasil entre 2008 e 2024.

Projeto desenvolvido como parte do MVP da pós-graduação em Ciência de Dados, com foco na análise exploratória e no pré-processamento de dados.

## Motivação

A distribuição dos profissionais de saúde pelo território brasileiro é um problema já discutido na literatura. A quantidade de trabalhadores disponíveis em determinado município não é necessariamente proporcional à sua população, o que torna relevante investigar as diferenças entre municípios, estados e regiões.

O estudo *Demografia Médica no Brasil 2025*, coordenado por Scheffer (2025), apresenta diferenças na distribuição dos médicos entre as regiões brasileiras. Em 2024, os municípios do interior da Região Sudeste apresentavam uma razão de 2,64 registros médicos por mil habitantes, enquanto no interior da Região Norte essa razão era de 0,75.

| Região | Registros médicos por mil habitantes no interior |
|---|---:|
| Norte | 0,75 |
| Nordeste | 0,95 |
| Centro-Oeste | 1,58 |
| Sul | 2,35 |
| Sudeste | 2,64 |
| Brasil | 1,90 |

*Fonte: Scheffer (2025), Demografia Médica no Brasil 2025, Tabela 5. Dados referentes a 2024, excluindo as capitais.*

As desigualdades territoriais também foram investigadas por Campoy et al. (2020), considerando médicos, enfermeiros, cirurgiões-dentistas e técnicos de enfermagem no SUS e na saúde suplementar entre 2005 e 2016.

Outros trabalhos, como o de Vasconcelos, Sousa e Santos (2015), sobre a distribuição de nutricionistas na atenção básica, e o de Carvalho et al. (2026), sobre a evolução da força de trabalho na atenção básica brasileira, ampliam essa discussão para além da medicina.

A partir desses estudos, surgiu o interesse em investigar se as desigualdades territoriais observadas na distribuição dos médicos também estão presentes em outras profissões da saúde e como essas diferenças evoluíram ao longo do tempo.

## Objetivo

Analisar a distribuição de diferentes categorias de trabalhadores da saúde nos municípios brasileiros entre 2008 e 2024, considerando sua disponibilidade em relação à população e a evolução das diferenças territoriais.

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

A seleção contempla diferentes áreas de atuação, incluindo assistência clínica, saúde mental, reabilitação, alimentação e nutrição, assistência farmacêutica e saúde comunitária.

As demais categorias disponíveis na RIPSA serão preservadas nos dados originais, mas não integrarão o recorte principal da análise.

## Fontes de dados

### RIPSA — Ministério da Saúde

A principal fonte do projeto é o indicador REC.1.01 — Trabalhadores da saúde por população, disponibilizado pela Rede Interagencial de Informações para a Saúde.

| Característica | Descrição |
|---|---|
| Período | 2008–2024 |
| Registros | 94.690 |
| Atributos | 36 |
| Municípios representados | 5.570 |
| Unidade de observação | Município por ano |
| Formato | CSV |

A base contém os quantitativos de trabalhadores por categoria profissional, a população estimada dos municípios e o multiplicador utilizado no cálculo dos indicadores.

- [Dataset original](https://dadosabertos.saude.gov.br/dataset/ripsa-recursos-dimensao-1-recursos-humanos/resource/ripsa003rc_csv)
- [Fichas de qualificação dos indicadores da RIPSA](https://doi.org/10.5281/zenodo.18272779)

### IBGE — SIDRA

A tabela 6579 do SIDRA, referente às estimativas da população residente, será utilizada para associar os códigos municipais da RIPSA aos nomes dos municípios brasileiros.

A exportação utilizada contém 5.771 linhas, das quais 5.571 correspondem a registros municipais e 200 a informações complementares presentes no arquivo.

A população utilizada no cálculo dos indicadores será a disponibilizada pela própria RIPSA, mantendo a referência populacional da fonte principal e a continuidade da série histórica.

- [SIDRA — Tabela 6579](https://sidra.ibge.gov.br/tabela/6579)

Mais informações sobre os arquivos estão disponíveis em [data/README.md](data/README.md).

## Diagnóstico dos dados

Após o carregamento das bases, foram realizadas verificações de estrutura, tipos de dados, valores ausentes, duplicidades, identificadores municipais, cobertura temporal e estatísticas descritivas.

| Verificação | RIPSA | IBGE |
|---|---:|---:|
| Linhas carregadas | 94.690 | 5.771 |
| Atributos | 36 | 16 |
| Linhas duplicadas | 0 | 27 |
| Registros com código no formato esperado | 94.690 | 5.571 |
| Registros com código fora do formato esperado | 0 | 200 |

Na RIPSA, não foram encontradas duplicidades na combinação entre município e ano. Também não foram identificados valores populacionais ausentes, iguais a zero ou negativos.

Após a seleção dos registros municipais do IBGE, não foram encontradas duplicidades de linhas ou códigos, nem nomes de municípios ausentes.

### Cobertura territorial e temporal

A RIPSA apresenta 5.570 municípios em cada ano da série histórica, de 2008 a 2024.

Durante a inspeção dos quantitativos profissionais, foram identificados 40 registros municipais anuais em que todos os numeradores são iguais a zero.

Entre esses registros, 25 correspondem a períodos anteriores à instalação administrativa de cinco municípios:

| Município | UF | Código RIPSA |
|---|---|---|
| Mojuí dos Campos | PA | 150475 |
| Pescaria Brava | SC | 421265 |
| Balneário Rincão | SC | 422000 |
| Pinto Bandeira | RS | 431454 |
| Paraíso das Águas | MS | 500627 |

Segundo o IBGE (2013), esses municípios foram instalados em 2013. Entretanto, a base da RIPSA apresenta registros populacionais para esses territórios desde 2008.

Essa característica motivou uma comparação entre duas alternativas de tratamento: manter os registros originais ou excluir aqueles anteriores à instalação administrativa.

### Comparação entre alternativas de tratamento

Para avaliar o efeito das duas alternativas, foram calculados os totais populacionais anuais e a densidade nacional de nutricionistas por mil habitantes.

A exclusão dos registros afetou os seguintes valores populacionais:

| Ano | População desconsiderada | Diferença relativa |
|---|---:|---:|
| 2008 | 41.612 | 0,0217% |
| 2009 | 41.993 | 0,0217% |
| 2010 | 42.516 | 0,0218% |
| 2011 | 43.295 | 0,0221% |
| 2012 | 44.334 | 0,0224% |

A maior diferença absoluta observada na densidade nacional de nutricionistas foi de aproximadamente 0,000020 trabalhadores por mil habitantes, em 2012.

Os cálculos, as visualizações e a discussão sobre as alternativas estão disponíveis no notebook.

### Classificação dos médicos

Durante o diagnóstico, foi identificada uma mudança na classificação das categorias médicas entre 2011 e 2012.

A base apresenta quatro atributos relacionados aos médicos:

- Médicos da classificação anterior;
- Médicos clínicos;
- Médicos de especialidades cirúrgicas;
- Médicos em medicina diagnóstica e terapêutica.

Foi realizada uma agregação experimental dessas categorias para investigar a continuidade da série histórica.

| Ano | Classificação anterior | Soma dos quatro numeradores |
|---|---:|---:|
| 2008 | 406.296 | 406.296 |
| 2011 | 482.273 | 482.273 |
| 2012 | 18.255 | 498.171 |
| 2024 | 45.877 | 827.799 |

A soma dos numeradores ainda não representa necessariamente uma contagem de médicos distintos. A definição do indicador agregado deverá considerar os critérios de contabilização da RIPSA e a possibilidade de sobreposição entre categorias ocupacionais.

## Integração dos dados

Os códigos municipais da RIPSA possuem seis dígitos, enquanto os códigos do IBGE possuem sete.

A integração será realizada utilizando os seis primeiros dígitos do código do IBGE como chave auxiliar, preservando o identificador original.

| Município | IBGE | RIPSA |
|---|---|---|
| Rio de Janeiro | 3304557 | 330455 |
| São Paulo | 3550308 | 355030 |
| Salvador | 2927408 | 292740 |

A relação entre as bases será de um para muitos, pois cada município possui vários registros anuais na RIPSA.

Durante a integração serão verificadas a unicidade dos identificadores, a correspondência entre os municípios e a preservação dos registros da base principal.

O enriquecimento territorial permitirá identificar os municípios, estados, regiões e capitais brasileiras.

## Indicadores

O principal indicador utilizado na análise será a quantidade de trabalhadores de determinada categoria por mil habitantes.

$$
D = \frac{Q}{P} \times 1000
$$

Onde:

- D: densidade de trabalhadores;
- Q: quantidade de trabalhadores da categoria;
- P: população estimada do município.

Para calcular a densidade de uma região, será utilizada a soma dos quantitativos de trabalhadores dividida pela soma das populações dos municípios, considerando o mesmo ano e categoria profissional.

Também serão comparadas a densidade regional e a média das densidades municipais, uma vez que essas medidas atribuem pesos diferentes aos municípios.

Outras medidas estatísticas serão definidas de acordo com as necessidades identificadas durante a análise exploratória.

## Arquitetura

O projeto está organizado como um pipeline de dados. As funções reutilizáveis de processamento são mantidas em módulos Python, enquanto o notebook coordena sua execução e reúne os resultados da análise.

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

Os arquivos originais são preservados durante o processamento, permitindo comparar os dados antes e depois das transformações.

Atualmente, o projeto possui dois módulos de processamento:

| Módulo | Responsabilidade |
|---|---|
| `ingestion.py` | Carregamento dos arquivos CSV. |
| `profiling.py` | Diagnóstico dos atributos e cálculo de estatísticas descritivas. |

A estrutura será ampliada conforme o desenvolvimento das etapas de transformação e análise.

Mais detalhes em [docs/architecture.md](docs/architecture.md).

## Estrutura do projeto

```text
.
├── data/
│   ├── raw/
│   │   ├── ripsa_health_workforce.csv
│   │   └── ibge_municipal_population.csv
│   ├── processed/
│   └── README.md
├── docs/
│   └── architecture.md
├── notebooks/
│   └── mvp.ipynb
├── src/
│   ├── __init__.py
│   ├── ingestion.py
│   └── profiling.py
├── tests/
│   ├── test_ingestion.py
│   └── test_profiling.py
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

O notebook contém o relatório principal do projeto, incluindo o código, as verificações de qualidade, as visualizações e as decisões metodológicas.

O link para execução no Google Colab será disponibilizado após a validação nesse ambiente.

## Ambiente de desenvolvimento

O projeto está sendo desenvolvido no Fedora Linux, utilizando Python 3.15.2, Visual Studio Code e Jupyter Notebook.

Principais bibliotecas:

- Pandas;
- NumPy;
- Matplotlib;
- Seaborn;
- Pytest;
- Requests.

As versões utilizadas durante a execução são registradas no notebook.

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

Os arquivos foram renomeados para facilitar sua identificação, sem alterações em seu conteúdo.

Abra o arquivo `notebooks/mvp.ipynb`, selecione o kernel correspondente e execute as células na ordem apresentada.

A disponibilização pública dos arquivos e a configuração da execução no Google Colab ainda estão em desenvolvimento.

## Testes

Os testes automatizados podem ser executados na raiz do projeto, com o ambiente virtual ativado:

```bash
python -m pytest -v
```

Os testes implementados abrangem a leitura dos arquivos CSV, a preservação dos identificadores municipais e o cálculo das estatísticas utilizadas no diagnóstico dos dados.

As verificações específicas das bases, como duplicidades, cobertura temporal e consistência populacional, também são realizadas durante a execução do notebook.

## Limitações

A quantidade de trabalhadores por habitante não representa diretamente a capacidade de atendimento dos serviços de saúde.

É necessário considerar fatores como a carga horária dos profissionais, os critérios de contabilização dos trabalhadores, a infraestrutura disponível e o atendimento de pacientes provenientes de outros municípios.

A existência de múltiplos vínculos, ocupações ou municípios de atuação também pode influenciar os quantitativos agregados.

As alterações territoriais ocorridas entre 2008 e 2024 precisam ser consideradas nas comparações históricas. A presença de registros anteriores à instalação administrativa de determinados municípios é um exemplo dessa limitação.

Os resultados obtidos a partir da RIPSA não serão necessariamente equivalentes aos apresentados na Demografia Médica, devido às diferenças entre as fontes e suas metodologias.

## Andamento

- [x] Definição do problema e das perguntas de investigação
- [x] Seleção das fontes de dados
- [x] Seleção das categorias profissionais
- [x] Fundamentação bibliográfica inicial
- [x] Configuração do ambiente de desenvolvimento
- [x] Ingestão dos dados
- [x] Diagnóstico inicial de qualidade
- [x] Investigação da cobertura territorial histórica
- [x] Comparação inicial entre alternativas de tratamento
- [ ] Dicionário de dados
- [ ] Definição das regras de tratamento
- [ ] Limpeza e integração das bases
- [ ] Construção do dataset analítico
- [ ] Análise exploratória univariada
- [ ] Análise exploratória multivariada
- [ ] Análise temporal
- [ ] Pré-processamento e validação final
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

### Dados e metodologia

MINISTÉRIO DA SAÚDE. RIPSA — REC.1.01. Trabalhadores da saúde por população.  
https://dadosabertos.saude.gov.br/dataset/ripsa-recursos-dimensao-1-recursos-humanos/resource/ripsa003rc_csv

RIPSA. Fichas de qualificação dos indicadores. 2026.  
https://doi.org/10.5281/zenodo.18272779

IBGE. SIDRA — Tabela 6579. População residente estimada.  
https://sidra.ibge.gov.br/tabela/6579

IBGE. Novos mapas municipais do IBGE mostram que Brasil tem agora 5.570 municípios. 2013.  
https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa/2013-agencia-de-noticias/releases/14431-asi-novos-mapas-municipais-do-ibge-mostram-que-brasil-tem-agora-5570-municipios
