# Ex 03 - CRUD Web Application Development Using Django

## Date
25/10/2026

## Aim
To develop a full CRUD (Create, Read, Update, Delete) web application using Django, `ModelForm`, templates, and SQLite.

## Features
- **Create:** Add a new student task with title, subject, description, due date, and status.
- **Read:** View all tasks in a clean table with status filters (`All`, `Pending`, `In Progress`, `Completed`).
- **Update:** Edit any existing task using a pre-filled form.
- **Delete:** Delete a task with a confirmation page.

## How to Run
```bash
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```
Open `http://127.0.0.1:8000/` in your browser.

## Routes
| URL | Operation |
|-----|-----------|
| `/` | Read (list & filter tasks) |
| `/create/` | Create a new task |
| `/update/<id>/` | Update an existing task |
| `/delete/<id>/` | Delete a task |
| `/admin/` | Django Admin panel |

## Output
*(Add screenshots of List, Create, Edit, and Delete pages here.)*

## Result
The Django CRUD web application was developed and verified with all four database operations.
