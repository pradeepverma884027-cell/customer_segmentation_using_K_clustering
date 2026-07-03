# Customer Segmentation using K-Means Clustering

## 📌 Overview

This project implements **K-Means Clustering**, an unsupervised machine learning algorithm, to segment customers of a retail store based on their annual income and spending score.

The goal is to identify different customer groups so that businesses can design targeted marketing strategies.

---

## 📂 Dataset

**Dataset Name:** Mall Customers Dataset

Features:

- CustomerID
- Gender
- Age
- Annual Income (k$)
- Spending Score (1-100)

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn

---

## 📊 Exploratory Data Analysis

The following visualizations were performed:

- Histograms
- Gender Distribution
- Pair Plot
- Correlation Heatmap

---

## 🤖 Machine Learning Algorithm

K-Means Clustering

### Steps

1. Load Dataset
2. Perform Data Cleaning
3. Exploratory Data Analysis
4. Feature Selection
5. Find Optimal K using Elbow Method
6. Train K-Means Model
7. Predict Customer Clusters
8. Visualize Clusters
9. Interpret Results

---

## 📈 Elbow Method

The Elbow Method was used to determine the optimal number of clusters.

Optimal Number of Clusters:

K = 5

---

## 📊 Customer Segments

The algorithm identified five customer groups:

- Premium Customers
- Budget Customers
- Average Customers
- Careful Customers
- Impulsive Buyers

---

## 📁 Project Structure

```
PRODIGY_ML_02/
│
├── data/
├── images/
├── src/
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 How to Run

Clone the repository

```bash
git clone <repository-url>
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run

```bash
python src/kmeans.py
```

---

## 📷 Output

- Elbow Curve
- Customer Segmentation Plot
- Cluster Analysis

---

## 🎯 Learning Outcomes

- Data Analysis
- Feature Selection
- K-Means Clustering
- Elbow Method
- Customer Segmentation
- Data Visualization
- Business Insight Generation

---

## 📜 License

This project is created for learning purposes.