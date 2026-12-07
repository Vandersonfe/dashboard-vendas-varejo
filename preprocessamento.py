import pandas as pd




def preparar_dados(caminho):
    df = pd.read_csv(caminho)


    print('\nPrimeiras linhas:')
    print(df.head())

    print('\nInformações do dataset:')
    df.info()

    print('\nEstatísticas descritivas:')
    print(df.describe())

    print('\nValores ausentes:')
    print(df.isna().sum())

    print('\nCategorias:')
    print(df['Category'].value_counts())

    print('\nRegistros duplicados:')
    print(df.duplicated().sum())

    df = df.drop_duplicates()



    df = df.rename(columns={
        'Transaction ID': 'id_transacao',
        'Customer ID': 'id_cliente',
        'Category': 'categoria',
        'Item': 'produto',
        'Price Per Unit': 'preco_unitario',
        'Quantity': 'quantidade',
        'Total Spent': 'valor_total',
        'Payment Method': 'forma_pagamento',
        'Location': 'local_compra',
        'Transaction Date': 'data_transacao',
        'Discount Applied': 'desconto_aplicado'
    })



    # print('\n Dados ausentes')
    # print(df.isna().sum())

    # print('\n Dados duplicados')
    # print(df.duplicated().sum())

    # print(df.describe())

    # print(df['preco_unitario'].value_counts(dropna=False))

    # print(df['forma_pagamento'].value_counts(dropna=False))

    # print(df['desconto_aplicado'].value_counts(dropna=False))

    # print(df['data_transacao'].value_counts(dropna=False))

    # print(df['categoria'].value_counts(dropna=False))

    # print(df['local_compra'].value_counts(dropna=False))

    # print(df['produto'].nunique())

    # print(df[['preco_unitario', 'quantidade', 'valor_total', 'desconto_aplicado']].head(20))

    validos = df[['preco_unitario', 'quantidade', 'valor_total']].dropna()

    calculo = validos['preco_unitario'] * validos['quantidade']

    comparacao = calculo != validos['valor_total']

    # print(comparacao.sum())

    df['preco_unitario'] = df['preco_unitario'].fillna(df['valor_total'] / df['quantidade'])

    # print(df.isna().sum())

    ausentes = df['quantidade'].isna() & df['valor_total'].isna()
    # print(ausentes.sum())

    df = df.dropna(subset=['quantidade'])
    # print(df.shape)
    # print(df.isna().sum())

    produto = df.groupby(['categoria', 'preco_unitario'])['produto'].nunique()
    # print(produto)
    # print(produto[produto !=1])

    produto_recuperado = df.groupby(['categoria', 'preco_unitario'])['produto'].transform('first')

    df['produto'] = df['produto'].fillna(produto_recuperado)

    # print(df.isna().sum())

    df['desconto_aplicado'] = df['desconto_aplicado'].fillna('Desconhecido')

    # print(df['desconto_aplicado'].value_counts())
    # print(df.isna().sum())

    df['data_transacao'] = pd.to_datetime(df['data_transacao'])

    # print((df['quantidade']% 1 != 0).sum())

    df['quantidade'] = df['quantidade'].astype(int)

    # df.info()

    df['ano_transacao'] = df['data_transacao'].dt.year
    df['mes_transacao'] = df['data_transacao'].dt.month

    # print(df[['data_transacao', 'ano_transacao', 'mes_transacao']].head())

    df['categoria'] = df['categoria'].str.strip()
    df['produto'] = df['produto'].str.strip()
    df['forma_pagamento'] = df['forma_pagamento'].str.strip()
    df['local_compra'] = df['local_compra'].str.strip()

    df['forma_pagamento'] = df['forma_pagamento'].replace({
        'Cash': 'Dinheiro',
        'Digital Wallet': 'Carteira digital',
        'Credit Card': 'Cartão de crédito'
    })

    df['local_compra'] = df['local_compra'].replace({
    'In-store': 'Loja física',
    'Online': 'Loja virtual'
    })

    # print(df['forma_pagamento'].value_counts())
    # print(df['local_compra'].value_counts())

    df['categoria'] = df['categoria'].replace({
        'Furniture': 'Móveis',
        'Food': 'Alimentos',
        'Electric household essentials': 'Eletrodomésticos',
        'Milk Products': 'Laticínios',
        'Butchers': 'Açougue',
        'Beverages': 'Bebidas',
        'Computers and electric accessories': 'Informática e acessórios elétricos',
        'Patisserie': 'Confeitaria'
    })

    df['desconto_aplicado'] = df['desconto_aplicado'].astype(str)

    df['desconto_aplicado'] = df['desconto_aplicado'].replace({
        'True': 'Com desconto',
        'False': 'Sem desconto'
    })

    df = df.drop(columns=['id_transacao'])

    # print(df['categoria'].value_counts())
    # print(df['desconto_aplicado'].value_counts())

    return df


if __name__ == '__main__':
    df = preparar_dados('data/dataset_original.csv')
    df.to_csv('data/dataset_limpo.csv', index=False)
    # print(df.head())
    # print(df.shape)
    # print(df.isna().sum())
    # df.info()