# Expense Tracker API

This project is a simple Expense Tracker application built using Python, Django, and Django REST Framework.

The application allows users to manage their expenses, view summaries, and export data into an Excel file.

## Features

- Create, read, update, and delete expenses
- View total expense amount grouped by category
- Export all expense data to an Excel file

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite (default Django database)
- Pandas (for Excel export)

## Project Structure

- `expense_tracker/` – Django project settings
- `expenses/` – App handling expense logic
- `db.sqlite3` – Database file
- `manage.py` – Django management file

## API Endpoints

- `/api/expenses/`  
  Perform CRUD operations on expenses

- `/api/expenses/summary_by_category/`  
  Get total expense amount grouped by category

- `/api/expenses/export_excel/`  
  Download all expenses as an Excel file

## How to Run the Project

1. Clone the repository
2. Navigate into the project folder(cd expense_tracker)
3. Create and activate a virtual environment
4. Install required packages:
-`pip install django djangorestframework pandas openpyxl`
5. Run database migrations
6. Start the development server
7. Open the application in browser
