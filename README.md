# Dashboard de Vendas de Varejo

## Objetivo

Este projeto tem como objetivo realizar o pré-processamento e a análise de dados de vendas de uma loja de varejo, utilizando Python, Pandas e Plotly Dash para construir um dashboard interativo.

## Conjunto de dados

- Nome: Retail Store Sales (Dirty for Data Cleaning)
- Fonte: Kaggle
- Link: https://www.kaggle.com/datasets/ahmedmohamed2003/retail-store-sales-dirty-for-data-cleaning/data
- Quantidade original de registros: 12.575
- Quantidade original de colunas: 11
- Quantidade de registros após a limpeza: 11.971
- Quantidade de colunas após a limpeza: 12

## Pré-processamento dos dados

Inicialmente, foram utilizados os métodos `head()`, `info()`, `describe()`, `isna().sum()`, `value_counts()` e `duplicated()` para investigar a estrutura e a qualidade dos dados.

Durante a exploração, foram identificados valores ausentes nas colunas de produto, preço unitário, quantidade, valor total e desconto aplicado.

### Tratamentos realizados

- Recuperação de 609 preços unitários ausentes por meio da divisão do valor total pela quantidade.
- Remoção de 604 registros que não possuíam informações essenciais de quantidade e valor total.
- Recuperação de 609 nomes de produtos utilizando agrupamentos por categoria e preço unitário, após verificar a correspondência entre essas informações.
- Preenchimento de 3.988 valores ausentes na coluna de desconto aplicado com a classificação "Desconhecido", evitando atribuir descontos sem evidências.
- Verificação de registros duplicados.
- Conversão da coluna de data para o formato datetime.
- Conversão da quantidade para o tipo inteiro.
- Criação das colunas derivadas de ano e mês da transação.
- Padronização de textos e tradução dos nomes das colunas e valores categóricos.
- Remoção da coluna de identificação da transação, que não era necessária para as análises realizadas.

Todas as etapas foram reunidas na função `preparar_dados(caminho)`.

O resultado do pré-processamento foi exportado para o arquivo `data/dataset_limpo.csv`.

## Dashboard

O dashboard permite explorar os dados por meio de quatro filtros:

- Categoria de produto.
- Forma de pagamento.
- Local da compra.
- Intervalo de valores das vendas.

### Indicadores

- Faturamento total.
- Total de vendas.
- Ticket médio.
- Total de clientes.

### Gráficos

- Gráfico de barras: faturamento por categoria.
- Gráfico de rosca: distribuição das formas de pagamento.
- Gráfico de linha: evolução mensal do faturamento.
- Histograma: distribuição dos valores das vendas.

Os gráficos e indicadores são atualizados dinamicamente por meio de callbacks com múltiplas entradas e saídas.

## Tecnologias utilizadas

- Python
- Pandas
- Plotly Express
- Plotly Dash
- CSS

## Como instalar e executar

Instale as dependências:

```bash
pip install -r requirements.txt
```

Para gerar o conjunto de dados limpo:

```bash
python preprocessamento.py
```

Para executar o dashboard:

```bash
python app.py
```

Acesse no navegador:

http://127.0.0.1:8050

## Captura de tela

![Dashboard de vendas](dashboard.png)

## Uso de inteligência artificial

O ChatGPT foi utilizado como ferramenta de apoio durante o desenvolvimento do projeto, auxiliando na compreensão dos métodos do Pandas, investigação e tratamento de valores ausentes, construção dos gráficos, desenvolvimento dos callbacks, estilização com CSS, revisão dos requisitos e explicação dos códigos.

A ferramenta também auxiliou na elaboração da documentação e na identificação de melhorias no projeto.

## Integrantes

- Eduardo dos Santos Freitas, Vanderson Felipe
