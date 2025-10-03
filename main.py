# Bank Management System
import json
import random
import string
from pathlib import Path


class Bank:
    database = "data.json"
    data = []

    try:
        if Path(database).exists():
            with open(database, "r") as fs:
                data = json.load(fs.read())
        else:
            print("Database file not found. Creating a new one.")

    except Exception as e:
        print(f"Error reading database: {e}")

    @staticmethod
    def create_account():
        info = {
            "name": input("Enter your name: "),
            "age": int(input("Enter your age: ")),
            "email": input("Enter your email: "),
            "phone": input("Enter your phone number: "),
            "address": input("Enter your address: "),
            "pin": int(input("Set a 4-digit PIN: ")),
            "account_number": "".join(random.choices(string.digits, k=10)),
            "balance": 0.0,
        }
        if info["age"] < 18:
            print("You must be at least 18 years old to create an account.")
            return
        elif info["pin"] < 1000 or info["pin"] > 9999:
            print("PIN must be a 4-digit number.")
            return
        else:
            print("Account created successfully!")
            print(f"Your account number is: {info['account_number']}")
            print("Please keep it safe.")

            if Path(Bank.database).exists():
                with open(Bank.database, "r") as fs:
                    Bank.data = json.load(fs)
            else:
                Bank.data = []

            Bank.data.append(info)
            try:
                with open(Bank.database, "w") as fs:
                    fs.write(json.dumps(Bank.data, indent=4))
            except Exception as e:
                print(f"Error writing to database: {e}")

    @staticmethod
    def deposit_money():
        accno = input("Enter your account number: ")
        pin = int(input("Enter your PIN: "))
        with open(Bank.database, "r") as fs:
            Bank.data = json.load(fs)

        for item in Bank.data:
            if item["account_number"] == accno and item["pin"] == pin:
                amount = float(input("Enter amount to deposit: "))
                if amount <= 0:
                    print("Deposit amount must be positive.")
                    return
                item["balance"] += amount
                print(f"Deposited {amount}. New balance is {item['balance']}.")
                try:
                    with open(Bank.database, "w") as fs:
                        fs.write(json.dumps(Bank.data, indent=4))
                except Exception as e:
                    print(f"Error writing to database: {e}")
                return
            else:
                print("Invalid account number or PIN.")
                return

    @staticmethod
    def withdraw_money():
        accno = input("Enter your account number: ")
        pin = int(input("Enter your PIN: "))

        with open(Bank.database, "r") as fs:
            Bank.data = json.load(fs)

        for item in Bank.data:
            if item["account_number"] == accno and item["pin"] == pin:
                amount = float(input("Enter amount to withdraw: "))
                if amount <= 0:
                    print("Withdrawal amount must be positive.")
                    return
                if amount > item["balance"]:
                    print("Insufficient balance.")
                    return
                item["balance"] -= amount
                print(f"Withdrew {amount}. New balance is {item['balance']}.")
                try:
                    with open(Bank.database, "w") as fs:
                        fs.write(json.dumps(Bank.data, indent=4))
                except Exception as e:
                    print(f"Error writing to database: {e}")
                return
            else:
                print("Invalid account number or PIN.")
                return

    @staticmethod
    def check_balance():
        accno = input("Enter your account number: ")
        pin = int(input("Enter your PIN: "))
        with open(Bank.database, "r") as fs:
            Bank.data = json.load(fs)

        for item in Bank.data:
            if item["account_number"] == accno and item["pin"] == pin:
                print(f"Your current balance is: {item['balance']}")
                return
            else:
                print("Invalid account number or PIN.")
                return

    @staticmethod
    def detail_account():
        name = input("Enter your name: ")
        accno = input("Enter your account number: ")
        pin = int(input("Enter your PIN: "))
        with open(Bank.database, "r") as fs:
            Bank.data = json.load(fs)
        for item in Bank.data:
            if (
                item["name"] == name
                and item["account_number"] == accno
                and item["pin"] == pin
            ):
                print("Account Details:")
                print(f"Name: {item['name']}")
                print(f"Age: {item['age']}")
                print(f"Email: {item['email']}")
                print(f"Phone: {item['phone']}")
                print(f"Address: {item['address']}")
                print(f"Account Number: {item['account_number']}")
                print(f"Balance: {item['balance']}")
                return

    @staticmethod
    def delete_account():
        accno = input("Enter your account number: ")
        pin = int(input("Enter your PIN: "))
        with open(Bank.database, "r") as fs:
            Bank.data = json.load(fs)
        for i, item in enumerate(Bank.data):
            if item["account_number"] == accno and item["pin"] == pin:
                confirm = input(
                    "Are you sure you want to delete your account? (yes/no): "
                )
                if confirm.lower() == "yes":
                    del Bank.data[i]
                    try:
                        with open(Bank.database, "w") as fs:
                            fs.write(json.dumps(Bank.data, indent=4))
                            print("Account deleted successfully.")
                    except Exception as e:
                        print(f"Error writing to database: {e}")
                else:
                    print("Account deletion cancelled.")

    @staticmethod
    def update_details():
        accno = input("Enter your account number: ")
        pin = int(input("Enter your PIN: "))
        with open(Bank.database, "r") as fs:
            Bank.data = json.load(fs)
        for item in Bank.data:
            if item["account_number"] == accno and item["pin"] == pin:
                print("Update Details Menu:")
                print("1. Update Name")
                print("2. Update Age")
                print("3. Update Email")
                print("4. Update Phone")
                print("5. Update Address")
                choice = int(input("Enter your choice: "))
                if choice == 1:
                    item["name"] = input("Enter new name: ")
                elif choice == 2:
                    item["age"] = int(input("Enter new age: "))
                elif choice == 3:
                    item["email"] = input("Enter new email: ")
                elif choice == 4:
                    item["phone"] = input("Enter new phone number: ")
                elif choice == 5:
                    item["address"] = input("Enter new address: ")
                else:
                    print("Invalid choice.")
                    return

                try:
                    with open(Bank.database, "w") as fs:
                        fs.write(json.dumps(Bank.data, indent=4))
                    print("Details updated successfully.")
                except Exception as e:
                    print(f"Error writing to database: {e}")
                return
            else:
                print("Invalid account number or PIN.")
                return

    @staticmethod
    def exit():
        print("Exiting... Thank you!")
        quit()

print("Bank Management System")
print("Press 1. for Create Account")
print("Press 2. for Deposit Money")
print("Press 3. for Withdraw Money")
print("Press 4. for Check Balance")
print("Press 5. for Detail Account")
print("Press 6. for Delete Account")
print("Press 7. for Update details of Account")
print("Press 8. for Exit")

response = int(input("Enter your response: "))

if response == 1:
    Bank.create_account()
elif response == 2:
    Bank.deposit_money()
elif response == 3:
    Bank.withdraw_money()
elif response == 4:
    Bank.check_balance()
elif response == 5:
    Bank.detail_account()
elif response == 6:
    Bank.delete_account()
elif response == 7:
    Bank.update_details()
elif response == 8:
    print("Exiting... Thank you!")
else:
    print("Invalid response. Please try again.")
