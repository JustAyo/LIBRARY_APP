from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

class Author(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField(null=True)

    def __str__(self):
        return f'{self.first_name} {self.last_name}'

class Genre(models.Model):
    name = models.CharField(max_length = 50, unique = True)

    def __str__(self):
        return f'{self.name}'

class Book(models.Model):
    title = models.CharField(max_length = 200)
    author = models.ForeignKey(Author, on_delete = models.CASCADE, related_name = "books")
    genres = models.ManyToManyField(Genre)
    summary = models.TextField(max_length=1000, blank=True)
    isbn = models.CharField(max_length=13, unique=True)

    def __str__(self):
        return f'{self.title} by {self.author}'

class Borrow(models.Model):

    BORROW_STATUS = (
        ('on_loan', 'On Loan'), 
        ('returned', 'Returned'),
    )

    book = models.ForeignKey(Book, on_delete = models.CASCADE)
    borrower = models.ForeignKey(User, on_delete=models.CASCADE)
    borrow_date = models.DateField(auto_now_add=True)
    return_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=BORROW_STATUS, default="borrowed")

    def __str__(self):
        return f'{self.book.title} - {self.borrower.username}'