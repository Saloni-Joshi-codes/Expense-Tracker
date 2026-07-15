import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Expense Tracker", page_icon="💰")

st.sidebar.title("Expense Tracker")
st.sidebar.write("Internship Project")
st.sidebar.write("Developed using Python + Streamlit")

st.title("💰 Expense Tracker")
st.header("Add Expense")

date = st.date_input("Date")
category = st.selectbox(
    "Category",
    ["Food", "Travel", "Shopping", "Bills", "Entertainment", "Other"]
)
amount = st.number_input("Amount", min_value=0.0)
description = st.text_input("Description")

if st.button("Save Expense"):

    new_data = pd.DataFrame({
        "Date": [date],
        "Category": [category],
        "Amount": [amount],
        "Description": [description]
    })

    if os.path.exists("expenses.csv"):
        old_data = pd.read_csv("expenses.csv")
        data = pd.concat([old_data, new_data], ignore_index=True)
    else:
        data = new_data

    data.to_csv("expenses.csv", index=False)

    st.success("Expense Saved Successfully!")

st.subheader("Saved Expenses")

if os.path.exists("expenses.csv"):
    data = pd.read_csv("expenses.csv")
    st.dataframe(data)

st.subheader("💰 Total Expenses")

if os.path.exists("expenses.csv"):
    total = data["Amount"].sum()
    st.metric("Total Amount", f"₹ {total}")

import matplotlib.pyplot as plt

st.subheader("📊 Expense Distribution")

category_data = data.groupby("Category")["Amount"].sum()

fig, ax = plt.subplots()

ax.pie(
    category_data,
    labels=category_data.index,
    autopct="%1.1f%%"
)

st.pyplot(fig)

st.subheader("📊 Expense Bar Chart")

bar_data = data.groupby("Category")["Amount"].sum()

fig2, ax2 = plt.subplots()
ax2.bar(bar_data.index, bar_data.values)

ax2.set_xlabel("Category")
ax2.set_ylabel("Amount")
ax2.set_title("Expenses by Category")

st.pyplot(fig2)

st.subheader("📥 Export Data")

if st.button("Export to Excel"):
    data.to_excel("Expense_Report.xlsx", index=False)
    st.success("Expense_Report.xlsx created successfully!")

st.markdown("---")
st.markdown("### Developed by Saloni Joshi")
st.markdown("Python Internship Project - Expense Tracker")