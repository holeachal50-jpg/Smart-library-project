from django.shortcuts import render,redirect,get_object_or_404
from django.db.models import Q
from .models import Book

# Create your views here.
def index(request):
    if request.method=="POST":
        title=request.POST.get('title')
        author=request.POST.get('author')
        if title and author:
            Book.objects.create(title=title,author=author,available=True)
            return redirect('index')
    books=Book.objects.all()
    search_query = request.GET.get('search', '')
    if search_query:
        books=books.filter(
            Q(title__icontains=search_query) | Q(author__icontains=search_query)
        )

    status_filter = request.GET.get('status', '')
    if status_filter == 'available':
        books = books.filter(available=True)
    elif status_filter == 'issued':
        books = books.filter(available=False)

    
    context = {
        'books': books,
        'search_query': search_query,
        'status_filter': status_filter,
    }
    return render(request, 'index.html',{'books':books})

def home(request):
    books=Book.objects.all()
    return render(request, 'home.html',{'books':books})

def toggle_status(request, book_id):
    book=get_object_or_404(Book, id=book_id)
    book.available=not book.available
    book.save()
    return redirect('index')

def edit_book(request,book_id):
    book=get_object_or_404
    if request.method=="POST":
            book.title=request.POST.get('title')
            book.author=request.POST.get('author')
            book.save
            return redirect('home')
    return render(request, 'edit_book.html',{'book':book})

def delete_book(request, book_id):
     book=get_object_or_404(Book, id=book_id)
     book.delete()
     return redirect('home')

def front_page(request):
    return render(request,'front.html')