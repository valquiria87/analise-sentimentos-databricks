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

Projeto demonstrativo de **análise de sentimentos em frases escritas em português**, desenvolvido no Databricks Free Edition com Python, PySpark e a função nativa de IA `ai_analyze_sentiment()`.

O notebook compara rótulos definidos manualmente com as classificações produzidas pela IA, calcula a concordância entre elas e resume a distribuição dos sentimentos.

**Resultado observado:** concordância em 5 de 5 frases (100%) nesta amostra específica. Esse resultado não representa uma medida geral de precisão ou desempenho do modelo.

### Objetivos e tecnologias

O projeto demonstra como:

- Criar um DataFrame com frases em português e categorias de referência.
- Agrupar e contar registros com PySpark.
- Aplicar classificação de sentimentos com `ai_analyze_sentiment()`.
- Comparar a classificação automática com os rótulos manuais.
- Calcular a concordância observada e resumir as categorias.
- Consultar as saídas e visualizações nativas no Databricks.

**Tecnologias:** Databricks Free Edition, Python, Apache Spark/PySpark, `ai_analyze_sentiment()` e notebooks Jupyter.

### Processo de desenvolvimento

1. Criação de um DataFrame com cinco frases e rótulos manuais.
2. Sumarização das categorias de referência com `groupBy()` e `count()`.
3. Classificação automática das frases com `ai_analyze_sentiment()`.
4. Tradução das categorias retornadas pela função para rótulos em português.
5. Comparação entre classificação manual e automática.
6. Cálculo da concordância e sumarização dos resultados da IA.
7. Registro das saídas e das evidências visuais do experimento.

O conjunto de frases está definido diretamente no notebook; o projeto não implementa ingestão de uma fonte externa de dados.

### Insights e aprendizados

**O que foi observado no experimento**

- As duas frases rotuladas manualmente como positivas — “O atendimento foi excelente!” e “A experiência foi satisfatória.” — também foram classificadas como positivas pela IA.
- As duas frases rotuladas como negativas — uma sobre um produto com defeito e outra sobre demora no serviço — também receberam classificação negativa.
- A frase “O atendimento foi normal.” foi classificada como neutra tanto na rotulagem manual quanto pela IA.
- Não houve divergência entre os rótulos manuais e os resultados da IA nos cinco exemplos. A concordância observada foi de 5/5.
- A sumarização automática reproduziu a distribuição da amostra: duas frases negativas, uma neutra e duas positivas.

**Interpretação e limites**

Neste conjunto pequeno, com frases curtas e sinais de sentimento relativamente explícitos, a função nativa demonstrou como pode apoiar uma primeira classificação automatizada. O experimento não permite concluir que o modelo terá o mesmo desempenho em textos mais variados ou em situações reais.

A amostra não avalia de forma suficiente fenômenos como ironia, sarcasmo, negação complexa, ambiguidade, contexto conversacional ou opiniões que misturam aspectos positivos e negativos. A concordância de 100% deve ser interpretada somente como o resultado observado nesses cinco exemplos.

**Possibilidades futuras — não implementadas neste projeto**

- Aplicar a classificação a avaliações de produtos e serviços.
- Organizar comentários e feedbacks de clientes por sentimento.
- Analisar mensagens de atendimento para identificar temas que merecem atenção.
- Avaliar um conjunto maior e representativo de frases rotuladas por pessoas.
- Comparar os resultados da função nativa com outras abordagens de classificação.

Essas possibilidades são caminhos de evolução; não fazem parte da implementação atual.

### Resultados

Distribuição observada nas cinco frases:

| Categoria | Quantidade |
|---|---:|
| Negativo | 2 |
| Neutro | 1 |
| Positivo | 2 |
| **Total** | **5** |

A comparação entre os rótulos manuais e os resultados da IA registrou concordância em todos os cinco casos. O tamanho e a simplicidade da amostra impedem generalizações estatísticas.

### Ambiente e escopo

A execução documentada foi realizada no **Databricks Free Edition**, utilizando o ambiente de compute disponibilizado pela plataforma. O projeto não demonstra a criação ou administração de um cluster dedicado em uma assinatura Azure.

O repositório utiliza **GitHub Actions** para validar estaticamente a estrutura e a sintaxe do notebook. Esse workflow não é uma integração Azure DevOps e não executa o notebook no Databricks.

O escopo é intencionalmente demonstrativo: não há ingestão externa, persistência em Delta Lake, pipeline de produção ou avaliação estatística com uma base ampla.

### Como executar

**Pré-requisitos**

- Conta e workspace Databricks com acesso a um ambiente compatível.
- Compute ativo e associado ao notebook.
- Permissão para executar notebooks e utilizar os recursos de IA habilitados no workspace.
- Disponibilidade da função SQL `ai_analyze_sentiment()` no ambiente escolhido.

