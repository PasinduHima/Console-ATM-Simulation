# ATM System - Python Project

A modular Python application that simulates an Automated Teller Machine (ATM) system with comprehensive banking features.

## 🏦 Project Description

This ATM system is built using a modular design approach, splitting functionality across multiple Python files for better maintainability and code organization. The system provides a realistic ATM experience with secure authentication, transaction management, and comprehensive error handling.

## ✨ Features

### 🔐 Authentication & Security
- **Secure Login System**: Account number and 4-digit PIN authentication
- **Account Lockout**: Automatic account locking after 3 failed PIN attempts
- **24-Hour Lockout**: Locked accounts automatically unlock after 24 hours
- **Input Validation**: Comprehensive validation for all user inputs

### 💰 Banking Operations
- **Balance Inquiry**: View current account balance
- **Deposit Money**: Add funds to account (positive values only)
- **Withdraw Money**: Remove funds (cannot exceed available balance)
- **PIN Change**: Secure PIN modification with confirmation
- **Mini Statement**: View last 5 transactions with detailed information

### 📊 Transaction Management
- **Transaction History**: Automatic recording of all banking activities
- **Transaction Types**: Deposit, Withdrawal, and PIN Change tracking
- **Balance Tracking**: Real-time balance updates after each transaction
- **Data Persistence**: All data stored in JSON files for persistence

### 🛡️ Error Handling & Validation
- **Input Validation**: Numbers only, correct PIN format, positive amounts
- **Exception Handling**: Comprehensive try-except blocks throughout
- **User Feedback**: Clear error messages and success confirmations
- **Graceful Exit**: Proper handling of keyboard interrupts

## 🏗️ Project Structure

```
New ATM/
├── main.py              # Main entry point and user interface
├── auth.py              # Authentication and security management
├── transactions.py      # Financial transactions and balance management
├── utils.py             # Utility functions and input validation
├── accounts.json        # Account data storage (auto-generated)
├── transactions.json    # Transaction history storage (auto-generated)
├── lockout.json         # Account lockout data (auto-generated)
└── README.md            # Project documentation
```

## 🚀 How to Run

### Prerequisites
- Python 3.6 or higher
- No additional packages required (uses only standard library)

### Running the Application
1. **Navigate to the project directory:**
   ```bash
   cd "New ATM"
   ```

2. **Run the main program:**
   ```bash
   python main.py
   ```

3. **Follow the on-screen prompts to use the ATM system**

## 🔑 Default Test Accounts

The system comes with two pre-configured test accounts:

| Account Number | PIN  | Initial Balance |
|----------------|------|-----------------|
| 12345         | 1234 | $1,000.00      |
| 67890         | 5678 | $2,500.00      |

## 📱 Usage Examples

### Successful Login
```
============================================================
                    Welcome to ATM System
============================================================

==================================================
LOGIN
==================================================
Enter Account Number: 12345
Enter PIN (4 digits): 1234
Login successful!

Welcome, Account: 12345
```

### Invalid PIN Attempts
```
Enter Account Number: 12345
Enter PIN (4 digits): 9999
Invalid PIN!
Remaining attempts: 2

Enter Account Number: 12345
Enter PIN (4 digits): 8888
Invalid PIN!
Remaining attempts: 1

Enter Account Number: 12345
Enter PIN (4 digits): 7777
Invalid PIN!
Account 12345 has been locked due to multiple failed attempts.
Please try again after 24 hours or contact customer service.
```

### Mini Statement
```
==================================================
MINI STATEMENT
==================================================
Date                 Type         Amount        Balance
------------------------------------------------------------
2024-01-15 14:30:25 Deposit      $100.00      $1100.00
2024-01-15 14:25:10 Withdrawal   $50.00       $1000.00
2024-01-15 14:20:15 PIN Change   $0.00        $1050.00
```

## 🏛️ Architecture Design

