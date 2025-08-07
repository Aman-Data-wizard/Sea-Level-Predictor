import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv("//workspace//Sea-Level-Predictor//epa-sea-level.csv")
    
    # Ensure correct capitalization of the column names
    min_year = df['Year'].min()
    
    # Create scatter plot
    plt.figure(figsize=(10, 6))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color='b', alpha=0.6, label='Data')
    
    # Line of best fit for all data
    slope_all, intercept_all, _, _, _ = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_extended = np.arange(min_year, 2051)
    line_all = intercept_all + slope_all * years_extended
    plt.plot(years_extended, line_all, 'r', label='Fit: 1880 to recent')
    
    # Line of best fit for data from 2000 onward
    df_recent = df[df['Year'] >= 2000]
    slope_recent, intercept_recent, _, _, _ = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    line_recent = intercept_recent + slope_recent * years_extended
    plt.plot(years_extended, line_recent, 'g', label='Fit: 2000 to recent')
    
    # Add labels, title, legend, and grid
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()
    plt.grid(True)
    
    # Save plot to file
    plt.savefig('sea_level_plot.png')
    plt.show()
    
    # Print predictions for 2050
    rise_2050_all = intercept_all + slope_all * 2050
    rise_2050_recent = intercept_recent + slope_recent * 2050
    print(f"Predicted sea level rise in 2050 (from 1880): {rise_2050_all:.2f} inches")
    print(f"Predicted sea level rise in 2050 (from 2000): {rise_2050_recent:.2f} inches")
    
    # Return current axis for testing if needed
    return plt.gca()

# To run the function:
# draw_plot()
