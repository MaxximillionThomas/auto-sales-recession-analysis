# File:     charting.py
# Author:   Maxximillion Thomas
# Purpose:  Create a dashboard to display meaningful charts
# Date:     October 21, 2025

##########  Library imports  ##########
import pandas as pd
import dash

##########  Dataset preparation  ##########
# Import and set up the dataset
DATA_PATH = "./data/historical_automobile_sales.csv"
df = pd.read_csv(DATA_PATH)

##########  App initialization  ##########
app = dash.Dash(__name__)