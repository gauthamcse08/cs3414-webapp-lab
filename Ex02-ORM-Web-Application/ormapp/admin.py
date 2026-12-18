from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("isbn", "title", "author", "category", "price", "published_year", "available")
    list_filter = ("category", "available", "published_year")
    search_fields = ("isbn", "title", "author")
    ordering = ("title",)
