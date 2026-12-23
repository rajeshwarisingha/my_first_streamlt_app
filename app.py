
import streamlit as st
import pandas as pd
from datetime import date
from pathlib import Path

# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="SpendWise",
    page_icon="💰",
    layout="wide"
)

FILE = Path("transactions.csv")

# -------------------------------
# LOAD DATA
# -------------------------------

def load_data():
    if FILE.exists():
        return pd.read_csv(FILE)

    return pd.DataFrame(columns=[
        "Date", "Type", "Category",
        "Description", "Amount"
    ])


df = load_data()

# -------------------------------
# SAVE DATA
# -------------------------------

def save_data(data):
    data.to_csv(FILE, index=False)


# -------------------------------
# APP TITLE
# -------------------------------

st.title("💰 SpendWise")
st.subheader("Your Personal Finance Tracker")
st.write("Manage your income, expenses and monthly budget.")

st.divider()

# -------------------------------
# SIDEBAR
# -------------------------------

st.sidebar.title("SpendWise Menu")

page = st.sidebar.radio(
    "Navigate",
    ["Dashboard", "Add Transaction", "Transaction History"]
)

budget = st.sidebar.number_input(
    "Set Monthly Budget (৳)",
    min_value=0.0,
    value=10000.0,
    step=500.0
)

# -------------------------------
# DASHBOARD
# -------------------------------

if page == "Dashboard":

    st.header("📊 Financial Overview")

    if not df.empty:

        df["Amount"] = pd.to_numeric(df["Amount"])
        df["Date"] = pd.to_datetime(df["Date"])

        # Current month transactions
        current_month = pd.Timestamp.today().strftime("%Y-%m")

        monthly_df = df[
            df["Date"].dt.strftime("%Y-%m") == current_month
        ]

        income = monthly_df[
            monthly_df["Type"] == "Income"
        ]["Amount"].sum()

        expenses = monthly_df[
            monthly_df["Type"] == "Expense"
        ]["Amount"].sum()

        balance = income - expenses

        # Dashboard cards
        col1, col2, col3 = st.columns(3)

        col1.metric("Monthly Income", f"৳{income:,.2f}")
        col2.metric("Monthly Expenses", f"৳{expenses:,.2f}")
        col3.metric("Remaining Balance", f"৳{balance:,.2f}")

        st.divider()

        # Budget progress
        st.subheader("Monthly Budget")

        if budget > 0:
            progress = min(expenses / budget, 1.0)

            st.progress(progress)

            st.write(f"Budget: ৳{budget:,.2f}")
            st.write(f"Spent: ৳{expenses:,.2f}")
            st.write(f"Remaining Budget: ৳{budget-expenses:,.2f}")

            if expenses > budget:
                st.warning("You have exceeded your monthly budget!")
            else:
                st.success("You are within your monthly budget!")

        else:
            st.info("Set a budget from the sidebar.")

        st.divider()

        # Expense category chart
        st.subheader("Expense Breakdown")

        expense_data = monthly_df[
            monthly_df["Type"] == "Expense"
        ]

        if not expense_data.empty:

            category_data = expense_data.groupby(
                "Category"
            )["Amount"].sum()

            st.bar_chart(category_data)

            st.subheader("Category Details")
            st.dataframe(
                category_data.reset_index(),
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No expenses recorded this month.")

    else:
        st.info("No transactions yet. Add your first transaction!")

# -------------------------------
# ADD TRANSACTION
# -------------------------------

elif page == "Add Transaction":

    st.header("➕ Add a Transaction")

    with st.form("transaction_form"):

        transaction_type = st.selectbox(
            "Transaction Type",
            ["Expense", "Income"]
        )

        transaction_date = st.date_input(
            "Date",
            value=date.today()
        )

        if transaction_type == "Expense":

            category = st.selectbox(
                "Category",
                [
                    "Food",
                    "Shopping",
                    "Transport",
                    "Education",
                    "Entertainment",
                    "Bills",
                    "Health",
                    "Other"
                ]
            )

        else:

            category = st.selectbox(
                "Income Category",
                [
                    "Salary",
                    "Allowance",
                    "Scholarship",
                    "Freelance",
                    "Other"
                ]
            )

        description = st.text_input(
            "Description",
            placeholder="What was this transaction for?"
        )

        amount = st.number_input(
            "Amount (৳)",
            min_value=0.0,
            step=10.0
        )

        submit = st.form_submit_button(
            "Save Transaction"
        )

        if submit:

            if amount > 0:

                new_transaction = pd.DataFrame([{
                    "Date": str(transaction_date),
                    "Type": transaction_type,
                    "Category": category,
                    "Description": description,
                    "Amount": amount
                }])

                df = pd.concat(
                    [df, new_transaction],
                    ignore_index=True
                )

                save_data(df)

                st.success("Transaction saved successfully!")

            else:
                st.error("Please enter an amount greater than zero.")

# -------------------------------
# TRANSACTION HISTORY
# -------------------------------

elif page == "Transaction History":

    st.header("📜 Transaction History")

    if not df.empty:

        display_df = df.copy()

        display_df["Amount"] = pd.to_numeric(
            display_df["Amount"]
        )

        st.dataframe(
            display_df.sort_values(
                "Date",
                ascending=False
            ),
            use_container_width=True,
            hide_index=True
        )

        # Download CSV
        csv = display_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="⬇️ Download Transaction Report",
            data=csv,
            file_name="spendwise_report.csv",
            mime="text/csv"
        )

    else:
        st.info("No transaction history available.")

# -------------------------------
# FOOTER
# -------------------------------

st.divider()

st.caption(
    "SpendWise © 2026 | Manage your money wisely 💚"
)