O notebook utiliza Python e PySpark fornecidos pelo Databricks. O código atual não declara instalação adicional de pacotes Python. As versões de runtime e Spark são gerenciadas pelo workspace e podem variar.

**Passos**

1. Baixe o arquivo [`analise_sentencas_ia.ipynb`](analise_sentencas_ia.ipynb).
2. Importe o notebook para o workspace Databricks.
3. Associe um compute compatível.
4. Confirme a disponibilidade de `ai_analyze_sentiment()`.
5. Execute as células de código na ordem apresentada.
6. Confira as tabelas, a comparação, a sumarização e as visualizações.

Os resultados salvos no arquivo documentam uma execução anterior. Para reproduzir o experimento, execute novamente o notebook em um workspace compatível. A disponibilidade da função e os resultados podem depender das condições e permissões do ambiente.

### Evidências do projeto

As seis capturas publicadas estão descritas e organizadas no [índice de evidências](evidencias-analise-sentimentos/README.md).

| Classificação automática | Comparação entre classificações |
|---|---|
| ![Etapa 05 — Classificação automática](evidencias-analise-sentimentos/etapa-05-classificacao-automatica.png) | ![Etapa 06 — Comparação IA](evidencias-analise-sentimentos/etapa-06-comparacao-ia.png) |
| **Resumo dos resultados** | **Gráfico da classificação** |
| ![Etapa 07 — Resumo IA](evidencias-analise-sentimentos/etapa-07-resumo-ia.png) | ![Etapa 08 — Gráfico de classificação IA](evidencias-analise-sentimentos/etapa-08-grafico-classificacao-ia.png) |
| **Documentação do projeto** | **Execução final** |
| ![Etapa 09 — Documentação](evidencias-analise-sentimentos/etapa-09-documentacao-projeto.png) | ![Etapa 10 — Execução final sem erros](evidencias-analise-sentimentos/etapa-10-execucao-final-sem-erros.png) |

### Validação automatizada

O GitHub Actions executa uma validação estática em pushes para `main`, pull requests direcionados a `main` e acionamentos manuais. O script verifica:

- JSON válido e formato Jupyter Notebook 4.
- Estrutura das células e presença de células Python.
- Sintaxe Python das células de código.

Essa validação **não executa PySpark**, não acessa um compute Databricks e não verifica a disponibilidade ou o comportamento de `ai_analyze_sentiment()`. A execução funcional depende de um workspace Databricks compatível.

Arquivos: [workflow do GitHub Actions](.github/workflows/notebook-validation.yml) · [script de validação](.github/scripts/validate_notebook.py).

### Limitações conhecidas

- A amostra contém somente cinco frases e não é representativa de dados reais.
- A concordância de 5/5 não constitui uma métrica geral de precisão.
- Os dados de entrada estão definidos diretamente no notebook.
- As visualizações são recursos nativos do Databricks associados às saídas salvas; sua reprodução depende do ambiente Databricks.
- O workflow do GitHub valida estrutura e sintaxe, mas não substitui testes funcionais no Databricks.
- A disponibilidade de `ai_analyze_sentiment()` depende do suporte e das permissões do workspace.

### Licença

Este projeto está disponível sob a licença [MIT](LICENSE). A licença permite uso, cópia, modificação e distribuição, inclusive para fins comerciais, desde que sejam mantidos o aviso de direitos autorais e o texto da licença. Ela não substitui os termos aplicáveis a serviços e recursos de terceiros, como o Databricks.

---

## English

### Overview

A demonstration project for **sentiment analysis of Portuguese-language sentences**, developed in Databricks Free Edition with Python, PySpark, and the native AI function `ai_analyze_sentiment()`.

The notebook compares manually assigned labels with AI-generated classifications, calculates their observed agreement, and summarizes the sentiment distribution.

**Observed result:** agreement in 5 out of 5 sentences (100%) in this specific sample. This result is not a general measure of model accuracy or performance.

### Objectives and technologies

The project demonstrates how to:

- Create a DataFrame containing Portuguese sentences and reference labels.
- Group and count records with PySpark.
- Apply sentiment classification with `ai_analyze_sentiment()`.
- Compare automated classifications with manual labels.
- Calculate observed agreement and summarize the categories.
- Inspect native Databricks outputs and visualizations.

**Technologies:** Databricks Free Edition, Python, Apache Spark/PySpark, `ai_analyze_sentiment()`, and Jupyter notebooks.

### Development workflow

