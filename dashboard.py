import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
st.set_page_config(page_title="Customer Lifetime Value Dashboard", layout="wide")

st.title("Customer Lifetime Value Prediction Dashboard")
# Load data
data = pd.read_csv("customer_clv.csv")
data["CustomerID"] = data["CustomerID"].astype(int)

# Sidebar
st.sidebar.header("Dashboard Filters")
min_clv = st.sidebar.slider(
    "Minimum CLV",
    int(data["CLV"].min()),
    int(data["CLV"].max()),
    int(data["CLV"].min())
)

filtered = data[data["CLV"] >= min_clv]
# KPI Metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", len(filtered))
col2.metric("Average CLV", round(filtered["CLV"].mean(),2))
col3.metric("Max CLV", round(filtered["CLV"].max(),2))
col4.metric("Predicted Purchases", round(filtered["predicted_purchases"].sum(),0))

st.divider()
# CLV Distribution
st.subheader("CLV Distribution")

fig, ax = plt.subplots()
sns.histplot(filtered["CLV"], bins=50, kde=True, ax=ax)
ax.set_title("Customer Lifetime Value Distribution")

st.pyplot(fig)

st.divider()

# Top Customers
st.subheader("Top 20 High Value Customers")

top_customers = filtered.sort_values("CLV", ascending=False).head(20)

st.dataframe(top_customers)

st.divider()

# Scatter Plot
st.subheader("Customer Behavior")

fig2, ax2 = plt.subplots()

sns.scatterplot(
    data=filtered,
    x="frequency",
    y="monetary_value",
    size="CLV",
    hue="CLV",
    palette="viridis",
    ax=ax2
)

ax2.set_title("Customer Purchase Behaviour")

st.pyplot(fig2)

st.divider()

# Customer Search
st.subheader("Customer Explorer")

customer_id = st.text_input("Enter Customer ID")

if customer_id:
    customer_id = int(customer_id)
    result = data[data["CustomerID"] == customer_id]

    if len(result) > 0:
        st.write(result)
    else:
        st.warning("Customer not found")