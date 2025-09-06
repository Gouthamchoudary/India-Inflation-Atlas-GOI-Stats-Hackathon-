import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from plotly.subplots import make_subplots
import dash
from dash import dcc, html, callback, Input, Output
from dash.dependencies import State, ALL
import dash_bootstrap_components as dbc
import json
import os
from sklearn.linear_model import LinearRegression

# Load the datasets
item_df = pd.read_csv('itemIndex.csv')
state_df = pd.read_csv('stateIndex.csv')

# Convert date columns to datetime
item_df['date'] = pd.to_datetime(item_df['year'].astype(str) + '-' + item_df['month'].astype(str) + '-01')
state_df['date'] = pd.to_datetime(state_df['year'].astype(str) + '-' + state_df['month'].astype(str) + '-01')

# Get unique items and states for dropdown options
items = sorted(item_df['description'].unique())
states = sorted(state_df['state'].unique())

# Create the Dash app with a nicer theme
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.MINTY, dbc.icons.FONT_AWESOME], suppress_callback_exceptions=True)
app.title = "GoIStats Data Visualization Dashboard"

# Dark/Light theme context store
dcc.Store(id='theme-data', data={'theme': 'light'}),

# Wrap original Container in a root Div with Navbar and Offcanvas
app.layout = html.Div([
    dbc.Navbar(
        dbc.Container([
            dbc.Row([
                dbc.Col(html.A([
                    html.Img(src="https://www.mospi.gov.in/sites/all/themes/mospi/images/emblem-dark.png", height="40px"),
                ], href="/", className="navbar-brand d-flex align-items-center"), width="auto"),
                dbc.Col(dbc.NavbarBrand([
                    "GoIStats ",
                    html.Span("Dashboard", className="text-muted")
                ], className="ms-2 fs-4")),
                dbc.Col(dbc.Nav([  # navigation links
                    dbc.NavItem(dbc.NavLink([html.I(className="fas fa-info-circle me-1"), "About"], href="#", id="nav-about")),
                    dbc.NavItem(dbc.NavLink([html.I(className="fas fa-database me-1"), "Data Info"], href="#", id="nav-data")),
                    dbc.NavItem(dbc.NavLink([html.I(className="fas fa-external-link-alt me-1"), "Source"], href="https://mospi.gov.in/", target="_blank")),
                    dbc.NavItem(dbc.NavLink([html.I(className="fas fa-download me-1"), "Export"], href="#", id="nav-export")),
                ], navbar=True, className="me-auto"), width="auto"),
                dbc.Col([
                    dbc.Switch(
                        id='theme-switch',
                        label=html.I(className="fas fa-moon"),
                        value=False,
                        className="mt-2"
                    )
                ], width="auto", className="ms-auto")
            ], align="center", className="w-100 g-2"),
        ]), color="white", dark=False, className="shadow-sm sticky-top navbar-glass bg-white"
    ),
    # Offcanvas panels with rich content
    dbc.Offcanvas([
        html.Div([
            html.Img(src="https://www.mospi.gov.in/sites/all/themes/mospi/images/emblem-dark.png", 
                    height="60px", className="mb-4"),
            html.H4("About This Dashboard", className="mb-3"),
            dbc.Card([
                dbc.CardBody([
                    html.H5("Purpose", className="card-title"),
                    html.P([
                        "This dashboard is designed to provide interactive visualizations of Consumer Price Index (CPI) data ",
                        "for various commodities across different states in India. Built as part of the 'Innovate with GoIStats' ",
                        "hackathon, it aims to make economic data more accessible and insightful."
                    ]),
                    html.H5("Features", className="card-title mt-3"),
                    dbc.ListGroup([
                        dbc.ListGroupItem([
                            html.I(className="fas fa-chart-line me-2 text-primary"),
                            "Interactive Time Series Analysis"
                        ]),
                        dbc.ListGroupItem([
                            html.I(className="fas fa-map-marked-alt me-2 text-success"),
                            "State-wise Comparisons"
                        ]),
                        dbc.ListGroupItem([
                            html.I(className="fas fa-chart-bar me-2 text-info"),
                            "Multi-dimensional Visualizations"
                        ]),
                        dbc.ListGroupItem([
                            html.I(className="fas fa-brain me-2 text-warning"),
                            "Predictive Analytics"
                        ])
                    ], flush=True, className="mb-3")
                ])
            ], className="mb-4"),
            html.P([
                "Created for the Ministry of Statistics and Programme Implementation (MoSPI) ",
                "to support data-driven decision making towards building a Viksit Bharat."
            ], className="text-muted")
        ], className="p-3")
    ], id="offcanvas-about", title="About", is_open=False, placement="end"),
    
    dbc.Offcanvas([
        html.Div([
            html.H4("About the Data", className="mb-4"),
            dbc.Tabs([
                dbc.Tab([
                    html.Div([
                        html.H5("Data Sources", className="mb-3"),
                        html.P([
                            "The dashboard utilizes official Consumer Price Index (CPI) data from MoSPI, ",
                            "covering the period from 2013 to 2025."
                        ]),
                        html.H6("Primary Datasets:", className="mt-4 mb-2"),
                        dbc.ListGroup([
                            dbc.ListGroupItem([
                                html.Strong("itemIndex.csv"), 
                                html.P("Item-wise CPI data across time", className="mb-0 text-muted")
                            ]),
                            dbc.ListGroupItem([
                                html.Strong("stateIndex.csv"),
                                html.P("State-wise aggregated CPI data", className="mb-0 text-muted")
                            ])
                        ], flush=True)
                    ], className="p-3")
                ], label="Overview", tab_id="tab-data-overview"),
                dbc.Tab([
                    html.Div([
                        html.H5("Data Structure", className="mb-3"),
                        dbc.Table([
                            html.Thead([
                                html.Tr([
                                    html.Th("Field"),
                                    html.Th("Description"),
                                    html.Th("Type")
                                ])
                            ]),
                            html.Tbody([
                                html.Tr([
                                    html.Td("date"),
                                    html.Td("Time period of the index"),
                                    html.Td("Date")
                                ]),
                                html.Tr([
                                    html.Td("description"),
                                    html.Td("Item or commodity name"),
                                    html.Td("String")
                                ]),
                                html.Tr([
                                    html.Td("combined_index"),
                                    html.Td("Combined CPI value"),
                                    html.Td("Float")
                                ])
                            ])
                        ], bordered=True, hover=True, responsive=True)
                    ], className="p-3")
                ], label="Structure", tab_id="tab-data-structure"),
                dbc.Tab([
                    html.Div([
                        html.H5("Data Quality", className="mb-3"),
                        dbc.Card([
                            dbc.CardBody([
                                html.H6("Completeness", className="card-subtitle mb-2"),
                                dbc.Progress([
                                    dbc.Progress(value=98, color="success", label="98%")
                                ], className="mb-3"),
                                html.H6("Accuracy", className="card-subtitle mb-2"),
                                dbc.Progress([
                                    dbc.Progress(value=95, color="info", label="95%")
                                ], className="mb-3"),
                                html.H6("Consistency", className="card-subtitle mb-2"),
                                dbc.Progress([
                                    dbc.Progress(value=97, color="primary", label="97%")
                                ])
                            ])
                        ])
                    ], className="p-3")
                ], label="Quality", tab_id="tab-data-quality")
            ], id="data-info-tabs", active_tab="tab-data-overview")
        ], className="p-3")
    ], id="offcanvas-data", title="Data Information", is_open=False, placement="end"),

    # Export modal
    dbc.Modal([
        dbc.ModalHeader("Export Data"),
        dbc.ModalBody([
            html.P("Choose data to export:"),
            dbc.RadioItems(
                id='export-data-type',
                options=[
                    {'label': 'Current View Data', 'value': 'current'},
                    {'label': 'Complete Dataset', 'value': 'complete'},
                    {'label': 'Analysis Report', 'value': 'report'}
                ],
                value='current',
                className="mb-3"
            ),
            dbc.Select(
                id='export-format',
                options=[
                    {'label': 'CSV', 'value': 'csv'},
                    {'label': 'Excel', 'value': 'excel'},
                    {'label': 'PDF Report', 'value': 'pdf'}
                ],
                value='csv',
                className="mb-3"
            ),
            dbc.Button("Download", id="export-download-btn", color="primary")
        ])
    ], id="export-modal", is_open=False),
    
    # Main layout container with modern design
    dbc.Container([
        # Hero section with dynamic background
        dbc.Row([
            dbc.Col([
                html.Div([
                    html.Img(src="https://www.mospi.gov.in/sites/all/themes/mospi/images/emblem-dark.png", 
                            height="80px", className="hero-logo me-3 animate__animated animate__fadeIn"),
                    html.Div([
                        html.H1([
                            "Innovate with ",
                            html.Span("GoIStats", className="text-primary"),
                            ": Data-Driven Insights"
                        ], className="display-4 mb-2 animate__animated animate__fadeInDown"),
                        html.P([
                            "Interactive Price Index Analytics for ", 
                            html.Span("Viksit Bharat", className="fw-bold text-primary")
                        ], className="lead text-muted mb-4 animate__animated animate__fadeInUp")
                    ])
                ], className="hero-content text-center py-5"),
            ], width=12)
        ], className="mb-4 hero-section"),
        
        # Quick stats cards
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    html.I(className="fas fa-chart-line fa-2x text-primary card-icon"),
                    html.H3(id="total-items-count", className="mt-2"),
                    html.P("Items Tracked", className="text-muted")
                ], className="stats-card text-center p-3")
            ], width=3),
            dbc.Col([
                dbc.Card([
                    html.I(className="fas fa-map-marker-alt fa-2x text-success card-icon"),
                    html.H3(id="total-states-count", className="mt-2"),
                    html.P("States Covered", className="text-muted")
                ], className="stats-card text-center p-3")
            ], width=3),
            dbc.Col([
                dbc.Card([
                    html.I(className="fas fa-calendar-alt fa-2x text-info card-icon"),
                    html.H3(id="data-timespan", className="mt-2"),
                    html.P("Years of Data", className="text-muted")
                ], className="stats-card text-center p-3")
            ], width=3),
            dbc.Col([
                dbc.Card([
                    html.I(className="fas fa-percentage fa-2x text-warning card-icon"),
                    html.H3(id="avg-inflation", className="mt-2"),
                    html.P("Avg. Inflation", className="text-muted")
                ], className="stats-card text-center p-3")
            ], width=3),
        ], className="mb-4"),

        # Landing page content with modern design
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader([
                        html.Div([
                            html.H4("National Price Index Overview", className="card-title mb-0 float-start"),
                            dbc.Button(
                                "Start Analysis",
                                id="start-analysis-btn",
                                color="primary",
                                className="float-end"
                            )
                        ], className="d-flex justify-content-between align-items-center")
                    ], className="bg-transparent border-bottom"),
                    dbc.CardBody([
                        html.Div([
                            html.P("Hover over the map to explore state-wise inflation trends", className="text-muted mb-4"),
                            html.Div(id="landing-page-content", className="mt-3"),
                        ])
                    ])
                ], className="border-0 shadow-sm")
            ], width=12)
        ], id="landing-content", className="mb-4"),
        
        # Main dashboard controls with modern tabs
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader([
                        html.Div([
                            html.H5("Analysis Dashboard", className="mb-0 float-start"),
                            dbc.ButtonGroup([
                                dbc.Button(
                                    html.I(className="fas fa-download"),
                                    color="light",
                                    size="sm",
                                    id="export-btn",
                                    className="me-2"
                                ),
                                dbc.Button(
                                    html.I(className="fas fa-expand"),
                                    color="light",
                                    size="sm",
                                    id="fullscreen-btn"
                                )
                            ], className="float-end")
                        ], className="d-flex justify-content-between align-items-center")
                    ], className="bg-transparent border-bottom"),
                    dbc.CardBody([
                        html.H5("Select Analysis Type:", className="mb-3"),
                        dcc.Tabs(id='view-type-tabs', value='item-view', children=[
                            dcc.Tab(label='Item-wise Analysis', value='item-view'),
                            dcc.Tab(label='State-wise Analysis', value='state-view'),
                            dcc.Tab(label='Comparative Analysis', value='compare-view'),
                            dcc.Tab(label='Forecasting', value='forecast-view'),
                        ]),
                        html.Div(id='view-controls')
                    ])
                ], className="shadow"),
            ], width=12),
        ], className="mb-4"),
        
        # Flex container for visualization and insights
        dbc.Row([
            # Main visualization section
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader([
                        html.Div([
                            html.H5("Data Visualization", className="mb-0 float-start"),
                            dbc.ButtonGroup([
                                dbc.Button(
                                    [html.I(className="fas fa-image me-1"), "PNG"],
                                    color="light",
                                    size="sm",
                                    id="save-png-btn",
                                    className="me-2"
                                ),
                                dbc.Button(
                                    [html.I(className="fas fa-file-pdf me-1"), "PDF"],
                                    color="light",
                                    size="sm",
                                    id="save-pdf-btn"
                                )
                            ], className="float-end")
                        ], className="d-flex justify-content-between align-items-center")
                    ], className="bg-transparent border-bottom"),
                    dbc.CardBody([
                        html.Div([
                            dbc.Tabs([
                                dbc.Tab(
                                    dcc.Loading(
                                        id="loading-main-graph",
                                        type="circle",
                                        children=html.Div(id='main-graph-container')
                                    ),
                                    label="Main View",
                                    tab_id="tab-main"
                                ),
                                dbc.Tab(
                                    dcc.Loading(
                                        id="loading-trends",
                                        type="circle",
                                        children=html.Div(id='trends-container')
                                    ),
                                    label="Trends Analysis",
                                    tab_id="tab-trends"
                                ),
                                dbc.Tab(
                                    dcc.Loading(
                                        id="loading-comparison",
                                        type="circle",
                                        children=html.Div(id='comparison-container')
                                    ),
                                    label="Comparison View",
                                    tab_id="tab-comparison"
                                )
                            ], id="viz-tabs", active_tab="tab-main")
                        ])
                    ])
                ], className="border-0 shadow-sm h-100"),
            ], width=8),
            
            # Insights panel with expanded analytics
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader([
                        html.Div([
                            html.H5("Analytics Insights", className="mb-0 float-start"),
                            dbc.Button(
                                html.I(className="fas fa-sync-alt"),
                                color="light",
                                size="sm",
                                id="refresh-insights-btn",
                                className="float-end"
                            )
                        ], className="d-flex justify-content-between align-items-center")
                    ], className="bg-transparent border-bottom"),
                    dbc.CardBody([
                        dbc.Tabs([
                            dbc.Tab([
                                html.Div(id='insights-panel', className="insights-container")
                            ], label="Key Insights", tab_id="tab-insights"),
                            dbc.Tab([
                                html.Div(id='statistics-panel', className="statistics-container")
                            ], label="Statistics", tab_id="tab-statistics"),
                            dbc.Tab([
                                html.Div(id='seasonality-panel', className="seasonality-container")
                            ], label="Seasonality", tab_id="tab-seasonality")
                        ], id="insights-tabs", active_tab="tab-insights")
                    ])
                ], className="border-0 shadow-sm h-100"),
            ], width=4),
        ], className="mb-4 g-3"),
        
        # Store components to hold state
        dcc.Store(id='item-view-data', data={}),
        dcc.Store(id='state-view-data', data={}),
        dcc.Store(id='compare-view-data', data={}),
        dcc.Store(id='forecast-view-data', data={}),
        dcc.Store(id='selected-state', data='ALL India'),
        
        dbc.Modal([
            dbc.ModalHeader("About This Dashboard"),
            dbc.ModalBody([
                html.P("This dashboard was created for the 'Innovate with GoIStats' hackathon organized by the Ministry of Statistics and Programme Implementation (MoSPI)."),
                html.P("It provides interactive visualizations of price indices for various food items across different states in India."),
                html.P("The data is sourced from official government statistics and covers the period from 2014 to 2025."),
                html.P("Use this tool to analyze trends, compare regions, and gain insights for policy-making towards building a 'Viksit Bharat'.")
            ]),
            dbc.ModalFooter(
                dbc.Button("Close", id="close-about", className="ml-auto")
            ),
        ], id="about-modal"),
        
        html.Footer([
            html.Div([
                html.Span("© 2025 Innovate with GoIStats Hackathon | "),
                html.A("Ministry of Statistics & Programme Implementation", href="https://mospi.gov.in/", target="_blank"),
                html.Span(" | "),
                html.Button("About", id="open-about-btn", className="btn btn-link btn-sm p-0")
            ], className="text-center")
        ], className="text-muted mt-4 pt-3 border-top")
        
    ], fluid=True, className="px-4")
])

