# Ex 02 - ORM Web Application

## Date
15/10/2026

## Aim
To design and implement a Django web application that demonstrates Object-Relational Mapping (ORM) with a `Book` model, admin interface, filtering, and aggregation queries.

## Project Structure
```
Ex02-ORM-Web-Application/
├── manage.py
├── requirements.txt
├── seed_data.py
├── ormproject/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── ormapp/
    ├── models.py
    ├── admin.py
    ├── views.py
    ├── urls.py
    └── templates/ormapp/book_list.html
```

## How to Run
```bash
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python seed_data.py
python manage.py createsuperuser
python manage.py runserver
```
- Web View: `http://127.0.0.1:8000/`
- Django Admin: `http://127.0.0.1:8000/admin/`

## Sample ORM Shell Commands
```python
python manage.py shell

from ormapp.models import Book
from django.db.models import Avg, Count

# Create
Book.objects.create(
    isbn="978-0134093413",
    title="Python Crash Course",
    author="Eric Matthes",
    category="Programming",
    price="599.00",
    published_year=2023,
    available=True,
)

# Read & Filter
Book.objects.all()
Book.objects.filter(category="Programming", available=True)

# Aggregate
Book.objects.aggregate(total=Count("id"), avg_price=Avg("price"))

# Update
b = Book.objects.get(isbn="978-0134093413")
b.price = "549.00"
b.save()

# Delete
b.delete()
```

## Output
*(Add your Django Admin and browser output screenshots here.)*

## Result
The Django ORM web application was implemented successfully with database migrations, admin registration, filtering, and aggregation queries.
