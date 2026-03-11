-- Total Revenue by Region
SELECT Region, ROUND(SUM(Revenue), 2) as Total_Revenue
FROM sales_data
GROUP BY Region
ORDER BY Total_Revenue DESC;

-- Monthly Sales Trends
SELECT Year, Month, ROUND(SUM(Revenue), 2) as Monthly_Revenue
FROM sales_data
GROUP BY Year, Month
ORDER BY Year, 
    CASE Month 
        WHEN 'January' THEN 1 WHEN 'February' THEN 2 WHEN 'March' THEN 3 
        WHEN 'April' THEN 4 WHEN 'May' THEN 5 WHEN 'June' THEN 6 
        WHEN 'July' THEN 7 WHEN 'August' THEN 8 WHEN 'September' THEN 9 
        WHEN 'October' THEN 10 WHEN 'November' THEN 11 WHEN 'December' THEN 12 
    END;

-- Top 10 Products by Revenue
SELECT Product, Category, ROUND(SUM(Revenue), 2) as Total_Revenue
FROM sales_data
GROUP BY Product, Category
ORDER BY Total_Revenue DESC
LIMIT 10;

-- Category Performance
SELECT Category, 
       ROUND(SUM(Revenue), 2) as Total_Revenue,
       ROUND(AVG(Profit_Margin), 2) as Avg_Profit_Margin
FROM sales_data
GROUP BY Category
ORDER BY Total_Revenue DESC;

-- Customer Segment Contribution
SELECT Customer_Segment, 
       COUNT(Order_ID) as Total_Orders,
       ROUND(SUM(Revenue), 2) as Total_Revenue
FROM sales_data
GROUP BY Customer_Segment
ORDER BY Total_Revenue DESC;
