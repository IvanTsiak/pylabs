# Цяк Іван Петрович, К-24

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dash import Dash, dcc, html, Input, Output

df = pd.read_csv('weather2026.csv')
df = df.dropna(subset=['період'])

df['хмарність'] = df['хмарність'].str.replace('%', '', regex=False).astype(float)
df['опади'] = df['опади'].astype(str).str.replace('-', '0').str.replace(' м.м.', '', regex=False).astype(float)
df['денна темп'] = df['денна температура повітря'].str.replace('°C', '', regex=False).astype(float)
df['нічна темп'] = df['нічна температура повітря'].str.replace('°C', '', regex=False).astype(float)
df['вітер'] = df['сила вітру'].str.replace(' м/с', '', regex=False).astype(float)

bins = [-1, 34.99, 70, 100.1]
labels = ['сонячний', 'мінлива хмарність', 'хмарний']
df['категорія хмарності'] = pd.cut(df['хмарність'], bins=bins, labels=labels)
df['опади розмір'] = df['опади'].replace(0, 0.5)
df['відхилення темп'] = df['нічна темп'] - df['денна темп']
df['є опади'] = df['опади'] > 0

app = Dash(__name__)

app.layout = html.Div(children=[
    html.H1("Виконавець: Цяк Іван Петрович, Група: К-24"),

    html.Div([
        html.H2("Графіки за обраний період"),
        html.Div([
            html.Label("Оберіть місяць: "),
            dcc.Dropdown(
                id='period-dropdown',
                options=[{'label': p, 'value': p} for p in sorted(df['період'].unique())],
                value=sorted(df['період'].unique())[0],
                clearable=False,
            ),
        ]),
        
        html.Div([
            html.Label("Оберіть тип графіка для обраного місяця: "),
            dcc.RadioItems(
                id='period-chart-type',
                options=[
                    {'label': 'Зміна денної та нічної температури', 'value': 'temp'},
                    {'label': 'Хмарність', 'value': 'clouds'},
                    {'label': 'Сила вітру', 'value': 'wind'},
                    {'label': 'Графік денної температури з кількістю опадів', 'value': 'scatter'}
                ],
                value='temp',
            ),
        ]),
        dcc.Graph(id='period-graph')
    ]),
    
    html.Div([
        html.H2("Аналітика за весь період"),
        html.Div([
            html.Label("Оберіть діаграму: "),
            dcc.RadioItems(
                id='analytics-chart-type',
                options=[
                    {'label': 'Гістограма відхилення нічної температури від денної', 'value': 'hist'},
                    {'label': 'Стовпчикова діаграма хмарності з накопиченням', 'value': 'bar'},
                    {'label': 'Діаграма "сонячного вибуху" з розподілом днів', 'value': 'sunburst'},
                    {'label': 'Кругова діаграма з кількістю у місяці днів з опадами', 'value': 'pie'}
                ],
                value='hist',
            ),
        ]),
        dcc.Graph(id='analytics-graph')
    ])
])

@app.callback(
    Output('period-graph', 'figure'),
    [Input('period-dropdown', 'value'),
     Input('period-chart-type', 'value')]
)
def update_period_graph(period, chart_type):
    dff = df[df['період'] == period].copy()

    if chart_type == 'temp':
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=dff['день'], y=dff['денна темп'], mode='lines+markers', name='Денна темп.'))
        fig.add_trace(go.Scatter(x=dff['день'], y=dff['нічна темп'], mode='lines+markers', name='Нічна темп.'))
        fig.update_layout(title=f'Зміна денної та нічної температури в {period}', 
                          xaxis_title='День місяця', yaxis_title='Температура (°C)')
        return fig
        
    elif chart_type == 'clouds':
        fig = px.bar(dff, x='день', y='хмарність', title=f'Хмарність в {period}')
        fig.update_layout(xaxis_title='День місяця', yaxis_title='Хмарність (%)')
        return fig
        
    elif chart_type == 'wind':
        fig = px.line(dff, x='день', y='вітер', markers=True, title=f'Сила вітру в {period}')
        fig.update_layout(xaxis_title='День місяця', yaxis_title='Сила вітру (м/с)')
        return fig
        
    elif chart_type == 'scatter':
        fig = px.scatter(dff, x='день', y='денна темп', size='опади розмір',
                         color='опади',
                         color_continuous_scale='Portland_r',
                         title=f'Графік денної температури з кількістю опадів в {period}',
                         labels={'опади': 'Опади (м.м.)', 'день': 'День місяця', 'денна темп': 'Денна темп. (°C)'})
        fig.update_traces(marker=dict(sizemin=4))
        return fig
    
@app.callback(
    Output('analytics-graph', 'figure'),
    Input('analytics-chart-type', 'value')
)
def update_analytics_graph(chart_type):
    sorted_periods = sorted(df['період'].unique())
    if chart_type == 'hist':
        fig = px.histogram(df, x='відхилення темп', nbins=15, 
                           title='Гістограма відхилення нічної температури від денної')
        max_abs = df['відхилення темп'].abs().max()
        limit = max_abs + 1
        fig.update_layout(xaxis_title='Відхилення (°C)', yaxis_title='Кількість випадків', xaxis=dict(range=[-limit, limit]))
        return fig
        
    elif chart_type == 'bar':
        cloud_counts = df.groupby(['період', 'категорія хмарності'], observed=True).size().reset_index(name='кількість днів')
        cloud_counts['накопичено днів'] = cloud_counts.groupby('категорія хмарності')['кількість днів'].cumsum()
        fig = px.bar(cloud_counts, x='період', y='накопичено днів', color='категорія хмарності',
                     title='Стовпчикова діаграма хмарності з накопиченням', 
                     barmode='group', 
                     category_orders={'категорія хмарності': ['сонячний', 'мінлива хмарність', 'хмарний'],
                                      'період': sorted_periods})
        fig.update_layout(xaxis_title='Місяць', yaxis_title='Накопичена кількість днів')
        return fig
        
    elif chart_type == 'sunburst':
        cloud_counts = df.groupby(['період', 'категорія хмарності'], observed=True).size().reset_index(name='кількість днів')
        cloud_counts = cloud_counts[cloud_counts['кількість днів'] > 0]
        fig = px.sunburst(cloud_counts, path=['період', 'категорія хмарності'], values='кількість днів',
                          title='Діаграма "сонячного вибуху" з розподілом днів')
        
        fig.update_traces(sort=False)
        return fig
        
    elif chart_type == 'pie':
        precip_days = df[df['є опади']].groupby('період').size().reset_index(name='кількість днів')
        fig = px.pie(precip_days, names='період', values='кількість днів', 
                     title='Кругова діаграма з кількістю у місяці днів з опадами',
                     category_orders={'період': sorted_periods})

        fig.update_traces(sort=False)             
        return fig
    
if __name__ == '__main__':
    app.run(debug=True)