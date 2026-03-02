# Importing Libraries 
import serial 
import time 

# def getfingerprintId(): 
#     arduino = serial.Serial(port='COM5', baudrate=9600, timeout=.1)
#     def write_read(x=1): 
#         # arduino.write(bytes(x, 'utf-8')) 
#         time.sleep(0.05) 
#         data = arduino.readline().decode() 
#         return data 
#     while True: 
#         # num = input("Enter a number: ") # Taking input from user 
#         value = write_read() 
#         # print(value) # printing the value
#         if 'Found ID' in value:
#             return value
        
        
def runArduinoCode(endCondition,verbose=False): 
    arduino = serial.Serial(port='COM5', baudrate=9600, timeout=.1)
    def write_read(): 
        time.sleep(0.05) 
        data = arduino.readline().decode() 
        return data 
    while True: 
        value = write_read()
        if value :
            print(value,end='') # printing the value
        # if 'Stored!' in value:
        if endCondition in value:
            return value

import sqlite3
from datetime import datetime
import os

# Connect to the database (or create it if it doesn't exist)
conn = sqlite3.connect('demo.db',check_same_thread=False)
cursor = conn.cursor()

# Create users and transactions tables if they don't exist
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT,
    email TEXT,
    mobile_num TEXT,
    balance REAL
)
''')

# TEMPORARY FIX — DROP OLD TABLE
#cursor.execute('DROP TABLE IF EXISTS transactions')
#conn.commit()

# Now recreate with proper schema
cursor.execute('''
CREATE TABLE IF NOT EXISTS transactions (
    transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
    sender_id INTEGER NULL,
    receiver_id INTEGER NULL,
    user_id INTEGER NULL, -- optional if you want
    amount REAL NOT NULL,
    transaction_type TEXT,  -- e.g. 'credit', 'debit', 'transfer'
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    status TEXT,
    FOREIGN KEY (sender_id) REFERENCES users(id),
    FOREIGN KEY (receiver_id) REFERENCES users(id),
    FOREIGN KEY (user_id) REFERENCES users(id)
)
''')
conn.commit()
# Mock function to simulate fingerprint scanning and get user ID
def fingerprint_scan():
    print('Loading fingerprint code to arduino')
    os.system('load_arduino_file fingerprint')
    fid = runArduinoCode('Found ID')
    fid = int(fid[fid.find('#')+1:fid.rfind('#')])
    return fid

# Request money function
def request_money(amount):
    user_id = fingerprint_scan()
    if user_id is None:
        print("Fingerprint scan failed.")
        return

    cursor.execute('SELECT balance FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    if not user:
        print("User not found!")
        return

    balance = user[0]
    print(f"Current balance: {balance}")


    if balance >= amount:
        new_balance = balance - amount
        cursor.execute('''
            INSERT INTO transactions (sender_id, receiver_id, amount, transaction_type, timestamp, status)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (user_id, 1, amount, 'debit', datetime.now(), 'pass'))

        cursor.execute('UPDATE users SET balance = ? WHERE id = ?', (new_balance, user_id))
        conn.commit()
        print(f"Transaction successful! New balance: {new_balance}")
        return True,f"Transaction successful! New balance: {new_balance}"
    else:
        print("Insufficient balance!")
        return False,"Insufficient balance!"


def storeFP(user_id):
    f1 = open(f'enroll{os.sep}enroll.ino')
    ogt=f1.read()
    f1.close()

    f2 = open(f'enroll{os.sep}enroll.ino','w+')
    ers = f2.write(ogt.replace('id = readnumber();',f'id = {user_id};'))
    f2.close()
    print(ers)
    os.system('load_arduino_file enroll')
    
    f3 = open(f'enroll{os.sep}enroll.ino','w+')
    ers = f3.write(ogt)
    f3.close()
    result = runArduinoCode('Stored!')
    return True,f'Fingerprint linked to user #{user_id}'

# Example usage
# request_money()
# storeFP(50)
# Display all transactions
# cursor.execute('SELECT * FROM transactions')
# transactions = cursor.fetchall()
# print("\nTransaction History:")
# for transaction in transactions:
#     print(transaction)

def registerUser(username, password, email, mob, bal):
    try:
        balance = float(bal)
    except ValueError:
        print("Invalid balance amount.")
        return False, "Invalid balance amount."

    try:
        conn = sqlite3.connect('demo.db')
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO Users (username, password, email, mobile_num, balance)
            VALUES (?, ?, ?, ?, ?)
        ''', (username, password, email, mob, balance))

        conn.commit()
        new_user_id = cursor.lastrowid
        conn.close()

        # Link fingerprint
        success, fp_msg = storeFP(new_user_id)
        return success, fp_msg
    except Exception as e:
        print(f"Error registering user: {e}")
        return False, f"Registration failed: {str(e)}"
    

    return storeFP(new_user_id)
    
def viewbalance():
    user_id = fingerprint_scan()

    cursor.execute('SELECT balance FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()

    if not user:
        print("User not found!")
        return False,'User not found!'

    balance = user[0]
    print(balance)  # Only print balance
    return True,balance        # Exit the function here

def add_money(amount):
    user_id = fingerprint_scan()

    # Fetch current balance
    cursor.execute('SELECT balance FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()

    if not user:
        print("User not found!")
        return

    balance = user[0]
    print(f"Current balance: {balance}")

    try:
        if amount <= 0:
            print("Amount must be positive.")
            return
    except ValueError:
        print("Invalid amount.")
        return

    # Add the amount to the balance
    new_balance = balance + amount

    # Update the user's balance
    cursor.execute('UPDATE users SET balance = ? WHERE id = ?', (new_balance, user_id))

    # Log the transaction (match your current schema exactly!)
    cursor.execute('''
    INSERT INTO transactions (sender_id, receiver_id, user_id, amount, transaction_type, timestamp, status)
    VALUES (?, ?, ?, ?, ?, ?, ?)
''', (user_id, 1, user_id, amount, 'credit', datetime.now(), 'pass'))


    conn.commit()
    print(f"Money added successfully! New balance: {new_balance}")
    return True,f"Money added successfully! New balance: {new_balance}"

if __name__ == '__main__':
    o1 = int(input('Select Option:\n1. Register User\n2.Request Money\n3.Add_money\n4.Assign Fingerprint to User\n5.viewbalance\n\nSelect Option:'))
    if o1 == 1:
        username = input('Username: ')
        password = input('Password: ')
        email = input('Email: ')
        mob = input('Mobile Number: ')
        bal = input('Initial Balance: ')
        registerUser(username,password,email,mob,bal)
        
    elif o1 == 3:
        amount = float(input("Enter amount to add: "))
        add_money(amount)
    elif o1 == 2:
        amount = float(input("Enter the amount to request: "))
        request_money(amount)
    elif o1 == 4:
        storeFP(int(input("Enter User ID : ")))
    elif o1 == 5:
        viewbalance()


# Close the cursor and connection
# cursor.close()
# conn.close()
# result = runArduinoCode('Stored!')
os.system('load_arduino_file unload')