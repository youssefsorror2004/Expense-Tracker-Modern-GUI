# Personal Expense Tracker

A desktop Personal Expense Tracker built with Python, Tkinter, and MySQL using MVC architecture, Repository and Singleton design patterns, and OOP principles.

## Features

- Full CRUD operations (Add, View, Update, Delete expenses)
- Permanent storage using MySQL
- Search by keyword and filter by category
- Undo last add/delete action using a Stack
- Fast O(1) record lookup using a Dictionary

## Project Structure

```text
expense_tracker/
├── main.py
├── requirements.txt
├── models/
│   ├── base_record.py
│   ├── expense.py
│   └── user.py
├── database/
│   ├── db_connection.py
│   ├── expense_repository.py
│   └── schema.sql
├── services/
│   └── expense_manager.py
├── controllers/
│   └── expense_controller.py
├── views/
│   └── main_view.py
├── uml/
└── screenshots/
```

## Setup & How to Run

1. **Create the MySQL database and tables:**
   Run `database/schema.sql` in MySQL Workbench or the MySQL CLI:
   ```bash
   mysql -u root -p < database/schema.sql
   ```

2. **Configure database credentials (if needed):**
   Update your MySQL username/password in `database/db_connection.py`, or set environment variables `DB_HOST`, `DB_USER`, `DB_PASSWORD`, and `DB_NAME`.

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```bash
   python main.py
   ```

## UML Diagrams & Screenshots

- Add your exported UML diagrams inside `uml/`.
- Add screenshots of the running Tkinter window inside `screenshots/`.
