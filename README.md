# Password Manager

## About
A command-line Password Manager built using Python. This application allows users to store and manage website account credentials locally using JSON file handling.

This project was developed to practise Python programming concepts and understand file-based data storage.

## Features
- Add new accounts
- View all saved accounts
- Search accounts by website name
- Update account credentials
- Delete saved accounts
- Automatically save account details to a JSON file
- Load previously saved accounts when the application starts

## Technologies Used
- Python 3
- JSON
- OS Module

## Concepts Practiced
- Functions
- Dictionaries and nested dictionaries
- Loops and conditional statements
- Exception handling
- File handling
- JSON serialization and deserialization
- CRUD operations

## Project Structure

```text
Password-Manager/
│
├── main.py
├── passwords.json
└── README.md
```

## How to Run

1. Clone this repository.
2. Open the project folder.
3. Run the following command:

```bash
python main.py
```

4. Follow the menu displayed in the terminal.

## Data Storage
Account information is stored locally in a JSON file named `passwords.json`. The application automatically loads existing records when started and saves changes when accounts are added, updated, or deleted.

## Security Note
This is an educational project and is not suitable for storing real passwords. Credentials are stored in plain text without encryption. Use fictional test data only.

## Future Improvements
- Add password encryption.
- Add a master-password authentication system.
- Improve input validation.
- Add secure credential storage.

## Author
Shashwati Pingalkar