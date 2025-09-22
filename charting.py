# File:     charting.py
# Author:   Maxximillion Thomas
# Purpose:  Create meaningful chart visualizations from an automobile sales dataset
# Date:     September 31, 2025

##########  Library imports  ##########
import pandas as pd

##########  Dataset preparation  ##########
# Import and set up the dataset
DATA_PATH = "./data/historical_automobile_sales.csv"
df = pd.read_csv(DATA_PATH)

# Verify the handle on the data
print(df.head())

