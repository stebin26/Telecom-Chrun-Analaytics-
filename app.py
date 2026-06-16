import streamlit as st
import pandas as pd
import plotly.express as px


# Page Config

st.set_page_config(
    page_title="Telecom Churn Analytics",
    layout="wide"
)


# Load Data

df = pd.read_csv(
    "data/processed/telecom_cleaned.csv"
)


# Dashboard Title

st.title("Telecom Customer Churn Analytics Dashboard")


# Sidebar Filters

st.sidebar.header("Dashboard Filters")


# Contract Filter
contract_filter = st.sidebar.multiselect(
    "Contract Type",
    options=df["Contract"].unique(),
    default=df["Contract"].unique()
)


# Internet Service Filter
internet_filter = st.sidebar.multiselect(
    "Internet Service",
    options=df["InternetService"].unique(),
    default=df["InternetService"].unique()
)


# Gender Filter
gender_filter = st.sidebar.multiselect(
    "Gender",
    options=df["gender"].unique(),
    default=df["gender"].unique()
)


# Tenure Slider
tenure_filter = st.sidebar.slider(
    "Customer Tenure",
    int(df["tenure"].min()),
    int(df["tenure"].max()),
    (
        int(df["tenure"].min()),
        int(df["tenure"].max())
    )
)


# Apply Filters

filtered_df = df[
    (df["Contract"].isin(contract_filter)) &
    (df["InternetService"].isin(internet_filter)) &
    (df["gender"].isin(gender_filter)) &
    (df["tenure"] >= tenure_filter[0]) &
    (df["tenure"] <= tenure_filter[1])
]


# KPI Cards

total_customers = len(filtered_df)

churn_customers = (
    filtered_df["Churn"] == 1
).sum()

churn_rate = (
    churn_customers / total_customers
) * 100

avg_monthly = filtered_df[
    "MonthlyCharges"
].mean()


col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Customers",
    total_customers
)

col2.metric(
    "Churn Customers",
    churn_customers
)

col3.metric(
    "Churn Rate",
    f"{churn_rate:.2f}%"
)

col4.metric(
    "Average Monthly Charges",
    f"${avg_monthly:.2f}"
)


# Row 1 Charts

col5, col6 = st.columns(2)


# Bar Chart
with col5:

    st.subheader("Churn Rate by Contract Type")

    contract_chart_data = filtered_df.groupby(
        "Contract"
    )["Churn"].mean().reset_index()

    contract_chart = px.bar(
        contract_chart_data,

        x="Contract",
        y="Churn",

        color="Contract",

        title="Contract Type vs Churn Rate"
    )

    st.plotly_chart(
        contract_chart,
        use_container_width=True
    )


# Pie Chart
with col6:

    st.subheader("Customer Churn Distribution")

    pie_chart = px.pie(
        filtered_df,

        names="Churn",

        title="Churn Distribution"
    )

    st.plotly_chart(
        pie_chart,
        use_container_width=True
    )


# Row 2 Charts

col7, col8 = st.columns(2)


# Tenure Analysis
with col7:

    st.subheader("Average Monthly Charges by Tenure")

    tenure_chart_data = filtered_df.groupby(
        "tenure"
    )["MonthlyCharges"].mean().reset_index()

    line_chart = px.line(
        tenure_chart_data,

        x="tenure",
        y="MonthlyCharges",

        title="Tenure vs Average Monthly Charges"
    )

    st.plotly_chart(
        line_chart,
        use_container_width=True
    )


# Internet Service Analysis
with col8:

    st.subheader("Churn by Internet Service")

    internet_chart_data = filtered_df.groupby(
        "InternetService"
    )["Churn"].mean().reset_index()

    internet_chart = px.pie(
        internet_chart_data,

        names="InternetService",
        values="Churn",

        hole=0.5,

        title="Internet Service vs Churn Rate"
    )

    internet_chart.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    st.plotly_chart(
        internet_chart,
        use_container_width=True
    )

# Customer Demographics

st.subheader("Customer Demographics")


demographic_chart = px.histogram(
    filtered_df,

    x="gender",

    color="Churn",

    barmode="group",

    title="Gender vs Churn"
)

st.plotly_chart(
    demographic_chart,
    use_container_width=True
)


# Dataset Preview

st.subheader("Filtered Dataset Preview")

st.dataframe(
    filtered_df.head(20)
)