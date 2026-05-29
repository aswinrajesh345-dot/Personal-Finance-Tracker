import sqlite3
import os

# --- Database Setup Functions ---
def connect_db():
    # Ensures the 'data' folder exists
    if not os.path.exists('data'):
        os.makedirs('data')
    return sqlite3.connect('data/finance.db')

def init_db():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            description TEXT,
            amount REAL,
            category TEXT
        )
    ''')
    conn.commit()
    conn.close()

# --- Transaction Functions ---
def add_transaction(date, desc, amount, cat):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO transactions (date, description, amount, category) VALUES (?, ?, ?, ?)", 
                   (date, desc, amount, cat))
    conn.commit()
    conn.close()
    print("\n[SUCCESS] Transaction added successfully!")

def view_transactions():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM transactions")
    rows = cursor.fetchall()
    print("\n--- Your Transactions ---")
    if not rows:
        print("No transactions found.")
    else:
        for row in rows:
            print(f"ID: {row[0]} | Date: {row[1]} | Desc: {row[2]} | Amount: {row[3]} | Cat: {row[4]}")
    conn.close()

def get_balance():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(amount) FROM transactions")
    result = cursor.fetchone()[0]
    conn.close()
    return result if result else 0.0

# --- Interactive Menu ---
def main_menu():
    while True:
        print("\n--- Personal Finance Tracker ---")
        print("1. Add Transaction")
        print("2. View Transactions")
        print("3. Check Total Balance")
        print("4. Exit")
        choice = input("Select an option: ")
        
        if choice == '1':
            date = input("Enter date (YYYY-MM-DD): ")
            desc = input("Enter description: ")
            amount = float(input("Enter amount: "))
            cat = input("Enter category: ")
            add_transaction(date, desc, amount, cat)
        elif choice == '2':
            view_transactions()
        elif choice == '3':
            print(f"\n[INFO] Total Balance: ${get_balance():.2f}")
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    init_db()
    main_menu()