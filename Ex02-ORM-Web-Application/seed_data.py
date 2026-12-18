"""Populate sample Book records using the Django ORM."""

import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ormproject.settings")
django.setup()

from ormapp.models import Book  # noqa: E402

SAMPLE_BOOKS = [
    ("978-0134685991", "Effective Java", "Joshua Bloch", "Programming", "650.00", 2018, True),
    ("978-0596009205", "Head First Java", "Kathy Sierra", "Programming", "520.00", 2022, True),
    ("978-1491950357", "Building Microservices", "Sam Newman", "Architecture", "790.00", 2021, False),
    ("978-0262046305", "Introduction to Algorithms", "Thomas H. Cormen", "Algorithms", "950.00", 2022, True),
    ("978-0132350884", "Clean Code", "Robert C. Martin", "Software Engineering", "680.00", 2008, True),
]

for isbn, title, author, category, price, year, available in SAMPLE_BOOKS:
    Book.objects.update_or_create(
        isbn=isbn,
        defaults={
            "title": title,
            "author": author,
            "category": category,
            "price": price,
            "published_year": year,
            "available": available,
        },
    )

print(f"Seeded {Book.objects.count()} books successfully.")
