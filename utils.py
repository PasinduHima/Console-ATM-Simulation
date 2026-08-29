#!/usr/bin/env python3

import os
import sys


def clear_screen():
    try:
        if os.name == 'nt':
            os.system('cls')
        else:
            os.system('clear')
    except:
        print("\n" * 50)


def print_header(title):
    print("=" * 60)
    print(f"{title:^60}")
    print("=" * 60)


def print_separator():
    print("-" * 60)


def get_user_choice(prompt, min_value, max_value):
    while True:
        try:
            choice = input(prompt).strip()
            
            if choice.lower() in ['exit', 'quit', 'q']:
                print("Exiting...")
                sys.exit(0)
            
            choice = int(choice)
            
            if min_value <= choice <= max_value:
                return choice
            else:
                print(f"Please enter a number between {min_value} and {max_value}")
                
        except ValueError:
            print("Please enter a valid number!")
        except KeyboardInterrupt:
            print("\nExiting...")
            sys.exit(0)


def get_positive_float(prompt):
    while True:
        try:
            value = input(prompt).strip()
            
            if value.lower() in ['exit', 'quit', 'q']:
                print("Exiting...")
                sys.exit(0)
            
            value = float(value)
            
            if value > 0:
                return value
            else:
                print("Please enter a positive number!")
                
        except ValueError:
            print("Please enter a valid number!")
        except KeyboardInterrupt:
            print("\nExiting...")
            sys.exit(0)


def get_pin_input(prompt):
    while True:
        try:
            pin = input(prompt).strip()
            
            if pin.lower() in ['exit', 'quit', 'q']:
                print("Exiting...")
                sys.exit(0)
            
            if pin.isdigit() and len(pin) == 4:
                return pin
            else:
                print("PIN must be exactly 4 digits!")
                
        except KeyboardInterrupt:
            print("\nExiting...")
            sys.exit(0)


def format_currency(amount):
    try:
        return f"${amount:.2f}"
    except:
        return f"${amount}"


def validate_account_number(account_number):
    if not account_number:
        return False, "Account number cannot be empty"
    
    if not account_number.isdigit():
        return False, "Account number must contain only digits"
    
    if len(account_number) < 5:
        return False, "Account number must be at least 5 digits"
    
    return True, "Valid account number"


def confirm_action(prompt="Are you sure? (y/n): "):
    while True:
        try:
            response = input(prompt).strip().lower()
            
            if response in ['y', 'yes']:
                return True
            elif response in ['n', 'no']:
                return False
            else:
                print("Please enter 'y' or 'n'")
                
        except KeyboardInterrupt:
            print("\nExiting...")
            sys.exit(0)


def print_error(message):
    print(f"\n❌ ERROR: {message}")


def print_success(message):
    print(f"\n✅ SUCCESS: {message}")


def print_info(message):
    print(f"\nℹ️  INFO: {message}")


def print_warning(message):
    print(f"\n⚠️  WARNING: {message}")


def pause_for_user():
    try:
        input("\nPress Enter to continue...")
    except KeyboardInterrupt:
        print("\nExiting...")
        sys.exit(0)


def is_valid_amount(amount_str):
    try:
        amount = float(amount_str)
        return amount > 0
    except ValueError:
        return False


def format_transaction_date(date_str):
    try:
        return date_str
    except:
        return date_str
