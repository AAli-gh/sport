from rest_framework import serializers
from .models import profile 
from django.contrib.auth.hashers import make_password
from django.contrib.auth import authenticate
from django.contrib.auth.models import User


# class user_serializer(serializers.ModelSerializer) :
    # class Meta :
        # model = profile 
        # fields =('__all__')
        # extra_kwargs = {'password': {'write_only': True}}
    
    # def create(self, validated_data):
        
        # validated_data['password'] = make_password(validated_data['password'])
        # return super(user_serializer, self).create(validated_data)
 


# User Serializer
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = profile
        fields = ('id', 'username', 'email','phone_number','confirm')


# Register Serializer
class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = profile
        fields = ('email','username','name','phone_number','password')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User.objects.create_user(validated_data['username'], validated_data['email'], validated_data['password'])
        validated_data['password'] = make_password(validated_data['password'])
        return super(RegisterSerializer, self).create(validated_data)
        
        

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()

    def create(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Incorrect Username or Password")

