
import os
import io
import streamlit as st
import pandas as pd
import plotly.express as px

from main import run_clustering


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Customer Segmentation Dashboard",
    page_icon="🛒",
    layout="wide"
)


# ---------------- CUSTOM UI ----------------

st.markdown("""
<style>
.main {
    background-color: #f7f9fc;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
}

.stButton button {
    border-radius: 8px;
    height: 45px;
    font-weight: 600;
}

h1, h2, h3 {
    color: #172554;
}
</style>
""", unsafe_allow_html=True)


# ---------------- DATA LOADING ----------------

@st.cache_data(show_spinner=False)
def load_excel(file_bytes):
    return pd.read_excel(
        io.BytesIO(file_bytes),
        engine="openpyxl"
    )


# ---------------- CLUSTER STYLE ----------------

def apply_cluster_style():

    st.markdown("""
    <style>

    /* Cluster expandable panels */
    [data-testid="stExpander"] {
        background-color: #172554 !important;
        border: 1px solid #3b82f6 !important;
        border-radius: 12px !important;
    }

    /* Expanded panel background */
    [data-testid="stExpanderDetails"] {
        background-color: #172554 !important;
    }

    /* Metric cards inside cluster panels */
    [data-testid="stExpander"] [data-testid="stMetric"] {
        background-color: #1e3a8a !important;
        border: 1px solid #60a5fa !important;
        border-radius: 10px !important;
        padding: 18px !important;
    }

    /* Metric labels */
    [data-testid="stExpander"] [data-testid="stMetricLabel"],
    [data-testid="stExpander"] [data-testid="stMetricLabel"] p {
        color: #bfdbfe !important;
    }

    /* Metric values */
    [data-testid="stExpander"] [data-testid="stMetricValue"],
    [data-testid="stExpander"] [data-testid="stMetricValue"] div {
        color: #ffffff !important;
        font-size: 28px !important;
        font-weight: 700 !important;
    }

    /* Other text inside cluster panels */
    [data-testid="stExpander"] p,
    [data-testid="stExpander"] li,
    [data-testid="stExpander"] strong {
        color: #ffffff !important;
    }

    </style>
    """, unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

st.sidebar.title("🛒 Retail Analytics")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "K-Means Analysis",
        "DBSCAN Analysis",
        "Customer Data"
    ]
)

st.sidebar.divider()

st.sidebar.subheader("Dataset Upload")

uploaded_file = st.sidebar.file_uploader(
    "Upload Online Retail.xlsx",
    type=["xlsx"]
)

default_path = os.path.join(
    "dataset",
    "Online Retail.xlsx"
)


# ---------------- LOAD DATASET ----------------

df = None

if uploaded_file is not None:

    try:
        file_bytes = uploaded_file.getvalue()

        with st.spinner("Reading Excel dataset. Please wait..."):
            df = load_excel(file_bytes)

        st.sidebar.success("Dataset loaded successfully!")

    except Exception as e:
        st.error(f"Dataset loading error: {e}")
        st.stop()

elif os.path.exists(default_path):

    try:
        with open(default_path, "rb") as f:
            file_bytes = f.read()

        with st.spinner("Loading local dataset..."):
            df = load_excel(file_bytes)

        st.sidebar.success("Local dataset loaded!")

    except Exception as e:
        st.error(f"Dataset loading error: {e}")
        st.stop()


# ---------------- MAIN HEADER ----------------

st.title("🛒 Supermarket Customer Segmentation")

st.caption(
    "Analyze customer purchasing patterns using "
    "K-Means and DBSCAN clustering."
)

st.divider()


if df is None:

    st.info(
        "Please upload Online Retail.xlsx from the sidebar "
        "or place it inside the dataset folder."
    )

    st.stop()


# ---------------- DATASET INFORMATION ----------------

col1, col2, col3 = st.columns(3)

col1.metric("Total Transactions", f"{len(df):,}")
col2.metric("Total Columns", len(df.columns))
col3.metric(
    "Dataset Size",
    "22.6 MB" if uploaded_file else "Local file"
)

with st.expander("Preview Original Dataset"):

    preview_df = df.head(10).copy()

    for col in preview_df.select_dtypes(include=["object"]).columns:
        preview_df[col] = preview_df[col].astype(str)

    st.dataframe(
        preview_df,
        use_container_width=True
    )


# ---------------- RUN ANALYSIS ----------------

st.divider()

st.subheader("Customer Segmentation")

st.write(
    "Run both clustering algorithms to analyze customer groups."
)

if st.button(
    "🚀 Run Customer Segmentation",
    type="primary",
    use_container_width=True
):

    try:

        with st.spinner(
            "Processing customer data and running clustering models..."
        ):

            kmeans_result, dbscan_result = run_clustering(df.copy())

            st.session_state["kmeans"] = kmeans_result
            st.session_state["dbscan"] = dbscan_result
            st.session_state["analysis_done"] = True

        st.success("Customer segmentation completed successfully!")

    except Exception as e:

        st.error(f"Analysis failed: {e}")
        st.exception(e)


