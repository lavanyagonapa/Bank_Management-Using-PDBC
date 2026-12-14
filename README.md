# 🏦 Bank Management System Using Python and MySQL

## 📌 Project Overview

The **Bank Management System** is a Python-based application developed using Object-Oriented Programming (OOP) concepts and MySQL database connectivity (PDBC).

This application helps manage bank accounts and perform basic banking operations such as account creation, deposits, withdrawals, fund transfers, and account management.

## ✨ Features

- **Create Account:** Create a new bank account with customer details and an initial deposit.
- **Deposit Money:** Add money to an existing bank account.
- **Withdraw Money:** Withdraw money with balance validation.
- **Fund Transfer:** Transfer money between two bank accounts.
- **Check Balance:** Check the available balance of an account.
- **Search Account:** Search for an account using its account number.
- **View All Accounts:** Display all registered bank accounts.
- **Update Account:** Update customer name, phone number, and address.
- **Delete Account:** Delete an account if the balance is zero.

## 🛠️ Technologies Used

- Python
- MySQL
- MySQL Connector
- SQL
- Object-Oriented Programming (OOP)

## 🗄️ Database Design

The project uses two MySQL tables:

### 1. Accounts
Stores customer and bank account details.

- Account Number
- Username
- Phone Number
- Address
- Balance
- Account Creation Date

### 2. Transactions
Maintains the transaction records.

- Transaction ID
- Account Number
- Transaction Type
- Amount
- Description
- Transaction Date

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/lavanyagonapa/Bank_Management-Using-PDBC.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Bank_Management-Using-PDBC
```

### Step 3: Install Required Package

```bash
pip install mysql-connector-python
```

### Step 4: Create MySQL Database

Open MySQL and execute:

```sql
CREATE DATABASE bank;
```

Create the required `accounts` and `transactions` tables before running the application.

### Step 5: Configure Database Connection

Update the database connection details in the Python code with your local MySQL username, password, host, and database name.

**Note:** Do not upload passwords or sensitive credentials to GitHub.

### Step 6: Run the Application

```bash
python main.py
```

## 📚 Concepts Covered

- Classes and Objects
- Constructors
- Instance Variables
- Encapsulation
- MySQL Database Connectivity (PDBC)
- SQL CRUD Operations
- Parameterized SQL Queries
- Exception Handling
- Commit and Rollback
- Database Transactions

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Connecting Python applications with MySQL databases.
- Implementing OOP concepts in real-world applications.
- Performing database operations using SQL queries.
- Handling exceptions and database errors.
- Managing financial transactions using commit and rollback.

## 👩‍💻 Developed By

**Lavanya Gonapa**

GitHub: [lavanyagonapa](https://github.com/lavanyagonapa)
