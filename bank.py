import json
import random
import string
from pathlib import Path

class Bank:
    database = "data.json"

    @staticmethod
    def _read_data():
        if Path(Bank.database).exists():
            with open(Bank.database, "r") as fs:
                return json.load(fs)
        return []

    @staticmethod
    def _write_data(data):
        with open(Bank.database, "w") as fs:
            json.dump(data, fs, indent=4)

    @staticmethod
    def create_account(name, age, email, phone, address, pin):
        data = Bank._read_data()

        if age < 18:
            return False, "You must be at least 18 years old to create an account."
        if pin < 1000 or pin > 9999:
            return False, "PIN must be a 4-digit number."

        account = {
            "name": name,
            "age": age,
            "email": email,
            "phone": phone,
            "address": address,
            "pin": pin,
            "account_number": "".join(random.choices(string.digits, k=10)),
            "balance": 0.0,
        }
        data.append(account)
        Bank._write_data(data)
        return True, account

    @staticmethod
    def find_account(accno, pin=None):
        data = Bank._read_data()
        for acc in data:
            if acc["account_number"] == accno and (pin is None or acc["pin"] == pin):
                return acc
        return None

    @staticmethod
    def deposit(accno, pin, amount):
        data = Bank._read_data()
        for acc in data:
            if acc["account_number"] == accno and acc["pin"] == pin:
                if amount <= 0:
                    return False, "Deposit amount must be positive."
                acc["balance"] += amount
                Bank._write_data(data)
                return True, f"Deposited {amount}. Balance: {acc['balance']}"
        return False, "Invalid account number or PIN."

    @staticmethod
    def withdraw(accno, pin, amount):
        data = Bank._read_data()
        for acc in data:
            if acc["account_number"] == accno and acc["pin"] == pin:
                if amount <= 0:
                    return False, "Withdrawal must be positive."
                if amount > acc["balance"]:
                    return False, "Insufficient balance."
                acc["balance"] -= amount
                Bank._write_data(data)
                return True, f"Withdrew {amount}. Balance: {acc['balance']}"
        return False, "Invalid account number or PIN."

    @staticmethod
    def check_balance(accno, pin):
        acc = Bank.find_account(accno, pin)
        if acc:
            return True, acc["balance"]
        return False, "Invalid account number or PIN."

    @staticmethod
    def delete_account(accno, pin):
        data = Bank._read_data()
        for i, acc in enumerate(data):
            if acc["account_number"] == accno and acc["pin"] == pin:
                del data[i]
                Bank._write_data(data)
                return True, "Account deleted."
        return False, "Invalid account number or PIN."

    @staticmethod
    def update_details(accno, pin, field, value):
        data = Bank._read_data()
        for acc in data:
            if acc["account_number"] == accno and acc["pin"] == pin:
                acc[field] = value
                Bank._write_data(data)
                return True, "Details updated."
        return False, "Invalid account number or PIN."
