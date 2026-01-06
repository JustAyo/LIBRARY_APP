from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Book, Borrow


# BOOKS

# get books
def book_list(request):
    books=Book.objects.select_related('author').prefetch_related('genres')

    return render(request, "library_app/book_list.html", {'books': books})

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)

    active_borrow = Borrow.objects.filter(
        book=book,
        status="borrowed"
    ).first()

    return render(request, "library_app/book_detail.html", {
        'book': book,
        "active_borrow": active_borrow
    })

def book_by_author(request, author_id):
    books = Book.objects.filter(author_id=author_id)


# Borrow Books
@login_required
def borrow_book(request, pk):
    book = get_object_or_404(Book, pk=pk)

    already_borrowed = Borrow.objects.filter(
        book=book,
        status = "borrowed"
    ).exists()

    if already_borrowed:
        messages.error(request, "This book is already borrowed.")

        return redirect ('library_app:book_detail', pk=book.pk)

    Borrow.objects.create(
        book=book,
        borrower=request.user
    )
    messages.success(request, "You have successfully borrowed the book.")

    return redirect('library_app:book_detail', pk=book.pk)


# Return books
@login_required
def return_book(request, pk):
    borrow = get_object_or_404(
        Borrow,
        book_id=pk,
        borrower = request.user,
        status='borrowed'
    )

    borrow.status='returned'
    borrow.return_date=timezone.now().date()
    borrow.save()

    messages.success(request, "You have successfully returned the book.")

    return redirect('library_app:book_detail', pk=pk)


# User Borrow History
@login_required
def my_borrowed_books(request):
    borrows = Borrow.objects.filter(
        borrower = request.user
    ).select_related('book')

    return render(request, 'library_app/my_borrows.html', {
        'borrows': borrows
    })