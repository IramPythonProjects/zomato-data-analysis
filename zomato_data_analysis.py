# 🍽️ Zomato Data Analysis
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load Data
df = pd.read_csv("zomato.csv", encoding="latin-1")
country = pd.read_excel("Country-Code.xlsx")

print(df.head())
print("Rows, Columns:", df.shape)
print(df.info())

# 2. Merge Country Name
df = pd.merge(df, country, on="Country Code", how="left")

# 3. Data Cleaning
print(df.isnull().sum())
df = df.dropna(subset=["Cuisines"])
df = df.drop_duplicates()

# 4. Top Countries
print(df["Country"].value_counts())
df["Country"].value_counts().head(10).plot(kind="bar", color="tomato")
plt.title("Top 10 Countries Using Zomato")
plt.xlabel("Country")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=45)
plt.show()

# 5. Top Cities
print(df["City"].value_counts().head(10))
df["City"].value_counts().head(10).plot(kind="bar", color="orange")
plt.title("Top 10 Cities")
plt.xlabel("City")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=45)
plt.show()

# 6. Rating Analysis
print(df["Aggregate rating"].describe())
print(df["Rating text"].value_counts())

plt.figure(figsize=(8,5))
sns.countplot(x="Rating text", data=df, order=df["Rating text"].value_counts().index)
plt.title("Rating Text Distribution")
plt.xticks(rotation=30)
plt.show()

# 7. Online Delivery & Table Booking
print("Online Delivery:")
print(df["Has Online delivery"].value_counts())

print("Table Booking:")
print(df["Has Table booking"].value_counts())

fig, ax = plt.subplots(1, 2, figsize=(10,4))
df["Has Online delivery"].value_counts().plot(kind="pie", autopct="%1.1f%%", ax=ax[0], title="Online Delivery")
df["Has Table booking"].value_counts().plot(kind="pie", autopct="%1.1f%%", ax=ax[1], title="Table Booking")
plt.show()

# 8. Most Popular Cuisines
cuisines = df["Cuisines"].str.split(", ").explode()
print(cuisines.value_counts().head(10))

cuisines.value_counts().head(10).plot(kind="barh", color="green")
plt.title("Top 10 Cuisines")
plt.xlabel("Number of Restaurants")
plt.show()

# 9. Average Cost for Two
print(df["Average Cost for two"].describe())

plt.figure(figsize=(8,5))
sns.histplot(df[df["Average Cost for two"] < 5000]["Average Cost for two"], bins=30, color="purple")
plt.title("Average Cost for Two Distribution")
plt.show()

# 10. Price Range vs Rating
print(df.groupby("Price range")["Aggregate rating"].mean())

sns.boxplot(x="Price range", y="Aggregate rating", data=df)
plt.title("Price Range vs Aggregate Rating")
plt.show()

# 11. Top Rated Restaurants
top_rated = df.sort_values(by=["Aggregate rating", "Votes"], ascending=False)
print(top_rated[["Restaurant Name", "City", "Cuisines", "Aggregate rating", "Votes"]].head(10))

# 12. Correlation
print(df[["Average Cost for two", "Price range", "Aggregate rating", "Votes"]].corr())

plt.figure(figsize=(7,5))
sns.heatmap(df[["Average Cost for two", "Price range", "Aggregate rating", "Votes"]].corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

print("Analysis Completed Successfully! ✅")