import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from database import *
from datetime import date

st.set_page_config(page_title="Smart Expense Tracker", page_icon="💰", layout="wide")

st.title("💰 Smart Expense Tracker")

# Sidebar - Add Expense
st.sidebar.header("➕ Add New Expense")

with st.sidebar:
    exp_date = st.date_input("Date", value=date.today())
    category = st.selectbox("Category", ["Food", "Transport", "Shopping", "Bills", "Entertainment", "Health", "Education", "Other"])
    description = st.text_input("Description")
    amount = st.number_input("Amount (₹)", min_value=0.0, step=1.0)

    if st.button("Add Expense"):
        if amount > 0:
            add_expense(str(exp_date), category, description, amount)
            st.success("✅ Expense Added!")
        else:
            st.error("Amount 0 కంటే ఎక్కువ ఉండాలి!")

# Main Area
col1, col2 = st.columns(2)

# All Expenses Table
st.subheader("📋 All Expenses")
data = get_all_expenses()

if data:
    df = pd.DataFrame(data, columns=["ID", "Date", "Category", "Description", "Amount (₹)"])
    st.dataframe(df, use_container_width=True)

    # Delete Expense
    st.subheader("🗑️ Delete Expense")
    del_id = st.number_input("Enter ID to Delete", min_value=1, step=1)
    if st.button("Delete"):
        delete_expense(del_id)
        st.warning("🗑️ Deleted!")
        st.rerun()

    # Charts
    st.subheader("📊 Spending Analysis")

    col1, col2 = st.columns(2)

    with col1:
        cat_data = get_expenses_by_category()
        if cat_data:
            cat_df = pd.DataFrame(cat_data, columns=["Category", "Amount"])
            fig1, ax1 = plt.subplots()
            ax1.pie(cat_df["Amount"], labels=cat_df["Category"], autopct="%1.1f%%", startangle=90)
            ax1.set_title("Category-wise Spending")
            st.pyplot(fig1)

    with col2:
        month_data = get_monthly_expenses()
        if month_data:
            month_df = pd.DataFrame(month_data, columns=["Month", "Amount"])
            fig2, ax2 = plt.subplots()
            ax2.bar(month_df["Month"], month_df["Amount"], color="steelblue")
            ax2.set_title("Monthly Spending")
            ax2.set_xlabel("Month")
            ax2.set_ylabel("Amount (₹)")
            plt.xticks(rotation=45)
            st.pyplot(fig2)

    total = sum([row[4] for row in data])
    st.metric("💸 Total Spent", f"₹ {total:,.2f}")

    # Export CSV
    st.subheader("📥 Export Data")
    csv = df.to_csv(index=False)
    st.download_button("Download CSV", csv, "expenses.csv", "text/csv")

else:
    st.info("No expenses yet! Add some from the sidebar 👈")