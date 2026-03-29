from django.contrib import admin
from .models import Book

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'rating']
    list_filter = ['category']
    search_fields = ['name', 'description']
