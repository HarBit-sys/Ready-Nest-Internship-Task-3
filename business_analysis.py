# ============================================================
# GOOGLE MAPS BUSINESS ANALYSIS PROJECT
# Location: Mohali, Punjab
# Developed for Data Science Project
# ============================================================

# ==========================
# IMPORT LIBRARIES
# ==========================

import os
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

warnings.filterwarnings("ignore")

plt.style.use("ggplot")
sns.set_theme()

# ==========================
# CREATE GRAPH FOLDER
# ==========================

if not os.path.exists("graphs"):
    os.makedirs("graphs")

# ==========================
# LOAD DATASET
# ==========================

print("=" * 60)
print("LOADING DATASET...")
print("=" * 60)

try:
    df = pd.read_csv("Mohali_Google_Maps_Business_Analysis_Dataset.csv")
    print("Dataset Loaded Successfully")
except FileNotFoundError:
    print("Dataset Not Found!")
    print("Place 'Mohali_Google_Maps_Business_Analysis_Dataset.csv' in the same folder.")
    exit()

# ==========================
# BASIC INFORMATION
# ==========================

print("\nDATASET INFORMATION")
print("-" * 60)

print("Rows :", df.shape[0])
print("Columns :", df.shape[1])

print("\nColumn Names")
print(df.columns.tolist())

print("\nData Types")
print(df.dtypes)

print("\nFirst Five Records")
print(df.head())

# ==========================
# DATA CLEANING
# ==========================

print("\n")
print("=" * 60)
print("DATA CLEANING")
print("=" * 60)

# --------------------------
# Missing Values
# --------------------------

print("\nMissing Values")

print(df.isnull().sum())

# Fill Missing Values

for col in df.columns:

    if df[col].dtype == "object":

        df[col].fillna("Unknown", inplace=True)

    else:

        df[col].fillna(df[col].median(), inplace=True)

# --------------------------
# Duplicate Records
# --------------------------

duplicates = df.duplicated().sum()

print("\nDuplicate Records :", duplicates)

df.drop_duplicates(inplace=True)

# --------------------------
# Remove Extra Spaces
# --------------------------

text_columns = df.select_dtypes(include="object").columns

for col in text_columns:

    df[col] = df[col].str.strip()

# --------------------------
# Convert Data Types
# --------------------------

df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")
df["Reviews"] = pd.to_numeric(df["Reviews"], errors="coerce")
df["Latitude"] = pd.to_numeric(df["Latitude"], errors="coerce")
df["Longitude"] = pd.to_numeric(df["Longitude"], errors="coerce")

# Fill Again

df["Rating"].fillna(df["Rating"].median(), inplace=True)
df["Reviews"].fillna(df["Reviews"].median(), inplace=True)

# --------------------------
# Remove Invalid Ratings
# --------------------------

df = df[(df["Rating"] >= 0) & (df["Rating"] <= 5)]

# --------------------------
# Remove Invalid Reviews
# --------------------------

df = df[df["Reviews"] >= 0]

# --------------------------
# Standardize Website Column
# --------------------------

df["Website"] = df["Website"].replace({

    "YES": "Yes",

    "yes": "Yes",

    "No ": "No",

    "NO": "No",

    "no": "No"

})

# --------------------------
# Standardize Opportunity Score
# --------------------------

df["Opportunity_Score"] = df["Opportunity_Score"].str.title()

# --------------------------
# Reset Index
# --------------------------

df.reset_index(drop=True, inplace=True)

print("\nDataset Shape After Cleaning")

print(df.shape)

# ==========================
# DESCRIPTIVE STATISTICS
# ==========================

print("\n")
print("=" * 60)
print("DESCRIPTIVE STATISTICS")
print("=" * 60)

print(df.describe())

# ==========================
# CHECK UNIQUE VALUES
# ==========================

print("\nUnique Categories")

print(df["Category"].unique())

print("\nUnique Areas")

print(df["Area"].unique())

print("\nWebsite Status")

print(df["Website"].value_counts())

print("\nOpportunity Score")

print(df["Opportunity_Score"].value_counts())

# ==========================
# OUTLIER DETECTION
# ==========================

print("\n")
print("=" * 60)
print("OUTLIER DETECTION")
print("=" * 60)

plt.figure(figsize=(8,5))

sns.boxplot(x=df["Reviews"])

plt.title("Reviews Outlier Detection")

