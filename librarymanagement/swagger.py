from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework import permissions
from django.urls import path, include

schema_view = get_schema_view(
    openapi.Info(
        title="Library-Management API",
        default_version='v1',
        description="Welcome to the world of Library-management",
        terms_of_service="https://example.com/terms/",
        contact=openapi.Contact(email="support@example.com"),
        license=openapi.License(name="BSD License"),
        
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)
