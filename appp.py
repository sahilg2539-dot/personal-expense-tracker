
import streamlit as st

if "expenses" not in st.session_state:
    st.session_state.expenses = []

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
    amount = st.number_input("Enter Amount", min_value=0.0)

    category = st.selectbox(
        "Select Category",
        ["Food", "Travel", "Shopping", "Bills", "Other"]
    )

    description = st.text_input("Enter Description")

    if st.button("Add Expense"):
        if st.button("Add Expense"):
    if amount > 0 and description:
        new_expense = {
            "amount": amount,
            "category": category,
            "description": description
        }

        st.session_state.expenses.append(new_expense)

        st.success("Expense Added Successfully!")

    else:
        st.error("Please enter valid details.")


elif menu == "View Expenses":
    st.header("📋 All Expenses")