1. Create a DataFrame with five sentences and manual labels.
2. Summarize the reference categories using `groupBy()` and `count()`.
3. Classify the sentences with `ai_analyze_sentiment()`.
4. Translate the function's returned categories into Portuguese labels.
5. Compare manual and AI-generated classifications.
6. Calculate agreement and summarize the AI results.
7. Record the outputs and visual evidence of the experiment.

The sample sentences are defined directly in the notebook; the project does not implement ingestion from an external data source.

### Insights and learnings

**What was observed**

- Both sentences manually labeled as positive — “O atendimento foi excelente!” and “A experiência foi satisfatória.” — were also classified as positive by the AI.
- Both manually labeled negative sentences — one describing a defective product and the other a delayed service — were also classified as negative.
- The sentence “O atendimento foi normal.” was classified as neutral by both the manual reference and the AI.
- No disagreement occurred between the manual labels and AI results in the five examples. Observed agreement was 5/5.
- The automated summary reproduced the sample distribution: two negative, one neutral, and two positive sentences.

**Interpretation and limitations**

In this small set of short sentences with relatively explicit sentiment cues, the native function demonstrated how it can support an initial automated classification. The experiment does not establish that the model will perform equally well on more varied texts or real-world data.

The sample does not sufficiently evaluate phenomena such as irony, sarcasm, complex negation, ambiguity, conversational context, or opinions combining positive and negative aspects. The 100% agreement must be interpreted only as the result observed in these five examples.

**Future possibilities — not implemented in this project**

- Classify product and service reviews.
- Organize customer comments and feedback by sentiment.
- Analyze customer-service messages to identify topics that require attention.
- Evaluate a larger, representative dataset labeled by people.
- Compare the native function with other classification approaches.

These are possible directions for future work; they are not part of the current implementation.

### Results

Observed distribution across the five sentences:

| Category | Count |
|---|---:|
| Negative | 2 |
| Neutral | 1 |
| Positive | 2 |
| **Total** | **5** |

The comparison between manual labels and AI results showed agreement in all five cases. The sample size and simplicity do not support statistical generalizations.

### Environment and scope

The documented execution was performed in **Databricks Free Edition**, using the compute environment provided by the platform. The project does not demonstrate the creation or administration of a dedicated cluster in an Azure subscription.

The repository uses **GitHub Actions** for static validation of the notebook's structure and syntax. This workflow is not an Azure DevOps integration and does not execute the notebook in Databricks.

The scope is intentionally demonstrative: there is no external data ingestion, Delta Lake persistence, production pipeline, or statistical evaluation using a large dataset.

### How to run

**Prerequisites**

- A Databricks account and workspace with access to a compatible environment.
- Active compute attached to the notebook.
- Permission to run notebooks and use the AI features enabled in the workspace.
- Availability of the `ai_analyze_sentiment()` SQL function in the selected environment.

The notebook uses Python and PySpark provided by Databricks. The current code does not declare additional Python package installations. Runtime and Spark versions are managed by the workspace and may vary.

**Steps**

1. Download [`analise_sentencas_ia.ipynb`](analise_sentencas_ia.ipynb).
2. Import the notebook into your Databricks workspace.
3. Attach compatible compute.
4. Confirm that `ai_analyze_sentiment()` is available.
5. Run the code cells in the presented order.
6. Review the tables, comparison, summary, and visualizations.

Saved outputs document a previous execution. To reproduce the experiment, run the notebook again in a compatible workspace. Function availability and results may depend on the environment and its permissions.

### Project evidence

The six published screenshots are described and organized in the [evidence index](evidencias-analise-sentimentos/README.md).

The screenshots are displayed in the Portuguese section above.

### Automated validation

GitHub Actions runs static validation on pushes to `main`, pull requests targeting `main`, and manual workflow dispatch. The script checks:

- Valid JSON and Jupyter Notebook 4 format.
- Cell structure and the presence of Python cells.
- Python syntax in code cells.

This validation **does not execute PySpark**, access Databricks compute, or verify the availability or behavior of `ai_analyze_sentiment()`. Functional execution requires a compatible Databricks workspace.

Files: [GitHub Actions workflow](.github/workflows/notebook-validation.yml) · [validation script](.github/scripts/validate_notebook.py).

### Known limitations

- The sample contains only five sentences and is not representative of real-world data.
- The 5/5 agreement is not a general accuracy metric.
- Input data is defined directly in the notebook.
- Visualizations are native Databricks features associated with saved outputs; reproducing them depends on the Databricks environment.
- GitHub workflow checks structure and syntax but do not replace functional tests in Databricks.
- Availability of `ai_analyze_sentiment()` depends on workspace support and permissions.

### License

This project is released under the [MIT License](LICENSE). The license permits use, copying, modification, and distribution, including for commercial purposes, provided that the copyright notice and license text are retained. It does not replace the terms applicable to third-party services and features, such as Databricks.