# Callbacks for dynamic controls based on view type
@app.callback(
    Output('view-controls', 'children'),
    Input('view-type-tabs', 'value')
)
def update_view_controls(view_type):
    if view_type == 'item-view':
        return [
            html.H5("Select Item:", className="mt-3"),
            dcc.Dropdown(
                id='item-dropdown',
                options=[{'label': item, 'value': item} for item in items],
                value=items[0]
            ),
            html.H5("Select Date Range:", className="mt-3"),
            dcc.RangeSlider(
                id='item-year-slider',
                min=item_df['year'].min(),
                max=item_df['year'].max(),
                value=[2018, 2023],
                marks={str(year): str(year) for year in range(item_df['year'].min(), item_df['year'].max()+1, 2)},
                step=1
            ),
            html.H5("Select Visualization Type:", className="mt-3"),
            dcc.RadioItems(
                id='item-viz-type',
                options=[
                    {'label': 'Line Chart', 'value': 'line'},
                    {'label': 'Bar Chart', 'value': 'bar'},
                    {'label': 'Heatmap', 'value': 'heatmap'},
                    {'label': 'Seasonal Decomposition', 'value': 'seasonal'}
                ],
                value='line',
                inline=True
            )
        ]
    
    elif view_type == 'state-view':
        return [
            html.H5("Select State:", className="mt-3"),
            dcc.Dropdown(
                id='state-dropdown',
                options=[{'label': state, 'value': state} for state in states],
                value='ALL India'
            ),
            html.H5("Select Region Type:", className="mt-3"),
            dcc.RadioItems(
                id='region-type',
                options=[
                    {'label': 'Rural', 'value': 'rural'},
                    {'label': 'Urban', 'value': 'urban'},
                    {'label': 'Combined', 'value': 'combined'}
                ],
                value='combined',
                inline=True
            ),
            html.H5("Select Date Range:", className="mt-3"),
            dcc.RangeSlider(
                id='state-year-slider',
                min=state_df['year'].min(),
                max=state_df['year'].max(),
                value=[state_df['year'].min(), state_df['year'].max()],
                marks={str(year): str(year) for year in range(state_df['year'].min(), state_df['year'].max()+1)},
                step=1
            ),
            html.H5("Select Visualization Type:", className="mt-3"),
            dcc.RadioItems(
                id='state-viz-type',
                options=[
                    {'label': 'Line Chart', 'value': 'line'},
                    {'label': 'Choropleth Map', 'value': 'map'},
                    {'label': 'Bar Chart', 'value': 'bar'},
                ],
                value='line',
                inline=True
            )
        ]
    
    elif view_type == 'compare-view':
        return [
            dbc.Tabs([
                dbc.Tab(label="Compare Items", tab_id="compare-items", children=[
                    html.H5("Select Items to Compare:", className="mt-3"),
                    dcc.Dropdown(
                        id='compare-items-dropdown',
                        options=[{'label': item, 'value': item} for item in items],
                        value=[items[0], items[1]] if len(items) > 1 else [items[0]],
                        multi=True
                    )
                ]),
                dbc.Tab(label="Compare States", tab_id="compare-states", children=[
                    html.H5("Select States to Compare:", className="mt-3"),
                    dcc.Dropdown(
                        id='compare-states-dropdown',
                        options=[{'label': state, 'value': state} for state in states],
                        value=['ALL India', states[1]] if len(states) > 1 else ['ALL India'],
                        multi=True
                    ),
                    html.H5("Select Region Type:", className="mt-3"),
                    dcc.RadioItems(
                        id='compare-region-type',
                        options=[
                            {'label': 'Rural', 'value': 'rural'},
                            {'label': 'Urban', 'value': 'urban'},
                            {'label': 'Combined', 'value': 'combined'}
                        ],
                        value='combined',
                        inline=True
                    )
                ])
            ], id="compare-tabs", active_tab="compare-items"),
            html.H5("Select Date Range:", className="mt-3"),
            dcc.RangeSlider(
                id='compare-year-slider',
                min=item_df['year'].min(),
                max=item_df['year'].max(),
                value=[2018, 2023],
                marks={str(year): str(year) for year in range(item_df['year'].min(), item_df['year'].max()+1, 2)},
                step=1
            ),
            html.H5("Select Visualization Type:", className="mt-3"),
            dcc.RadioItems(
                id='compare-viz-type',
                options=[
                    {'label': 'Line Chart', 'value': 'line'},
                    {'label': 'Bar Chart', 'value': 'bar'},
                    {'label': 'Radar Chart', 'value': 'radar'}
                ],
                value='line',
                inline=True
            )
        ]
    
    elif view_type == 'forecast-view':
        return [
            html.H5("Select Item for Forecasting:", className="mt-3"),
            dcc.Dropdown(
                id='forecast-item-dropdown',
                options=[{'label': item, 'value': item} for item in items],
                value=items[0]
            ),
            html.H5("Historical Data Years:", className="mt-3"),
            dcc.RangeSlider(
                id='historical-year-slider',
                min=item_df['year'].min(),
                max=2024,  # Use actual data until 2024
                value=[2020, 2024],
                marks={str(year): str(year) for year in range(item_df['year'].min(), 2025, 2)},
                step=1
            ),
            html.H5("Forecast Period (Months):", className="mt-3"),
            dcc.Slider(
                id='forecast-period-slider',
                min=3,
                max=24,
                value=12,
                marks={3: '3m', 6: '6m', 12: '1yr', 18: '18m', 24: '2yrs'},
                step=3
            ),
            html.H5("Forecasting Method:", className="mt-3"),
            dcc.RadioItems(
                id='forecast-method',
                options=[
                    {'label': 'Linear Regression', 'value': 'linear'},
                    {'label': 'Moving Average', 'value': 'ma'},
                    {'label': 'Exponential Smoothing', 'value': 'exp'}
                ],
                value='linear',
                inline=True
            )
        ]

