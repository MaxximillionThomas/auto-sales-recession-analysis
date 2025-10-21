# File:     charting.py
# Author:   Maxximillion Thomas
# Purpose:  Create a dashboard to display meaningful charts
# Date:     October 21, 2025

##########  Library imports  ##########
import pandas as pd
import dash
from dash import html
from dash import dcc

##########  Dataset preparation  ##########
# Import and set up the dataset
DATA_PATH = "./data/historical_automobile_sales.csv"
df = pd.read_csv(DATA_PATH)

##########  App initialization  ##########
# Use dash to create an  dasboard application
app = dash.Dash(__name__)
app.title = "Automobile Statistics Dashboard"

##########  App variables  ##########
# List of years for filtering data
YEARS_LIST = [i for i in range(1980, 2024, 1)]

##########  App layout  ##########
app.layout = html.Div(children=[
    # Title header
    html.H1('Automobile Statistics'),

    # Dropdown menus
    html.Div([
        # Dropdown menu 1 - statistics
        html.Div([
            html.H2('Select Statistics:'),
            dcc.Dropdown(
                id='statistics-dropdown',
                options='',
                value=''
            )
        ]),

        # Dropdown menu 2 - year
        html.Div([
            html.H2('Select Year:'),
            dcc.Dropdown(
                id='year-dropdown',
                options='',
                value=''
            )
        ]),

        # Output graphs
        html.Div([
            html.Div([ ], id='plot1'),
            html.Div([ ], id='plot2')
        ], style={'display': 'flex'})
    ])
])