plt.savefig("graphs/reviews_boxplot.png")

plt.close()

plt.figure(figsize=(8,5))

sns.boxplot(x=df["Rating"])

plt.title("Rating Outlier Detection")

plt.savefig("graphs/rating_boxplot.png")

plt.close()

# ==========================
# REMOVE OUTLIERS USING IQR
# ==========================

Q1 = df["Reviews"].quantile(0.25)

Q3 = df["Reviews"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR

upper = Q3 + 1.5 * IQR

df = df[(df["Reviews"] >= lower) & (df["Reviews"] <= upper)]

df.reset_index(drop=True, inplace=True)

print("\nShape After Outlier Removal")

print(df.shape)

# ==========================
# SAVE CLEAN DATASET
# ==========================

df.to_csv("cleaned_dataset.csv", index=False)

print("\nCleaned Dataset Saved Successfully!")

print("\nPART 1 COMPLETED SUCCESSFULLY")
# ============================================================
# PART 2 : EXPLORATORY DATA ANALYSIS (EDA)
# ============================================================

print("\n")
print("=" * 60)
print("STARTING EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# ------------------------------------------------------------
# Total Businesses
# ------------------------------------------------------------

print("\nTotal Businesses :", len(df))

# ------------------------------------------------------------
# Average Rating
# ------------------------------------------------------------

print("Average Rating :", round(df["Rating"].mean(),2))

# ------------------------------------------------------------
# Average Reviews
# ------------------------------------------------------------

print("Average Reviews :", round(df["Reviews"].mean(),2))

# ------------------------------------------------------------
# Website Analysis
# ------------------------------------------------------------

print("\nWebsite Distribution")

print(df["Website"].value_counts())

plt.figure(figsize=(7,7))

df["Website"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90,
    shadow=True
)

plt.title("Businesses With and Without Website")

plt.ylabel("")

plt.savefig("graphs/website_distribution.png")

plt.show()

# ------------------------------------------------------------
# Category Distribution
# ------------------------------------------------------------

plt.figure(figsize=(12,6))

sns.countplot(
    data=df,
    x="Category",
    order=df["Category"].value_counts().index
)

plt.xticks(rotation=45)

plt.title("Businesses by Category")

plt.xlabel("Category")

plt.ylabel("Count")

plt.tight_layout()

plt.savefig("graphs/category_distribution.png")

plt.show()

# ------------------------------------------------------------
# Area Distribution
# ------------------------------------------------------------

plt.figure(figsize=(10,6))

sns.countplot(
    data=df,
    y="Area",
    order=df["Area"].value_counts().index
)

plt.title("Businesses by Area")

plt.tight_layout()

plt.savefig("graphs/area_distribution.png")

plt.show()

# ------------------------------------------------------------
# Rating Distribution
# ------------------------------------------------------------

plt.figure(figsize=(8,5))

plt.hist(
    df["Rating"],
    bins=15,
    edgecolor="black"
)

plt.xlabel("Rating")

plt.ylabel("Frequency")

plt.title("Rating Distribution")

plt.savefig("graphs/rating_distribution.png")

plt.show()

# ------------------------------------------------------------
# Reviews Distribution
# ------------------------------------------------------------

plt.figure(figsize=(8,5))

plt.hist(
    df["Reviews"],
    bins=20,
    edgecolor="black"
)

plt.xlabel("Reviews")

plt.ylabel("Frequency")

plt.title("Reviews Distribution")

plt.savefig("graphs/reviews_distribution.png")

plt.show()

# ------------------------------------------------------------
# Opportunity Score
# ------------------------------------------------------------

plt.figure(figsize=(7,5))

sns.countplot(
    data=df,
    x="Opportunity_Score",
    order=["High","Medium","Low"]
)

plt.title("Opportunity Score")

plt.savefig("graphs/opportunity_score.png")

plt.show()

# ------------------------------------------------------------
# Average Rating By Category
# ------------------------------------------------------------

rating_category = df.groupby("Category")["Rating"].mean().sort_values()

plt.figure(figsize=(12,6))

rating_category.plot(
    kind="barh"
)

plt.xlabel("Average Rating")

plt.title("Average Rating by Category")

plt.tight_layout()

plt.savefig("graphs/avg_rating_category.png")

plt.show()

# ------------------------------------------------------------
# Average Reviews By Category
# ------------------------------------------------------------

review_category = df.groupby("Category")["Reviews"].mean().sort_values()

plt.figure(figsize=(12,6))

review_category.plot(
    kind="barh"
)

plt.xlabel("Average Reviews")

plt.title("Average Reviews by Category")

plt.tight_layout()

plt.savefig("graphs/avg_reviews_category.png")

plt.show()

# ------------------------------------------------------------
# Average Rating by Area
# ------------------------------------------------------------

rating_area = df.groupby("Area")["Rating"].mean().sort_values()

plt.figure(figsize=(10,5))

rating_area.plot(kind="bar")

plt.ylabel("Average Rating")

plt.title("Average Rating by Area")

plt.tight_layout()

plt.savefig("graphs/avg_rating_area.png")

plt.show()

# ------------------------------------------------------------
# Top 10 Most Reviewed Businesses
# ------------------------------------------------------------

top_review = df.sort_values(
    by="Reviews",
    ascending=False
).head(10)

print("\nTop 10 Most Reviewed Businesses")

print(top_review[["Business_Name","Category","Area","Reviews"]])

plt.figure(figsize=(12,6))

plt.bar(
    top_review["Business_Name"],
    top_review["Reviews"]
)

plt.xticks(rotation=90)

plt.title("Top 10 Most Reviewed Businesses")

plt.tight_layout()

plt.savefig("graphs/top_reviewed_businesses.png")

plt.show()

# ------------------------------------------------------------
# Top Categories Without Website
# ------------------------------------------------------------

no_web = df[df["Website"]=="No"]

plt.figure(figsize=(10,6))

sns.countplot(
    data=no_web,
    y="Category",
    order=no_web["Category"].value_counts().index
)

plt.title("Businesses Without Website")

plt.tight_layout()

plt.savefig("graphs/business_without_website.png")

plt.show()

# ------------------------------------------------------------
# Website vs Rating
# ------------------------------------------------------------

plt.figure(figsize=(7,5))

sns.boxplot(
    data=df,
    x="Website",
    y="Rating"
)

plt.title("Website vs Rating")

plt.savefig("graphs/website_vs_rating.png")

plt.show()

# ------------------------------------------------------------
# Scatter Plot
# ------------------------------------------------------------

plt.figure(figsize=(8,6))

plt.scatter(
    df["Longitude"],
    df["Latitude"],
    alpha=0.6
)

plt.xlabel("Longitude")

plt.ylabel("Latitude")

plt.title("Business Locations")

plt.savefig("graphs/business_locations.png")

plt.show()

# ------------------------------------------------------------
# Correlation Heatmap
# ------------------------------------------------------------

numeric = df.select_dtypes(include=np.number)

plt.figure(figsize=(8,6))

sns.heatmap(
    numeric.corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")

plt.savefig("graphs/correlation_heatmap.png")

plt.show()

print("\nEDA Completed Successfully.")

print("Graphs Saved Inside graphs Folder.")
# ============================================================
# PART 3 : ADVANCED BUSINESS ANALYSIS
# ============================================================

print("\n")
print("=" * 60)
print("ADVANCED BUSINESS ANALYSIS")
print("=" * 60)

# ------------------------------------------------------------
# HIGH OPPORTUNITY BUSINESSES
# ------------------------------------------------------------

high = df[df["Opportunity_Score"] == "High"]

print("\nTop 10 High Opportunity Businesses")

top_high = high.sort_values(
    by=["Rating", "Reviews"],
    ascending=False
).head(10)

print(top_high[[
    "Business_Name",
    "Category",
    "Area",
    "Rating",
    "Reviews"
]])

plt.figure(figsize=(12,6))

plt.bar(
    top_high["Business_Name"],
    top_high["Reviews"]
)

plt.xticks(rotation=90)

plt.title("Top 10 High Opportunity Businesses")

plt.tight_layout()

plt.savefig("graphs/top_high_opportunity.png")

plt.show()

# ------------------------------------------------------------
# CATEGORY PERFORMANCE
# ------------------------------------------------------------

category_summary = df.groupby("Category").agg({

    "Rating":"mean",

    "Reviews":"mean",

    "Business_ID":"count"

})

category_summary.rename(columns={

    "Business_ID":"Total_Businesses"

}, inplace=True)

print("\nCategory Performance")

print(category_summary)

category_summary.to_csv(
    "category_summary.csv"
)

# ------------------------------------------------------------
# AREA PERFORMANCE
# ------------------------------------------------------------

area_summary = df.groupby("Area").agg({

    "Rating":"mean",

    "Reviews":"mean",

    "Business_ID":"count"

})

area_summary.rename(columns={

    "Business_ID":"Total_Businesses"

}, inplace=True)

print("\nArea Performance")

print(area_summary)

area_summary.to_csv(
    "area_summary.csv"
)

# ------------------------------------------------------------
# TOP 5 CATEGORIES
# ------------------------------------------------------------

top_category = df["Category"].value_counts().head(5)

plt.figure(figsize=(8,5))

top_category.plot(kind="bar")

plt.title("Top 5 Categories")

plt.ylabel("Businesses")

plt.tight_layout()

plt.savefig("graphs/top5_categories.png")

plt.show()

# ------------------------------------------------------------
# TOP 5 AREAS
# ------------------------------------------------------------

top_area = df["Area"].value_counts().head(5)

plt.figure(figsize=(8,5))

top_area.plot(kind="bar")

plt.title("Top 5 Areas")

plt.ylabel("Businesses")

plt.tight_layout()

plt.savefig("graphs/top5_areas.png")

plt.show()

# ------------------------------------------------------------
# WEBSITE PERCENTAGE
# ------------------------------------------------------------

website_percent = round(
    df["Website"].value_counts(normalize=True)*100,
    2
)

print("\nWebsite Percentage")

print(website_percent)

# ------------------------------------------------------------
# CATEGORY VS WEBSITE
# ------------------------------------------------------------

cross = pd.crosstab(

    df["Category"],

    df["Website"]

)

print("\nCategory vs Website")

print(cross)

cross.plot(

    kind="bar",

    figsize=(12,6)

)

plt.title("Category vs Website")

plt.tight_layout()

plt.savefig("graphs/category_vs_website.png")

plt.show()

# ------------------------------------------------------------
# AREA VS WEBSITE
# ------------------------------------------------------------

cross2 = pd.crosstab(

    df["Area"],

    df["Website"]

)

cross2.plot(

    kind="bar",

    figsize=(10,5)

)

plt.title("Area vs Website")

plt.tight_layout()

plt.savefig("graphs/area_vs_website.png")

plt.show()

# ------------------------------------------------------------
# RATING GROUPS
# ------------------------------------------------------------

rating_bins = [0,3,4,4.5,5]

labels = [

    "Poor",

    "Average",

    "Good",

    "Excellent"

]

df["Rating_Group"] = pd.cut(

    df["Rating"],

    bins=rating_bins,

    labels=labels,

    include_lowest=True

)

print("\nRating Groups")

print(df["Rating_Group"].value_counts())

plt.figure(figsize=(7,5))

sns.countplot(

    data=df,

    x="Rating_Group",

    order=labels

)

plt.title("Business Rating Groups")

plt.savefig("graphs/rating_groups.png")

plt.show()

# ------------------------------------------------------------
# REVIEW GROUPS
# ------------------------------------------------------------

review_bins = [

    0,

    100,

    300,

    700,

    2000

]

review_labels = [

    "Low",

    "Medium",

    "High",

    "Very High"

]

df["Review_Group"] = pd.cut(

    df["Reviews"],

    bins=review_bins,

    labels=review_labels,

    include_lowest=True

)

print("\nReview Groups")

print(df["Review_Group"].value_counts())

plt.figure(figsize=(7,5))

sns.countplot(

    data=df,

    x="Review_Group",

    order=review_labels

)

plt.title("Business Review Groups")

plt.savefig("graphs/review_groups.png")

plt.show()

# ------------------------------------------------------------
# TOP RATED BUSINESSES
# ------------------------------------------------------------

top_rated = df.sort_values(

    by=["Rating","Reviews"],

    ascending=False

).head(10)

print("\nTop Rated Businesses")

print(top_rated[[
    "Business_Name",
    "Category",
    "Area",
    "Rating",
    "Reviews"
]])

top_rated.to_csv(

    "top_rated_businesses.csv",

    index=False

)

# ------------------------------------------------------------
# SAVE UPDATED DATASET
# ------------------------------------------------------------

df.to_csv(

    "cleaned_dataset.csv",

    index=False

)

print("\nUpdated Cleaned Dataset Saved")

print("\nPart 3 Completed Successfully.")
# ============================================================
# PART 4 : BUSINESS INSIGHTS & FINAL REPORT
# ============================================================

print("\n")
print("=" * 70)
print("BUSINESS INSIGHTS & FINAL REPORT")
print("=" * 70)

# ------------------------------------------------------------
# KEY METRICS
# ------------------------------------------------------------

total_businesses = len(df)
total_categories = df["Category"].nunique()
total_areas = df["Area"].nunique()

avg_rating = round(df["Rating"].mean(), 2)
avg_reviews = round(df["Reviews"].mean(), 2)

website_yes = len(df[df["Website"] == "Yes"])
website_no = len(df[df["Website"] == "No"])

high = len(df[df["Opportunity_Score"] == "High"])
medium = len(df[df["Opportunity_Score"] == "Medium"])
low = len(df[df["Opportunity_Score"] == "Low"])

print(f"\nTotal Businesses        : {total_businesses}")
print(f"Total Categories        : {total_categories}")
print(f"Total Areas             : {total_areas}")
print(f"Average Rating          : {avg_rating}")
print(f"Average Reviews         : {avg_reviews}")
print(f"Businesses with Website : {website_yes}")
print(f"Businesses without Website : {website_no}")

# ------------------------------------------------------------
# TOP CATEGORY
# ------------------------------------------------------------

top_category = df["Category"].value_counts().idxmax()
top_category_count = df["Category"].value_counts().max()

print(f"\nTop Category : {top_category} ({top_category_count} businesses)")

# ------------------------------------------------------------
# TOP AREA
# ------------------------------------------------------------

top_area = df["Area"].value_counts().idxmax()
top_area_count = df["Area"].value_counts().max()

print(f"Top Area : {top_area} ({top_area_count} businesses)")

# ------------------------------------------------------------
# BEST RATED CATEGORY
# ------------------------------------------------------------

best_category = (
    df.groupby("Category")["Rating"]
    .mean()
    .sort_values(ascending=False)
)

print("\nBest Rated Categories")
print(best_category.head())

# ------------------------------------------------------------
# BEST AREA
# ------------------------------------------------------------

best_area = (
    df.groupby("Area")["Rating"]
    .mean()
    .sort_values(ascending=False)
)

print("\nBest Rated Areas")
print(best_area.head())

# ------------------------------------------------------------
# OPPORTUNITY ANALYSIS
# ------------------------------------------------------------

print("\nOpportunity Score")

print(df["Opportunity_Score"].value_counts())

# ------------------------------------------------------------
# HIGH OPPORTUNITY BY CATEGORY
# ------------------------------------------------------------

high_cat = df[df["Opportunity_Score"]=="High"]["Category"].value_counts()

print("\nHigh Opportunity Categories")

print(high_cat)

# ------------------------------------------------------------
# HIGH OPPORTUNITY BY AREA
# ------------------------------------------------------------

high_area = df[df["Opportunity_Score"]=="High"]["Area"].value_counts()

print("\nHigh Opportunity Areas")

print(high_area)

# ------------------------------------------------------------
# SAVE SUMMARY REPORT
# ------------------------------------------------------------

report = open("Business_Report.txt","w",encoding="utf-8")

report.write("="*60+"\n")
report.write("GOOGLE MAPS BUSINESS ANALYSIS REPORT\n")
report.write("="*60+"\n\n")

report.write(f"Total Businesses : {total_businesses}\n")
report.write(f"Total Categories : {total_categories}\n")
report.write(f"Total Areas : {total_areas}\n")
report.write(f"Average Rating : {avg_rating}\n")
report.write(f"Average Reviews : {avg_reviews}\n")
report.write(f"Businesses With Website : {website_yes}\n")
report.write(f"Businesses Without Website : {website_no}\n\n")

report.write("Top Category\n")
report.write(str(df["Category"].value_counts().head()))
report.write("\n\n")

report.write("Top Areas\n")
report.write(str(df["Area"].value_counts().head()))
report.write("\n\n")

report.write("Opportunity Score\n")
report.write(str(df["Opportunity_Score"].value_counts()))
report.write("\n\n")

report.write("Best Rated Categories\n")
report.write(str(best_category.head()))
report.write("\n\n")

report.write("Best Rated Areas\n")
report.write(str(best_area.head()))
report.write("\n\n")

report.close()

print("\nBusiness_Report.txt Generated Successfully!")

# ------------------------------------------------------------
# FINAL INSIGHTS
# ------------------------------------------------------------

print("\n")
print("="*70)
print("FINAL BUSINESS INSIGHTS")
print("="*70)

print("""
1. Identify businesses that have high ratings but no website.
2. Restaurants and Cafes usually dominate local business listings.
3. Businesses without websites have strong digital marketing potential.
4. Focus on high-opportunity businesses for website development.
5. Areas with the most businesses can be targeted for marketing campaigns.
6. Categories with high ratings indicate better customer satisfaction.
7. Businesses with more reviews generally have higher visibility.
8. Website presence can improve online reach and customer engagement.
9. Opportunity Score helps prioritize businesses for digital transformation.
10. Power BI dashboard can visualize these insights effectively.
""")

print("="*70)
print("PROJECT COMPLETED SUCCESSFULLY")
print("="*70)

print("\nGenerated Files:")
print("✔ cleaned_dataset.csv")
print("✔ category_summary.csv")
print("✔ area_summary.csv")
print("✔ top_rated_businesses.csv")
print("✔ Business_Report.txt")
print("✔ graphs/ (20+ charts)")
# ============================================================
# PART 5 : MACHINE LEARNING & ADVANCED ANALYTICS
# ============================================================

from sklearn.linear_model import LinearRegression
from sklearn.cluster import KMeans
from sklearn.metrics import r2_score
import folium

print("\n")
print("="*70)
print("ADVANCED ANALYTICS")
print("="*70)

# ------------------------------------------------------------
# LINEAR REGRESSION
# ------------------------------------------------------------

print("\nRunning Linear Regression...")

X = df[["Reviews"]]
y = df["Rating"]

model = LinearRegression()
model.fit(X, y)

prediction = model.predict(X)

score = r2_score(y, prediction)

print("R² Score :", round(score,3))

plt.figure(figsize=(8,5))

plt.scatter(df["Reviews"], df["Rating"], alpha=0.5)

plt.plot(df["Reviews"], prediction)

plt.xlabel("Reviews")
plt.ylabel("Rating")

plt.title("Linear Regression : Reviews vs Rating")

plt.tight_layout()

plt.savefig("graphs/linear_regression.png")

plt.show()

# ------------------------------------------------------------
# KMEANS CLUSTERING
# ------------------------------------------------------------

print("\nRunning K-Means Clustering...")

cluster_data = df[["Rating","Reviews"]]

kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

df["Cluster"] = kmeans.fit_predict(cluster_data)

plt.figure(figsize=(8,6))

plt.scatter(
    df["Reviews"],
    df["Rating"],
    c=df["Cluster"]
)

plt.xlabel("Reviews")

plt.ylabel("Rating")

plt.title("Business Clusters")

plt.tight_layout()

plt.savefig("graphs/business_clusters.png")

plt.show()

print(df["Cluster"].value_counts())

# ------------------------------------------------------------
# INTERACTIVE MAP
# ------------------------------------------------------------

print("\nCreating Interactive Map...")

business_map = folium.Map(
    location=[30.7046,76.7179],
    zoom_start=11
)

for _, row in df.iterrows():

    folium.CircleMarker(

        location=[row["Latitude"],row["Longitude"]],

        radius=3,

        popup=row["Business_Name"],

        fill=True

    ).add_to(business_map)

business_map.save("Business_Map.html")

print("Business_Map.html Created")

# ------------------------------------------------------------
# EXPORT TO EXCEL
# ------------------------------------------------------------

with pd.ExcelWriter("Business_Report.xlsx") as writer:

    df.to_excel(writer,index=False,sheet_name="Businesses")

    category_summary.to_excel(writer,sheet_name="Category Summary")

    area_summary.to_excel(writer,sheet_name="Area Summary")

print("Business_Report.xlsx Saved")

# ------------------------------------------------------------
# FINAL CONCLUSION
# ------------------------------------------------------------

print("\n")
print("="*70)
print("FINAL CONCLUSION")
print("="*70)

print("""
This project analyzed Google Maps business data for Mohali.

Key Outcomes:
✔ Data Cleaning
✔ Exploratory Data Analysis
✔ Statistical Analysis
✔ Business Insights
✔ Machine Learning
✔ Business Clustering
✔ Interactive Business Map
✔ Excel Report
✔ CSV Report

This dataset can now be imported into Power BI
for creating a professional dashboard.
""")

print("="*70)

print("THANK YOU")

print("="*70)