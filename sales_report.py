import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv('retail_sales_dataset.csv')


print("First 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())


# Convert Date column to datetime
df['Date'] = pd.to_datetime(df['Date'])

# Rename columns (optional, for easy use)
df.columns = df.columns.str.replace(" ", "_")


total_sales = df['Total_Amount'].sum()
print("\nTotal Sales:", total_sales)


category_sales = df.groupby('Product_Category')['Total_Amount'].sum()

print("\nSales by Category:")
print(category_sales)

# Plot
plt.figure()
category_sales.plot(kind='bar')
plt.title('Sales by Product Category')
plt.xlabel('Category')
plt.ylabel('Total Sales')
plt.show()


gender_sales = df.groupby('Gender')['Total_Amount'].sum()

print("\nSales by Gender:")
print(gender_sales)

plt.figure()
gender_sales.plot(kind='bar')
plt.title('Sales by Gender')
plt.xlabel('Gender')
plt.ylabel('Total Sales')
plt.show()


bins = [18, 25, 35, 45, 55, 65]
labels = ['18-25', '26-35', '36-45', '46-55', '56-65']

df['Age_Group'] = pd.cut(df['Age'], bins=bins, labels=labels)

age_sales = df.groupby('Age_Group')['Total_Amount'].sum()

print("\nSales by Age Group:")
print(age_sales)

plt.figure()
age_sales.plot(kind='bar')
plt.title('Sales by Age Group')
plt.xlabel('Age Group')
plt.ylabel('Total Sales')
plt.show()


df['Month'] = df['Date'].dt.to_period('M')

monthly_sales = df.groupby('Month')['Total_Amount'].sum()

print("\nMonthly Sales:")
print(monthly_sales)

plt.figure()
monthly_sales.plot()
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.show()


top_transactions = df.sort_values(by='Total_Amount', ascending=False).head(10)

print("\nTop 10 Transactions:")
print(top_transactions[['Transaction_ID', 'Total_Amount']])


corr = df[['Age', 'Quantity', 'Price_per_Unit', 'Total_Amount']].corr()

print("\nCorrelation Matrix:")
print(corr)

# Heatmap
import seaborn as sns

plt.figure()
sns.heatmap(corr, annot=True)
plt.title('Correlation Heatmap')
plt.show()