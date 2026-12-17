# Brazil Health Workforce Analysis

## Desigualdades territoriais na distribuição dos profissionais de saúde no Brasil (2008–2024)

MVP acadêmico de Análise de Dados e Boas Práticas — análise exploratória e pré-processamento de dados.

[![Abrir no Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/AROLima/brazil-health-workforce-analysis/blob/main/notebooks/mvp.ipynb)

[Notebook completo](notebooks/mvp.ipynb) · [Implementação e reprodutibilidade](docs/reproducibility.md)

## 1. Resumo

Esta pesquisa investiga a distribuição territorial de nove categorias de trabalhadores da saúde nos municípios brasileiros entre 2008 e 2024. A partir da integração de dados da RIPSA com a identificação territorial do IBGE, foram calculados indicadores de densidade profissional por mil habitantes e examinadas as desigualdades entre regiões, unidades federativas, capitais e demais municípios.

Em 2024, sete das nove categorias apresentaram suas maiores densidades no Sul ou Sudeste, enquanto o Norte apresentou as menores em seis categorias. A densidade médica nas capitais foi aproximadamente 2,10 vezes a dos demais municípios. A análise histórica revelou que a redução das desigualdades relativas pode coexistir com o aumento das diferenças absolutas. Além disso, a associação entre tamanho populacional e densidade profissional apresentou baixa magnitude.

Os resultados indicam que a distribuição da força de trabalho em saúde deve ser compreendida considerando a profissão, o período, a escala territorial e a medida de desigualdade adotada. O estudo é descritivo e não estabelece relações causais nem avalia diretamente a suficiência assistencial.

**Palavras-chave:** força de trabalho em saúde; desigualdade territorial; análise exploratória; densidade profissional; Brasil.

## 2. Introdução e objetivos

A quantidade de trabalhadores da saúde disponível em um território precisa ser interpretada em relação à sua população. Totais absolutos não permitem, isoladamente, comparar municípios ou regiões de tamanhos distintos. Por outro lado, mesmo indicadores proporcionais podem ocultar diferenças internas quando agregados em grandes territórios.

O objetivo deste estudo é investigar a distribuição territorial dos trabalhadores da saúde no Brasil, considerando sua evolução histórica e as particularidades das diferentes categorias profissionais.

| ID | Pergunta de investigação |
|---|---|
| H1 | Como a densidade profissional varia entre as cinco regiões brasileiras? |
| H2 | As capitais apresentam maior densidade que os demais municípios? |
| H3 | As desigualdades territoriais diminuíram entre 2008 e 2024? |
| H4 | Quais categorias profissionais apresentam maior desigualdade territorial? |
| H5 | Existe associação entre população municipal e densidade profissional? |

## 3. Dados e recorte da pesquisa

| Indicador | Cobertura |
|---|---:|
| Período | 2008–2024 (17 anos) |
| Municípios na base analítica | 5.570 |
| Categorias profissionais | 9 |
| Registros originais da RIPSA | 94.690 |
| Registros na base analítica | 852.210 |

A unidade de observação original é o município por ano. Após a transformação para o formato longo, cada linha representa uma combinação de município, ano e categoria profissional. Assim, os 852.210 registros correspondem a 5.570 × 17 × 9, e não a indivíduos ou observações estatisticamente independentes.

### 3.1. Fontes

| Fonte | Aplicação |
|---|---|
| [RIPSA — REC.1.01](https://dadosabertos.saude.gov.br/dataset/ripsa-recursos-dimensao-1-recursos-humanos/resource/ripsa003rc_csv) | Quantitativos de trabalhadores da saúde e população estimada. |
| [IBGE — SIDRA, tabela 6579](https://sidra.ibge.gov.br/tabela/6579) | Códigos, identificação e enriquecimento territorial dos municípios. |
| [geobr_prep_data — v2.0.0](https://github.com/ipea/geobr_prep_data/releases/tag/v2.0.0) | Malhas geográficas regionais, estaduais e municipais de 2024. |

A população utilizada no denominador é a da própria RIPSA. A tabela SIDRA é utilizada para identificação territorial, não para substituir os valores populacionais do indicador.

### 3.2. Categorias profissionais

Médicos; enfermeiros; técnicos e auxiliares de enfermagem; cirurgiões-dentistas; psicólogos e psicanalistas; fisioterapeutas; nutricionistas; farmacêuticos; agentes de saúde.

## 4. Metodologia

### 4.1. Construção dos indicadores

A densidade municipal de uma categoria é calculada pela razão entre o quantitativo registrado de profissionais e a população do município no mesmo ano, multiplicada por 1.000:

$$D_i = \frac{Q_i}{P_i}\times 1000$$

Para um território agregado, utiliza-se a razão entre o total de profissionais e o total de habitantes dos municípios que o compõem, para uma mesma categoria e ano:

$$D_R = \frac{\sum_i Q_i}{\sum_i P_i}\times 1000$$

Essa medida equivale à média das densidades municipais ponderada pela população. Diferentemente da média aritmética simples, ela representa a disponibilidade registrada em relação ao total de habitantes do território.

A densidade relativa utiliza como referência a densidade nacional da mesma categoria e do mesmo ano:

$$I_R = \frac{D_R}{D_{Brasil}}$$

Valores inferiores a 1 representam densidades abaixo da referência nacional; superiores a 1, densidades acima dela. A referência nacional não constitui um parâmetro normativo de suficiência profissional.

### 4.2. Pré-processamento e decisões metodológicas

Os arquivos originais foram preservados. O processamento inclui validação de códigos municipais, integração territorial, harmonização ocupacional, transformação da base para formato longo e cálculo das densidades. As bases intermediárias e analíticas são armazenadas em Parquet.

| Decisão | Procedimento e evidência |
|---|---|
| D1 — Registros territoriais | Filtragem automatizada de 200 registros não municipais do IBGE, preservando os 94.690 registros da RIPSA na integração. |
| D2 — Registros históricos | Preservação com identificação de 25 registros anteriores à instalação de cinco municípios. A exclusão experimental produziu variações inferiores a 0,1% nas densidades regionais agregadas. |
| D3 — Categoria médica | Consolidação de quatro numeradores médicos para reduzir a descontinuidade associada às mudanças de classificação ocupacional. |
| D4 — Valores extremos | Identificação pelo IQR e preservação na base principal. Em 2024, 2.391 registros (4,77%) foram sinalizados; sua exclusão experimental reduziu a média médica em 19,42% e a mediana em 6,03%. |
| D5 — Agregação territorial | Utilização da densidade ponderada pela população. No Nordeste, em 2024, a densidade médica agregada foi aproximadamente 2,08 vezes a média simples das densidades municipais. |
| D6 — Agentes de saúde | Preservação da definição original da categoria. Entre 2014 e 2016, seus registros diminuíram 56,42%, enquanto os de promoção e apoio à saúde aumentaram 19,95%; a soma experimental cresceu 10,65%. |

A mudança observada nos registros de agentes de saúde foi contextualizada com documentação normativa de 2015 e 2016. A análise não permite comprovar transferências individuais entre classificações.

As decisões, alternativas e verificações são detalhadas na seção 14 do [notebook](notebooks/mvp.ipynb).

### 4.3. Estratégia de análise

Foram utilizados estatística descritiva, distribuições, séries históricas, diferenças absolutas, razões entre extremos, coeficientes de variação, correlações de Pearson e Spearman e mapas coropléticos em três escalas. Não foram aplicadas técnicas de balanceamento, codificação para modelos ou divisão em treinamento e teste, pois não houve treinamento de modelos preditivos.

### 4.4. Qualidade da base analítica

| Verificação | Resultado |
|---|---:|
| Dimensão final | 852.210 linhas × 14 colunas |
| Registros duplicados na chave analítica | 0 |
| Densidades ausentes, negativas ou infinitas | 0 |
| Densidades iguais a zero | 100.113 |
| Registros RIPSA integrados à dimensão territorial | 100% |
| Municípios analíticos com geometria correspondente | 100% |

Quantitativos iguais a zero não foram tratados automaticamente como valores ausentes. As verificações demonstram consistência estrutural e computacional, mas não garantem a exatidão de todos os registros administrativos de origem.

## 5. Resultados e discussão

### 5.1. H1 — Desigualdades regionais

![Mapa de calor das densidades profissionais nas cinco regiões em 2024](docs/figures/01-densidades-regionais.png)

*Figura 1 — Densidades profissionais por mil habitantes, por região, em 2024. Fonte: elaboração no notebook, seção 9.4, a partir da RIPSA.*

Sete categorias atingiram suas maiores densidades no Sul ou Sudeste, e seis apresentaram as menores densidades no Norte. O contraste é particularmente expressivo na categoria médica:

| Região | Médicos por mil habitantes (2024) |
|---|---:|
| Norte | 2,0559 |
| Nordeste | 2,6762 |
| Centro-Oeste | 3,8798 |
| Sudeste | 4,8115 |
| Sul | 4,6270 |

A densidade médica do Sudeste foi aproximadamente 2,34 vezes a do Norte. Já entre enfermeiros, a razão entre essas mesmas regiões foi aproximadamente 1,15, demonstrando que a intensidade da desigualdade varia por profissão.

Os agentes de saúde apresentaram um padrão distinto: a densidade relativa no Norte atingiu 1,94, ou 94% acima da referência nacional da categoria. Esse resultado deve ser interpretado considerando as limitações de classificação ocupacional.

![Mapas estaduais de densidade relativa das nove categorias em 2024](docs/figures/02-densidades-estaduais.png)

*Figura 2 — Densidades relativas por unidade federativa em 2024. Fonte: notebook, seção 9.13.4. A escala está centrada em 1; valores iguais ou superiores a 2 compartilham a tonalidade máxima.*

A análise estadual também evidenciou desigualdades dentro de uma mesma região. No Centro-Oeste, o Distrito Federal apresentou densidade médica relativa de 1,60, enquanto Mato Grosso apresentou 0,77. No Maranhão, o indicador correspondeu a 0,41 da referência nacional.

**Resultado:** H1 sustentada pelas evidências descritivas. A escala regional, contudo, não revela integralmente as diferenças entre estados e municípios.

### 5.2. H2 — Capitais e demais municípios

![Evolução das razões de densidade entre capitais e interior](docs/figures/03-capitais-interior.png)

*Figura 3 — Evolução da razão entre as densidades agregadas das capitais e dos demais municípios. Fonte: notebook, seção 10.3.*

Em 2024, as capitais apresentaram densidades agregadas superiores nas nove categorias, embora os agentes de saúde tenham registrado valores praticamente iguais nos dois grupos.

| Categoria selecionada | Capitais | Demais municípios | Razão |
|---|---:|---:|---:|
| Médicos | 6,5158 | 3,1050 | 2,10 |
| Enfermeiros | 2,9533 | 1,6689 | 1,77 |
| Técnicos e auxiliares de enfermagem | 7,2174 | 4,0104 | 1,80 |
| Nutricionistas | 0,3313 | 0,1872 | 1,77 |
| Agentes de saúde | 0,0690 | 0,0689 | 1,00 |

A razão médica passou de 1,96 em 2008 para 2,10 em 2024, enquanto a dos nutricionistas caiu de 2,64 para 1,77. A evolução não foi, portanto, uniforme entre as profissões.

**Resultado:** H2 sustentada descritivamente. O grupo denominado interior abrange todos os municípios que não são capitais, inclusive grandes centros urbanos e regiões metropolitanas. Não se trata de uma comparação urbano-rural.

### 5.3. H3 — Evolução histórica das desigualdades

![Evolução das desigualdades regionais absolutas e relativas](docs/figures/04-evolucao-desigualdades.png)

*Figura 4 — Evolução das diferenças absolutas e das razões entre densidades regionais extremas. Fonte: notebook, seção 11.2.*

Entre 2008 e 2024, a diferença absoluta entre as maiores e menores densidades regionais aumentou em oito categorias. A razão entre os extremos, entretanto, diminuiu em sete. Em escala municipal, o coeficiente de variação diminuiu em seis categorias.

A categoria médica exemplifica a diferença entre as medidas:

| Indicador | 2008 | 2024 |
|---|---:|---:|
| Diferença absoluta regional (por mil habitantes) | 1,5443 | 2,7556 |
| Razão entre densidades regionais extremas | 2,4065 | 2,3403 |
| Coeficiente de variação municipal | 80,85% | 100,36% |

As regiões se aproximaram ligeiramente em termos proporcionais, mas se distanciaram em valores absolutos. Além disso, a dispersão municipal aumentou, indicando que a aproximação entre grandes regiões não implica necessariamente maior homogeneidade entre municípios.

Entre nutricionistas, por outro lado, o coeficiente de variação municipal caiu de 212,07% para 83,30%.

**Resultado:** H3 parcialmente sustentada. A conclusão depende da medida estatística e da escala territorial utilizadas.

### 5.4. H4 — Desigualdades entre categorias profissionais

![Comparação da dispersão municipal e das razões regionais por categoria](docs/figures/05-desigualdades-ocupacionais.png)

*Figura 5 — Comparação das desigualdades municipais e regionais em 2024. Fonte: notebook, seção 12.2.*

Em escala municipal, os agentes de saúde apresentaram o maior coeficiente de variação (174,01%), seguidos pelos médicos (100,36%). Em escala regional, a maior razão entre densidades extremas foi a dos psicólogos e psicanalistas (2,38), seguida por médicos (2,34) e agentes de saúde (2,32).

Enfermeiros e técnicos e auxiliares de enfermagem apresentaram distribuições relativamente mais homogêneas nas duas escalas. Isso não significa necessariamente que sua disponibilidade seja suficiente.

![Mapas municipais de densidade relativa das nove categorias](docs/figures/06-densidades-municipais.png)

*Figura 6 — Densidades relativas municipais em 2024. Fonte: notebook, seção 12.3.5. Cinza indica ausência de correspondência analítica; a escala cromática é limitada a 2 na extremidade superior.*

Em 2024, 5.060 dos 5.570 municípios (90,84%) apresentaram densidade médica inferior à referência nacional. Entre agentes de saúde, 2.490 municípios registraram densidade zero e 1.676 apresentaram densidade igual ou superior ao dobro da referência nacional.

A integração geográfica contemplou todos os municípios da base analítica. Três dos 5.573 territórios da malha não possuíam correspondência na base e foram representados em cinza, sem imputação de valores zerados.

**Resultado:** H4 sustentada descritivamente. A identificação das profissões mais desiguais depende tanto da medida quanto da escala territorial.

### 5.5. H5 — População e densidade profissional

![Gráficos de dispersão das densidades profissionais segundo a população municipal](docs/figures/07-populacao-densidade.png)

*Figura 7 — Distribuição das densidades profissionais segundo a população municipal em 2024. Fonte: notebook, seção 13.3. A escala logarítmica da população é um recurso de visualização.*

As correlações de Pearson e Spearman apresentaram baixa magnitude em 2024. Os médicos registraram associação positiva, enquanto outras categorias apresentaram resultados próximos de zero ou negativos.

| Categoria | Pearson | Spearman |
|---|---:|---:|
| Médicos | 0,1859 | 0,2293 |
| Enfermeiros | 0,1072 | −0,0400 |
| Técnicos e auxiliares de enfermagem | 0,1491 | 0,0653 |
| Cirurgiões-dentistas | 0,0431 | −0,0581 |
| Psicólogos e psicanalistas | 0,0686 | −0,0464 |
| Fisioterapeutas | 0,0445 | −0,1473 |
| Nutricionistas | 0,0156 | −0,2341 |
| Farmacêuticos | 0,0099 | −0,2087 |
| Agentes de saúde | −0,0458 | −0,0879 |

Entre nutricionistas, o coeficiente de Spearman passou de 0,3618 em 2008 para −0,2341 em 2024. Isso indica uma mudança na direção da associação monotônica ao longo do período.

A população integra o denominador do próprio indicador de densidade. Essa relação matemática, assim como a maior sensibilidade das densidades em municípios pequenos, deve ser considerada na interpretação das correlações.

**Resultado:** H5 com suporte limitado. O tamanho populacional, isoladamente, não é suficiente para caracterizar as desigualdades identificadas.

## 6. Limitações

- Os registros administrativos não representam necessariamente profissionais únicos; não foi possível investigar individualmente possíveis duplicidades de vínculos.
- Mudanças de classificação ocupacional, especialmente entre agentes de saúde, podem afetar a comparabilidade histórica.
- A utilização de uma referência territorial comum e a presença de registros anteriores à instalação municipal limitam algumas comparações históricas.
- A densidade não mede acesso efetivo, carga horária, demanda, infraestrutura, deslocamentos ou distribuição entre os setores público e privado.
- A referência nacional é comparativa, não normativa. Nos mapas, a extensão territorial colorida não corresponde à proporção da população, e a saturação cromática pode ocultar diferenças entre valores elevados.
- As análises são descritivas, sem testes inferenciais para as hipóteses ou identificação de relações causais.

## 7. Conclusão

A expansão da disponibilidade registrada de trabalhadores da saúde entre 2008 e 2024 não foi acompanhada por uma redução uniforme das desigualdades territoriais. Enquanto diversas profissões apresentaram aproximação proporcional entre regiões, as diferenças absolutas aumentaram na maioria das categorias.

| Hipótese | Síntese |
|---|---|
| H1 — Desigualdades regionais | Sustentada |
| H2 — Capitais e interior | Sustentada |
| H3 — Redução histórica das desigualdades | Parcialmente sustentada |
| H4 — Diferenças entre categorias | Sustentada |
| H5 — Associação com população | Suporte limitado |

Essas classificações sintetizam as evidências exploratórias, não resultados de testes estatísticos de hipóteses. A distribuição da força de trabalho em saúde constitui um fenômeno multidimensional, cuja compreensão requer a combinação de diferentes indicadores e escalas territoriais.

## 8. Trabalhos futuros

A estrutura de dados desenvolvida permite incorporar indicadores socioeconômicos, infraestrutura assistencial, carga horária e informações sobre os setores público e privado. Outras possibilidades são a aplicação de estatística espacial, a utilização dos índices de Gini e Theil e a automatização da atualização dos dados.

Como extensão futura ao estudo, também é possível investigar agrupamentos de municípios segundo seus perfis ocupacionais ou modelos de previsão temporal das densidades. Essas propostas de Machine Learning não integram o MVP concluído e dependem de novos objetivos, critérios de validação e avaliação de comparabilidade histórica.

## 9. Implementação e reprodutibilidade

O processamento foi implementado em Python, com módulos separados para ingestão, inspeção, transformação e persistência. O notebook organiza a execução do pipeline, os resultados e as verificações metodológicas.

As principais tecnologias são pandas, NumPy, Matplotlib, seaborn, GeoPandas, PyArrow, Apache Parquet, pytest e Jupyter. Os dados originais estão associados à revisão [`ba71e12`](https://github.com/AROLima/brazil-health-workforce-analysis/tree/ba71e12c2467943bd0b676ac9d6693ec88f850b7/data/raw), as malhas à release `v2.0.0` do `geobr_prep_data`, e os arquivos são verificados por SHA-256.

Para reproduzir a pesquisa, abra o [notebook no Google Colab](https://colab.research.google.com/github/AROLima/brazil-health-workforce-analysis/blob/main/notebooks/mvp.ipynb) e execute as células em sequência em uma sessão limpa. Para a execução local, instalação das dependências, testes, estrutura de pastas e detalhes do pipeline, consulte [Implementação e reprodutibilidade](docs/reproducibility.md).

## 10. Referências

- BRASIL. Ministério da Saúde. RIPSA. [REC.1.01 — Trabalhadores da saúde por população](https://dadosabertos.saude.gov.br/dataset/ripsa-recursos-dimensao-1-recursos-humanos/resource/ripsa003rc_csv).
- RIPSA. [Ficha de qualificação do indicador REC.1.01](https://doi.org/10.5281/zenodo.18272779).
- IBGE. [SIDRA — Tabela 6579: População residente estimada](https://sidra.ibge.gov.br/tabela/6579).
- IBGE. [Códigos dos municípios](https://www.ibge.gov.br/explica/codigos-dos-municipios.php).
- geobr. [Download Official Spatial Data Sets of Brazil](https://github.com/ipea/geobr); [geobr_prep_data, release v2.0.0](https://github.com/ipea/geobr_prep_data/releases/tag/v2.0.0).
- BRASIL. Ministério da Saúde. [Portaria SAS nº 165, de 25 de fevereiro de 2015](https://www.legisweb.com.br/legislacao/?id=281509).
- BRASIL. Ministério da Saúde. [Portaria GM/MS nº 535, de 30 de março de 2016](https://bvsms.saude.gov.br/bvs/saudelegis/gm/2016/prt0535_30_03_2016.html).

As referências completas, a documentação das condições de uso das fontes, o dicionário de dados e a declaração de uso de inteligência artificial estão nas respectivas seções do [notebook completo](notebooks/mvp.ipynb).
