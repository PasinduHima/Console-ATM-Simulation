#!/usr/bin/env python3

"""
Account: 12345, PIN: 1234, Balance: $1,000.00
Account: 67890, PIN: 5678, Balance: $2,500.00
"""

import sys
from auth import Authentication
from transactions import TransactionManager
from utils import clear_screen, print_header, get_user_choice


def main():
    print_header("Welcome to ATM System")

    auth = Authentication()
    transaction_mgr = TransactionManager()

    while True:
        try:
            print("\n" + "="*50)
            print("LOGIN")
            print("="*50)

            account_number = input("Enter Account Number: ").strip()
            pin = input("Enter PIN (4 digits): ").strip()

            if not account_number or not pin:
                print("Error: Account number and PIN cannot be empty!")
                continue

            if not pin.isdigit() or len(pin) != 4:
                print("Error: PIN must be exactly 4 digits!")
                continue

            if auth.login(account_number, pin):
                print(f"\nWelcome, Account: {account_number}")
                show_main_menu(account_number, transaction_mgr)
                break
            else:
                print("Login failed. Please try again.")

        except KeyboardInterrupt:
            print("\n\nExiting ATM system...")
            sys.exit(0)
        except Exception as e:
            print(f"An error occurred: {e}")
            print("Please try again.")


def show_main_menu(account_number, transaction_mgr):
    while True:
        try:
            clear_screen()
            print_header("ATM Main Menu")
            print(f"Account: {account_number}")
            print("\n" + "="*50)
            print("1. View Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Change PIN")
            print("5. Mini Statement")
            print("6. Exit")
            print("="*50)

            choice = get_user_choice("Enter your choice (1-6): ", 1, 6)

            if choice == 1:
                balance = transaction_mgr.get_balance(account_number)
                print(f"\nCurrent Balance: ${balance:.2f}")
                input("\nPress Enter to continue...")

            elif choice == 2:
                handle_deposit(account_number, transaction_mgr)

            elif choice == 3:
                handle_withdrawal(account_number, transaction_mgr)

            elif choice == 4:
                handle_pin_change(account_number, transaction_mgr)

            elif choice == 5:
                show_mini_statement(account_number, transaction_mgr)

            elif choice == 6:
                print("\nThank you for using our ATM system!")
                print("Goodbye!")
                sys.exit(0)

        except KeyboardInterrupt:
            print("\n\nExiting ATM system...")
            sys.exit(0)
        except Exception as e:
            print(f"An error occurred: {e}")
            input("Press Enter to continue...")


def handle_deposit(account_number, transaction_mgr):
    print("\n" + "="*50)
    print("DEPOSIT MONEY")
    print("="*50)

    try:
        amount = float(input("Enter amount to deposit: $"))
        if amount <= 0:
            print("Error: Amount must be positive!")
        else:
            new_balance = transaction_mgr.deposit(account_number, amount)
            print(f"Deposit successful!")
            print(f"New balance: ${new_balance:.2f}")
    except ValueError:
        print("Error: Please enter a valid number!")
    except Exception as e:
        print(f"Error during deposit: {e}")

    input("\nPress Enter to continue...")


def handle_withdrawal(account_number, transaction_mgr):
    print("\n" + "="*50)
    print("WITHDRAW MONEY")
    print("="*50)

    try:
        amount = float(input("Enter amount to withdraw: $"))
        if amount <= 0:
            print("Error: Amount must be positive!")
        else:
            new_balance = transaction_mgr.withdraw(account_number, amount)
            if new_balance is not None:
                print(f"Withdrawal successful!")
                print(f"New balance: ${new_balance:.2f}")
            else:
                print("Error: Insufficient funds!")
    except ValueError:
        print("Error: Please enter a valid number!")
    except Exception as e:
        print(f"Error during withdrawal: {e}")

    input("\nPress Enter to continue...")


def handle_pin_change(account_number, transaction_mgr):
    print("\n" + "="*50)
    print("CHANGE PIN")
    print("="*50)

    try:
        current_pin = input("Enter current PIN: ").strip()
        new_pin = input("Enter new PIN (4 digits): ").strip()
        confirm_pin = input("Confirm new PIN: ").strip()

        if not new_pin.isdigit() or len(new_pin) != 4:
            print("Error: New PIN must be exactly 4 digits!")
        elif new_pin != confirm_pin:
            print("Error: PINs do not match!")
        else:
            transaction_mgr.record_pin_change(account_number)
            print("PIN change recorded successfully!")

    except Exception as e:
        print(f"Error during PIN change: {e}")

    input("\nPress Enter to continue...")


def show_mini_statement(account_number, transaction_mgr):
    print("\n" + "="*50)
    print("MINI STATEMENT")
    print("="*50)

    transactions = transaction_mgr.get_mini_statement(account_number)

    if not transactions:
        print("No transactions found.")
    else:
        print(f"{'Date':<20} {'Type':<12} {'Amount':<12} {'Balance':<12}")
        print("-" * 60)
        for trans in transactions:
            print(
                f"{trans['date']:<20} {trans['type']:<12} ${trans['amount']:<11.2f} ${trans['balance']:<11.2f}")

    input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