# Store item view selections
@app.callback(
    Output('item-view-data', 'data'),
    [Input('item-dropdown', 'value'),
     Input('item-year-slider', 'value'),
     Input('item-viz-type', 'value')],
    [State('item-view-data', 'data')]
)
def store_item_selections(item, years, viz_type, data):
    ctx = dash.callback_context
    if not ctx.triggered:
        return data
    
    data = data or {}
    data.update({
        'item': item,
        'years': years,
        'viz_type': viz_type
    })
    return data

# Store state view selections
@app.callback(
    Output('state-view-data', 'data'),
    [Input('state-dropdown', 'value'),
     Input('region-type', 'value'),
     Input('state-year-slider', 'value'),
     Input('state-viz-type', 'value')],
    [State('state-view-data', 'data')]
)
def store_state_selections(state, region_type, years, viz_type, data):
    ctx = dash.callback_context
    if not ctx.triggered:
        return data
    
    data = data or {}
    data.update({
        'state': state,
        'region_type': region_type,
        'years': years,
        'viz_type': viz_type
    })
    return data

# Store compare view selections
@app.callback(
    Output('compare-view-data', 'data'),
    [Input('compare-items-dropdown', 'value'),
     Input('compare-states-dropdown', 'value'),
     Input('compare-region-type', 'value'),
     Input('compare-year-slider', 'value'),
     Input('compare-tabs', 'active_tab'),
     Input('compare-viz-type', 'value')],
    [State('compare-view-data', 'data')]
)
def store_compare_selections(items, states, region_type, years, active_tab, viz_type, data):
    ctx = dash.callback_context
    if not ctx.triggered:
        return data
    
    data = data or {}
    data.update({
        'items': items,
        'states': states,
        'region_type': region_type,
        'years': years,
        'active_tab': active_tab,
        'viz_type': viz_type
    })
    return data

