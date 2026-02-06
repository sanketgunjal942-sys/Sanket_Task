from rest_framework import serializers

from . models import *



class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(style={'input_type': 'text'}, write_only=True)
    class Meta:
        model=User
        fields=['username','email','password','role']


    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data.get("email"),
            password=validated_data["password"],
            role=validated_data.get("role", "STUDENT"),
        )
        return user
    

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        try:
            user = User.objects.get(email=data['email'])
        except User.DoesNotExist:
            raise serializers.ValidationError("Invalid email or password")

        if not user.check_password(data['password']):
            raise serializers.ValidationError("Invalid email or password")

        if not user.is_active:
            raise serializers.ValidationError("User account disabled")

        data['user'] = user
        return data
    


class AuthorsSerializer(serializers.ModelSerializer):
    class Meta:
        model=Author
        fields="__all__"


class GeneresSerializer(serializers.ModelSerializer):
    class Meta:
        model=Genre
        fields="__all__"