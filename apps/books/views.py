from django.shortcuts import render,HttpResponse
from .models import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from . serializers import *
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

class BooksListView(APIView):

    @swagger_auto_schema(
            title='Books list',
    )
    def get(self,request):
        user=request.user
        task=Book.objects.all()
        serializer=BookSerializer(task,many=True)
        
        return Response(
            {
                'success':True,
                'data':serializer.data,
                'message':"suceessfully books list featched",
                'status':201,
            }
        ) 
    

class BookDetailsView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self,request,pk):
        book=Book.objects.filter(pk=pk).first()
        serializer=BookSerializer(book)
        return Response(
            {
                'success':True,
                'data':serializer.data,
                'message':"suceessfully books details featched",
                'status':201,
            }
        ) 
    
class BookCreateView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
            title='Book create',
            request_body=CreateBookSerializer()
    )
    def post(self,request):
        user=request.user
        if user.role != "LIBRARIAN":
            return Response({"error": "Only librarian can add book"}, status=403)
        serializer=CreateBookSerializer(data=request.data,context={'user':user})
        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    'success':True,
                    'data':serializer.data,
                    'message':"suceessfully created book",
                    'status':201,
                }
            )    
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST) 
    

class BookUpdateView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
            title='Book create',
            request_body=UpdateBookSerializer()
    )
    def patch(self,request,pk):
        user=request.user
        if user.role != "LIBRARIAN":
            return Response({"error": "Only librarian can add book"}, status=403)
        serializer=UpdateBookSerializer(data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    'success':True,
                    'data':serializer.data,
                    'message':"suceessfully updated book",
                    'status':201,
                }
            )    
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST) 
    

class BookDeleteView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def delete(self,request,pk):
        user=request.user
        book=Book.objects.filter(pk=pk).first()
        book.delete()
        return Response(
                {
                    'success':True,
                    'data':'',
                    'message':"suceessfully deleted book",
                    'status':201,
                }
            )   

