import streamlit as st
from bank import Bank

st.title("🏦 Bank Management System")

menu = [
    "Create Account",
    "Deposit Money",
    "Withdraw Money",
    "Check Balance",
    "Delete Account",
    "Update Details"
]

choice = st.sidebar.selectbox("Select an option", menu)

if choice == "Create Account":
    with st.form("create"):
        name = st.text_input("Name")
        age = st.number_input("Age", min_value=0)
        email = st.text_input("Email")
        phone = st.text_input("Phone")
        address = st.text_area("Address")
        pin = st.number_input("Set 4-digit PIN", min_value=1000, max_value=9999)
        submitted = st.form_submit_button("Create Account")

        if submitted:
            ok, res = Bank.create_account(name, age, email, phone, address, pin)
            if ok:
                st.success("Account created successfully!")
                st.json(res)
            else:
                st.error(res)

elif choice == "Deposit Money":
    acc = st.text_input("Account Number")
    pin = st.number_input("PIN", min_value=1000, max_value=9999)
    amount = st.number_input("Amount", min_value=0.0)
    if st.button("Deposit"):
        ok, res = Bank.deposit(acc, pin, amount)
        st.success(res) if ok else st.error(res)

elif choice == "Withdraw Money":
    acc = st.text_input("Account Number")
    pin = st.number_input("PIN", min_value=1000, max_value=9999)
    amount = st.number_input("Amount", min_value=0.0)
    if st.button("Withdraw"):
        ok, res = Bank.withdraw(acc, pin, amount)
        st.success(res) if ok else st.error(res)

elif choice == "Check Balance":
    acc = st.text_input("Account Number")
    pin = st.number_input("PIN", min_value=1000, max_value=9999)
    if st.button("Check"):
        ok, res = Bank.check_balance(acc, pin)
        st.info(f"Balance: {res}") if ok else st.error(res)

elif choice == "Delete Account":
    acc = st.text_input("Account Number")
    pin = st.number_input("PIN", min_value=1000, max_value=9999)
    if st.button("Delete"):
        ok, res = Bank.delete_account(acc, pin)
        st.success(res) if ok else st.error(res)

elif choice == "Update Details":
    acc = st.text_input("Account Number")
    pin = st.number_input("PIN", min_value=1000, max_value=9999)
    field = st.selectbox("Field to update", ["name", "age", "email", "phone", "address"])
    value = st.text_input("New Value")
    if st.button("Update"):
        ok, res = Bank.update_details(acc, pin, field, value)
        st.success(res) if ok else st.error(res)
