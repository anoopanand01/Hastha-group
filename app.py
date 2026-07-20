import streamlit as st
import gspread
from oauth2client.service_account import ServiceAccountCredentials

# --- GOOGLE SHEETS SETUP ---
def get_sheet(sheet_name):
    scope = ["https://spreadsheets.google.com/feeds", 'https://www.googleapis.com/auth/spreadsheets']
    # 'gcp_service_account' is the name you will use in Streamlit Secrets
    creds = ServiceAccountCredentials.from_json_keyfile_dict(st.secrets["gcp_service_account"], scope)
    client = gspread.authorize(creds)
    return client.open("Hastha_Data").worksheet(sheet_name)

# --- APP LAYOUT ---
st.set_page_config(page_title="Hastha Business Admin", layout="wide")
st.title("📦 Hastha Business Command Center")
menu = ["Dashboard", "Inventory Tracking", "Customer & Orders", "Financial/Expenses"]
choice = st.sidebar.selectbox("Select Function", menu)

# --- INVENTORY ---
if choice == "Inventory Tracking":
    st.subheader("Manage Inventory")
    item = st.text_input("Product Name")
    qty = st.number_input("Quantity", min_value=0)
    price = st.number_input("Unit Price")
    if st.button("Add to Inventory"):
        sheet = get_sheet("Inventory")
        sheet.append_row([item, qty, price])
        st.success("Added to Inventory!")

# --- ORDERS ---
elif choice == "Customer & Orders":
    st.subheader("Customer Order Database")
    customer = st.text_input("Customer Name")
    details = st.text_area("Order Details")
    status = st.selectbox("Status", ["Pending", "Shipped", "Delivered"])
    if st.button("Save Order"):
        sheet = get_sheet("Orders")
        sheet.append_row([customer, details, status])
        st.success("Order Saved!")

# --- FINANCIALS ---
elif choice == "Financial/Expenses":
    st.subheader("Financial Tracker")
    desc = st.text_input("Description")
    amount = st.number_input("Amount (INR)", min_value=0.0)
    if st.button("Log Expense"):
        sheet = get_sheet("Financials")
        sheet.append_row([desc, amount])
        st.success("Expense Logged!")

elif choice == "Dashboard":
    st.info("Welcome back, Admin.")