# ---------------- CHECK RESULTS ----------------

if not st.session_state.get("analysis_done", False):

    st.info(
        "Click Run Customer Segmentation to generate clustering results."
    )

    st.stop()


kmeans_df = st.session_state["kmeans"]
dbscan_df = st.session_state["dbscan"]


# ---------------- DASHBOARD PAGE ----------------

if page == "Dashboard":

    st.header("📊 Analytics Overview")

    total_customers = len(kmeans_df)

    average_spend = kmeans_df["Total_Bill_Size"].mean()

    kmeans_clusters = kmeans_df["Cluster"].nunique()

    dbscan_clusters = dbscan_df.loc[
        dbscan_df["Cluster"] != -1, "Cluster"
    ].nunique()

    noise_count = (dbscan_df["Cluster"] == -1).sum()

    # Dashboard metric styling
    st.markdown("""
    <style>

    [data-testid="stMetric"] {
        background-color: #172554;
        border: 1px solid #3b82f6;
        padding: 22px;
        border-radius: 14px;
    }

    [data-testid="stMetricLabel"] {
        color: #bfdbfe !important;
        font-size: 15px !important;
        font-weight: 600 !important;
    }

    [data-testid="stMetricValue"] {
        color: #ffffff !important;
        font-size: 30px !important;
        font-weight: 700 !important;
    }

    </style>
    """, unsafe_allow_html=True)

    # Analytics Overview
    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Customers", f"{total_customers:,}")
    c2.metric("Average Spend", f"{average_spend:,.2f}")
    c3.metric("K-Means Clusters", f"{kmeans_clusters}")
    c4.metric("DBSCAN Clusters", f"{dbscan_clusters}")

    st.divider()

    # ---------------- K-MEANS OVERVIEW ----------------

    st.subheader("🔵 K-Means Overview")

    st.write(
        "Distribution of customers across K-Means clusters."
    )

    distribution = (
        kmeans_df["Cluster"]
        .value_counts()
        .sort_index()
        .rename_axis("Cluster")
        .reset_index(name="Customers")
    )

    distribution["Cluster"] = distribution["Cluster"].astype(str)

    fig = px.bar(
        distribution,
        x="Cluster",
        y="Customers",
        color="Cluster",
        text="Customers",
        title="K-Means Customer Distribution",
        color_discrete_sequence=[
            "#60a5fa",
            "#34d399",
            "#fbbf24",
            "#c084fc",
            "#fb7185"
        ],
        template="plotly_dark"
    )

    fig.update_traces(
        textposition="outside",
        textfont=dict(size=14, color="#ffffff")
    )

    fig.update_layout(
        plot_bgcolor="#111827",
        paper_bgcolor="#111827",
        font=dict(color="#ffffff", size=14),
        xaxis_title="Cluster",
        yaxis_title="Number of Customers",
        showlegend=False,
        yaxis=dict(gridcolor="#374151")
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ---------------- DBSCAN OVERVIEW ----------------

    st.subheader("🟠 DBSCAN Overview")

    st.write(
        "Distribution of customers identified by DBSCAN, "
        "including noise points."
    )

    dbscan_distribution = (
        dbscan_df["Cluster"]
        .value_counts()
        .sort_index()
        .rename_axis("Cluster")
        .reset_index(name="Customers")
    )

    dbscan_distribution["Cluster"] = (
        dbscan_distribution["Cluster"].astype(str)
    )

    dbscan_fig = px.bar(
        dbscan_distribution,
        x="Cluster",
        y="Customers",
        color="Cluster",
        text="Customers",
        title="DBSCAN Customer Distribution",
        color_discrete_sequence=[
            "#fb923c",
            "#38bdf8",
            "#4ade80",
            "#c084fc",
            "#f472b6",
            "#facc15"
        ],
        template="plotly_dark"
    )

    dbscan_fig.update_traces(
        textposition="outside",
        textfont=dict(size=14, color="#ffffff")
    )

    dbscan_fig.update_layout(
        plot_bgcolor="#111827",
        paper_bgcolor="#111827",
        font=dict(color="#ffffff", size=14),
        xaxis_title="Cluster (-1 represents noise)",
        yaxis_title="Number of Customers",
        showlegend=False,
        yaxis=dict(gridcolor="#374151")
    )

    st.plotly_chart(dbscan_fig, use_container_width=True)

    # DBSCAN additional metrics
    d1, d2 = st.columns(2)

    d1.metric("DBSCAN Clusters", f"{dbscan_clusters}")
    d2.metric("Noise Customers", f"{noise_count:,}")


# ---------------- K-MEANS PAGE ----------------

elif page == "K-Means Analysis":

    apply_cluster_style()

    st.header("🔵 K-Means Analysis")

    st.write(
        "Customer groups generated using K-Means clustering."
    )

    cluster_counts = (
        kmeans_df["Cluster"]
        .value_counts()
        .sort_index()
        .rename_axis("Cluster")
        .reset_index(name="Customers")
    )

    cluster_counts["Cluster"] = cluster_counts["Cluster"].astype(str)

    # Pie Chart
    fig = px.pie(
        cluster_counts,
        names="Cluster",
        values="Customers",
        title="K-Means Cluster Distribution",
        hole=0.4,
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Scatter Plot
    scatter = px.scatter(
        kmeans_df,
        x="Purchase_Interval_Days",
        y="Total_Bill_Size",
        color=kmeans_df["Cluster"].astype(str),
        hover_data=[
            "Most_Common_Location",
            "Top_Item"
        ],
        title="Customer Spending vs Purchase Interval",
        template="plotly_dark"
    )

    st.plotly_chart(scatter, use_container_width=True)

    # Cluster Summary
    st.subheader("Cluster Summary")

    for cluster in sorted(kmeans_df["Cluster"].unique()):

        group = kmeans_df[
            kmeans_df["Cluster"] == cluster
        ]

        with st.expander(f"Cluster {cluster}"):

            c1, c2 = st.columns(2)

            c1.metric(
                "Number of Customers",
                f"{len(group):,}"
            )

            c2.metric(
                "Average Spend",
                f"{group['Total_Bill_Size'].mean():,.2f}"
            )

            st.write("### Top Locations")

            locations = (
                group["Most_Common_Location"]
                .value_counts()
                .head(3)
                .rename_axis("Location")
                .reset_index(name="Customers")
            )

            st.dataframe(
                locations,
                use_container_width=True,
                hide_index=True
            )

            st.write("### Top Item Codes")

            items = (
                group["Top_Item"]
                .value_counts()
                .head(3)
                .rename_axis("Item Code")
                .reset_index(name="Customers")
            )

            st.dataframe(
                items,
                use_container_width=True,
                hide_index=True
            )


# ---------------- DBSCAN PAGE ----------------

elif page == "DBSCAN Analysis":

    apply_cluster_style()

    st.header("🟠 DBSCAN Analysis")

    st.write(
        "Density-based customer clustering and noise detection."
    )

    cluster_counts = (
        dbscan_df["Cluster"]
        .value_counts()
        .sort_index()
        .rename_axis("Cluster")
        .reset_index(name="Customers")
    )

    cluster_counts["Cluster"] = cluster_counts["Cluster"].astype(str)

    # DBSCAN Bar Chart
    fig = px.bar(
        cluster_counts,
        x="Cluster",
        y="Customers",
        color="Cluster",
        text="Customers",
        title="DBSCAN Cluster Distribution",
        template="plotly_dark"
    )

    fig.update_traces(
        textposition="outside",
        textfont=dict(color="white", size=14)
    )

    st.plotly_chart(fig, use_container_width=True)

    # Noise Information
    noise_count = (
        dbscan_df["Cluster"] == -1
    ).sum()

    st.metric(
        "Noise Customers",
        f"{noise_count:,}"
    )

    # Scatter Plot
    scatter = px.scatter(
        dbscan_df,
        x="Purchase_Interval_Days",
        y="Total_Bill_Size",
        color=dbscan_df["Cluster"].astype(str),
        hover_data=[
            "Most_Common_Location",
            "Top_Item"
        ],
        title="DBSCAN Customer Distribution",
        template="plotly_dark"
    )

    st.plotly_chart(scatter, use_container_width=True)

    # Cluster Summary
    st.subheader("Cluster Summary")

    for cluster in sorted(dbscan_df["Cluster"].unique()):

        # -1 represents noise
        if cluster == -1:
            continue

        group = dbscan_df[
            dbscan_df["Cluster"] == cluster
        ]

        with st.expander(f"Cluster {cluster}"):

            st.metric(
                "Number of Customers",
                f"{len(group):,}"
            )

            st.metric(
                "Average Total Bill",
                f"{group['Total_Bill_Size'].mean():,.2f}"
            )

            st.metric(
                "Average Purchase Interval",
                f"{group['Purchase_Interval_Days'].mean():,.2f} days"
            )


# ---------------- CUSTOMER DATA PAGE ----------------

elif page == "Customer Data":

    st.header("👥 Customer-Level Analysis")

    algorithm = st.selectbox(
        "Choose Algorithm",
        ["K-Means", "DBSCAN"]
    )

    if algorithm == "K-Means":
        result_df = kmeans_df
    else:
        result_df = dbscan_df

    st.dataframe(
        result_df,
        use_container_width=True
    )

    csv = result_df.to_csv(index=True).encode("utf-8")

    st.download_button(
        "⬇ Download Customer Data",
        data=csv,
        file_name=f"{algorithm.lower()}_results.csv",
        mime="text/csv"
    )
