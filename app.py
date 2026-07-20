import streamlit as st
import pandas as pd

# Set up the page
st.set_page_config(page_title="Hastha Business Admin", layout="wide")

st.title("📦 Hastha Business Command Center")
st.sidebar.title("Admin Navigation")

# Navigation
menu = ["Dashboard", "Inventory Tracking", "Customer & Orders", "Financial/Expenses"]
choice = st.sidebar.selectbox("Select Function", menu)

# --- INVENTORY TRACKING ---
if choice == "Inventory Tracking":
    st.subheader("Manage Handloom Inventory")
    col1, col2 = st.columns(2)
    with col1:
        item = st.text_input("Saree/Product Name")
        qty = st.number_input("Quantity", min_value=0)
    with col2:
        price = st.number_input("Unit Price")
        st.button("Add to Inventory")

# --- CUSTOMER & ORDERS ---
elif choice == "Customer & Orders":
    st.subheader("Customer Order Database")
    customer = st.text_input("Customer Name")
    order_details = st.text_area("Order Details")
    status = st.selectbox("Order Status", ["Pending", "Shipped", "Delivered"])
    if st.button("Save Order"):
        st.success(f"Order for {customer} saved successfully!")

# --- FINANCIALS ---
elif choice == "Financial/Expenses":
    st.subheader("Financial & Expense Tracker")
    expense_item = st.text_input("Description (e.g., Raw Material)")
    amount = st.number_input("Amount (INR)", min_value=0.0)
    if st.button("Log Expense"):
        st.write(f"Expense of ₹{amount} recorded.")

# --- DASHBOARD SUMMARY ---
elif choice == "Dashboard":
    st.subheader("Overview")
    st.info("Welcome back, Admin. Use the sidebar to manage your business functions.")
