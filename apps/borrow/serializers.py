from rest_framework import serializers
from . models import *




class BorrowRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = BorrowRequest
        fields = "__all__"
        read_only_fields = ["user", "status", "requested_at", "approved_at", "returned_at"]


class BorrowStatusUpdateSerializer(serializers.Serializer):
    status = serializers.ChoiceField(choices=[
        "APPROVED",
        "REJECTED",
        "RETURNED"
    ])