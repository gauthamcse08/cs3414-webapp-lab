from django.contrib import admin
from .models import StudentTask


@admin.register(StudentTask)
class StudentTaskAdmin(admin.ModelAdmin):
    list_display = ("title", "subject", "due_date", "status", "created_at")
    list_filter = ("status", "subject")
    search_fields = ("title", "subject")
