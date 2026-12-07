
from dash import Dash, html, dcc, Input, Output
from preprocessamento import preparar_dados
import plotly.express as px



app = Dash(__name__, assets_folder='assets')

app.title = 'Dashboard de vendas'

df = preparar_dados('data/dataset_original.csv')



categorias = sorted(df['categoria'].unique())
formas_pagamento = sorted(df['forma_pagamento'].unique())
locais = sorted(df['local_compra'].unique())
valor_minimo = float(df['valor_total'].min())
valor_maximo = float(df['valor_total'].max())

app.layout = html.Div([

    # CABEÇALHO
    html.Div([
        html.H1('Dashboard de vendas'),
        html.P('Análise de vendas de uma loja de varejo'),
        html.P('Fonte: Retail Store Sales - Kaggle')
    ], className='cabecalho'),


    # FILTROS CATEGÓRICOS
    html.Div([

        html.Div([
            html.Label('Categoria:'),

            dcc.Dropdown(
                options=categorias,
                id='filtro-categoria',
                multi=True,
                placeholder='Todas as categorias'
            )
        ], className='filtro'),

        html.Div([
            html.Label('Forma de pagamento:'),

            dcc.Dropdown(
                options=formas_pagamento,
                id='filtro-pagamento',
                multi=True,
                placeholder='Todas as formas de pagamento'
            )
        ], className='filtro'),

        html.Div([
            html.Label('Local da compra:'),

            dcc.Dropdown(
                options=locais,
                id='filtro-local',
                multi=True,
                placeholder='Todos os locais'
            )
        ], className='filtro')

    ], className='filtros'),


    html.Div([
        html.Label('Intervalo de valores das vendas:'),

        dcc.RangeSlider(
            id='filtro-valor',
            min=valor_minimo,
            max=valor_maximo,
            step=0.5,
            value=[valor_minimo, valor_maximo],
            marks={
                v: {
                    'label': str(v),
                    'style': {'color': '#cbd5e1'}
                }
                for v in [5, 100, 200, 300, 410]
            },
            tooltip={
                'placement': 'top',
                'always_visible': False
            }
        )

    ], className='filtro-valor'),


    html.Div([

        html.Div([
            html.H3('Faturamento total'),
            html.H2(id='kpi-faturamento')
        ], className='indicador'),

        html.Div([
            html.H3('Total de vendas'),
            html.H2(id='kpi-vendas')
        ], className='indicador'),

        html.Div([
            html.H3('Ticket médio'),
            html.H2(id='kpi-ticket')
        ], className='indicador'),

        html.Div([
            html.H3('Total de clientes'),
            html.H2(id='kpi-clientes')
        ], className='indicador')

    ], className='indicadores'),

    html.Div([

        dcc.Graph(
            id='grafico-vendas-categoria',
            className='grafico'
        ),

        dcc.Graph(
            id='grafico-forma-de-pagamento',
            className='grafico'
        ),

        dcc.Graph(
            id='grafico-faturamento-mensal',
            className='grafico'
        ),

        dcc.Graph(
            id='grafico-distribuicao-vendas',
            className='grafico'
        )

    ], className='graficos'),


    # RODAPÉ
    html.Div([
        html.P('Dashboard de vendas | Análise de dados com Python e Plotly Dash')
    ], className='rodape')

], className='container')


@app.callback(

    Output('grafico-vendas-categoria', 'figure'),
    Output('grafico-forma-de-pagamento', 'figure'),
    Output('grafico-faturamento-mensal', 'figure'),
    Output('grafico-distribuicao-vendas', 'figure'),

    Output('kpi-faturamento', 'children'),
    Output('kpi-vendas', 'children'),
    Output('kpi-ticket', 'children'),
    Output('kpi-clientes', 'children'),

    Input('filtro-categoria', 'value'),
    Input('filtro-pagamento', 'value'),
    Input('filtro-local', 'value'),
    Input('filtro-valor', 'value')
)

def atualizar_graficos(categorias, pagamentos, locais, valores):

    dff = df.copy()



    if categorias:
        dff = dff[dff['categoria'].isin(categorias)]

    if pagamentos:
        dff = dff[dff['forma_pagamento'].isin(pagamentos)]

    if locais:
        dff = dff[dff['local_compra'].isin(locais)]

    if valores:
       dff = dff[dff['valor_total'].between(valores[0], valores[1])]



    faturamento = dff['valor_total'].sum()

    total_vendas = len(dff)

    ticket_medio = (
        dff['valor_total'].mean()
        if total_vendas > 0 else 0
    )

    total_clientes = dff['id_cliente'].nunique()



    vendas_categoria = (
        dff.groupby('categoria')['valor_total']
        .sum()
        .reset_index()
    )

    fig_produtos = px.bar(
        vendas_categoria,
        x='categoria',
        y='valor_total',
        title='Faturamento por categoria',
        labels={
            'categoria': 'Categoria',
            'valor_total': 'Faturamento'
        },
        color='categoria',
        template='plotly_dark'
    )

    fig_produtos.update_layout(showlegend=False)



    pagamentos_df = (
        dff['forma_pagamento']
        .value_counts()
        .reset_index()
    )

    fig_pagamentos = px.pie(
        pagamentos_df,
        names='forma_pagamento',
        values='count',
        title='Distribuição das formas de pagamento',
        template='plotly_dark',
        hole=0.5
    )



    dff['periodo'] = (
        dff['data_transacao']
        .dt.to_period('M')
        .astype(str)
    )

    vendas_mensais = (
        dff.groupby('periodo')['valor_total']
        .sum()
        .reset_index()
    )

    fig_mensal = px.line(
        vendas_mensais,
        x='periodo',
        y='valor_total',
        title='Evolução mensal do faturamento',
        markers=True,
        labels={
            'periodo': 'Período',
            'valor_total': 'Faturamento'
        },
        template='plotly_dark'
    )

    fig_mensal.update_traces(
        line=dict(color='#38bdf8', width=3)
    )


    fig_distribuicao = px.histogram(
        dff,
        x='valor_total',
        nbins=30,
        title='Distribuição dos valores das vendas',
        labels={
            'valor_total': 'Valor da venda',
            'count': 'Frequência'
        },
        template='plotly_dark'
    )

    fig_distribuicao.update_traces(
        marker_color='#38bdf8'
    )

    fig_distribuicao.update_yaxes(
        title_text='Frequência'
    )



    for fig in [
        fig_produtos,
        fig_pagamentos,
        fig_mensal,
        fig_distribuicao
    ]:

        fig.update_layout(
            paper_bgcolor='#1e293b',
            plot_bgcolor='#1e293b',
            font_color='#f8fafc',
            font_family='Arial',
            title_font_size=18,
            height=400,
            margin=dict(
                l=40,
                r=30,
                t=65,
                b=50
            )
        )

        fig.update_xaxes(
            gridcolor='#334155',
            automargin=True
        )

        fig.update_yaxes(
            gridcolor='#334155',
            automargin=True
        )



    return (
        fig_produtos,
        fig_pagamentos,
        fig_mensal,
        fig_distribuicao,
        f'$ {faturamento:,.2f}',
        f'{total_vendas:,}',
        f'$ {ticket_medio:,.2f}',
        f'{total_clientes:,}'
    )



if __name__ == '__main__':
    app.run(debug=True)
