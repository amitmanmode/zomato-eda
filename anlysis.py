import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv('zomato.csv')

# Step 1: Basic Info
print("Dataset Shape:", df.shape)
print("\nColumn Names & Types:")
print(df.dtypes)
print("\nFirst 5 rows:")
print(df.head())

# Step 2: Missing values
print("\nmissing values:")
print(df.isnull().sum())
print("\nduplicate rows:", df.duplicated().sum())

# Step 3: Clean the data
df.drop(columns=['Unnamed: 0.1', 'Unnamed: 0'], inplace=True)
df.dropna(subset=['rate (out of 5)', 'avg cost (two people)'], inplace=True)
print("After cleaning shape:", df.shape)

# Step 4: Descriptive statistics
print(df.describe())
print("\nValue counts - online_order:")
print(df['online_order'].value_counts())
print("\nValue counts - table booking:")
print(df['table booking'].value_counts())

# Step 5: Visualizations
plt.figure(figsize=(8,5))
sns.histplot(df['rate (out of 5)'], bins=20, kde=True, color='orange')
plt.title('Distribution of Restaurant Ratings')
plt.savefig('rating_distribution.png')
plt.show()

plt.figure(figsize=(8,5))
sns.boxplot(x='online_order', y='rate (out of 5)', data=df)
plt.title('Online Order vs Rating')
plt.savefig('online_order_vs_rating.png')
plt.show()

plt.figure(figsize=(10,6))
df['restaurant type'].value_counts().head(10).plot(kind='bar', color='steelblue')
plt.title('Top 10 Restaurant Types')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('restaurant_types.png')
plt.show()

plt.figure(figsize=(12,6))
df['area'].value_counts().head(10).plot(kind='bar', color='coral')
plt.title('Top 10 Areas by Restaurant Count')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('top_areas.png')
plt.show()

plt.figure(figsize=(8,5))
sns.scatterplot(x='avg cost (two people)', y='rate (out of 5)', data=df, alpha=0.4)
plt.title('Cost vs Rating')
plt.savefig('cost_vs_rating.png')
plt.show()