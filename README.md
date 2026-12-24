# Supermarket Customer Segmentation

An interactive Machine Learning application that analyzes supermarket customer purchasing behavior and segments customers using **K-Means and DBSCAN clustering algorithms**.

## Project Overview

This project focuses on identifying customer groups based on their purchasing patterns, spending behavior, and transaction history. It uses data preprocessing and feature engineering to prepare customer-level information for clustering. An interactive dashboard built with Streamlit allows users to explore customer segments, analyze spending patterns, and compare clustering results.

## Features

- Customer data preprocessing and cleaning.
- Feature engineering using transaction history.
- Customer segmentation using K-Means clustering.
- Density-based clustering using DBSCAN.
- Identification of noise points and outliers.
- Interactive dashboard built with Streamlit.
- Visual analysis and comparison of clustering results.

## Technologies Used

- Programming Language:Python
- Libraries:  Pandas, NumPy, Scikit-learn
- Machine Learning: K-Means, DBSCAN
- Dashboard: Streamlit
- Visualization: Plotly
- Dataset Format: Excel

## Project Structure

```text
supermarket-customer-segmentation/
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Execution

1. Clone the repository:

```bash
git clone https://github.com/Harikishore71/supermarket_customer_segmentation.git
```

2. Navigate to the project directory:

```bash
cd supermarket-customer-segmentation
```

3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

4. Run the Streamlit application:

```bash
streamlit run app.py
```

## Machine Learning Algorithms

K-Means Clustering: Groups customers into a predefined number of clusters based on similarities in their purchasing behavior.

DBSCAN Clustering:Identifies customer groups based on data density and detects noise points that do not belong to any cluster.

## Dataset

The project uses the Online Retail dataset from the UCI Machine Learning Repository. It contains retail transaction information used to analyze customer purchasing behavior.

Dataset source: https://archive.ics.uci.edu/dataset/352/online+retail

Ensure the dataset is available through the application's upload option or configured data source before running the analysis.


- Developed the interactive Streamlit dashboard.
- Integrated K-Means and DBSCAN clustering into the application.
- Created visualizations to analyze customer segments.
- Worked on presenting clustering results through an interactive interface.

**Acknowledgment:** The project builds upon existing customer segmentation code. The dashboard development, algorithm integration, and visualizations described above represent my contributions.

## Future Improvements

- Deploy the application for public access.
- Add more customer behavior analytics.
- Experiment with additional clustering techniques.
- Improve customer segment interpretation and recommendations.
