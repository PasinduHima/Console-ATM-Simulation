#!/usr/bin/env python3

import json
import os
from datetime import datetime


class TransactionManager:
    
    def __init__(self):
        self.accounts_file = "accounts.json"
        self.transactions_file = "transactions.json"
        self.max_transactions = 5
        self.initialize_transactions()
    
    def initialize_transactions(self):
        if not os.path.exists(self.transactions_file):
            empty_transactions = {}
            self.save_transactions(empty_transactions)
    
    def load_transactions(self):
        try:
            with open(self.transactions_file, 'r') as file:
                return json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            return {}
    
    def save_transactions(self, transactions):
        try:
            with open(self.transactions_file, 'w') as file:
                json.dump(transactions, file, indent=2)
        except Exception as e:
            print(f"Error saving transactions: {e}")
    
    def load_accounts(self):
        try:
            with open(self.accounts_file, 'r') as file:
                return json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            return {}
    
    def save_accounts(self, accounts):
        try:
            with open(self.accounts_file, 'w') as file:
                json.dump(accounts, file, indent=2)
        except Exception as e:
            print(f"Error saving accounts: {e}")
    
    def record_transaction(self, account_number, transaction_type, amount, balance):
        try:
            transactions = self.load_transactions()
            
            if account_number not in transactions:
                transactions[account_number] = []
            
            new_transaction = {
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "type": transaction_type,
                "amount": amount,
                "balance": balance
            }
            
            transactions[account_number].insert(0, new_transaction)
            
            if len(transactions[account_number]) > self.max_transactions:
                transactions[account_number] = transactions[account_number][:self.max_transactions]
            
            self.save_transactions(transactions)
            
        except Exception as e:
            print(f"Error recording transaction: {e}")
    
    def get_balance(self, account_number):
        try:
            accounts = self.load_accounts()
            if account_number in accounts:
                return accounts[account_number]["balance"]
            return 0.0
        except Exception as e:
            print(f"Error getting balance: {e}")
            return 0.0
    
    def update_balance(self, account_number, new_balance):
        try:
            accounts = self.load_accounts()
            if account_number in accounts:
                accounts[account_number]["balance"] = new_balance
                self.save_accounts(accounts)
                return True
            return False
        except Exception as e:
            print(f"Error updating balance: {e}")
            return False
    
    def deposit(self, account_number, amount):
        try:
            if amount <= 0:
                print("Error: Deposit amount must be positive!")
                return None
            
            current_balance = self.get_balance(account_number)
            new_balance = current_balance + amount
            
            if self.update_balance(account_number, new_balance):
                self.record_transaction(account_number, "Deposit", amount, new_balance)
                return new_balance
            else:
                print("Error: Failed to update balance!")
                return None
                
        except Exception as e:
            print(f"Error during deposit: {e}")
            return None
    
    def withdraw(self, account_number, amount):
        try:
            if amount <= 0:
                print("Error: Withdrawal amount must be positive!")
                return None
            
            current_balance = self.get_balance(account_number)
            
            if amount > current_balance:
                print("Error: Insufficient funds!")
                return None
            
            new_balance = current_balance - amount
            
            if self.update_balance(account_number, new_balance):
                self.record_transaction(account_number, "Withdrawal", amount, new_balance)
                return new_balance
            else:
                print("Error: Failed to update balance!")
                return None
                
        except Exception as e:
            print(f"Error during withdrawal: {e}")
            return None
    
    def record_pin_change(self, account_number):
        try:
            current_balance = self.get_balance(account_number)
            self.record_transaction(account_number, "PIN Change", 0.0, current_balance)
        except Exception as e:
            print(f"Error recording PIN change: {e}")
    
    def get_mini_statement(self, account_number):
        try:
            transactions = self.load_transactions()
            
            if account_number in transactions:
                return transactions[account_number]
            else:
                return []
                
        except Exception as e:
            print(f"Error getting mini statement: {e}")
            return []
    
    def get_transaction_summary(self, account_number):
        try:
            transactions = self.load_transactions()
            
            if account_number not in transactions:
                return {
                    "total_transactions": 0,
                    "last_transaction": None,
                    "total_deposits": 0,
                    "total_withdrawals": 0
                }
            
            account_transactions = transactions[account_number]
            
            summary = {
                "total_transactions": len(account_transactions),
                "last_transaction": account_transactions[0] if account_transactions else None,
                "total_deposits": 0,
                "total_withdrawals": 0
            }
            
            for trans in account_transactions:
                if trans["type"] == "Deposit":
                    summary["total_deposits"] += trans["amount"]
                elif trans["type"] == "Withdrawal":
                    summary["total_withdrawals"] += trans["amount"]
            
            return summary
            
        except Exception as e:
            print(f"Error getting transaction summary: {e}")
            return {
                "total_transactions": 0,
                "last_transaction": None,
                "total_deposits": 0,
                "total_withdrawals": 0
            }
