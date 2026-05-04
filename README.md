# 📊 Sales Prediction using Machine Learning (Flask App)

## 📌 Overview

This project predicts **future sales** based on advertising spend using machine learning.
It analyzes how investments in **TV, Radio, and Newspaper advertising** impact sales outcomes and provides an interactive web interface for predictions.

---

## 🎯 Features

- Data cleaning and preprocessing
- Feature selection and analysis
- Regression model for prediction
- Visualization of actual vs predicted sales
- Interactive **Flask web application**
- Real-time sales prediction

---

## 🛠️ Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Flask

---

## 📂 Project Structure

CodeAlpha_Sales_Prediction/
│
├── data/
│ └── advertising.csv
│
├── notebook/
│ └── analysis.ipynb
│
├── images/
│ └── sales_prediction.png
│
├── model/
│ └── sales_model.pkl
│
├── templates/
│ └── index.html
│
├── app.py
├── requirements.txt
└── README.md

---

## 📊 Dataset

The dataset includes:

- TV advertising budget
- Radio advertising budget
- Newspaper advertising budget
- Sales

---

## ⚙️ Workflow

1. Data Preprocessing
   - Checked missing values
   - Cleaned dataset

2. Feature Selection
   - Selected TV, Radio, Newspaper as input features

3. Model Training
   - Used **Linear Regression**

4. Evaluation
   - Mean Absolute Error (MAE)
   - Mean Squared Error (MSE)

5. Deployment
   - Built Flask web app for prediction

---

## 📈 Output

### Prediction Graph

![Sales Prediction](images/sales_prediction.png)

---

## 🚀 Run the Project

### 1. Install dependencies

pip install -r requirements.txt

### 2. Run Flask app

python app.py

### 3. Open in browser

http://127.0.0.1:5000

---

## 🌐 Web App Features

- Enter advertising budgets
- Instant prediction of sales
- Simple and user-friendly interface

---

## 🧠 Key Insights

- TV advertising has the strongest impact on sales
- Radio advertising also contributes significantly
- Newspaper advertising has relatively lower impact
- Increasing ad spend generally increases sales

---

## 📌 Applications

- Marketing budget optimization
- Business sales forecasting
- Advertising strategy planning

---

## 👨‍💻 Author

Gajanan

---

## ⭐ Acknowledgment

Project completed as part of **CodeAlpha Internship**.
