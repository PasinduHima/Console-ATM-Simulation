#!/usr/bin/env python3


import json
import os
from datetime import datetime


class Authentication:
    
    def __init__(self):
        self.accounts_file = "accounts.json"
        self.lockout_file = "lockout.json"
        self.max_attempts = 3
        self.initialize_accounts()
        self.load_lockout_data()
    
    def initialize_accounts(self):
        if not os.path.exists(self.accounts_file):
            default_accounts = {
                "12345": {
                    "pin": "1234",
                    "balance": 1000.00,
                    "locked": False
                },
                "67890": {
                    "pin": "5678",
                    "balance": 2500.00,
                    "locked": False
                }
            }
            self.save_accounts(default_accounts)
    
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
    
    def load_lockout_data(self):
        try:
            with open(self.lockout_file, 'r') as file:
                self.lockout_data = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            self.lockout_data = {}
    
    def save_lockout_data(self):
        try:
            with open(self.lockout_file, 'w') as file:
                json.dump(self.lockout_data, file, indent=2)
        except Exception as e:
            print(f"Error saving lockout data: {e}")
    
    def is_account_locked(self, account_number):
        if account_number in self.lockout_data:
            lockout_info = self.lockout_data[account_number]
            if lockout_info["locked"]:
                lockout_time = datetime.fromisoformat(lockout_info["lockout_time"])
                current_time = datetime.now()
                time_diff = current_time - lockout_time
                
                if time_diff.total_seconds() < 86400:
                    return True
                else:
                    self.unlock_account(account_number)
                    return False
        return False
    
    def lock_account(self, account_number):
        self.lockout_data[account_number] = {
            "locked": True,
            "lockout_time": datetime.now().isoformat(),
            "failed_attempts": 0
        }
        self.save_lockout_data()
    
    def unlock_account(self, account_number):
        if account_number in self.lockout_data:
            del self.lockout_data[account_number]
            self.save_lockout_data()
    
    def record_failed_attempt(self, account_number):
        if account_number not in self.lockout_data:
            self.lockout_data[account_number] = {
                "locked": False,
                "lockout_time": None,
                "failed_attempts": 0
            }
        
        self.lockout_data[account_number]["failed_attempts"] += 1
        
        if self.lockout_data[account_number]["failed_attempts"] >= self.max_attempts:
            self.lock_account(account_number)
            return True
        
        self.save_lockout_data()
        return False
    
    def reset_failed_attempts(self, account_number):
        if account_number in self.lockout_data:
            self.lockout_data[account_number]["failed_attempts"] = 0
            self.save_lockout_data()
    
    def login(self, account_number, pin):
        try:
            if self.is_account_locked(account_number):
                print(f"Account {account_number} is locked due to multiple failed attempts.")
                print("Please try again after 24 hours or contact customer service.")
                return False
            
            accounts = self.load_accounts()
            
            if account_number not in accounts:
                print("Invalid account number!")
                return False
            
            account = accounts[account_number]
            
            if account.get("locked", False):
                print(f"Account {account_number} is locked. Please contact customer service.")
                return False
            
            if account["pin"] == pin:
                self.reset_failed_attempts(account_number)
                print("Login successful!")
                return True
            else:
                print("Invalid PIN!")
                is_locked = self.record_failed_attempt(account_number)
                
                if is_locked:
                    print(f"Account {account_number} has been locked due to multiple failed attempts.")
                    print("Please try again after 24 hours or contact customer service.")
                else:
                    remaining_attempts = self.max_attempts - self.lockout_data[account_number]["failed_attempts"]
                    print(f"Remaining attempts: {remaining_attempts}")
                
                return False
                
        except Exception as e:
            print(f"Error during login: {e}")
            return False
    
    def change_pin(self, account_number, current_pin, new_pin):
        try:
            accounts = self.load_accounts()
            
            if account_number not in accounts:
                return False, "Account not found"
            
            account = accounts[account_number]
            
            if account["pin"] != current_pin:
                return False, "Current PIN is incorrect"
            
            if not new_pin.isdigit() or len(new_pin) != 4:
                return False, "New PIN must be exactly 4 digits"
            
            account["pin"] = new_pin
            self.save_accounts(accounts)
            
            return True, "PIN changed successfully"
            
        except Exception as e:
            return False, f"Error changing PIN: {e}"
    
    def get_account_info(self, account_number):
        try:
            accounts = self.load_accounts()
            if account_number in accounts:
                return accounts[account_number]
            return None
        except Exception as e:
            print(f"Error getting account info: {e}")
            return None
