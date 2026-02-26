
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

df = pd.read_csv("ev_global_data.csv")

app = Dash(__name__)

app.layout = html.Div([
    html.H1("EV Market Forecast Dashboard", style={"textAlign":"center"}),
    dcc.Dropdown(df['country'].unique(), value='India', id='country'),
    dcc.Graph(id='line'),
    dcc.Graph(id='map')
])

@app.callback(
    Output('line','figure'),
    Input('country','value')
)
def update_line(country):
    d = df[df['country']==country]
    return px.line(d, x='year', y='ev_sales', title=f"EV Sales Trend - {country}")

@app.callback(
    Output('map','figure'),
    Input('country','value')
)
def update_map(country):
    latest = df[df['year']==df['year'].max()]
    return px.choropleth(latest, locations='country',
                         locationmode='country names',
                         color='ev_sales',
                         title="Global EV Adoption")

if __name__ == "__main__":
    app.run(debug=True)
