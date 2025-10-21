# File:     charting.py
# Author:   Maxximillion Thomas
# Purpose:  Create a dashboard to display meaningful charts
# Date:     October 21, 2025

##########  Library imports  ##########
import pandas as pd
import dash
from dash import html
from dash import dcc
from dash.dependencies import Input, Output
import webbrowser

##########  Dataset preparation  ##########
# Import and set up the dataset
DATA_PATH = "./data/historical_automobile_sales.csv"
df = pd.read_csv(DATA_PATH)

##########  App initialization  ##########
# Use dash to create an  dasboard application
app = dash.Dash(__name__)
app.title = "Automobile Sales Statistics Dashboard"

##########  App variables  ##########
# List of years for filtering data
YEAR_LIST = [i for i in range(1980, 2024, 1)]

##########  App layout  ##########
app.layout = html.Div(children=[
    # Title header
    html.H1('Automobile Sales Statistics', style={'textAlign': 'center', 'color': "#363650", 'font': '24'}),

    # Dropdown menus
    html.Div([
        # Dropdown menu 1 - statistics
        html.Div([
            html.H2('Select Statistics:'),
            dcc.Dropdown(
                id='statistics-dropdown',
                options=[
                    {'label': 'Yearly Statistics', 'value': 'Yearly Statistics'},
                    {'label': 'Recession Period Statistics', 'value': 'Recession Period Statistics'}
                ],
                value=None,
                placeholder='Select a report type'
            )
        ], style={'width': '25%', 'padding': '5px', 'font-size': '20px'}),

        # Dropdown menu 2 - year
        html.Div([
            html.H2('Select Year:'),
            dcc.Dropdown(
                id='year-dropdown',
                options=[{'label': i, 'value': i} for i in YEAR_LIST],
                value=None,
                placeholder='Select a year'
            )
        ], style={'width': '25%', 'padding': '5px', 'font-size': '20px'}),

        # Output display
        html.Div([
            html.Div(id='output-container', className='chart-grid', style={'display': 'flex'})
        ])
    ])
])

##########  Callback  ##########
# Define the callback function to update the input container based on the selected statistics
@app.callback(
    [
    Output(component_id='year-dropdown', component_property='disabled'),
    Output(component_id='year-dropdown', component_property='value')
    ],
    Input(component_id='statistics-dropdown', component_property='value')
)

def update_input_container(selected_statistics):
    if selected_statistics =='Yearly Statistics': 
        return False, None
    else: 
        return True, None   
    
# Define the callback function to update the output container based on the selected statistics
@app.callback(
    Output(component_id='output-container', component_property='children'),
    [Input(component_id='statistics-dropdown', component_property='value'), Input(component_id='year-dropdown', component_property='value')]
)

def update_output_container(report_type, input_year):
    if report_type == 'Recession Period Statistics':
        # Filter the data for recession periods
        recession_data = df[df['Recession'] == 1]                   # For testing only             
    else:
        # Filter the data for the year selected
        recession_data = df[df['Year'] == input_year]               # For testing only

    test = recession_data['Year'].head(1)                           # For testing only
    print(test)                                                     # For testing only
        

##########  Execution  ##########
if __name__ == '__main__':
    webbrowser.open_new("http://127.0.0.1:8050/")
    app.run(debug=True)