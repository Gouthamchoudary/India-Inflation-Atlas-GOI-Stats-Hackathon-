import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from dash import Dash, dcc, html, Input, Output, State
import dash_bootstrap_components as dbc

# Load data
item_df = pd.read_csv('itemIndex.csv')
state_df = pd.read_csv('stateIndex.csv')
item_df['date'] = pd.to_datetime(item_df['year'].astype(str) + '-' + item_df['month'].astype(str) + '-01')
state_df['date'] = pd.to_datetime(state_df['year'].astype(str) + '-' + state_df['month'].astype(str) + '-01')

items = sorted(item_df['description'].unique())
states = sorted(state_df['state'].unique())

# Initialize app
app = Dash(__name__, external_stylesheets=[dbc.themes.COSMO])
app.title = "India Inflation Atlas"

# Layout
app.layout = html.Div(id='app-root', className='theme-light', children=[
    # Navbar
    dbc.Navbar(
        dbc.Container([
            html.A(
                dbc.Row([
                    dbc.Col(html.Img(src="https://www.mospi.gov.in/sites/all/themes/mospi/images/emblem-dark.png", height="40px")),
                    dbc.Col(dbc.NavbarBrand("India Inflation Atlas", className="ms-2")),
                ], align="center"),
                href="#"
            ),
            dbc.NavbarToggler(id="navbar-toggler"),
            dbc.Collapse(
                dbc.Nav([
                    dbc.NavItem(dbc.NavLink("About", href="#", id='btn-about')),
                    dbc.NavItem(dbc.NavLink("Data Info", href="#", id='btn-data')),
                    dbc.NavItem(dbc.NavLink("Source", href="https://mospi.gov.in/", target="_blank")),
                    dbc.NavItem(dbc.Switch(id="switch-theme", label="Dark", value=False)),
                ], className="ms-auto", navbar=True),
                id="navbar-collapse", navbar=True
            ),
        ]),
        color="light", light=True, className="shadow-sm sticky-top"
    ),
    # Offcanvas About
    dbc.Offcanvas(
        html.Div([
            html.H4("About This Dashboard", className="mb-3"),
            html.P("Built for Innovate with GoIStats hackathon."),
            html.P("Interactive CPI analysis: items, states, comparison, forecasting."),
        ]),
        id="offcanvas-about", title="About",
    ),
    # Offcanvas Data
    dbc.Offcanvas(
        html.Div([
            html.H4("About the Data", className="mb-3"),
            html.Ul([
                html.Li("MoSPI CPI series 2013-2025."),
                html.Li("Item and state-level CPI indices."),
            ]),
        ]),
        id="offcanvas-data", title="Data Info",
    ),
    # Main Container
    dbc.Container([
        # Controls
        dbc.Row([
            dbc.Col([dcc.Tabs(id='tabs', value='item', children=[
                dcc.Tab(label='Item Analysis', value='item'),
                dcc.Tab(label='State Analysis', value='state'),
                dcc.Tab(label='Compare', value='compare'),
                dcc.Tab(label='Forecast', value='forecast'),
            ])], width=12)
        ], className="my-3"),
        html.Div(id='controls'),
        html.Div(id='visuals'),
    ], fluid=True)
])

# Callbacks for Offcanvas and theme
@app.callback(
    Output('offcanvas-about', 'is_open'),
    [Input('btn-about', 'n_clicks')], [State('offcanvas-about', 'is_open')]
)
def toggle_about(n, is_open):
    if n:
        return not is_open
    return is_open

@app.callback(
    Output('offcanvas-data', 'is_open'),
    [Input('btn-data', 'n_clicks')], [State('offcanvas-data', 'is_open')]
)
def toggle_data(n, is_open):
    if n:
        return not is_open
    return is_open

@app.callback(
    Output('app-root', 'className'),
    [Input('switch-theme', 'value')]
)
def toggle_theme(is_dark):
    return 'theme-dark' if is_dark else 'theme-light'

# Placeholder for future control/visual callbacks
@app.callback(
    [Output('controls', 'children'), Output('visuals', 'children')],
    [Input('tabs', 'value')]
)
def render_tab(tab):
    return html.Div(), html.Div()

if __name__ == '__main__':
    app.run(debug=True)
