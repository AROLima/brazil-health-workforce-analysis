# Arquitetura

O projeto está organizado como um pipeline de dados. A ideia é manter o código de processamento separado do notebook, facilitando a manutenção e os testes das transformações realizadas.

## Fluxo de processamento

```mermaid
flowchart TD
    A[RIPSA] --> C[Ingestão]
    B[IBGE] --> C
    C --> D[Diagnóstico]
    D --> E[Limpeza e integração]
    E --> F[Validação]
    F --> G[Dados processados]
    G --> H[Análise exploratória]
    H --> I[Relatório]
```

## Organização

| Diretório | Responsabilidade |
|---|---|
| `data/raw` | Arquivos originais. |
| `data/processed` | Dados tratados e integrados. |
| `src` | Funções de processamento e análise. |
| `notebooks` | Análise exploratória e relatório do MVP. |
| `tests` | Testes das funções e transformações. |
| `docs` | Documentação técnica. |

## Integração dos dados

A RIPSA utiliza códigos municipais de seis dígitos, enquanto o IBGE utiliza sete.

Para integrar as bases, será criada uma chave auxiliar a partir dos seis primeiros dígitos do código do IBGE, mantendo o identificador original.

A relação entre as bases será de um para muitos, pois cada município possui vários registros anuais na RIPSA.

## Decisões iniciais

A população estimada da RIPSA será utilizada como denominador dos indicadores de disponibilidade de profissionais. Dessa forma, mantemos a referência populacional da própria fonte de saúde.

Os arquivos originais não serão modificados durante o processamento.

O notebook deverá ser executável tanto localmente quanto no Google Colab. Os módulos Python e os dados necessários deverão estar acessíveis ao ambiente de execução.

A estrutura dos módulos será definida conforme o desenvolvimento do pipeline.