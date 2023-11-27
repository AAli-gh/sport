from rest_framework import serializers
from .models import profile 
from django.contrib.auth.hashers import make_password
from django.contrib.auth import authenticate
from django.contrib.auth.models import User



 
# User Serializer
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = profile
        fields = ('id', 'username', 'email')


# Register Serializer
class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = profile
        fields = ('email','username','password')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User.objects.create_user(validated_data['username'], validated_data['email'], validated_data['password'])
        validated_data['password'] = make_password(validated_data['password'])
        return super(RegisterSerializer, self).create(validated_data)
        
        

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField() 
    password = serializers.CharField()

    def validate(self, data):
        username = data.get('username')
        password = data.get('password')

        user = authenticate(self.context['request'], username=username, password=password)

        if user and user.is_active:
            data['user'] = user
            return data
        raise serializers.ValidationError("Incorrect username or password")

