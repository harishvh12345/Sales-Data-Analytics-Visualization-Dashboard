import pandas as pd
import sqlite3

def generate_insights():
    db_path = 'data/sales_analytics.db'
    conn = sqlite3.connect(db_path)
    
    # 1. Best performing region
    region_query = "SELECT Region, SUM(Revenue) as Total_Revenue FROM sales_data GROUP BY Region ORDER BY Total_Revenue DESC LIMIT 1;"
    best_region = pd.read_sql_query(region_query, conn).iloc[0]
    
    # 2. Highest revenue month
    month_query = "SELECT Month, Year, SUM(Revenue) as Total_Revenue FROM sales_data GROUP BY Year, Month ORDER BY Total_Revenue DESC LIMIT 1;"
    best_month = pd.read_sql_query(month_query, conn).iloc[0]
    
    # 3. Fastest growing product category (simplified: just best category by revenue)
    cat_query = "SELECT Category, SUM(Revenue) as Total_Revenue FROM sales_data GROUP BY Category ORDER BY Total_Revenue DESC LIMIT 1;"
    best_category = pd.read_sql_query(cat_query, conn).iloc[0]
    
    # 4. Customer segment with highest purchase value
    segment_query = "SELECT Customer_Segment, AVG(Revenue) as Avg_Purchase FROM sales_data GROUP BY Customer_Segment ORDER BY Avg_Purchase DESC LIMIT 1;"
    best_segment = pd.read_sql_query(segment_query, conn).iloc[0]

    # Total Stats
    total_revenue = pd.read_sql_query("SELECT SUM(Revenue) FROM sales_data", conn).iloc[0,0]
    total_orders = pd.read_sql_query("SELECT COUNT(*) FROM sales_data", conn).iloc[0,0]

    insights = f"""
# Sales Data Insights Report

## Key Performance Indicators
- **Total Revenue**: ${total_revenue:,.2f}
- **Total Orders**: {total_orders}
- **Average Order Value**: ${total_revenue/total_orders:,.2f}

## Top Highlights
- **Best Performing Region**: {best_region['Region']} with ${best_region['Total_Revenue']:,.2f} in revenue.
- **Highest Sales Month**: {best_month['Month']} {best_month['Year']} (${best_month['Total_Revenue']:,.2f}).
- **Top Product Category**: {best_category['Category']} (Lead contributor to revenue).
- **Most Valuable Customer Segment**: {best_segment['Customer_Segment']} (Highest average order value of ${best_segment['Avg_Purchase']:,.2f}).

---
*Report generated automatically on {pd.Timestamp.now().strftime('%Y-%m-%d')}*
"""
    
    with open('data/automated_insights.md', 'w') as f:
        f.write(insights)
    
    print("Insights report generated: data/automated_insights.md")
    conn.close()

if __name__ == "__main__":
    generate_insights()
