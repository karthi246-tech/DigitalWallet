
from datetime import datetime, timedelta


class DigitalWallet:

    def __init__(self, daily_limit=50000, large_transaction_limit=20000):
        self.accounts = {}
        self.daily_limit = daily_limit
        self.large_transaction_limit = large_transaction_limit

    
    def create_account(self, account_id, name, pin):
        if account_id in self.accounts:
            raise ValueError("Duplicate account")

        if len(str(pin)) != 4:
            raise ValueError("PIN must contain 4 digits")

        self.accounts[account_id] = {
            "name": name,
            "pin": str(pin),
            "balance": 0,
            "transactions": [],
            "failed_pins": 0,
            "daily_total": 0,
            "used_transaction_ids": set()
        }

        return "Account created successfully"

   

    def verify_pin(self, account_id, pin):
        account = self.accounts[account_id]

        if account["pin"] == str(pin):
            account["failed_pins"] = 0
            return True

        account["failed_pins"] += 1

        if account["failed_pins"] >= 3:
            return False

        return False

    

    def validate_amount(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

    

    def check_fraud(self, account, amount):

        suspicious_reasons = []

        now = datetime.now()

       
        recent_transactions = [
            t for t in account["transactions"]
            if now - t["time"] <= timedelta(minutes=10)
        ]

        if len(recent_transactions) >= 5:
            suspicious_reasons.append(
                "More than 5 transactions in 10 minutes"
            )

        
        if amount > self.large_transaction_limit:
            suspicious_reasons.append(
                "Large transaction"
            )

       
        if account["failed_pins"] >= 3:
            suspicious_reasons.append(
                "Multiple failed PIN attempts"
            )

        
        if amount > account["balance"] * 0.8 and account["balance"] > 0:
            suspicious_reasons.append(
                "Unusual transaction amount"
            )

        return suspicious_reasons

    
    def process_transaction(
        self,
        account_id,
        amount,
        transaction_type,
        pin,
        transaction_id
    ):

        if account_id not in self.accounts:
            raise ValueError("Account not found")

        account = self.accounts[account_id]

        
        if transaction_id in account["used_transaction_ids"]:
            raise ValueError("Duplicate transaction")

        self.validate_amount(amount)

        
        if not self.verify_pin(account_id, pin):
            raise ValueError("Invalid PIN")

        
        if account["daily_total"] + amount > self.daily_limit:
            raise ValueError("Daily transaction limit exceeded")

        
        if transaction_type in ["withdraw", "transfer"]:

            if amount > account["balance"]:
                raise ValueError("Insufficient balance")

        
        fraud_reasons = self.check_fraud(account, amount)

        status = "SUSPICIOUS" if fraud_reasons else "SUCCESS"

      
        if transaction_type == "deposit":
            account["balance"] += amount

        elif transaction_type == "withdraw":
            account["balance"] -= amount

        elif transaction_type == "transfer":
            account["balance"] -= amount

        else:
            raise ValueError("Invalid transaction type")

        transaction = {
            "id": transaction_id,
            "type": transaction_type,
            "amount": amount,
            "time": datetime.now(),
            "status": status,
            "fraud_reasons": fraud_reasons
        }

        account["transactions"].append(transaction)
        account["used_transaction_ids"].add(transaction_id)

        account["daily_total"] += amount

        return transaction

    

    def deposit(self, account_id, amount, pin, transaction_id):

        return self.process_transaction(
            account_id,
            amount,
            "deposit",
            pin,
            transaction_id
        )

    

    def withdraw(self, account_id, amount, pin, transaction_id):

        return self.process_transaction(
            account_id,
            amount,
            "withdraw",
            pin,
            transaction_id
        )

    

    def transfer(
        self,
        sender_id,
        receiver_id,
        amount,
        pin,
        transaction_id
    ):

        if receiver_id not in self.accounts:
            raise ValueError("Receiver account not found")

        transaction = self.process_transaction(
            sender_id,
            amount,
            "transfer",
            pin,
            transaction_id
        )

        self.accounts[receiver_id]["balance"] += amount

        return transaction

    

    def get_balance(self, account_id):

        if account_id not in self.accounts:
            raise ValueError("Account not found")

        return self.accounts[account_id]["balance"]

    

    def get_transaction_history(self, account_id):

        if account_id not in self.accounts:
            raise ValueError("Account not found")

        return self.accounts[account_id]["transactions"]

   

    def reset_daily_limit(self, account_id):

        self.accounts[account_id]["daily_total"] = 0