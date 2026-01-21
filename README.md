# 🏠 Real Estate Price Prediction & Analysis

## 📌 Project Overview

This project focuses on analyzing real estate property data and building a machine learning model to predict property prices based on key features such as area, number of bedrooms, bathrooms, balcony count, and location.

The objective is to demonstrate an end-to-end data science workflow including data cleaning, exploratory data analysis (EDA), feature engineering, and regression modeling.

---

## 📂 Dataset

* **File name:** `real_estate_property_prices.csv`
* **Description:** Curated real estate housing dataset containing property features and corresponding prices.
* **Target variable:** `price`

The dataset contains a mix of numerical and categorical features and reflects real-world data quality challenges such as missing values and inconsistent formats.

---

## 🛠️ Tools & Technologies

* 🐍 Python
* 📊 Pandas, NumPy
* 📈 Matplotlib, Seaborn
* 🤖 Scikit-learn

---

## 🔧 Data Preprocessing

The following preprocessing steps were performed:

* ✨ Cleaned column names for consistency
* ❌ Dropped features with excessive missing values (e.g., `society`)
* 🧹 Removed rows with missing critical information
* ➗ Converted area ranges into numeric values
* 🏠 Extracted number of bedrooms (BHK) from textual data
* 📉 Handled missing numeric values using median imputation
* 📍 Reduced high-cardinality location values to improve model stability
* 🧠 Engineered meaningful numerical features from raw textual attributes to improve model learning

---

## 📊 Exploratory Data Analysis (EDA)

Key analyses performed include:

* 📈 Distribution of property prices
* 📐 Relationship between price and total square footage
* 🛏️ Price variation across different BHK categories
* 🔗 Correlation analysis among numerical features

EDA helped identify the most influential factors affecting property prices.

---

## 🤖 Model Building

* **Model used:** Linear Regression, chosen for its simplicity and interpretability in price prediction tasks
* Data split into training and testing sets
* Categorical variables encoded using one-hot encoding

---

## 📐 Model Evaluation

The model performance was evaluated using:

* ✅ Mean Absolute Error (MAE)
* ✅ Root Mean Squared Error (RMSE)
* ✅ R² Score

An **Actual vs Predicted Price** plot was also used to visually assess model performance.

---

## 🔍 Key Insights

* 📐 Property area and number of bedrooms are strong predictors of price
* 📍 Location significantly impacts property valuation
* 🧹 Proper data cleaning greatly improves model reliability
* 📊 Area-based features showed the strongest linear relationship with property price

---

## 📌 Conclusion

This project demonstrates a complete real estate price prediction pipeline using machine learning.
It highlights the importance of data preprocessing, feature engineering, and exploratory analysis in building reliable predictive models.

The project is well-suited for **entry-level data science and analytics roles**.

---

## 👩‍💻 Author

**Niveditha Udupa**
MSc Data Science
