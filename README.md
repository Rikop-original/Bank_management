# 🏦 Bank Management System

A simple, menu-driven Bank Management System built with Python. This project simulates core banking operations, allowing users to create accounts, manage funds, and view account details seamlessly.

## ✨ Features

* **Create New Account:** Register a new customer with an account number, name, account type (Savings/Current), and initial deposit.
* **Deposit Money:** Add funds to an existing account with real-time balance updates.
* **Withdraw Money:** Deduct funds securely with built-in checks for sufficient balance.
* **Balance Inquiry:** View current balance and account holder details.
* **Modify Account:** Update customer details such as name or account type.
* **Close Account:** Delete an existing account from the system.
* **All Account Holders List:** View a summary of all registered accounts (Admin view).

## 🛠️ Technologies Used

* **Language:** Python 3.x
* **Storage:** [Choose one: File Handling (CSV / JSON / TXT) / SQLite / MySQL / In-Memory Lists & Dictionaries]
* **Interface:** [Choose one: Command Line Interface (CLI) / Tkinter GUI / PyQt5 GUI]

## 🚀 Getting Started

### Prerequisites

Make sure you have Python installed on your system. You can check by running:
```bash
python --version
```

### Installation & Running the Project

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   ```
2. **Navigate to the project directory:**
   ```bash
   cd bank-management-system
   ```
3. **Install required dependencies (if any):**
   ```bash
   pip install -r requirements.txt
   ```
   *(Skip this step if you only used Python's built-in standard libraries)*

4. **Run the application:**
   ```bash
   python main.py
   ```
   *(Replace `main.py` with the actual name of your Python file)*

## 📸 Usage / Example Output

```text
====================================
   WELCOME TO BANK MANAGEMENT SYSTEM
====================================
1. Create New Account
2. Deposit Amount
3. Withdraw Amount
4. Balance Inquiry
5. Modify Account Details
6. Close an Account
7. View All Accounts
8. Exit

Enter your choice (1-8): 
```

## 🔮 Future Improvements

* Add PIN or password authentication for individual accounts.
* Generate downloadable transaction history / bank statements.
* Encrypt sensitive customer data.
* Upgrade to a web or desktop GUI interface.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page or submit a pull request.

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
