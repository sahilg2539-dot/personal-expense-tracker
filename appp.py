
import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# App Title
st.title("💰 Personal Expense Tracker")

st.subheader("Manage your daily expenses easily!")

st.write("Welcome to your personal finance dashboard.")



# Sidebar
st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Select an option",
    ["Dashboard", "Add Expense", "View Expenses"]
)

# Display selected page
if menu == "Dashboard":
    st.header("📊 Dashboard")
    st.write("Welcome to your expense dashboard!")

elif menu == "Add Expense":
    st.header("➕ Add New Expense")

elif menu == "View Expenses":
    st.header("📋 All Expenses")

