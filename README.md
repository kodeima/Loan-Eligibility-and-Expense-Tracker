# Loan-Eligibility-and-Expense-Tracker

A command line personal finance portal written in Python. This aplication features a secure user login gateway, dynamic expense tracker that flags overspending, and an automated loan eligibility evaluator.

---

## Features

* **Secure Onboarding Flow:** Age validation barrier followed by functional account registeration and login system.
* **Data Persistence:** User credentials are saved to and loaded from a local JSON file database.
* **Dynamic Budget Allocation:** Automatically calculates a custom monthly budget based on a 50% rule of the user's income.
* **Expense Tracker:** Allows users to log individual expenses, view full monthly statements, and recieve warnings if they exceed their budget.
* **Loan Eligibility Checker:** Reuses logged session income and evaluates user-inputed credit scores.

---

## Requirements and Dependencies

This project relies entirely on Python's standard built-in libraries
Built-in modules used: `os`, `sys`, `json`

---

## Data Files and Initialization

The program manages user accounts using a local JSON database

* **File Name:** `users.json`
* **Initialization:** You do not need to create this file manually.

---

## How to run the program

1. Clone the repository
2. Navigate into the projct directory
3. Execute the Python script
