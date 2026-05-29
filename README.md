# 📊 DGT2823 - Tecnologias para Desenv. de Soluções de Big Data

> Implementação de análise e limpeza de dados utilizando a biblioteca Pandas em Python, focando no tratamento de valores nulos, conversão de tipos de dados e manipulação de DataFrames.

## 📍 Contexto
A prática foi desenvolvida individualmente como parte da disciplina de **Tecnologias para Desenvolvimento de Soluções de Big Data**, focando no tratamento de dados para posterior mineração e análise.

## 🎯 Objetivo da Prática
* Ler arquivos CSV utilizando a biblioteca Pandas (Python).
* Criar subconjuntos de dados a partir de conjuntos existentes.
* Configurar o número máximo de linhas exibidas na visualização de dados.
* Utilizar métodos para exibir as primeiras e últimas "N" linhas de um conjunto de dados.
* Extrair informações gerais sobre colunas, linhas e tipos de dados.
* Realizar a limpeza e tratamento de dados corrompidos ou ausentes.

## 💻 Tecnologias e Materiais Utilizados
* **Linguagem:** Python 3
* **Bibliotecas:** Pandas, NumPy
* **Ambiente:** Interpretador Python / Jupyter Notebook / Google Colab
* **Dados:** Dataset no formato CSV (Colunas: *ID, Duration, Date, Pulse, Maxpulse, Calories*)

## 📦 Execução
O projeto seguiu um roteiro estruturado de tratamento de dados:
1. **Leitura de Dados:** Importação do arquivo CSV com configurações específicas de separador (`;`) e engine.
2. **Exploração Inicial:** Visualização de subconjuntos de dados e metadados (`info`, `head`, `tail`).
3. **Tratamento de Nulos:** Substituição de valores ausentes na coluna `Calories` por `0` e tratamento inicial da coluna `Date`.
4. **Conversão de Tipos:** Transformação da coluna `Date` para o formato `datetime`, corrigindo inconsistências de formatação (ex: valores brutos como `"20201226"`).
5. **Limpeza de Registros:** Remoção de linhas com dados nulos remanescentes para garantir a integridade da análise.
6. **Validação:** Verificação final da estrutura do DataFrame após todos os processos de transformação.

## 📊 Resultados
Foram validadas as seguintes funcionalidades durante a execução:
* Carregamento correto de dados externos via Pandas.
* Manipulação eficiente de DataFrames e criação de subconjuntos.
* Sucesso na substituição de valores nulos (`NaN`) por valores padrão.
* Correção de erros de formatação de data e conversão para o tipo `datetime`.
* Remoção efetiva de registros inválidos.
* **Entrega final:** Geração de um conjunto de dados limpo e pronto para processos de Big Data.

---

## ✅ Autor
**Pedro Henrique Marques Medeiros Pinho**
