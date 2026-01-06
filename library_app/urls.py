from django.urls import path
from . import views

app_name = 'library_app'

urlpatterns = [
    path('books', views.book_list, name='book_list'),
    path('books/<int:pk>/', views.book_detail, name='book_detail'),
    path('books/<int:pk>/borrow/', views.borrow_book, name='borrow_book'),
    path('books/<int:pk>/return/', views.return_book, name='return_book'),
    path('books/', views.my_borrowed_books, name='my_borrows'),
]

# Component	Part of Code
# URL Pattern	'details/<int:pk>/'	What the user sees in the browser.
# View Function	views.book_detail	The logic that generates the page content.
# URL Name	name='book_detail'	The internal "nickname" used in templates and redirects.
