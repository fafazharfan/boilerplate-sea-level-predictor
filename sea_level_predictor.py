import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

    # Create first line of best fit
    Line1 = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    L1x = pd.Series(range(int(df['Year'].min()), 2051, 1))
    L1y = L1x * Line1.slope + Line1.intercept
    plt.plot(L1x, L1y)

    # Create second line of best fit
    df_sec = df[df['Year'] >= 2000]

    Line2 = linregress(df_sec['Year'], df_sec['CSIRO Adjusted Sea Level'])
    L2x = pd.Series(range(2000, 2051, 1))
    L2y = L2x * Line2.slope + Line2.intercept
    plt.plot(L2x, L2y)

    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()