from django.shortcuts import render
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
from django.utils.timezone import now



class BorrowBookView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
            title='Book create',
            request_body=BorrowRequestSerializer()
    )
    def post(self,request):
        user=request.user
        if user.role != "STUDENT":
            return Response({"error": "Only librarian can do this"}, status=403)
        serializer = BorrowRequestSerializer(data=request.data)
        if serializer.is_valid():
            book_id = request.data.get("book_fk")
            book = Book.objects.get(id=book_id)

            if book.available_copies <= 0:
                return Response({"error": "No copies available"}, status=400)

            serializer.save(user_fk=request.user)
            return Response(
            {
                'success':True,
                'data':serializer.data,
                'message':"suceessfully created borrow request",
                'status':201,
            }
        ) 
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST) 


class RequestListView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
            title='Request list',
    )
    def get(self,request):
        user=request.user
        requests=BorrowRequest.objects.filter(user_fk=user)
        serializer=BorrowRequestSerializer(requests,many=True)
        
        return Response(
            {
                'success':True,
                'data':serializer.data,
                'message':"suceessfully request list featched",
                'status':201,
            }
        ) 
    


class BorrowRequestStatusUpdateView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
        operation_summary="Approve / Reject / Return Borrow Request",
        operation_description="Librarian can update borrow request status.",
        request_body=BorrowStatusUpdateSerializer,
       
    )
    def patch(self, request, id):

        if request.user.role != "LIBRARIAN":
            return Response({"error": "Only librarian can update request"}, status=403)

        try:
            br = BorrowRequest.objects.get(id=id)
        except BorrowRequest.DoesNotExist:
            return Response({"error": "Request not found"}, status=404)

        serializer = BorrowStatusUpdateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=400)

        new_status = serializer.validated_data["status"]

        if br.status in ["APPROVED", "REJECTED", "RETURNED"]:
            return Response({"error": f"Request already {br.status}"}, status=400)

        if new_status == "APPROVED":
            if br.book_fk.available_copies <= 0:
                return Response({"error": "No copies available"}, status=400)

            br.status = "APPROVED"
            br.approved_at = now()

            br.book_fk.available_copies -= 1
            br.book_fk.save()

        elif new_status == "REJECTED":
            br.status = "REJECTED"

        elif new_status == "RETURNED":
            if br.status != "APPROVED":
                return Response({"error": "Only approved request can be returned"}, status=400)

            br.status = "RETURNED"
            br.returned_at = now()

            br.book_fk.available_copies += 1
            br.book_fk.save()

        br.save()

        return Response({
            "success": True,
            "message": f"Request successfully updated to {br.status}",
            "data": {
                "id": br.id,
                "book_id": br.book_fk.id,
                "user_id": br.user_fk.id,
                "status": br.status,
                "requested_at": br.requested_at,
                "approved_at": br.approved_at,
                "returned_at": br.returned_at,
            },
            "status_code": 200
        }, status=status.HTTP_200_OK)