from django.db import models


class Book(models.Model):
    """Represents a book stored in the library inventory database."""

    isbn = models.CharField(max_length=20, unique=True)
    title = models.CharField(max_length=150)
    author = models.CharField(max_length=100)
    category = models.CharField(max_length=60)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    published_year = models.PositiveIntegerField()
    available = models.BooleanField(default=True)

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return f"{self.title} by {self.author} ({self.isbn})"
