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

### Como executar

1. Baixe o arquivo `analise_sentencas_ia.ipynb`.
2. Importe-o para um workspace Databricks compatível.
3. Execute as células em ordem.
4. A disponibilidade de `ai_analyze_sentiment()` depende dos recursos habilitados no ambiente Databricks.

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

### Project evidence

The six screenshots documenting the main workflow are displayed in the Portuguese section above. [Open the evidence folder on GitHub](evidencias-analise-sentimentos/).

### Project file

- [Open the notebook on GitHub](analise_sentencas_ia.ipynb)

### How to run

1. Download `analise_sentencas_ia.ipynb`.
2. Import it into a compatible Databricks workspace.
3. Run the cells in order.
4. Availability of `ai_analyze_sentiment()` depends on the features enabled in the Databricks environment.
