# Análise de Sentimentos em Português | Portuguese Sentiment Analysis

[🇧🇷 Português](#português) · [🇺🇸 English](#english)

---

## Português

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
- Não foram definidos neste repositório testes automatizados independentes nem versões fixas de runtime.

#### Verificação técnica do arquivo publicado

Foi realizada uma inspeção estática do notebook exportado. O arquivo contém cinco células de código e uma célula Markdown; as saídas armazenadas não apresentam registros de erro e os dados salvos correspondem às cinco frases descritas. A numeração interna das etapas não é contínua (a etapa 1 é seguida pela etapa 4). O gráfico aparece como visualização nativa salva no formato do Databricks, sem uma célula de código dedicada para reconstruí-lo automaticamente. Esta inspeção não equivale a uma nova execução do notebook em um workspace Databricks.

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
- This repository does not currently define independent automated tests or pinned runtime versions.

#### Technical inspection of the published file

A static inspection of the exported notebook was performed. The file contains five code cells and one Markdown cell; the stored outputs contain no error records and the saved data matches the five documented sentences. The internal step numbering is not continuous (step 1 is followed by step 4). The chart is stored as a native Databricks visualization, with no dedicated code cell to rebuild it automatically. This inspection does not constitute a fresh notebook execution in a Databricks workspace.

### Project evidence

The six screenshots documenting the main workflow are displayed in the Portuguese section above. [Open the evidence folder on GitHub](evidencias-analise-sentimentos/).

### Project file

- [Open the notebook on GitHub](analise_sentencas_ia.ipynb)
