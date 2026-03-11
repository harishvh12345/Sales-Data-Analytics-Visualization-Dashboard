import pandas as pd
import numpy as np
import sqlite3
import os

def clean_and_process_data(input_path='data/raw_sales_data.csv'):
    print(f"Loading data from {input_path}...")
    df = pd.read_csv(input_path)

    # 1. Handle missing values
    # For Unit_Price, we'll fill with median (or drop if crucial)
    df['Unit_Price'] = df['Unit_Price'].fillna(df['Unit_Price'].median())
    # For Region/Category, we'll fill with 'Unknown'
    df['Region'] = df['Region'].fillna('Unknown')
    df['Category'] = df['Category'].fillna('Unknown')

    # 2. Convert date columns
    df['Order_Date'] = pd.to_datetime(df['Order_Date'])

    # 3. Remove duplicate records
    initial_len = len(df)
    df = df.drop_duplicates()
    print(f"Removed {initial_len - len(df)} duplicates.")

    # 4. Standardize product category names
    category_map = {
        'electronics': 'Electronics',
        'ELECTRONICS': 'Electronics',
        'furniture': 'Furniture',
        'Apparel': 'Clothing',
        'Garments': 'Clothing',
        'Health & Beauty': 'Beauty',
        'Food': 'Groceries'
    }
    df['Category'] = df['Category'].replace(category_map)

    # 5. Create derived fields
    df['Revenue'] = df['Quantity'] * df['Unit_Price']
    df['Month'] = df['Order_Date'].dt.month_name()
    df['Year'] = df['Order_Date'].dt.year
    
    # Adding a Profit Margin (assuming a 20-40% cost margin for demo)
    # Revenue - (Revenue * Cost_Ratio) = Profit
    np.random.seed(42)
    cost_ratios = np.random.uniform(0.6, 0.8, size=len(df))
    df['Profit'] = df['Revenue'] * (1 - cost_ratios)
    df['Profit_Margin'] = (df['Profit'] / df['Revenue']) * 100

    # Save cleaned data to CSV
    cleaned_csv_path = 'data/cleaned_sales_data.csv'
    df.to_csv(cleaned_csv_path, index=False)
    print(f"Cleaned data saved to {cleaned_csv_path}")

    # Store into SQL database (SQLite)
    db_path = 'data/sales_analytics.db'
    conn = sqlite3.connect(db_path)
    df.to_sql('sales_data', conn, if_exists='replace', index=False)
    conn.close()
    print(f"Data successfully stored in SQL database: {db_path}")

    return df

if __name__ == "__main__":
    clean_and_process_data()
