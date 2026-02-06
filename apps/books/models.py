from django.db import models
from apps.account.models import Author,Genre
# Create your models here.


class Book(models.Model):
    book_title = models.CharField(max_length=200)
    author_fk = models.ForeignKey(Author, on_delete=models.CASCADE)
    genres_fk = models.ManyToManyField(Genre)
    ISBN = models.CharField(max_length=20)
    total_copies = models.PositiveIntegerField()
    available_copies = models.PositiveIntegerField()