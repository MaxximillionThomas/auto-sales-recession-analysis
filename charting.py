# File:     charting.py
# Author:   Maxximillion Thomas
# Purpose:  Create meaningful chart visualizations from an automobile sales dataset
# Date:     September 31, 2025

##########  Library imports  ##########
import pandas as pd
import matplotlib.pyplot as plt

##########  Dataset preparation  ##########
# Import and set up the dataset
DATA_PATH = "./data/historical_automobile_sales.csv"
df = pd.read_csv(DATA_PATH)

##########  Line chart - sales during recessions  ##########
# Summarize automobile sales by year
yearly_sales_df = df.groupby('Year')['Automobile_Sales'].sum()

# Create a new canvas and plot the yearly sales
plt.figure(figsize=(12, 6))
yearly_sales_df.plot(x=yearly_sales_df.index, y=yearly_sales_df.values)

# Annotate the data
plt.xticks(list(range(df['Year'].min(), df['Year'].max() + 1)), rotation = 75)
plt.xlabel('Year')
plt.ylabel('Automobile Sales')
plt.title('Automobile Sales during Recession (R)')
plt.text(1983, 9000, 'R: 1980-1982')
plt.text(1992, 9000, 'R: 1990-1991')
plt.text(2002, 9000, 'R: 2000-2001')
plt.text(2010, 9000, 'R: 2008-2009')

# Display the information
plt.show()