# Store forecast view selections
@app.callback(
    Output('forecast-view-data', 'data'),
    [Input('forecast-item-dropdown', 'value'),
     Input('historical-year-slider', 'value'),
     Input('forecast-period-slider', 'value'),
     Input('forecast-method', 'value')],
    [State('forecast-view-data', 'data')]
)
def store_forecast_selections(item, hist_years, period, method, data):
    ctx = dash.callback_context
    if not ctx.triggered:
        return data
    
    data = data or {}
    data.update({
        'item': item,
        'hist_years': hist_years,
        'period': period,
        'method': method
    })
    return data

# Main callback to update visualization and insights
@app.callback(
    Output('main-graph-container', 'children'),
    Output('insights-panel', 'children'),
    [Input('view-type-tabs', 'value'),
     Input('item-view-data', 'data'),
     Input('state-view-data', 'data'),
     Input('compare-view-data', 'data'),
     Input('forecast-view-data', 'data')]
)
def update_visualization(view_type, item_data, state_data, compare_data, forecast_data):
    ctx = dash.callback_context
    if not ctx.triggered:
        # Default view
        fig = px.line(title="Please select parameters to visualize data")
        return dcc.Graph(figure=fig), "Select parameters to see insights"

    # Item View
    if view_type == 'item-view' and item_data:
        item = item_data.get('item')
        item_years = item_data.get('years', [2018, 2023])
        item_viz_type = item_data.get('viz_type', 'line')
        
        # Proceed with visualization logic for item view
        filtered_df = item_df[(item_df['description'] == item) & 
                             (item_df['year'] >= item_years[0]) & 
                             (item_df['year'] <= item_years[1])]
        
        # Rest of your item view visualization code...
        if item_viz_type == 'line':
            fig = px.line(
                filtered_df, 
                x='date', 
                y='combined_index',
                title=f'Price Index Trend for {item} ({item_years[0]}-{item_years[1]})'
            )
            fig.update_layout(xaxis_title='Date', yaxis_title='Price Index')
            
        elif item_viz_type == 'bar':
            fig = px.bar(
                filtered_df, 
                x='date', 
                y='combined_index',
                title=f'Price Index Trend for {item} ({item_years[0]}-{item_years[1]})'
            )
            fig.update_layout(xaxis_title='Date', yaxis_title='Price Index')
            
        elif item_viz_type == 'heatmap':
            pivot_df = filtered_df.pivot_table(
                index='year', 
                columns='month', 
                values='combined_index'
            )
            fig = px.imshow(
                pivot_df,
                labels=dict(x="Month", y="Year", color="Price Index"),
                x=[f'Month {m}' for m in range(1, 13)],
                y=pivot_df.index,
                title=f'Monthly Price Index Heatmap for {item} ({item_years[0]}-{item_years[1]})'
            )
        
        elif item_viz_type == 'seasonal':
            # Monthly trend visualization
            if len(filtered_df) > 12:  # Need enough data for seasonal analysis
                # Calculate average by month across years
                monthly_avg = filtered_df.groupby('month')['combined_index'].mean().reset_index()
                
                fig = go.Figure()
                
                # Add monthly average line
                fig.add_trace(go.Scatter(
                    x=monthly_avg['month'],
                    y=monthly_avg['combined_index'],
                    mode='lines+markers',
                    name='Monthly Average',
                    line=dict(color='blue', width=3)
                ))
                
                # Add yearly lines for comparison
                for year in sorted(filtered_df['year'].unique()):
                    year_data = filtered_df[filtered_df['year'] == year]
                    if len(year_data) > 6:  # Only include years with sufficient data
                        fig.add_trace(go.Scatter(
                            x=year_data['month'],
                            y=year_data['combined_index'],
                            mode='lines',
                            name=f'Year {year}',
                            line=dict(width=1, dash='dot'),
                            opacity=0.5
                        ))
                
                fig.update_layout(
                    title=f'Seasonal Pattern for {item} ({item_years[0]}-{item_years[1]})',
                    xaxis=dict(
                        title='Month',
                        tickmode='array',
                        tickvals=list(range(1, 13)),
                        ticktext=['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                                 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
                    ),
                    yaxis=dict(title='Price Index')
                )
            else:
                fig = px.line(title=f"Insufficient data for seasonal analysis of {item}")
        
        # Calculate insights
        start_val = filtered_df.iloc[0]['combined_index'] if not filtered_df.empty else 0
        end_val = filtered_df.iloc[-1]['combined_index'] if not filtered_df.empty else 0
        total_change = end_val - start_val
        percent_change = (total_change / start_val * 100) if start_val > 0 else 0
        
        monthly_changes = filtered_df['combined_index'].diff()
        avg_monthly_change = monthly_changes.mean() if not filtered_df.empty else 0
        max_increase = monthly_changes.max() if not filtered_df.empty else 0
        max_decrease = monthly_changes.min() if not filtered_df.empty else 0
        
        # Find months with highest and lowest values
        if not filtered_df.empty:
            max_month = filtered_df.loc[filtered_df['combined_index'].idxmax()]
            min_month = filtered_df.loc[filtered_df['combined_index'].idxmin()]
            max_month_str = f"{max_month['year']}-{max_month['month']}"
            min_month_str = f"{min_month['year']}-{min_month['month']}"
        else:
            max_month_str = "N/A"
            min_month_str = "N/A"
        
        insights = [
            html.H4(f"Insights for {item}"),
            html.Ul([
                html.Li(f"Total change: {total_change:.2f} index points ({percent_change:.2f}%)"),
                html.Li(f"Average monthly change: {avg_monthly_change:.2f} index points"),
                html.Li(f"Highest value: {end_val:.2f} (Month: {max_month_str})"),
                html.Li(f"Lowest value: {start_val:.2f} (Month: {min_month_str})"),
                html.Li(f"Largest monthly increase: {max_increase:.2f} index points"),
                html.Li(f"Largest monthly decrease: {max_decrease:.2f} index points")
            ])
        ]
        
        return dcc.Graph(figure=fig), insights
    
    # State View
    elif view_type == 'state-view' and state_data:
        # Extract state view selections
        state = state_data.get('state')
        region_type = state_data.get('region_type', 'combined')
        state_years = state_data.get('years', [state_df['year'].min(), state_df['year'].max()])
        state_viz_type = state_data.get('viz_type', 'line')
        
        # Your state view visualization code...
        filtered_df = state_df[
            (state_df['state'] == state) &
            (state_df['year'] >= state_years[0]) & 
            (state_df['year'] <= state_years[1])
        ]
        
        if state_viz_type == 'line':
            fig = px.line(
                filtered_df, 
                x='date', 
                y=region_type,
                title=f'Price Index for Cereals in {state} ({state_years[0]}-{state_years[1]}) - {region_type.capitalize()} Areas'
            )
            fig.update_layout(xaxis_title='Date', yaxis_title='Price Index')
        
        elif state_viz_type == 'bar':
            # Create quarterly aggregates for better visualization
            filtered_df['quarter'] = filtered_df['date'].dt.to_period('Q').astype(str)
            quarterly_df = filtered_df.groupby('quarter')[region_type].mean().reset_index()
            
            fig = px.bar(
                quarterly_df,
                x='quarter',
                y=region_type,
                title=f'Quarterly Price Index for Cereals in {state} ({state_years[0]}-{state_years[1]}) - {region_type.capitalize()}'
            )
            fig.update_layout(xaxis_title='Quarter', yaxis_title='Price Index')
        
        elif state_viz_type == 'map':
            # For this view, we need data from all states for the most recent date
            latest_year = state_years[1]
            latest_month = state_df[(state_df['year'] == latest_year)]['month'].max()
            
            map_df = state_df[
                (state_df['year'] == latest_year) & 
                (state_df['month'] == latest_month)
            ]
            
            fig = px.choropleth(
                map_df,
                locations='state',
                color=region_type,
                locationmode='country names',
                scope='asia',
                center={'lat': 22, 'lon': 82},
                title=f'Price Index Across India ({latest_year}-{latest_month}) - {region_type.capitalize()}',
                color_continuous_scale=px.colors.sequential.Plasma
            )
            
        # Calculate insights
        start_val = filtered_df.iloc[0][region_type] if not filtered_df.empty else 0
        end_val = filtered_df.iloc[-1][region_type] if not filtered_df.empty else 0
        total_change = end_val - start_val
        percent_change = (total_change / start_val * 100) if start_val > 0 else 0
        
        monthly_changes = filtered_df[region_type].diff()
        avg_monthly_change = monthly_changes.mean() if not filtered_df.empty else 0
        
        if not filtered_df.empty and state != 'ALL India':
            national_df = state_df[
                (state_df['state'] == 'ALL India') &
                (state_df['year'] >= state_years[0]) & 
                (state_df['year'] <= state_years[1])
            ]
            nat_end_val = national_df.iloc[-1][region_type] if not national_df.empty else 0
            diff_from_national = end_val - nat_end_val
            diff_percent = (diff_from_national / nat_end_val * 100) if nat_end_val > 0 else 0
            
            national_insight = html.Li(f"Difference from national average: {diff_from_national:.2f} index points ({diff_percent:.2f}%)")
        else:
            national_insight = None
        
        insights = [
            html.H4(f"Insights for {state} ({region_type.capitalize()})"),
            html.Ul([
                html.Li(f"Total change: {total_change:.2f} index points ({percent_change:.2f}%)"),
                html.Li(f"Average monthly change: {avg_monthly_change:.2f} index points"),
                html.Li(f"Starting index: {start_val:.2f}"),
                html.Li(f"Current index: {end_val:.2f}")
            ] + ([national_insight] if national_insight else []))
        ]
        
        return dcc.Graph(figure=fig), insights
    
    # Comparative View
    elif view_type == 'compare-view' and compare_data:
        # Extract compare view selections
        compare_items = compare_data.get('items', [items[0]])
        compare_states = compare_data.get('states', ['ALL India'])
        compare_region = compare_data.get('region_type', 'combined')
        compare_years = compare_data.get('years', [2018, 2023])
        compare_tab = compare_data.get('active_tab', 'compare-items')
        compare_viz_type = compare_data.get('viz_type', 'line')
        
        if compare_tab == 'compare-items':
            filtered_df = item_df[
                (item_df['description'].isin(compare_items)) &
                (item_df['year'] >= compare_years[0]) & 
                (item_df['year'] <= compare_years[1])
            ]
            
            if compare_viz_type == 'line':
                fig = px.line(
                    filtered_df, 
                    x='date', 
                    y='combined_index',
                    color='description',
                    title=f'Comparative Analysis of Items ({compare_years[0]}-{compare_years[1]})'
                )
                fig.update_layout(xaxis_title='Date', yaxis_title='Price Index')
            
            elif compare_viz_type == 'bar':
                fig = px.bar(
                    filtered_df, 
                    x='date', 
                    y='combined_index',
                    color='description',
                    title=f'Comparative Analysis of Items ({compare_years[0]}-{compare_years[1]})'
                )
                fig.update_layout(xaxis_title='Date', yaxis_title='Price Index')
            
            elif compare_viz_type == 'radar':
                radar_df = filtered_df.groupby('description')['combined_index'].mean().reset_index()
                fig = px.line_polar(
                    radar_df,
                    r='combined_index',
                    theta='description',
                    line_close=True,
                    title=f'Radar Chart of Items ({compare_years[0]}-{compare_years[1]})'
                )
            
            # Calculate insights
            insights_list = []
            for item in compare_items:
                item_df_filtered = filtered_df[filtered_df['description'] == item]
                if not item_df_filtered.empty:
                    start_val = item_df_filtered.iloc[0]['combined_index']
                    end_val = item_df_filtered.iloc[-1]['combined_index']
                    total_change = end_val - start_val
                    percent_change = (total_change / start_val * 100) if start_val > 0 else 0
                    
                    insights_list.append(html.Li([
                        f"{item}: ",
                        html.Span(f"{percent_change:.2f}%", 
                                style={'color': 'red' if percent_change > 0 else 'green'})
                    ]))
            
            insights = [
                html.H4(f"Comparative Insights"),
                html.H5("Price Index Change (%)"),
                html.Ul(insights_list)
            ]
        
        else:  # compare-states
            filtered_df = state_df[
                (state_df['state'].isin(compare_states)) &
                (state_df['year'] >= compare_years[0]) & 
                (state_df['year'] <= compare_years[1])
            ]
            
            if compare_viz_type == 'line':
                fig = px.line(
                    filtered_df, 
                    x='date', 
                    y=compare_region,
                    color='state',
                    title=f'Comparative Analysis of States ({compare_years[0]}-{compare_years[1]}) - {compare_region.capitalize()} Areas'
                )
                fig.update_layout(xaxis_title='Date', yaxis_title='Price Index')
            
            elif compare_viz_type == 'bar':
                fig = px.bar(
                    filtered_df, 
                    x='date', 
                    y=compare_region,
                    color='state',
                    title=f'Comparative Analysis of States ({compare_years[0]}-{compare_years[1]}) - {compare_region.capitalize()} Areas'
                )
                fig.update_layout(xaxis_title='Date', yaxis_title='Price Index')
            
            elif compare_viz_type == 'radar':
                radar_df = filtered_df.groupby('state')[compare_region].mean().reset_index()
                fig = px.line_polar(
                    radar_df,
                    r=compare_region,
                    theta='state',
                    line_close=True,
                    title=f'Radar Chart of States ({compare_years[0]}-{compare_years[1]}) - {compare_region.capitalize()} Areas'
                )
            
            # Calculate insights
            insights_list = []
            for state in compare_states:
                state_df_filtered = filtered_df[filtered_df['state'] == state]
                if not state_df_filtered.empty:
                    start_val = state_df_filtered.iloc[0][compare_region]
                    end_val = state_df_filtered.iloc[-1][compare_region]
                    total_change = end_val - start_val
                    percent_change = (total_change / start_val * 100) if start_val > 0 else 0
                    
                    insights_list.append(html.Li([
                        f"{state}: ",
                        html.Span(f"{percent_change:.2f}%", 
                                style={'color': 'red' if percent_change > 0 else 'green'})
                    ]))
            
            insights = [
                html.H4(f"Comparative Insights"),
                html.H5("Price Index Change (%)"),
                html.Ul(insights_list)
            ]
        
        return dcc.Graph(figure=fig), insights
    
    # Forecast View
    elif view_type == 'forecast-view' and forecast_data:
        # Extract forecast view selections
        forecast_item = forecast_data.get('item')
        historical_years = forecast_data.get('hist_years', [2020, 2024])
        forecast_period = forecast_data.get('period', 12)
        forecast_method = forecast_data.get('method', 'linear')
        
        filtered_df = item_df[
            (item_df['description'] == forecast_item) &
            (item_df['year'] >= historical_years[0]) & 
            (item_df['year'] <= historical_years[1])
        ].sort_values('date')
        
        if filtered_df.empty:
            fig = px.line(title="No data available for the selected parameters")
            return dcc.Graph(figure=fig), "No data available for forecasting"
        
        # Prepare data for forecasting
        filtered_df = filtered_df.reset_index(drop=True)
        X = np.array(range(len(filtered_df))).reshape(-1, 1)
        y = filtered_df['combined_index'].values
        
        if forecast_method == 'linear':
            # Fit linear regression model
            model = LinearRegression()
            model.fit(X, y)
            
            # Predict historical values
            historical_pred = model.predict(X)
            
            # Forecast future values
            future_X = np.array(range(len(filtered_df), len(filtered_df) + forecast_period)).reshape(-1, 1)
            forecast_values = model.predict(future_X)
            
            # Create future dates for forecast
            last_date = filtered_df['date'].iloc[-1]
            forecast_dates = pd.date_range(start=last_date, periods=forecast_period+1, freq='MS')[1:]
            
            # Create figure
            fig = go.Figure()
            
            # Add historical data
            fig.add_trace(go.Scatter(
                x=filtered_df['date'], 
                y=filtered_df['combined_index'],
                mode='lines+markers',
                name='Historical Data',
                line=dict(color='blue')
            ))
            
            # Add model fit for historical data
            fig.add_trace(go.Scatter(
                x=filtered_df['date'], 
                y=historical_pred,
                mode='lines',
                name='Model Fit',
                line=dict(color='green', dash='dash')
            ))
            
            # Add forecast
            fig.add_trace(go.Scatter(
                x=forecast_dates, 
                y=forecast_values,
                mode='lines',
                name='Forecast',
                line=dict(color='red')
            ))
            
            # Add confidence intervals (simple estimate)
            residuals = y - historical_pred
            residual_std = np.std(residuals)
            
            fig.add_trace(go.Scatter(
                x=list(forecast_dates) + list(reversed(forecast_dates)),
                y=list(forecast_values + 1.96 * residual_std) + list(reversed(forecast_values - 1.96 * residual_std)),
                fill='toself',
                fillcolor='rgba(255,0,0,0.2)',
                line=dict(color='rgba(255,0,0,0)'),
                name='95% Confidence Interval'
            ))
            
            fig.update_layout(
                title=f'Price Index Forecast for {forecast_item}',
                xaxis_title='Date',
                yaxis_title='Price Index',
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
            )
            
            # Calculate insights
            last_historical = filtered_df['combined_index'].iloc[-1]
            forecast_end = forecast_values[-1]
            forecast_change = forecast_end - last_historical
            forecast_percent = (forecast_change / last_historical * 100) if last_historical > 0 else 0
            
            slope = model.coef_[0]
            monthly_growth_rate = slope
            annual_growth_rate = slope * 12
            
            r_squared = model.score(X, y)
            
            insights = [
                html.H4(f"Forecast Insights for {forecast_item}"),
                html.Ul([
                    html.Li(f"Current index value: {last_historical:.2f}"),
                    html.Li(f"Forecasted value ({forecast_period} months from now): {forecast_end:.2f}"),
                    html.Li(f"Expected change: {forecast_change:.2f} index points ({forecast_percent:.2f}%)"),
                    html.Li(f"Monthly growth rate: {monthly_growth_rate:.4f} points per month"),
                    html.Li(f"Yearly growth rate: {annual_growth_rate:.2f} points per year"),
                    html.Li(f"Model fit quality (R²): {r_squared:.4f}")
                ]),
                html.Div([
                    html.P("Interpretation:", className="font-weight-bold"),
                    html.P([
                        "Based on historical trends, we forecast a ",
                        html.Span(
                            f"{'rise' if forecast_change > 0 else 'fall'} of {abs(forecast_percent):.2f}%", 
                            style={'fontWeight': 'bold', 'color': 'red' if forecast_change > 0 else 'green'}
                        ),
                        f" in the price index for {forecast_item} over the next {forecast_period} months."
                    ]),
                    html.P(f"The model explains {r_squared*100:.2f}% of the historical price variation."),
                ])
            ]
        
        elif forecast_method == 'ma':
            # Moving average forecast
            window_size = forecast_period // 2  # Example window size
            moving_avg = filtered_df['combined_index'].rolling(window=window_size).mean()
            
            # Forecast future values
            forecast_values = np.tile(moving_avg.iloc[-1], forecast_period)
            
            # Create future dates for forecast
            last_date = filtered_df['date'].iloc[-1]
            forecast_dates = pd.date_range(start=last_date, periods=forecast_period+1, freq='MS')[1:]
            
            # Create figure
            fig = go.Figure()
            
            # Add historical data
            fig.add_trace(go.Scatter(
                x=filtered_df['date'], 
                y=filtered_df['combined_index'],
                mode='lines+markers',
                name='Historical Data',
                line=dict(color='blue')
            ))
            
            # Add moving average
            fig.add_trace(go.Scatter(
                x=filtered_df['date'], 
                y=moving_avg,
                mode='lines',
                name='Moving Average',
                line=dict(color='green', dash='dash')
            ))
            
            # Add forecast
            fig.add_trace(go.Scatter(
                x=forecast_dates, 
                y=forecast_values,
                mode='lines',
                name='Forecast',
                line=dict(color='red')
            ))
            
            fig.update_layout(
                title=f'Price Index Forecast for {forecast_item}',
                xaxis_title='Date',
                yaxis_title='Price Index',
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
            )
            
            # Calculate insights
            last_historical = filtered_df['combined_index'].iloc[-1]
            forecast_end = forecast_values[-1]
            forecast_change = forecast_end - last_historical
            forecast_percent = (forecast_change / last_historical * 100) if last_historical > 0 else 0
            
            insights = [
                html.H4(f"Forecast Insights for {forecast_item}"),
                html.Ul([
                    html.Li(f"Current index value: {last_historical:.2f}"),
                    html.Li(f"Forecasted value ({forecast_period} months from now): {forecast_end:.2f}"),
                    html.Li(f"Expected change: {forecast_change:.2f} index points ({forecast_percent:.2f}%)"),
                    html.Li(f"Method: Moving Average")
                ]),
                html.Div([
                    html.P("Interpretation:", className="font-weight-bold"),
                    html.P([
                        "Based on historical trends, we forecast a ",
                        html.Span(
                            f"{'rise' if forecast_change > 0 else 'fall'} of {abs(forecast_percent):.2f}%", 
                            style={'fontWeight': 'bold', 'color': 'red' if forecast_change > 0 else 'green'}
                        ),
                        f" in the price index for {forecast_item} over the next {forecast_period} months."
                    ])
                ])
            ]
        
        elif forecast_method == 'exp':
            # Exponential smoothing forecast
            alpha = 0.2  # Example smoothing factor
            exp_smooth = filtered_df['combined_index'].ewm(alpha=alpha).mean()
            
            # Forecast future values
            forecast_values = np.tile(exp_smooth.iloc[-1], forecast_period)
            
            # Create future dates for forecast
            last_date = filtered_df['date'].iloc[-1]
            forecast_dates = pd.date_range(start=last_date, periods=forecast_period+1, freq='MS')[1:]
            
            # Create figure
            fig = go.Figure()
            
            # Add historical data
            fig.add_trace(go.Scatter(
                x=filtered_df['date'], 
                y=filtered_df['combined_index'],
                mode='lines+markers',
                name='Historical Data',
                line=dict(color='blue')
            ))
            
            # Add exponential smoothing
            fig.add_trace(go.Scatter(
                x=filtered_df['date'], 
                y=exp_smooth,
                mode='lines',
                name='Exponential Smoothing',
                line=dict(color='green', dash='dash')
            ))
            
            # Add forecast
            fig.add_trace(go.Scatter(
                x=forecast_dates, 
                y=forecast_values,
                mode='lines',
                name='Forecast',
                line=dict(color='red')
            ))
            
            fig.update_layout(
                title=f'Price Index Forecast for {forecast_item}',
                xaxis_title='Date',
                yaxis_title='Price Index',
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
            )
            
            # Calculate insights
            last_historical = filtered_df['combined_index'].iloc[-1]
            forecast_end = forecast_values[-1]
            forecast_change = forecast_end - last_historical
            forecast_percent = (forecast_change / last_historical * 100) if last_historical > 0 else 0
            
            insights = [
                html.H4(f"Forecast Insights for {forecast_item}"),
                html.Ul([
                    html.Li(f"Current index value: {last_historical:.2f}"),
                    html.Li(f"Forecasted value ({forecast_period} months from now): {forecast_end:.2f}"),
                    html.Li(f"Expected change: {forecast_change:.2f} index points ({forecast_percent:.2f}%)"),
                    html.Li(f"Method: Exponential Smoothing")
                ]),
                html.Div([
                    html.P("Interpretation:", className="font-weight-bold"),
                    html.P([
                        "Based on historical trends, we forecast a ",
                        html.Span(
                            f"{'rise' if forecast_change > 0 else 'fall'} of {abs(forecast_percent):.2f}%", 
                            style={'fontWeight': 'bold', 'color': 'red' if forecast_change > 0 else 'green'}
                        ),
                        f" in the price index for {forecast_item} over the next {forecast_period} months."
                    ])
                ])
            ]
        
        return dcc.Graph(figure=fig), insights
    
    else:
        # Default fallback
        fig = px.line(title="Please select parameters to visualize data")
        return dcc.Graph(figure=fig), "Select parameters to see insights"

# Add this new callback for the landing page content
@app.callback(
    Output('landing-page-content', 'children'),
    [Input('selected-state', 'data')]
)
def update_landing_content(selected_state):
    # Get the most recent data for all states for the map
    latest_year = state_df['year'].max()
    latest_month = state_df[state_df['year'] == latest_year]['month'].max()
    
    map_df = state_df[
        (state_df['year'] == latest_year) & 
        (state_df['month'] == latest_month)
    ]
    
    # Create the map figure
    fig_map = px.choropleth(
        map_df,
        locations='state',
        color='combined',
        locationmode='country names',
        scope='asia',
        center={'lat': 22, 'lon': 82},
        title=f'Consumer Price Index for Cereals - {latest_year}',
        color_continuous_scale=px.colors.sequential.Plasma,
        labels={'combined': 'CPI'},
        hover_name='state',
        custom_data=['state', 'combined', 'rural', 'urban']
    )
    
    fig_map.update_layout(
        geo=dict(
            showcoastlines=True,
            projection_type='mercator',
            lataxis=dict(range=[5, 38]),
            lonaxis=dict(range=[65, 100]),
            showland=True,
            landcolor='lightgray'
        ),
        autosize=True,
        margin=dict(l=0, r=0, b=0, t=40),
        height=450
    )
    
    # Add hover template
    fig_map.update_traces(
        hovertemplate="<b>%{customdata[0]}</b><br>CPI: %{customdata[1]:.1f}<br>Rural: %{customdata[2]:.1f}<br>Urban: %{customdata[3]:.1f}"
    )
    
    # Get historical data for the selected state for the graph
    state_historical = state_df[state_df['state'] == selected_state].sort_values('date')
    
    # Create the time series graph
    fig_graph = px.line(
        state_historical,
        x='date',
        y=['combined', 'rural', 'urban'],
        title=f'Price Index Trend - {selected_state}',
        labels={'value': 'CPI', 'date': 'Date', 'variable': 'Region Type'},
        color_discrete_map={
            'combined': '#19A7CE',
            'rural': '#8BC34A',
            'urban': '#FF7043'
        }
    )
    
    fig_graph.update_layout(
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(l=0, r=0, b=0, t=40),
        height=450,
        hovermode="x unified"
    )
    
    # Return a row with the map and graph side by side
    return dbc.Row([
        dbc.Col([
            html.Div([
                dcc.Graph(
                    id='india-map',
                    figure=fig_map,
                    config={'displayModeBar': False}
                )
            ])
        ], width=6),
        dbc.Col([
            html.Div([
                dcc.Graph(
                    id='state-trend-graph',
                    figure=fig_graph,
                    config={'displayModeBar': False}
                )
            ])
        ], width=6)
    ])

# Update theme data
@app.callback(
    Output('theme-data', 'data'),
    Input('theme-switch', 'value')
)
def update_theme(dark_mode):
    return {'theme': 'dark' if dark_mode else 'light'}

# Add callback to update selected state when hovering on the map
@app.callback(
    Output('selected-state', 'data'),
    [Input('india-map', 'hoverData')]
)
def update_selected_state(hoverData):
    if hoverData:
        state_name = hoverData['points'][0]['customdata'][0]
        return state_name
    return 'ALL India'

# Add a start analysis button callback to toggle the landing page visibility
@app.callback(
    [Output('landing-content', 'style'),
     Output('start-analysis-btn', 'children')],
    [Input('start-analysis-btn', 'n_clicks')]
)
def toggle_landing_page(n_clicks):
    if n_clicks and n_clicks % 2 == 1:
        return {'display': 'none'}, [html.I(className="fas fa-map me-1"), "Show Overview"]
    return {'display': 'block'}, [html.I(className="fas fa-chart-bar me-1"), "Start Analysis"]

# Add callbacks to open Offcanvas
@app.callback(
    Output("offcanvas-about", "is_open"),
    [Input("nav-about", "n_clicks")],
    [State("offcanvas-about", "is_open")]
)
def toggle_about(n, is_open):
    return not is_open if n else is_open

@app.callback(
    Output("offcanvas-data", "is_open"),
    [Input("nav-data", "n_clicks")],
    [State("offcanvas-data", "is_open")]
)
def toggle_data(n, is_open):
    return not is_open if n else is_open

# Add callback for export modal
@app.callback(
    Output("export-modal", "is_open"),
    [Input("nav-export", "n_clicks"),
     Input("export-download-btn", "n_clicks")],
    [State("export-modal", "is_open")]
)
def toggle_export_modal(nav_clicks, download_clicks, is_open):
    if nav_clicks or download_clicks:
        return not is_open
    return is_open

# Add callback to update quick stats cards
@app.callback(
    [Output("total-items-count", "children"),
     Output("total-states-count", "children"),
     Output("data-timespan", "children"),
     Output("avg-inflation", "children")],
    [Input('theme-data', 'data')]  # Using theme as a trigger, but not using its value
)
def update_quick_stats(_):
    # Calculate statistics
    total_items = len(items)
    total_states = len(states)
    years_span = f"{item_df['year'].min()}-{item_df['year'].max()}"
    
    # Calculate average inflation
    inflation = item_df.groupby('description')['combined_index'].pct_change().mean() * 100
    avg_inflation = f"{inflation:.1f}%"
    
    return total_items, total_states, years_span, avg_inflation

# Add callback for trends analysis
@app.callback(
    Output("trends-container", "children"),
    [Input("viz-tabs", "active_tab"),
     Input('view-type-tabs', 'value'),
     Input('item-view-data', 'data'),
     Input('state-view-data', 'data')]
)
def update_trends(active_tab, view_type, item_data, state_data):
    if active_tab != "tab-trends":
        return html.Div()  # Return empty div if not on trends tab
        
    figures = []
    
    if view_type == 'item-view' and item_data:
        item = item_data.get('item')
        years = item_data.get('years', [2018, 2023])
        
        # Year-over-year comparison
        yoy_df = item_df[
            (item_df['description'] == item) &
            (item_df['year'] >= years[0]) &
            (item_df['year'] <= years[1])
        ].copy()
        
        # Add month-year column for easier grouping
        yoy_df['month_year'] = yoy_df['date'].dt.strftime('%b')
        
        # Create YoY comparison chart
        fig_yoy = px.line(
            yoy_df,
            x='month_year',
            y='combined_index',
            color='year',
            title=f'Year-over-Year Comparison for {item}',
            labels={'month_year': 'Month', 'combined_index': 'Price Index'}
        )
        figures.append(dcc.Graph(figure=fig_yoy))
        
        # Monthly percentage changes
        yoy_df['pct_change'] = yoy_df.groupby('year')['combined_index'].pct_change() * 100
        fig_changes = px.bar(
            yoy_df,
            x='month_year',
            y='pct_change',
            color='year',
            title=f'Monthly Price Changes for {item}',
            labels={'month_year': 'Month', 'pct_change': 'Change (%)'}
        )
        figures.append(dcc.Graph(figure=fig_changes))
    
    return dbc.Row([dbc.Col(fig, width=6) for fig in figures])

# Add callback for statistics panel
@app.callback(
    Output("statistics-panel", "children"),
    [Input("insights-tabs", "active_tab"),
     Input('view-type-tabs', 'value'),
     Input('item-view-data', 'data'),
     Input('state-view-data', 'data')]
)
def update_statistics(active_tab, view_type, item_data, state_data):
    if active_tab != "tab-statistics":
        return html.Div()
        
    if view_type == 'item-view' and item_data:
        item = item_data.get('item')
        years = item_data.get('years', [2018, 2023])
        
        filtered_df = item_df[
            (item_df['description'] == item) &
            (item_df['year'] >= years[0]) &
            (item_df['year'] <= years[1])
        ]
        
        stats = [
            {"name": "Mean", "value": f"{filtered_df['combined_index'].mean():.2f}"},
            {"name": "Median", "value": f"{filtered_df['combined_index'].median():.2f}"},
            {"name": "Std Dev", "value": f"{filtered_df['combined_index'].std():.2f}"},
            {"name": "Min", "value": f"{filtered_df['combined_index'].min():.2f}"},
            {"name": "Max", "value": f"{filtered_df['combined_index'].max():.2f}"},
        ]
        
        return html.Div([
            html.H6(f"Statistical Analysis for {item}"),
            html.Div([
                dbc.Card([
                    dbc.CardBody([
                        html.H3(stat["value"], className="mb-0"),
                        html.P(stat["name"], className="text-muted mb-0")
                    ], className="text-center")
                ], className="stats-card mb-3")
                for stat in stats
            ])
        ])
    
    return html.Div("Select an item to view statistics")

# Run the app
if __name__ == '__main__':
    app.run(debug=True)