from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    path('api/borrow/',views.BorrowBookView.as_view()),
    path('api/borrow-requests/',views.RequestListView.as_view()),
    path('api/approve-borrow-requests/<int:id>/',views.BorrowRequestStatusUpdateView.as_view()),




]