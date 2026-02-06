from django.shortcuts import render

# Create your views here.
from .models import User
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from . serializers import *
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.tokens import RefreshToken


class RegisterUser(APIView):

    @swagger_auto_schema(
        operation_summary="Register User",
        operation_description="Register user as hospital or patient",
        request_body=RegisterSerializer,
        responses={
            201: openapi.Response(
                description="User registered successfully"
            ),
            400: openapi.Response(
                description="Validation Error"
            )
        })
    def post(self,request):
        serializer=RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "success": True,
                "status_code": 201,
                "message": "User registered successfully",
                "data": serializer.data,
                "errors": None
                })
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class LoginView(APIView):


    @swagger_auto_schema(
        title="login user",
        request_body=LoginSerializer
    )
    def post(self,request):
        serializer=LoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            print("user---------",user)
            refresh=RefreshToken.for_user(user)
            return Response({
                "success": True,
                "status_code": 201,
                "message": "User loggedin successfully",
                'refresh':str(refresh),
                'access':str(refresh.access_token),
                "data": serializer.data,
                "errors": None,
                })
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class AuthorsListView(APIView):

    @swagger_auto_schema(
            title='Author list',
    )
    def get(self,request):
        user=request.user
        auther=Author.objects.all()
        serializer=AuthorsSerializer(auther,many=True)
        
        return Response(
            {
                'success':True,
                'data':serializer.data,
                'message':"suceessfully authors list featched",
                'status':201,
            }
        ) 
    

class GenersListView(APIView):

    @swagger_auto_schema(
            title='geners list',
    )
    def get(self,request):
        user=request.user
        gnr=Genre.objects.all()
        serializer=GeneresSerializer(gnr,many=True)
        
        return Response(
            {
                'success':True,
                'data':serializer.data,
                'message':"suceessfully geners list featched",
                'status':201,
            }
        ) 
    



class CreateAuthorView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
            title='author create',
            request_body=AuthorsSerializer()
    )
    def post(self,request):
        user=request.user
        if user.role != "LIBRARIAN":
            return Response({"error": "Only librarian can add author"}, status=403)
        serializer=AuthorsSerializer(data=request.data,context={'user':user})
        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    'success':True,
                    'data':serializer.data,
                    'message':"suceessfully created author",
                    'status':201,
                }
            )    
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST) 
    

class CreateGenereView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
            title='author gener',
            request_body=GeneresSerializer()
    )
    def post(self,request):
        user=request.user
        if user.role != "LIBRARIAN":
            return Response({"error": "Only librarian can add gener"}, status=403)
        serializer=GeneresSerializer(data=request.data,context={'user':user})
        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    'success':True,
                    'data':serializer.data,
                    'message':"suceessfully created gener",
                    'status':201,
                }
            )    
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST) 

