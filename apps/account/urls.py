from django.contrib import admin
from django.urls import path,include
from rest_framework_simplejwt import views as jwt_views
from . import views

urlpatterns = [

    path('api/token/',
         jwt_views.TokenObtainPairView.as_view(),
         name ='token_obtain_pair'),
    path('api/token/refresh/',
         jwt_views.TokenRefreshView.as_view(),
         name ='token_refresh'),

    path('api/register', views.RegisterUser.as_view()),
    path('auth/login',views.LoginView.as_view(),name='login'),
    path('api/authors/',views.AuthorsListView.as_view()),
    path('api/genres/',views.GenersListView.as_view()),
    path('api/authors/create/',views.CreateAuthorView.as_view()),
    path('api/genres/create/',views.CreateGenereView.as_view()),





]