import pandas as pd
import matplotlib.pyplot as plt

print("=" * 80)
print("🔍 EDA - DecodeLabs Project 2")
print("=" * 80)

# Load cleaned data
df = pd.read_excel('Dataset_Cleaned.xlsx', sheet_name='Cleaned_Data')
print(f"\n✅ Loaded: {df.shape[0]} rows × {df.shape[1]} columns")

# 1. Basic Statistics
print("\n📊 BASIC STATISTICS:")
print(df[['Quantity', 'UnitPrice', 'TotalPrice']].describe().round(2))

# 2. Top Products
print("\n🏆 TOP 5 PRODUCTS BY SALES:")
print(df.groupby('Product')['TotalPrice'].sum().sort_values(ascending=False).head())

# 3. Payment Methods
print("\n💳 PAYMENT METHODS COUNT:")
print(df['PaymentMethod'].value_counts())

# 4. Order Status
print("\n📦 ORDER STATUS:")
print(df['OrderStatus'].value_counts())

# 5. Outliers (IQR Method)
print("\n⚠️ OUTLIERS IN TotalPrice:")
Q1 = df['TotalPrice'].quantile(0.25)
Q3 = df['TotalPrice'].quantile(0.75)
IQR = Q3 - Q1
outliers = df[(df['TotalPrice'] < Q1 - 1.5*IQR) | (df['TotalPrice'] > Q3 + 1.5*IQR)]
print(f"Total outliers found: {len(outliers)}")

# 6. Key Insights
print("\n💡 KEY INSIGHTS:")
print(f"Average Order Value: ${df['TotalPrice'].mean():.2f}")
print(f"Median Order Value: ${df['TotalPrice'].median():.2f}")
print(f"Highest Order: ${df['TotalPrice'].max():.2f}")
print(f"Lowest Order: ${df['TotalPrice'].min():.2f}")
print(f"Most Popular Product: {df['Product'].value_counts().index[0]}")
print(f"Most Used Payment: {df['PaymentMethod'].value_counts().index[0]}")

# 7. Save Charts
print("\n📈 Creating Charts...")

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle('DecodeLabs - EDA Report', fontsize=16)

# Chart 1: Top Products
df.groupby('Product')['TotalPrice'].sum().sort_values().plot(kind='barh', ax=axes[0,0], color='steelblue')
axes[0,0].set_title('Revenue by Product')

# Chart 2: Payment Methods
df['PaymentMethod'].value_counts().plot(kind='bar', ax=axes[0,1], color='green')
axes[0,1].set_title('Payment Methods')

# Chart 3: Order Status
df['OrderStatus'].value_counts().plot(kind='pie', ax=axes[1,0], autopct='%1.1f%%')
axes[1,0].set_title('Order Status')

# Chart 4: Price Distribution
df['TotalPrice'].plot(kind='hist', ax=axes[1,1], bins=30, color='orange')
axes[1,1].set_title('Price Distribution')

plt.tight_layout()
plt.savefig('EDA_Charts.png', dpi=150)
print("✅ Charts saved: EDA_Charts.png")
print("\n📝 FINAL OBSERVATIONS:")
print("- TotalPrice distribution is slightly right-skewed due to high-value orders.")
print("- Revenue is concentrated among a few top-selling products.")
print("- Payment methods are evenly distributed among customers.")
print("- Only a small number of outliers were detected, indicating relatively stable sales patterns.")
print("\n" + "=" * 80)
print("🎉 PROJECT 2 - EDA COMPLETE!")
print("=" * 80)