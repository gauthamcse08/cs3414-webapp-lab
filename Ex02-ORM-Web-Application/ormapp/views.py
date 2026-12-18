from django.db.models import Avg, Count, Max, Min
from django.shortcuts import render
from .models import Book


def book_list(request):
    """Display books with optional ORM category/search filtering and stats."""
    category = request.GET.get("category", "").strip()
    query = request.GET.get("q", "").strip()

    books = Book.objects.all()
    if category:
        books = books.filter(category__iexact=category)
    if query:
        books = books.filter(title__icontains=query) | books.filter(author__icontains=query)

    stats = Book.objects.aggregate(
        total=Count("id"),
        avg_price=Avg("price"),
        min_price=Min("price"),
        max_price=Max("price"),
    )
    categories = Book.objects.values_list("category", flat=True).distinct().order_by("category")

    return render(
        request,
        "ormapp/book_list.html",
        {
            "books": books,
            "stats": stats,
            "categories": categories,
            "selected_category": category,
            "query": query,
        },
    )
