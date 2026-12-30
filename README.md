# Personal Expense Tracker

A desktop Personal Expense Tracker built with **Python**, **Tkinter**, and **MySQL** using **MVC** architecture, **Repository** and **Singleton** design patterns, and OOP principles.

## Features

- Full **CRUD** operations (Add, View, Edit, and Delete expenses)
- Permanent storage using **MySQL**
- Live **Search** by keyword and **Category** filter
- **Undo Last Action** using a Stack data structure
- **Yearly Spending Chart** showing monthly spending totals by year
- **Dark Mode / Light Mode** toggle
- Ready-to-run Windows executable (`dist/ExpenseTracker.exe`)

## Screenshots

### Main Dashboard
<img width="1916" height="987" alt="Screenshot 2026-12-29 194814" src="https://github.com/user-attachments/assets/f353694d-ef83-4f14-a019-1f896156dde8" />


### Add New Object
<img width="1916" height="992" alt="Screenshot 2026-12-29 195035" src="https://github.com/user-attachments/assets/827e1de3-0a83-417c-8857-3e8e8a921c31" />





### Yearly Spending Chart
<img width="1917" height="982" alt="Screenshot 2026-12-29 195106" src="https://github.com/user-attachments/assets/1eaa6d19-640d-4817-bc2f-f4a1b310c5a8" />


## Architecture & Design

- **Architecture Pattern:** MVC (`models/`, `views/`, `controllers/`, `services/`, `database/`)
- **Design Patterns:**
  - **Repository Pattern** (`database/expense_repository.py`) to isolate SQL queries from business logic
  - **Singleton Pattern** (`database/db_connection.py`) to manage a single shared MySQL connection
- **OOP Concepts:** Encapsulation (`_amount` property with validation), Abstraction & Inheritance (`BaseRecord` -> `Expense`)
- **Data Structures:** Python `list`, `dict`, and `stack` (for Undo)

## UML Diagrams

### Use Case Diagram
<img width="1875" height="1275" alt="Use Case Digrame" src="https://github.com/user-attachments/assets/b1e38ef5-fa8b-4da3-aa78-b96e70d92e82" />

### Class Diagram
<img width="2400" height="1575" alt="Class Digrame" src="https://github.com/user-attachments/assets/8b501c0f-4f81-46d1-8064-67c34e39ed31" />


### Sequence Diagram (Add Expense Flow)
<img width="2475" height="1463" alt="Sequance Digrame" src="https://github.com/user-attachments/assets/84fbcdc5-d26f-4515-942d-b8a6e773aa1d" />


## Setup & How to Run

### 1. Set Up the MySQL Database (Required for Both Options)
1. Open **MySQL Workbench** and connect to your local MySQL server.
2. Open and run `database/schema.sql` to create the `expense_tracker_db` database and tables.

### 2. Configure Your MySQL Username & Password (Important)
Each user must enter their own local MySQL **username** and **password** before using the app.

When you run the app for the first time, it automatically creates a `db_config.json` file (next to `ExpenseTracker.exe` or in the project root). Open `db_config.json` and replace the values with your own MySQL credentials:

```json
{
    "host": "localhost",
    "user": "YOUR_MYSQL_USERNAME",
    "password": "YOUR_MYSQL_PASSWORD",
    "database": "expense_tracker_db",
    "port": 3306
}
```

### Run the Application

**Option A — Run the `.exe` directly (Windows — No Python or `pip` required):**
All required Python libraries are already bundled inside the `.exe`.
1. Open the `dist/` folder and run `ExpenseTracker.exe`.
2. Update `db_config.json` (created next to the `.exe`) with your MySQL username and password.
3. Launch `ExpenseTracker.exe` again.

**Option B — Run from Python source (`pip` required):**
If you want to run the source code directly, install the required MySQL driver first:

```bash
pip install -r requirements.txt
```

Or install it directly:

```bash
pip install mysql-connector-python
```

Then run:

```bash
python main.py
```
