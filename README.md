# 🚀 Google Maps Business Analysis Dashboard
### 📍 Mohali, Punjab | 📊 ReadyNest Internship Task 3

<p align="center">

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![Pandas](https://img.shields.io/badge/Pandas-2.x-black?style=for-the-badge&logo=pandas)
![Tableau](https://img.shields.io/badge/Tableau-Dashboard-orange?style=for-the-badge&logo=tableau)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-blue?style=for-the-badge)
![Seaborn](https://img.shields.io/badge/Seaborn-EDA-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Project-Completed-success?style=for-the-badge)

</p>

---

# 📑 Table of Contents

- 📖 About
- 🎯 Objectives
- 🏗 Architecture
- ⚙ Tech Stack
- 📂 Project Structure
- 📊 Dashboard Preview
- 📈 Visualizations
- 💡 Key Insights
- 🚀 Installation
- ▶️ Run Project
- 📬 Contact

---

# 📖 About

This project analyzes **Google Maps business data** from **Mohali, Punjab** to discover business trends, customer engagement, and digital opportunities.

Using **Python** for data cleaning & analysis and **Tableau** for visualization, this project provides actionable insights through an interactive dashboard.

---

# 🎯 Objectives

✅ Clean raw business data

✅ Perform Exploratory Data Analysis (EDA)

✅ Identify businesses without websites

✅ Compare Ratings & Reviews

✅ Build an Interactive Dashboard

✅ Recommend high opportunity businesses

---

# 🏗 Architecture

```text
               Raw CSV Dataset
                      │
                      ▼
      🐍 Python (Pandas + NumPy)
                      │
      ┌───────────────┴───────────────┐
      │                               │
🧹 Data Cleaning               📊 Exploratory Analysis
      │                               │
      └───────────────┬───────────────┘
                      ▼
           cleaned_dataset.csv
                      │
                      ▼
          📈 Tableau Dashboard
                      │
                      ▼
          💡 Business Insights
```

---

# ⚙ Tech Stack

| Technology | Usage |
|------------|------|
| 🐍 Python | Data Cleaning |
| 🐼 Pandas | Data Processing |
| 🔢 NumPy | Numerical Analysis |
| 📊 Matplotlib | Visualization |
| 🎨 Seaborn | Statistical Charts |
| 📈 Tableau | Interactive Dashboard |
| 💻 VS Code | Development |
| 📄 CSV | Dataset |

---

# 📂 Project Structure

```text
Ready-Nest-Internship-Task-3
│
├── business_analysis.py
├── cleaned_dataset.csv
├── Business_Report.xlsx
├── Business_Report.txt
├── README.md
│
├── graphs/
│
└── Tableau Dashboard
```

---

# 📊 Dashboard Features

| Feature | Status |
|---------|--------|
| 📍 Business Map | ✅ |
| 📊 KPI Cards | ✅ |
| 🍕 Category Analysis | ✅ |
| 🌍 Area Analysis | ✅ |
| 🌐 Website Analysis | ✅ |
| ⭐ Rating Analysis | ✅ |
| 💬 Reviews Analysis | ✅ |
| 🎯 Opportunity Score | ✅ |

---
# 🌐 Live Interactive Dashboard

> **Explore the interactive Tableau dashboard here:**

[![View in Tableau Public](https://img.shields.io/badge/📊-View%20Dashboard%20on%20Tableau%20Public-blue?style=for-the-badge&logo=tableau)](https://public.tableau.com/app/profile/harshit.saxena4505/viz/Task3ReadyNest/Dashboard1?publish=yes)

🔗 **Direct Link:**  
https://public.tableau.com/app/profile/harshit.saxena4505/viz/Task3ReadyNest/Dashboard1?publish=yes

# 📈 Visualizations

<details>
<summary>📊 Click to View All Charts</summary>

## 🌐 Website Distribution

![](graphs/website_distribution.png)

---

## 🍕 Category Distribution

![](graphs/category_distribution.png)

---

## 📍 Area Distribution

![](graphs/area_distribution.png)

---

## ⭐ Rating Distribution

![](graphs/rating_distribution.png)

---

## 💬 Reviews Distribution

![](graphs/reviews_distribution.png)

---

## 🎯 Opportunity Score

![](graphs/opportunity_score.png)

---

## ⭐ Average Rating by Category

![](graphs/avg_rating_category.png)

---

## 💬 Average Reviews by Category

![](graphs/avg_reviews_category.png)

---

## 📍 Average Rating by Area

![](graphs/avg_rating_area.png)

---

## 🏆 Top Reviewed Businesses

![](graphs/top_reviewed_businesses.png)

---

## 🚫 Businesses Without Website

![](graphs/business_without_website.png)

---

## 🌐 Website vs Rating

![](graphs/website_vs_rating.png)

---

## 🗺 Business Location

![](graphs/business_locations.png)

---

## 🔥 Correlation Heatmap

![](graphs/correlation_heatmap.png)

---

## 📦 Rating Boxplot

![](graphs/rating_boxplot.png)

---

## 📦 Reviews Boxplot

![](graphs/reviews_boxplot.png)

---

## 🚀 High Opportunity Businesses

![](graphs/top_high_opportunity.png)

---

## 🏅 Top Categories

![](graphs/top5_categories.png)

---

## 📍 Top Areas

![](graphs/top5_areas.png)

---

## 🌐 Category vs Website

![](graphs/category_vs_website.png)

---

## 🌍 Area vs Website

![](graphs/area_vs_website.png)

---

## ⭐ Rating Groups

![](graphs/rating_groups.png)

---

## 💬 Review Groups

![](graphs/review_groups.png)

---

## 📈 Linear Regression

![](graphs/linear_regression.png)

---

## 🤖 Business Clusters

![](graphs/business_clusters.png)

</details>

---

# 💡 Key Insights

- 🌟 Businesses with websites generally attract higher customer engagement.
- 🍽 Restaurants and Cafés dominate the local market.
- 📍 Mohali has several high-potential businesses lacking websites.
- ⭐ Ratings and Reviews help identify customer satisfaction.
- 🚀 Opportunity Score highlights businesses suitable for digital transformation.

---

# 🚀 Installation

```bash
git clone https://github.com/HarBit-sys/Ready-Nest-Internship-Task-3.git
```

Install libraries

```bash
pip install pandas numpy matplotlib seaborn scikit-learn folium openpyxl
```

---

# ▶️ Run Project

```bash
python business_analysis.py
```

---

# 📈 Tableau Dashboard

The Tableau Dashboard includes:

- 📊 KPI Cards
- 🌐 Website Analysis
- 🍕 Category Analysis
- 📍 Area Analysis
- 🎯 Opportunity Score
- 🗺 Interactive Map
- 🔍 Filters

---

# 🌟 Future Improvements

- 🤖 Machine Learning Prediction
- 📱 Mobile Responsive Dashboard
- ☁ Cloud Deployment
- 🌍 Live Google Maps API Integration

---

# 👨‍💻 Author

### HarBit

🎓 B.Tech CSE (AI & ML)

📍 Mohali, Punjab

🐙 GitHub: https://github.com/HarBit-sys

---

# ⭐ Support

If you found this project helpful,

### ⭐ Star this repository!
