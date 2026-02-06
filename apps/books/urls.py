from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    path('api/books/',views.BooksListView.as_view()),
    path('api/books/<int:pk>/',views.BookDetailsView.as_view()),
    path('api/books/create/',views.BookCreateView.as_view()),
    path('api/books/update/<int:pk>/',views.BookUpdateView.as_view()),
    path('api/books/delete/<int:pk>/',views.BookDeleteView.as_view()),




]