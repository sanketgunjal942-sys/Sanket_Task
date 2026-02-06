from django.shortcuts import render
from .models import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from . serializers import *
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi



class BookReviewView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
            title='Book create',
            request_body=ReviewSerializer()
    )
    def post(self, request):

        serializer = ReviewSerializer(data=request.data)
        if serializer.is_valid():
            try:
                book = Book.objects.get(id=request.data.get('book_fk'))
            except Book.DoesNotExist:
                return Response({"error": "Book not found"}, status=404)
            serializer.save(user_fk=request.user, book_fk=book)
            return Response(
                {
                    'success':True,
                    'data':serializer.data,
                    'message':"suceessfully created review",
                    'status':201,
                }
            )    
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class ReviewsListView(APIView):

    def get(self, request, id):
        reviews = BookReview.objects.filter(book_fk__id=id)
        serializer = ReviewSerializer(reviews, many=True)
        return Response(
                {
                    'success':True,
                    'data':serializer.data,
                    'message':"suceessfully created review",
                    'status':201,
                }
            )    