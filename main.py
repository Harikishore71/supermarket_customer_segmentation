
import pandas as pd

from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.cluster import KMeans, DBSCAN


def run_clustering(df):

    # Convert InvoiceDate to datetime format
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

    # Calculate total bill for each transaction
    df['Total_Bill'] = df['Quantity'] * df['UnitPrice']

    # Group data according to customers
    customer_df = df.groupby('CustomerID').agg(
        Total_Bill_Size=('Total_Bill', 'sum'),
        First_Purchase=('InvoiceDate', 'min'),
        Last_Purchase=('InvoiceDate', 'max'),
        Most_Common_Location=('Country', lambda x: x.mode()[0]),
        Top_Item=('StockCode', lambda x: x.value_counts().idxmax())
    )

    # Calculate purchase interval in days
    customer_df['Purchase_Interval_Days'] = (
        customer_df['Last_Purchase'] - customer_df['First_Purchase']
    ).dt.days

    # Drop date columns
    customer_df = customer_df.drop(
        columns=['First_Purchase', 'Last_Purchase']
    )

    # Handle missing numerical values
    num_cols = ['Total_Bill_Size', 'Purchase_Interval_Days']

    num_imputer = SimpleImputer(strategy='mean')
    customer_df[num_cols] = num_imputer.fit_transform(
        customer_df[num_cols]
    )

    # Handle missing categorical values
    cat_cols = ['Most_Common_Location', 'Top_Item']

    cat_imputer = SimpleImputer(strategy='most_frequent')
    customer_df[cat_cols] = cat_imputer.fit_transform(
        customer_df[cat_cols]
    )

    # Encode categorical columns
    customer_df_encoded = pd.get_dummies(
        customer_df,
        columns=cat_cols
    )

    # Standardize numerical columns
    scaler = StandardScaler()

    customer_df_encoded[num_cols] = scaler.fit_transform(
        customer_df_encoded[num_cols]
    )

    # ---------------- K-MEANS ----------------

    cluster_count = 5

    kmeans = KMeans(
        n_clusters=cluster_count,
        random_state=42,
        n_init=10
    )

    kmeans_labels = kmeans.fit_predict(customer_df_encoded)

    customer_df_kmeans = customer_df.copy()
    customer_df_kmeans['Cluster'] = kmeans_labels

    # ---------------- DBSCAN ----------------

    dbscan = DBSCAN(
        eps=0.5,
        min_samples=10
    )

    dbscan_labels = dbscan.fit_predict(customer_df_encoded)

    customer_df_dbscan = customer_df.copy()
    customer_df_dbscan['Cluster'] = dbscan_labels

    return customer_df_kmeans, customer_df_dbscan
