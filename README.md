# 🐍 Programação em Python para Data Science

Atividades práticas do curso **Programação em Python para Data Science** (60 h), do **SENAI "A. Jacob Lafer"** (Santo André/SP), realizado de 09/06/2025 a 15/07/2025.

O repositório mostra a evolução do curso, dos primeiros cálculos em Python até modelos de Machine Learning.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)

## 📚 Conteúdo

| Aula | Tema | Principais assuntos |
|---|---|---|
| 02 | [Introdução ao Python](notebooks/aula_02_introducao_ao_python.ipynb) | cálculos, variáveis, `print` |
| 03 | [Input e strings](notebooks/aula_03_input_e_strings.ipynb) | `input`, manipulação de texto |
| 04 | [Estruturas condicionais](notebooks/aula_04_estruturas_condicionais.ipynb) | `if/else`, operadores lógicos, exceções |
| 05 | [Estruturas de repetição](notebooks/aula_05_estruturas_de_repeticao.ipynb) | `while`, `for`, `range` |
| 07 | [Listas](notebooks/aula_07_listas.ipynb) | métodos de lista |
| 08 | [Tuplas e dicionários](notebooks/aula_08_tuplas_e_dicionarios.ipynb) | estruturas de dados |
| 10 | [Funções e arquivos](notebooks/aula_10_funcoes_e_arquivos_de_texto.ipynb) | funções, TXT, JSON |
| 12 | [Importação de dados](notebooks/aula_12_importacao_de_dados_com_pandas.ipynb) | CSV, JSON, Excel, web, SQLite |
| 13 | [Tratamento de dados](notebooks/aula_13_tratamento_de_dados.ipynb) | limpeza e análise exploratória |
| 14 | [Agrupamento e Seaborn](notebooks/aula_14_agrupamento_e_seaborn.ipynb) | filtros, `groupby`, gráficos |
| 15 | [Matplotlib](notebooks/aula_15_matplotlib.ipynb) | linhas, barras, histogramas |
| 16 | [Junção de tabelas e yfinance](notebooks/aula_16_juncao_de_tabelas_e_yfinance.ipynb) | `concat`, `merge`, subplots |
| 17 | [ML: classificação](notebooks/aula_17_machine_learning_classificacao.ipynb) | LinearSVC, KNN, árvore de decisão |
| 18 | [ML: regressão](notebooks/aula_18_machine_learning_regressao.ipynb) | regressão linear, correlação |
| 🏁 | [**Trabalho final: Titanic**](notebooks/trabalho_final_titanic.ipynb) | treino, métricas, Pickle e programa de previsão |

## 🏁 Trabalho final

Previsão de sobrevivência de passageiros do Titanic a partir de classe, sexo e idade. O modelo é treinado, avaliado, salvo com `joblib` e usado em um programa interativo. Foram testadas duas abordagens: **Regressão Linear** e **LinearSVC**.

> O LinearSVC obteve 92,86% de acurácia em uma amostra de teste pequena. Nesta base, o sexo do passageiro explica quase todo o resultado, por isso o número não deve ser lido como desempenho geral.

## 📁 Estrutura

```
├── notebooks/    # aulas e trabalho final (com as saídas salvas)
├── exercicios/   # exercícios de repetição em scripts .py
├── dados/        # bases usadas nas aulas
├── assets/       # imagem do certificado
└── requirements.txt
```

## ▶️ Como executar

```bash
git clone https://github.com/SEU_USUARIO/python-data-science-senai.git
cd python-data-science-senai
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook notebooks/
```

Os caminhos são relativos à pasta `notebooks/`. As aulas 12 e 16 precisam de internet. No Google Colab, é preciso clonar o repositório e entrar em `notebooks/` antes de executar.

## 🎓 Certificado

<p align="center">
  <img src="assets/certificado.png" alt="Certificado de Programação em Python para Data Science - SENAI" width="600">
</p>

## 👤 Autor

**Danilo Andrade Santos**

---

Os enunciados e o material didático pertencem ao SENAI-SP. As bases de dados pertencem às respectivas fontes. Este repositório tem finalidade educacional e de portfólio.
