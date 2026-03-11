import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

def generate_sales_data(num_records=1000):
    regions = ['North America', 'Europe', 'Asia-Pacific', 'Latin America', 'Middle East']
    categories = ['Electronics', 'Furniture', 'Clothing', 'Beauty', 'Groceries']
    customer_segments = ['Consumer', 'Corporate', 'Home Office']
    
    # Standardizing categories with some "dirty" entries for cleaning demonstration
    category_variants = {
        'Electronics': ['Electronics', 'electronics', 'ELECTRONICS'],
        'Furniture': ['Furniture', 'furniture'],
        'Clothing': ['Clothing', 'Apparel', 'Garments'],
        'Beauty': ['Beauty', 'Health & Beauty'],
        'Groceries': ['Groceries', 'Food']
    }

    data = []
    start_date = datetime(2023, 1, 1)

    for i in range(num_records):
        order_id = f"ORD-{1000 + i}"
        date = start_date + timedelta(days=random.randint(0, 400), hours=random.randint(0, 23))
        
        # Region selection
        region = random.choice(regions)
        
        # Category selection with variations
        true_category = random.choice(list(category_variants.keys()))
        category = random.choice(category_variants[true_category])
        
        product_names = {
            'Electronics': ['Smartphone', 'Laptop', 'Headphones', 'Tablet', 'Smartwatch'],
            'Furniture': ['Chair', 'Desk', 'Sofa', 'Bookshelf', 'Lamp'],
            'Clothing': ['T-Shirt', 'Jeans', 'Jacket', 'Sneakers', 'Dress'],
            'Beauty': ['Moisturizer', 'Perfume', 'Lipstick', 'Shampoo', 'Sunscreen'],
            'Groceries': ['Coffee', 'Cereal', 'Pasta', 'Milk', 'Snacks']
        }
        
        product = random.choice(product_names[true_category])
        quantity = random.randint(1, 10)
        unit_price = round(random.uniform(5.0, 1200.0), 2)
        segment = random.choice(customer_segments)
        
        data.append([
            order_id, date.strftime('%Y-%m-%d %H:%M:%S'), region, 
            category, product, quantity, unit_price, segment
        ])

    df = pd.DataFrame(data, columns=[
        'Order_ID', 'Order_Date', 'Region', 'Category', 
        'Product', 'Quantity', 'Unit_Price', 'Customer_Segment'
    ])

    # Introduce some "dirty" data
    # 1. Missing values (approx 2%)
    for col in ['Region', 'Category', 'Unit_Price']:
        df.loc[df.sample(frac=0.02).index, col] = np.nan
        
    # 2. Duplicates (approx 1%)
    duplicates = df.sample(frac=0.01)
    df = pd.concat([df, duplicates], ignore_index=True)

    # Save to data directory
    os.makedirs('data', exist_ok=True)
    file_path = 'data/raw_sales_data.csv'
    df.to_csv(file_path, index=False)
    print(f"Generated {len(df)} records in {file_path}")

if __name__ == "__main__":
    generate_sales_data(1000)
