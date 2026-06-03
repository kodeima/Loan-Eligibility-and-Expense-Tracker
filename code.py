import sys
import json
import os

db_file = 'users.json'

def load_users():
    """Load users from the JSON file."""
    if not os.path.exists(db_file):
        return {}
    # FIX: Changed " shreds" to "r" and json.lload to json.load
    with open(db_file, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}
        
def save_users(users):
    """Save users to the JSON file."""
    with open(db_file, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=4)

# Age validation and login flow
def main_dashboard():
    user_db = load_users()

    print('--- Welcome to the Finance Portal ---')

    # Age validation
    try:
        age = int(input('Please enter your age: '))
    except ValueError:
        print('Invalid input. Please enter a valid age.')
        return
    
    if age < 18:
        print('Sorry, you must be at least 18.')
        return
    
    # login / user registration
    logged_in_user = None

    while not logged_in_user:
        print('\n1. Login')
        print('2. Register')
        print('3. Exit')
        choice = input('Please select an option: ')

        if choice == '1':
            print('\n--- Login ---')
            username = input('Username: ')
            password = input('Password: ')

            # Check if the username and password matches
            if username in user_db and user_db[username] == password:
                print(f'\nWelcome back, {username}!')
                logged_in_user = username
            else:
                print('Invalid username or password. Please try again.')

        elif choice == '2':
            print('\n--- Register ---')
            new_username = input('Create a username: ').strip()

            if new_username in user_db:
                print('Username already exists. Please try another one.')
                continue
            if not new_username:
                print('Username cannot be empty. Please try again.')
                continue

            new_password = input('Create a password: ')

            # Save new user to database
            user_db[new_username] = new_password
            save_users(user_db)

            print(f'\nRegistration successful! You can now log in as {new_username}.')

        elif choice == '3':
            print('Goodbye!')
            sys.exit()
        else:
            print('Invalid option.')

    # Main dashboard after login
    if logged_in_user:
        print(f'\n--- Main Dashboard ---')
        print(f'Welcome, {logged_in_user}!')

        print('\nTo set up your dashboard, let\'s calculate your monthly budget.')
        while True:
            try:
                user_income = float(input('Please enter your monthly income: $'))
                if user_income <= 0:
                    print('Income must be greater than 0. Please try again.')
                    continue
                break
            except ValueError:
                print('Invalid input. Please enter a numeric value for income.')

        # monthly budget and expenses tracking
        monthly_budget = user_income * 0.5
        expenses = []

        # Main loop

        while True:
            print('\n' + '-' * 30)
            print('1. View Monthly Budget Summary')
            print('2. Add/ View Expense')
            print('3. Loan Eligibility Checker')
            print('4. Logout')

            choice = input('Please select an option: ')

            if choice == '1':
                print('\n--- Monthly Budget Summary ---')
                print(f'Your monthly income is: ${user_income:.2f}')
                print(f'\nCalculated budget is: ${monthly_budget:.2f}')

                total_expenses = sum(expenses)
                print(f'Total expenses this month: ${total_expenses:.2f}')
                print(f'Remaining budget: ${monthly_budget - total_expenses:.2f}')

            elif choice == '2':
                print('\n--- Add/ View Expenses ---')
                action = input('Would you like to add an expense? (A) or view expenses (V) or go back (B): ').strip().upper()

                if action == 'A':
                    try:
                        amount = float(input('Enter expense amount: $'))
                        expenses.append(amount)
                        print(f'Expense of ${amount:.2f} added successfully.')

                        if sum(expenses) > monthly_budget:
                            print('Warning: You have exceeded your monthly budget!')
                    except ValueError:
                        print('Invalid amount. Please enter a numeric value.')

                elif action == 'V':
                    if not expenses:
                        print('No expenses recorded yet.')
                    else:
                        print('Your expenses this month: ')
                        for idx, expense in enumerate(expenses, start=1):
                            print(f'{idx}. ${expense:.2f}')

                elif action == 'B':
                    continue
                else:
                    print('Invalid option. Please try again.')

            elif choice == '3':
                print('\n--- Loan Eligibility Checker ---')
                print(f'Using your logged monthly income: ${user_income:.2f}')

                try:
                    credit_score = int(input('Enter your credit score (300-850): '))

                    if user_income >= 3000 and credit_score >= 650:
                        print('Congratulations! You are eligible for a loan.')
                    else:
                        print('Loan denied. You do not meet the eligibility criteria.')
                except ValueError:
                    print('Invalid input. Please enter numeric values for income and credit score.')

            elif choice == '4':
                print('Logging out...')
                break

if __name__ == "__main__":
    main_dashboard()
