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
import plotly.express as px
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

##########  Callbacks  ##########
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
    #### Recession Period Statistics ####
    if report_type == 'Recession Period Statistics':
        # Filter the data for recession periods
        recession_data = df[df['Recession'] == 1]                        

        # Plot 1 - Line chart for yearly automobile sales
        total_yearly_sales = recession_data.groupby('Year')['Automobile_Sales'].mean().reset_index()
        recession_chart_1 = dcc.Graph(
            figure=px.line(total_yearly_sales, 
                x='Year',
                y='Automobile_Sales',
                title="Automobile Sales by Year During Recessions"))

        # Plot 2 - Bar chart for the average number of vehicles sold by vehicle type
        sales_by_vehicle_type = recession_data.groupby('Vehicle_Type')['Automobile_Sales'].mean().reset_index()                 
        recession_chart_2  = dcc.Graph(
            figure=px.bar(sales_by_vehicle_type,
                x='Vehicle_Type',
                y='Automobile_Sales',
                title='Automobile Sales by Vehicle Type During Recessions'))

        # Plot 3 - Pie chart for total advertising expenditure by vehicle type
        expenditure_by_vehicle_type = recession_data.groupby('Vehicle_Type')['Advertising_Expenditure'].sum().reset_index()       
        recession_chart_3 = dcc.Graph(
            figure=px.pie(expenditure_by_vehicle_type,
                values='Advertising_Expenditure',
                names='Vehicle_Type',
                title='Advertising Expenditure by Vehicle Type During Recessions'
            )
        )

        # Plot 4 - Bar chart for the effect of unemployment rates on vehicle type and automobile sales
        unemployment_vehicle_type_sales = recession_data.groupby(['unemployment_rate', 'Vehicle_Type'])['Automobile_Sales'].mean().reset_index()
        recession_chart_4 = dcc.Graph(
            figure=px.bar(unemployment_vehicle_type_sales,
                x='unemployment_rate',
                y='Automobile_Sales',
                color='Vehicle_Type',
                labels={'unemployment_rate': 'Unemployment Rate', 'Automobile_Sales': 'Average Automobile Sales'},
                title='Effect of Unemployment Rate on Vehicle Type and Sales'
            )
        )

        # Return the plots to the output container
        return [
            html.Div(className='chart-item', children=[html.Div(children=recession_chart_1),html.Div(children=recession_chart_2)],style={'display': 'flex'}),
            html.Div(className='chart-item', children=[html.Div(children=recession_chart_3),html.Div(children=recession_chart_4)],style={'display': 'flex'})
        ]

    #### Yearly Statistics ####
    elif (input_year in YEAR_LIST and report_type == 'Yearly Statistics') :
        yearly_data = df[df['Year'] == input_year]

        # Plot 1 - Line chart for total yearly automobile sales (all periods)
        total_yearly_sales = df.groupby('Year')['Automobile_Sales'].sum().reset_index()
        yearly_chart_1 = dcc.Graph(
            figure=px.line(total_yearly_sales,
                x='Year',
                y='Automobile_Sales',
                title=f'Total Yearly Automobile Sales'
            )
        )
            
        # Plot 2 - Line chart for total monthly automobile sales (all periods)
        total_monthly_sales = df.groupby('Month')['Automobile_Sales'].sum().reset_index()
        yearly_chart_2 = dcc.Graph(
            figure=px.line(total_monthly_sales,
                x='Month',
                y='Automobile_Sales',
                title=f'Total Monthly Automobile Sales'
            )
        )

        # Plot 3 - Bar chart for average number of vehicles sold during the given year
        average_yearly_sales = yearly_data.groupby('Vehicle_Type')['Automobile_Sales'].mean().reset_index()
        yearly_chart_3 = dcc.Graph(
            figure=px.bar(average_yearly_sales,
                x='Vehicle_Type',
                y='Automobile_Sales',
                title=f'Average Vehicles Sold by Vehicle Type in the year {input_year}'
            )
        )
   
        # Plot 4 - Pie chart for Total Advertisement Expenditure by vehicle type
        expenditure_by_vehicle_type = yearly_data.groupby('Vehicle_Type')['Advertising_Expenditure'].sum().reset_index()
        yearly_chart_4 = dcc.Graph(
            figure=px.pie(expenditure_by_vehicle_type, 
                values='Advertising_Expenditure',
                names='Vehicle_Type',
                title=f'Total Advertisment Expenditure for Each Vehicle in the year {input_year}'
            )
        )
        
        # Return the plots to the output container
        return [
            html.Div(className='chart-item', children=[html.Div(children=yearly_chart_1),html.Div(children=yearly_chart_2)],style={'display':'flex'}),
            html.Div(className='chart-item', children=[html.Div(children=yearly_chart_3),html.Div(children=yearly_chart_4)],style={'display':'flex'})
        ]
            
##########  Execution  ##########
if __name__ == '__main__':
    webbrowser.open_new("http://127.0.0.1:8050/")
    app.run(debug=True)