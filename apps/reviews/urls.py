from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [

    path('api/books/reviews/',views.BookReviewView.as_view()),
    path('api/books/reviews/<int:id>/',views.ReviewsListView.as_view()),


]