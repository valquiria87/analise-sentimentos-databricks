# Análise de Sentimentos em Português | Portuguese Sentiment Analysis

<p align="center">
  <img src="https://github.com/valquiria87/analise-sentimentos-databricks/actions/workflows/notebook-validation.yml/badge.svg" alt="Notebook validation">
  <img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="MIT License">
  <img src="https://img.shields.io/badge/platform-Databricks-orange.svg" alt="Databricks">
</p>

[🇧🇷 Português](#português) · [🇺🇸 English](#english) · [Notebook](analise_sentencas_ia.ipynb) · [Evidências](evidencias-analise-sentimentos/) · [Licença](LICENSE)

---

## Português

### Visão geral

Projeto demonstrativo de **análise de sentimentos em português** com Databricks, PySpark e a função de IA `ai_analyze_sentiment()`. O notebook compara rótulos manuais com classificações geradas por IA, resume os resultados e apresenta visualizações.

**Resultado documentado:** concordância de 5/5 (100%) em uma amostra de cinco frases. Esse número descreve apenas a amostra e não representa uma métrica geral de precisão do modelo.

### O que este projeto demonstra

- Preparação e agregação de dados com PySpark.
- Uso de função nativa de IA no Databricks.
- Comparação entre classificação de referência e classificação automatizada.
- Documentação de execução e evidências visuais.
- Validação estática do notebook com GitHub Actions.

### Navegação rápida

| Recurso | Descrição |
|---|---|
| [Notebook](analise_sentencas_ia.ipynb) | Código e saídas documentadas |
| [Evidências](evidencias-analise-sentimentos/) | Capturas das etapas e execução |
| [Validação automatizada](.github/workflows/notebook-validation.yml) | Workflow de CI |
| [Licença](LICENSE) | Termos de uso MIT |

---

## English

### Overview

A demonstration project for **Portuguese-language sentiment analysis** using Databricks, PySpark, and the `ai_analyze_sentiment()` AI function. The notebook compares manual labels with AI-generated classifications, summarizes the results, and presents visualizations.

**Documented result:** 5/5 agreement (100%) on a five-sentence sample. This figure describes the sample only and is not a general model-accuracy metric.

### What this project demonstrates

- Data preparation and aggregation with PySpark.
- Use of a native Databricks AI function.
- Comparison between reference labels and automated classifications.
- Execution documentation and visual evidence.
- Static notebook validation with GitHub Actions.

### Quick links

| Resource | Description |
|---|---|
| [Notebook](analise_sentencas_ia.ipynb) | Code and documented outputs |
| [Evidence](evidencias-analise-sentimentos/) | Screenshots of project stages and execution |
| [Automated validation](.github/workflows/notebook-validation.yml) | CI workflow |
| [License](LICENSE) | MIT terms |

---

### Licença

Este projeto está disponível sob a licença [MIT](LICENSE). Você pode usar, copiar, modificar e distribuir o código, inclusive para fins comerciais, desde que mantenha o aviso de direitos autorais e o texto da licença. A licença não substitui os termos aplicáveis aos serviços e recursos de terceiros utilizados, como o Databricks.


### Sobre o projeto

Projeto desenvolvido no **Databricks Free Edition** para explorar a análise de sentimentos de frases em português com PySpark e inteligência artificial.

O notebook cria um pequeno conjunto de frases, compara categorias atribuídas manualmente com a classificação gerada pela função nativa `ai_analyze_sentiment()` e apresenta os resultados em tabelas e gráficos.

### Tecnologias

- Databricks Free Edition
- Python
- Apache Spark / PySpark
- `ai_analyze_sentiment()`
- Notebook IPython (`.ipynb`)

### Etapas realizadas

1. Criação de um DataFrame com cinco frases em português e rótulos manuais.
2. Contagem e visualização das categorias manuais.
3. Classificação automática de sentimentos com IA.
4. Comparação entre os rótulos manuais e os resultados da IA.
5. Resumo e visualização das categorias identificadas pela IA.
6. Documentação e execução final do notebook.

### Resultado

Nesta amostra de cinco frases, houve concordância entre a classificação manual e a classificação da IA em **5 de 5 casos (100%)**.

Distribuição das categorias na amostra:

| Categoria | Quantidade |
|---|---:|
| Negativo | 2 |
| Neutro | 1 |
| Positivo | 2 |

> **Limitação:** a amostra contém apenas cinco frases. O resultado de 100% representa somente a concordância observada neste conjunto pequeno e não deve ser interpretado como uma medida geral de precisão ou desempenho do modelo.

### Reprodutibilidade

#### Ambiente e pré-requisitos

- Conta e workspace Databricks com acesso ao ambiente Free Edition ou a outro ambiente compatível.
- Compute Databricks ativo e associado ao notebook.
- Permissão para executar notebooks e utilizar os recursos de IA disponibilizados no workspace.
- Acesso à função SQL `ai_analyze_sentiment()` no ambiente selecionado.

O notebook utiliza Python e PySpark disponibilizados pelo próprio ambiente Databricks. Não há instalação adicional de pacotes Python indicada pelo código atual. A versão do runtime e do Spark é gerenciada pelo workspace e pode variar; por isso, este projeto não fixa números de versão que não foram validados.

#### Como reproduzir a execução

1. Baixe o arquivo [`analise_sentencas_ia.ipynb`](analise_sentencas_ia.ipynb) deste repositório.
2. No workspace Databricks, importe o notebook.
3. Selecione um compute compatível e associe-o ao notebook.
4. Confirme que a função `ai_analyze_sentiment()` está disponível para o workspace.
5. Execute as células de código na ordem apresentada.
6. Confira as tabelas, a comparação entre rótulos manuais e resultados da IA, o resumo e o gráfico.

#### Dados de entrada e resultados esperados

O conjunto de demonstração contém cinco frases em português, com duas categorias positivas, duas negativas e uma neutra atribuídas manualmente. A execução produz uma classificação automática para cada frase e uma comparação com os rótulos de referência.

A concordância de 5/5 registrada neste repositório corresponde à execução documentada com essa pequena amostra. Resultados da função de IA podem variar conforme a disponibilidade do recurso e as condições do ambiente Databricks. Para uma avaliação estatística, seria necessário utilizar uma base maior, representativa e previamente rotulada.

#### Limitações conhecidas

- O projeto é demonstrativo e utiliza somente cinco frases.
- A função `ai_analyze_sentiment()` depende de suporte e permissões no workspace Databricks; a simples importação do notebook não garante sua disponibilidade.
- Os resultados salvos no arquivo notebook documentam uma execução anterior. Para reproduzi-los, execute novamente as células em um ambiente compatível.
- A automação deste repositório valida estrutura e sintaxe do notebook, mas não executa testes funcionais Spark/Databricks nem fixa versões de runtime.

#### Verificação técnica do arquivo publicado

Foi realizada uma inspeção do notebook exportado e uma revisão cruzada de 13 capturas históricas locais com as seis evidências finais publicadas. O notebook contém cinco células de código, identificadas como etapas 1, 4, 5, 6 e 7, além de uma célula Markdown. A numeração das etapas não é contínua; a documentação em Markdown apresenta uma lista resumida própria, que não corresponde exatamente aos títulos das células.

O campo padrão `execution_count` aparece como `0` no arquivo `.ipynb`, mas isso, isoladamente, não comprova ausência de execução: o export também preserva metadados específicos do Databricks, incluindo horários de início e término, estados de execução e saídas. As capturas históricas e finais mostram células concluídas (indicadores verdes), tabelas geradas e ausência de erros visíveis na execução documentada. A captura inicial registra a criação do DataFrame com cinco frases; as seguintes mostram a sumarização manual (2 negativas, 1 neutra e 2 positivas) e seu gráfico nativo.

As capturas também documentam o uso do Genie Code para analisar o notebook e propor a abordagem de classificação automática. Antes da inclusão dessa solução no notebook, há evidência de um teste separado da função `ai_analyze_sentiment()` com três frases, classificadas corretamente em aproximadamente 12 segundos. Na execução final documentada, a classificação automática foi aplicada às cinco frases; a comparação registrou concordância de 5/5 (100%) e a sumarização da IA reproduziu a distribuição 2/1/2. Esse percentual descreve somente os cinco exemplos e não constitui avaliação geral do modelo.

Os gráficos estão armazenados como visualizações nativas do Databricks associadas às saídas do notebook, e não como gráficos reconstruídos por uma célula Python independente. A reprodução dessas visualizações depende do ambiente Databricks. A revisão das capturas comprova o histórico visual e a execução documentada, mas não substitui uma nova execução independente em outro workspace.

### Verificações automatizadas

O GitHub Actions executa uma validação estática do notebook em cada push para `main`, em pull requests direcionados a `main` e sob acionamento manual. O script verifica:

- Se o arquivo é um JSON válido e está no formato Jupyter Notebook 4.
- Se a estrutura de células é válida e contém células Python.
- Se o código de cada célula Python pode ser analisado sintaticamente.

Essas verificações não executam PySpark, não acessam um cluster Databricks e não validam a disponibilidade ou o comportamento de `ai_analyze_sentiment()`. A execução funcional continua dependendo de um workspace Databricks compatível.

Arquivos: [workflow do GitHub Actions](.github/workflows/notebook-validation.yml) · [script de validação](.github/scripts/validate_notebook.py).

### Evidências do projeto

As capturas abaixo documentam as principais etapas de classificação, comparação, análise e execução final.

| Classificação automática | Comparação entre classificações |
|---|---|
| ![Etapa 05 — Classificação automática](evidencias-analise-sentimentos/etapa-05-classificacao-automatica.png) | ![Etapa 06 — Comparação IA](evidencias-analise-sentimentos/etapa-06-comparacao-ia.png) |
| **Resumo dos resultados** | **Gráfico de classificação** |
| ![Etapa 07 — Resumo IA](evidencias-analise-sentimentos/etapa-07-resumo-ia.png) | ![Etapa 08 — Gráfico de classificação IA](evidencias-analise-sentimentos/etapa-08-grafico-classificacao-ia.png) |
| **Documentação do projeto** | **Execução final** |
| ![Etapa 09 — Documentação](evidencias-analise-sentimentos/etapa-09-documentacao-projeto.png) | ![Etapa 10 — Execução final sem erros](evidencias-analise-sentimentos/etapa-10-execucao-final-sem-erros.png) |

[Ver todas as evidências na pasta do GitHub](evidencias-analise-sentimentos/)

### Arquivo do projeto

- [Abrir o notebook no GitHub](analise_sentencas_ia.ipynb)

---

## English

### License

This project is released under the [MIT License](LICENSE). You may use, copy, modify, and distribute the code, including for commercial purposes, provided that the copyright notice and license text are retained. This license does not replace the terms applicable to third-party services and features used by the project, such as Databricks.


### About the project

This project was developed in **Databricks Free Edition** to explore sentiment analysis of Portuguese sentences using PySpark and artificial intelligence.

The notebook creates a small sentence dataset, compares manually assigned labels with the results produced by Databricks' native `ai_analyze_sentiment()` function, and presents the findings in tables and charts.

### Technologies

- Databricks Free Edition
- Python
- Apache Spark / PySpark
- `ai_analyze_sentiment()`
- IPython Notebook (`.ipynb`)

### Workflow

1. Create a DataFrame containing five Portuguese sentences and manual labels.
2. Count and visualize the manually assigned categories.
3. Run AI-based sentiment classification.
4. Compare manual labels with AI-generated results.
5. Summarize and visualize the AI classification categories.
6. Document the project and run the notebook from beginning to end.

### Results

For this five-sentence sample, the manual and AI classifications agreed in **5 out of 5 cases (100%)**.

Category distribution in the sample:

| Category | Count |
|---|---:|
| Negative | 2 |
| Neutral | 1 |
| Positive | 2 |

> **Limitation:** the dataset contains only five sentences. The 100% figure describes agreement within this small sample only; it should not be interpreted as a general measure of model accuracy or performance.

### Reproducibility

#### Environment and prerequisites

- A Databricks account and workspace with access to Free Edition or another compatible environment.
- Active Databricks compute attached to the notebook.
- Permission to run notebooks and use the AI features enabled in the workspace.
- Access to the `ai_analyze_sentiment()` SQL function in the selected environment.

The notebook uses Python and PySpark provided by Databricks. The current code does not specify additional Python package installations. Runtime and Spark versions are managed by the workspace and may vary; this repository does not claim unverified version numbers.

#### Run the notebook

1. Download [`analise_sentencas_ia.ipynb`](analise_sentencas_ia.ipynb) from this repository.
2. Import the notebook into your Databricks workspace.
3. Select compatible compute and attach it to the notebook.
4. Confirm that `ai_analyze_sentiment()` is available in your workspace.
5. Run the code cells in order.
6. Review the tables, manual-versus-AI comparison, summary, and chart.

#### Input data and expected results

The demonstration dataset contains five Portuguese sentences with two manually labeled as positive, two as negative, and one as neutral. The notebook generates an AI sentiment label for each sentence and compares it with the manual reference.

The recorded 5/5 agreement refers to the documented run on this small sample. AI function results may vary depending on feature availability and Databricks environment conditions. A statistically meaningful evaluation would require a larger, representative, manually labeled dataset.

#### Known limitations

- This is a demonstration project based on only five sentences.
- Availability of `ai_analyze_sentiment()` depends on workspace support and permissions; importing the notebook alone does not guarantee access.
- Saved notebook outputs document a previous run. Re-run the cells in a compatible environment to reproduce the workflow.
- Repository automation validates notebook structure and syntax, but does not run functional Spark/Databricks tests or pin runtime versions.

#### Technical inspection of the published file

The exported notebook was inspected and cross-checked against 13 local historical screenshots and the six final evidence screenshots published in this repository. The notebook contains five code cells, labeled as steps 1, 4, 5, 6, and 7, plus one Markdown cell. Step numbering is not continuous; the Markdown overview is a separate summary and does not map exactly to the code-cell titles.

The standard `execution_count` field is `0` in the `.ipynb` file, but this alone does not prove that the notebook was not executed. The export also preserves Databricks-specific metadata, including start and finish times, execution states, and outputs. Historical and final screenshots show completed cells (green indicators), generated tables, and no visible errors in the documented run. The initial screenshot records creation of the five-sentence DataFrame; subsequent screenshots show the manual summary (2 negative, 1 neutral, and 2 positive) and its native chart.

The screenshots also document the use of Genie Code to analyze the notebook and propose the automatic-classification approach. Before that solution was added to the notebook, a separate test of `ai_analyze_sentiment()` on three sentences is documented, with all three classified correctly in approximately 12 seconds. In the documented final run, AI classification was applied to all five sentences; the comparison reported 5/5 agreement (100%), and the AI summary reproduced the 2/1/2 distribution. This percentage describes only these five examples and is not a general model evaluation.

The charts are stored as native Databricks visualizations associated with notebook outputs, rather than as charts rebuilt by an independent Python code cell. Reproducing these visualizations depends on the Databricks environment. The screenshot review supports the visual development history and the documented execution, but does not replace a new independent run in another workspace.

### Automated checks

GitHub Actions runs a static notebook validation on every push to `main`, pull requests targeting `main`, and manual workflow dispatch. The script checks:

- Whether the notebook is valid JSON and uses Jupyter Notebook format 4.
- Whether the cell structure is valid and includes Python code cells.
- Whether the source of each Python code cell can be parsed syntactically.

These checks do not execute PySpark, access a Databricks cluster, or verify the availability or behavior of `ai_analyze_sentiment()`. Functional execution still requires a compatible Databricks workspace.

Files: [GitHub Actions workflow](.github/workflows/notebook-validation.yml) · [validation script](.github/scripts/validate_notebook.py).

### Project evidence

The six screenshots documenting the main workflow are displayed in the Portuguese section above. [Open the evidence folder on GitHub](evidencias-analise-sentimentos/).

### Project file

- [Open the notebook on GitHub](analise_sentencas_ia.ipynb)
