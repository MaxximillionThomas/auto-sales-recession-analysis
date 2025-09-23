# File:     charting.py
# Author:   Maxximillion Thomas
# Purpose:  Create meaningful chart visualizations from an automobile sales dataset
# Date:     September 31, 2025

##########  Library imports  ##########
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

##########  Dataset preparation  ##########
# Import and set up the dataset
DATA_PATH = "./data/historical_automobile_sales.csv"
df = pd.read_csv(DATA_PATH)

##########  Line charts - sales during recessions  ##########
# Plot 1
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

# Plot 2
# Create a custom dataframe only holding data for years of economic recession
recession_df = df[df['Recession'] == 1]

# Calculate mean vehicle sales by year and vehicle type
mean_recession_df = recession_df.groupby(['Year', 'Vehicle_Type'], as_index=False)['Automobile_Sales'].mean()

# Normalize sales by dividing by the average sales for each vehicle type
mean_recession_df['Normalized_Sales'] = mean_recession_df.groupby('Vehicle_Type')['Automobile_Sales'].transform(lambda x: x / x.mean())

# Set the year as the index
mean_recession_df.set_index('Year', inplace=True)

# Plot a line for each vehicle type
plt.figure(figsize=(12, 6))
for vehicle_type in mean_recession_df['Vehicle_Type'].unique():
    data = mean_recession_df[mean_recession_df['Vehicle_Type'] == vehicle_type]
    plt.plot(data.index, data['Normalized_Sales'], label=vehicle_type, marker='o')

# Highlight years of recession
recession_years = recession_df['Year'].unique()
for year in recession_years:
    plt.axvline(x=year, color='gray', linestyle='--', alpha=0.5)

# Annotate the data
plt.legend(title="Vehicle Type", bbox_to_anchor=(1.05, 1), loc='upper left')
plt.ylabel("Normalized Sales")
plt.xlabel("Year")
plt.title("Normalized Automobile Sales by Vehicle Type During Recession")

# Display the information
plt.tight_layout()
plt.show()

##########  Bar chart - sales comparison between recession & non-recession  ##########
# Create a dataframe holding average sales by vehicle type, split by recession and non-recession period
recession_types_df = df.groupby(['Recession', 'Vehicle_Type'])['Automobile_Sales'].mean().reset_index()

# Create a grouped bar chart to recognize the split between recession and non-recession period data
plt.figure(figsize=(10, 6))
sns.barplot(x='Recession', y='Automobile_Sales', hue='Vehicle_Type', data=recession_types_df)

# Annotate the data
plt.xticks(ticks=[0, 1], labels=['Non-Recession', 'Recession'])
plt.xlabel('Economic period')
plt.ylabel('Automobile Sales')
plt.title('Vehicle-Wise Sales during Recession and Non-Recession Period')

# Display the information
plt.show()