### Top-Down Design Approach
1. **Main Module** (`main.py`): Orchestrates the entire system flow
2. **Authentication Module** (`auth.py`): Handles security and user verification
3. **Transaction Module** (`transactions.py`): Manages financial operations
4. **Utilities Module** (`utils.py`): Provides helper functions and validation

### Data Flow
```
User Input → Validation → Authentication → Transaction Processing → Data Storage → User Feedback
```

### Security Features
- **PIN Validation**: 4-digit numeric format enforcement
- **Account Lockout**: Prevents brute force attacks
- **Input Sanitization**: All user inputs are validated and sanitized
- **Error Handling**: Comprehensive exception handling prevents crashes

## 🛠️ Technical Implementation

### Code Quality
- **PEP 8 Compliance**: Follows Python style guidelines
- **Modular Design**: Clean separation of concerns
- **Documentation**: Comprehensive docstrings and comments
- **Error Handling**: Robust exception handling throughout

### Data Storage
- **JSON Format**: Human-readable data storage
- **File-based**: No database required, simple file I/O
- **Automatic Creation**: Data files created on first run
- **Data Persistence**: All changes saved automatically

### Cross-Platform Compatibility
- **Windows Support**: Uses `cls` command for screen clearing
- **Unix/Linux/MacOS**: Uses `clear` command for screen clearing
- **Fallback Handling**: Graceful degradation for unsupported systems

## 🔧 Customization

### Adding New Features
1. **New Transaction Types**: Modify `transactions.py` to add new transaction types
2. **Additional Validation**: Extend `utils.py` with new validation functions
3. **Enhanced Security**: Modify `auth.py` for additional security measures
4. **UI Improvements**: Update `main.py` for better user experience

### Configuration Options
- **Max PIN Attempts**: Modify `max_attempts` in `auth.py`
- **Lockout Duration**: Change the 24-hour lockout period in `auth.py`
- **Transaction History**: Adjust `max_transactions` in `transactions.py`
- **Default Accounts**: Modify initial accounts in `auth.py`

## 🧪 Testing

### Manual Testing Scenarios
1. **Valid Login**: Test with correct credentials
2. **Invalid PIN**: Test PIN validation and lockout
3. **Transactions**: Test deposit, withdrawal, and balance inquiry
4. **Error Handling**: Test with invalid inputs and edge cases
5. **Data Persistence**: Verify data is saved between sessions

### Test Data
- Use the provided test accounts for initial testing
- Create additional accounts by modifying the `accounts.json` file
- Test transaction limits and edge cases

## 📋 Requirements Met

✅ **Login System**: 4-digit PIN with 3-attempt lockout  
✅ **ATM Menu**: All 6 required options implemented  
✅ **Transaction History**: Last 5 transactions with full details  
✅ **Validation & Error Handling**: Comprehensive input validation  
✅ **Modular Design**: Split into multiple Python files  
✅ **PEP 8 Compliance**: Follows Python style guidelines  
✅ **Documentation**: Clear comments and docstrings  
✅ **README.md**: Complete project documentation  
✅ **Production Ready**: Runnable with `python main.py`  

## 🤝 Contributing

This project is designed as a learning exercise and demonstration of modular Python programming. Feel free to:

- **Fork the repository** for your own learning
- **Submit issues** for bugs or improvements
- **Create pull requests** for enhancements
- **Use as a template** for similar projects

## 📄 License

This project is open source and available under the MIT License.

## 🎯 Learning Objectives

This project demonstrates:
- **Modular Programming**: Breaking complex systems into manageable modules
- **Object-Oriented Design**: Using classes for data and behavior encapsulation
- **File I/O Operations**: Reading and writing JSON data files
- **Error Handling**: Comprehensive exception handling and user feedback
- **Input Validation**: Ensuring data integrity and security
- **User Interface Design**: Creating intuitive command-line interfaces

---

**Happy Banking! 🏦💳**
