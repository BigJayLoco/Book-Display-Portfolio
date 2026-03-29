from django.shortcuts import render
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Book

def book_list(request):
    # Get the search query from the GET request
    search_query = request.GET.get('search', '')
    
    # Filter books based on search query
    if search_query:
        books = Book.objects.filter(
            Q(name__icontains=search_query) |
            Q(category__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    else:
        books = Book.objects.all()
    
    # Pagination: 8 books per page
    paginator = Paginator(books, 8)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'total_pages': paginator.num_pages,
        'current_page': page_obj.number,
    }
    
    return render(request, 'books/book_list.html', context)
