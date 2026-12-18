import json
import os

FILE_NAME = "passwords.json"

def load_passwords():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return {}
    return {}

def save_passwords(passwords):
    with open(FILE_NAME, "w") as file:
        json.dump(passwords, file, indent=4)

passwords = load_passwords()

def add_password():
    website_name = input("Enter Website Name: ").strip()
    username = input("Enter Username: ").strip()
    password = input("Enter Password: ").strip()
    passwords[website_name] = {"username": username, "password": password}
    save_passwords(passwords)  # Save changes
    print("Password Added Successfully")

def view_accounts():
    if not passwords:
        print("No Passwords Found")
    else:
        for website_name, details in passwords.items():
            print(f"Website: {website_name}")
            print(f"Username: {details['username']}")
            print(f"Password: {details['password']}")
            print("-" * 50)

def search_account():
    website = input("Enter Website Name: ").strip()
    if website in passwords:
        print("Password Found")
        print(f"Username: {passwords[website]['username']}")
        print(f"Password: {passwords[website]['password']}")
        print("-" * 50)
    else:
        print("Account Not Found")

def update_account():
    website = input("Enter Website Name: ").strip()
    if website in passwords:
        print("Password Found")
        print(f"Username: {passwords[website]['username']}")
        print(f"Password: {passwords[website]['password']}")
        new_username = input("Enter New Username: ").strip()
        new_password = input("Enter New Password: ").strip()
        passwords[website]["username"] = new_username
        passwords[website]["password"] = new_password
        save_passwords(passwords)  # Save changes
        print("Password Updated")
    else:
        print("Account Not Found")

def delete_account():
    website = input("Enter Website Name: ").strip()
    if website in passwords:
        del passwords[website]
        save_passwords(passwords)  # Save changes
        print("Password Deleted")
    else:
        print("Account Not Found")

while True:
    print("=" * 56)
    print("------------------PASSWORD MANAGER----------------------")
    print("Menu:")
    print("1. Add Account")
    print("2. View All Accounts")
    print("3. Search Account")
    print("4. Update Account")
    print("5. Delete Account")
    print("6. Exit")
    print("=" * 56)

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid Choice")
        continue

    if choice == 1:
        add_password()
    elif choice == 2:
        view_accounts()
    elif choice == 3:
        search_account()
    elif choice == 4:
        update_account()
    elif choice == 5:
        delete_account()
    elif choice == 6:
        print("Thank You")
        break
    else:
        print("Invalid Choice")
