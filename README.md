# 📊 Personal Finance Tracker

## Project Overview

The **Personal Finance Tracker** is a Python-based command-line application that helps users record, categorize, and analyze their daily expenses.  
This project was developed as part of **Week 4 coursework** to apply Python concepts learned in Weeks 1–4 to a practical, real-world problem.

The application focuses on clean modular design, persistent data storage, and meaningful financial reports to help users understand their spending habits.

---

## Project Objectives

- Apply Python fundamentals in a real-world application  
- Practice modular programming using multiple Python files  
- Implement file handling for data persistence  
- Use object-oriented programming concepts  
- Generate useful financial reports  
- Build a user-friendly menu-driven application  

---

## Features

### Implemented Features
- Add new expenses with input validation  
- Categorize expenses (Food, Transport, Bills, Entertainment, etc.)  
- Save expenses to a JSON file  
- Load saved expenses automatically on startup  
- Automatic data backup  
- Generate monthly expense reports  
- View category-wise expense breakdown  
- Search expenses by category  
- Export expense data to CSV  
- Menu-driven command-line interface  
- Error handling for invalid input and file operations  

### Planned / Future Enhancements
- Budget tracking and alerts  
- Expense editing functionality  
- Recurring expense support  
- Graphical data visualization  
- GUI-based interface  

---

## Technologies Used

- **Programming Language:** Python 3.8+  
- **Data Storage:** JSON  
- **Export Format:** CSV  
- **Interface:** Command Line Interface (CLI)  

---

## Project Structure
week4-finance-tracker/
│
├── finance_tracker/
│ ├── main.py
│ ├── expense.py
│ ├── expense_manager.py
│ ├── file_handler.py
│ ├── reports.py
│ └── utils.py
│
├── data/
│ ├── expenses.json
│ ├── backup/
│ └── exports/
│
├── tests/
│ ├── test_expense.py
│ ├── test_file_handler.py
│ └── test_reports.py
│
├── requirements.txt
├── README.md
└── run.py

---

## Code Structure Explanation

### `run.py`
- Entry point of the application  
- Starts the Finance Tracker program  

### `main.py`
- Contains the main menu logic  
- Handles user interaction  
- Integrates all modules  

### `expense.py`
- Defines the `Expense` class  
- Handles data validation for date and amount  

### `expense_manager.py`
- Manages expense collection  
- Provides add, delete, and search functionality  

### `file_handler.py`
- Handles saving and loading data from JSON  
- Implements backup functionality  
- Supports CSV export  

### `reports.py`
- Generates monthly expense reports  
- Displays category-wise expense summaries  

### `utils.py`
- Contains helper functions for input validation  

---

## Setup and Installation

### Prerequisites
- Python 3.8 or higher installed

### How to Run the Application

```bash
cd week4-finance-tracker
python run.py
```

## Sample Output

====== PERSONAL FINANCE TRACKER ======
1.Add  
2.View  
3.Search  
4.Report  
5.Category
6.Export 
CSV  
7.Backup  
0.Exit

## How Technical Requirements Were Met

| Requirement            | Implementation                     |
| ---------------------- | ---------------------------------- |
| Modular Code Structure | Separate Python modules            |
| File Operations        | JSON save/load, CSV export         |
| Error Handling         | Try-except blocks                  |
| Data Validation        | Input validation for date & amount |
| Reports                | Monthly & category-wise summaries  |
| Backup                 | Automatic backup system            |
| User Interface         | Menu-driven CLI                    |

## Testing

Basic unit tests are included to verify:

- Expense creation
- File handling operations
- Report generation logic

## Challenges Faced

- Handling invalid user input without crashing
- Designing a clean and scalable folder structure
- Maintaining data persistence across runs

## Future Enhancements

- Monthly budget tracking
- Expense editing and updating
- Graph-based expense visualization
- Graphical user interface (GUI)

## Author
**Pranav Mali**
The Developers Arena Intern