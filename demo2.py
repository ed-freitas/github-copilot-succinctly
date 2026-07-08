import pandas as pd
# 1. Load data from 'sales.csv'
# 2. Group by 'Region' and calculate the sum of 'Revenue'
# 3. Sort the results in descending order
# 4. Return the top 5 regions as a dictionary
def get_top_regions():
    # Load data from 'sales.csv'
    df = pd.read_csv('sales.csv')
    
    # Group by 'Region' and calculate the sum of 'Revenue'
    grouped = df.groupby('Region')['Revenue'].sum()
    
    # Sort the results in descending order
    sorted_grouped = grouped.sort_values(ascending=False)
    
    # Return the top 5 regions as a dictionary
    top_regions = sorted_grouped.head(5).to_dict()
    
    return top_regions