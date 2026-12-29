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
[screenshots/main_window.png]

### Yearly Spending Chart
[screenshots/yearly_chart.png]

## Architecture & Design

- **Architecture Pattern:** MVC (`models/`, `views/`, `controllers/`, `services/`, `database/`)
- **Design Patterns:**
  - **Repository Pattern** (`database/expense_repository.py`) to isolate SQL queries from business logic
  - **Singleton Pattern** (`database/db_connection.py`) to manage a single shared MySQL connection
- **OOP Concepts:** Encapsulation (`_amount` property with validation), Abstraction & Inheritance (`BaseRecord` -> `Expense`)
- **Data Structures:** Python `list`, `dict`, and `stack` (for Undo)

## UML Diagrams

### Use Case Diagram
[uml/use_case_diagram.png]

### Class Diagram
[uml/class_diagram.png]

### Sequence Diagram (Add Expense Flow)
[uml/sequence_diagram.png]

## Setup & How to Run

### 1. Set Up the MySQL Database
1. Open **MySQL Workbench** and connect to your local MySQL server.
2. Open and run `database/schema.sql` to create the `expense_tracker_db` database and tables.

### 2. Configure Your MySQL Username & Password (Important)
Each user must enter their own local MySQL **username** and **password** before using the app.

When you run the app for the first time, it creates a `db_config.json` file automatically (next to `ExpenseTracker.exe` or in the project root). Open `db_config.json` and update `"user"` and `"password"` with your own MySQL credentials:

```json
{
    "host": "localhost",
    "user": "YOUR_MYSQL_USERNAME",
    "password": "YOUR_MYSQL_PASSWORD",
    "database": "expense_tracker_db",
    "port": 3306
}
