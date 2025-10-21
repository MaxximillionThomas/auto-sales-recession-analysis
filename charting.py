# File:     charting.py
# Author:   Maxximillion Thomas
# Purpose:  Create meaningful chart visualizations from an automobile sales dataset
# Date:     September 31, 2025

##########  Library imports  ##########
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import folium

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

# Label the plot
plt.xticks(list(range(df['Year'].min(), df['Year'].max() + 1)), rotation = 75)
plt.xlabel('Year')
plt.ylabel('Automobile Sales')
plt.title('Automobile Sales during Recession (R)')

# Annotate the data
plt.text(1983, 9000, 'R: 1980-1982')
plt.text(1992, 9000, 'R: 1990-1991')
plt.text(2002, 9000, 'R: 2000-2001')
plt.text(2010, 9000, 'R: 2008-2009')

# Display the plot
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

# Label the plot
plt.legend(title="Vehicle Type", bbox_to_anchor=(1.05, 1), loc='upper left')
plt.ylabel("Normalized Sales")
plt.xlabel("Year")
plt.title("Normalized Automobile Sales by Vehicle Type During Recession")

# Display the plot
plt.tight_layout()
plt.show()

# Plot 3
df_rec = df[df['Recession']==1]
sns.lineplot(data=df_rec, x='unemployment_rate', y='Automobile_Sales',
             hue='Vehicle_Type', style='Vehicle_Type', markers='o', err_style=None)
plt.ylim(0,850)
plt.legend(loc=(0.05,.3))
plt.show()

##########  Bar chart - sales comparison between recession & non-recession  ##########
# Create a dataframe holding average sales by vehicle type, split by recession and non-recession period
recession_types_df = df.groupby(['Recession', 'Vehicle_Type'])['Automobile_Sales'].mean().reset_index()

# Create a grouped bar chart to recognize the split between recession and non-recession period data
plt.figure(figsize=(10, 6))
sns.barplot(x='Recession', y='Automobile_Sales', hue='Vehicle_Type', data=recession_types_df)

# Label the plot
plt.xticks(ticks=[0, 1], labels=['Non-Recession', 'Recession'])
plt.xlabel('Economic period')
plt.ylabel('Automobile Sales')
plt.title('Vehicle-Wise Sales during Recession and Non-Recession Period')

# Display the plot
plt.show()

##########  Line subplots - GDP comparison between recession & non-recession  ##########
# Create separate dataframes for recession and non-recession period
rec_data = df[df['Recession'] == 1]
non_rec_data = df[df['Recession'] == 0]

# Create the canvas and 2 subplots for the period types
fig=plt.figure(figsize=(12, 6))
ax0 = fig.add_subplot(1, 2, 1)
ax1 = fig.add_subplot(1, 2, 2)

# Create and label the first plot
sns.lineplot(x='Year', y='GDP', data=rec_data, label='Recession', ax=ax0)
ax0.set_xlabel('Year')
ax0.set_ylabel('GDP')
ax0.set_title('GDP Variation during Recession Period')

# Create and label the second plot
sns.lineplot(x='Year', y='GDP', data=non_rec_data, label='Non-Recession', ax=ax1)
ax1.set_xlabel('Year')
ax1.set_ylabel('GDP')
ax1.set_title('GDP Variation during Non-Recession Period')

# Display the plot
plt.tight_layout()
plt.show()

##########  Bubble plot - seasonality impact on automobile sales  ##########
# Select non-recession data
non_rec_data = df[df['Recession'] == 0]

# Isolate seasonality weight for use in sizing the bubbles
bubble_size = non_rec_data['Seasonality_Weight'] 

# Create the bubble plot
sns.scatterplot(data=non_rec_data, x='Month', y='Automobile_Sales', size='Automobile_Sales', hue=bubble_size, legend=False)

# Label the plot
plt.xlabel('Month')
plt.ylabel('Automobile Sales')
plt.title('Seasonality impact on Automobile Sales')

# Display the plot
plt.show()

##########  Scatter plots - automobile sales during recessions  ##########
# Plot 1 - sales correlation to consumer confidence
recession_data = df[df['Recession'] == 1]
plt.scatter(recession_data['Consumer_Confidence'], recession_data['Automobile_Sales'])

plt.xlabel('Consumer Confidence')
plt.ylabel('Automobile Sales')
plt.title('Correlation Between Consumer Confidence and Automobile Sales During Recessions')
plt.show()

# Plot 2 - sales correlation to price
plt.scatter(recession_data['Price'], recession_data['Automobile_Sales'])

plt.xlabel('Price')
plt.ylabel('Automobile Sales')
plt.title('Correlation Between Average Vehicle Price and Automobile Sales During Recessions')
plt.show()

##########  Pie charts - advertising during recession and non-recession periods  ##########
# Filter the data 
recession_data = df[df['Recession'] == 1]
non_recession_data = df[df['Recession'] == 0]

# Plot 1
# Calculate the total advertising expenditure for both periods
recession_advertising_total = recession_data['Advertising_Expenditure'].sum()
non_recession_advertising_total = non_recession_data['Advertising_Expenditure'].sum()

# Create a pie chart for the advertising expenditure 
plt.figure(figsize=(8, 6))
labels = ['Recession', 'Non-Recession']
sizes = [recession_advertising_total, non_recession_advertising_total]
plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)
plt.title('Advertising Expenditure During Recession and Non-Recession Periods')

plt.show()

# Plot 2
# Calculate the sales volume by vehicle type during recessions
vehicle_type_expenditure = recession_data.groupby('Vehicle_Type')['Advertising_Expenditure'].sum()

# Create a pie chart for the share of each vehicle type in total expenditure during recessions
plt.figure(figsize=(8, 6))
labels = vehicle_type_expenditure.index
sizes = vehicle_type_expenditure.values
plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)
plt.title('Advertising Expenditure by Vehicle Type During Recessions')

plt.show()

##########  Folium map - automobile sales by region during recessions  ##########
# Calculate the total sales by city
sales_by_city = recession_data.groupby('City')['Automobile_Sales'].sum().reset_index()

# Create a base map centered on the United States
united_states_map = folium.Map(location=[37.0902, -95.7129], zoom_start=4)

# Create a choropleth layer using Folium
choropleth = folium.Choropleth(
    geo_data= 'data/us-states.json',  
    data=sales_by_city,
    columns=['City', 'Automobile_Sales'],
    key_on='feature.properties.name',
    fill_color='YlOrRd',
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name='Automobile Sales by Region During Recessions'
).add_to(united_states_map)

# Add tooltips to the choropleth layer
choropleth.geojson.add_child(
    folium.features.GeoJsonTooltip(['name'], labels=True)
)

# Show the map
united_states_map.show_in_browser()