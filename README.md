# 📊 Project 2: Exploratory Data Analysis (EDA) - DecodeLabs Internship

## 🚀 Project Overview
This project represents the **Discovery Phase (EDA)** during my Data Analytics internship at DecodeLabs[span_0](start_span)[span_0](end_span). Instead of basic reporting, the goal here was to **"Uncover the Story"** behind the raw data[span_1](start_span)[span_1](end_span). By interrogating the dataset, I transformed static numbers into meaningful visual trends and actionable business logic, building a solid foundation for future predictive modeling or dashboard development[span_2](start_span)[span_2](end_span).

## 🛠️ Tools & Technologies Used
* **Python 3.x**
* **Pandas & NumPy** - For data manipulation, cleaning, and descriptive statistics[span_3](start_span)[span_3](end_span).
* **Matplotlib & Seaborn** - For creating professional data visualizations[span_4](start_span)[span_4](end_span).
* **OpenPyXL** - For exporting the final stabilized dataset into Excel format.

---

## 💡 Key Analytical Insights

### 1. Central Tendency & Distribution (Skewness)
* **Insight:** The **Mean** is significantly higher than the **Median**.
* **Business Meaning:** This indicates a right-skewed distribution caused by a few high-value orders (outliers) pulling the average up, while the majority of orders sit at a lower, stable price point.

### 2. Data Stability & Noise
* **Insight:** Detected only **8 outliers out of 1,200 rows**.
* **Business Meaning:** The dataset is highly stable and low on noise, meaning the general behavior of the data is predictable and reliable for future forecasting.

### 3. Balanced Operations (No Bias)
* **Payment Methods:** The distribution among payment options is almost identical; no single payment method dominates the market.
* **Order Statuses:** Distributed nearly evenly, proving there is no operational bias or critical bottleneck in specific order phases.

### 4. Popularity vs. Revenue Generation 🔥
* **Insight:** **Printers** are the most frequently ordered items (Highest Popularity), but **Chairs** generate the highest overall revenue.
* **Business Meaning:** Volume doesn't equal value. Marketing strategies should focus on volume retention for Printers, but margin/upselling optimization for Chairs to maximize profitability.

---

## 📊 Visualizations & Proof of Work

### EDA Insights Dashboard
*(Make sure to check the output charts generated in the repository)*
