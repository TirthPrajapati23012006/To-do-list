# To-do-list

To-Do List
A simple To-Do List web application built with Django (Python), allowing users to add, view, and manage their tasks.
Tech Stack
Python, Django
SQLite (default database)
HTML/CSS templates
Project Structure
```
TO_DO_LIST/
├── manage.py
├── db.sqlite3
├── TO_DO_LIST/        # project settings (settings.py, urls.py, etc.)
└── list/               # main app (models, views, templates)
```
How to Run
1. Clone the repo
```bash
git clone https://github.com/TirthPrajapati23012006/To-do-list.git
cd To-do-list/TO_DO_LIST
```
2. Create a virtual environment and install Django
```bash
python -m venv venv
source venv/bin/activate      # venv\Scripts\activate on Windows
pip install django
```
3. Apply migrations
```bash
python manage.py migrate
```
4. Run the development server
```bash
python manage.py runserver
```
5. Open the app
Visit `http://127.0.0.1:8000/` in your browser.
Notes
Requires Python 3.8+.
The included `db.sqlite3` already has the schema; if you hit database errors, delete it and re-run `python manage.py migrate`.
Consider adding a `requirements.txt` (`pip freeze > requirements.txt`) so others can install dependencies in one step.
