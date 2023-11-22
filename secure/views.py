from rest_framework.response import Response
from rest_framework import viewsets
from .models import profile
from rest_framework.mixins import CreateModelMixin 
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.generics import GenericAPIView
from django.contrib.auth import get_user_model
from rest_framework.viewsets import GenericViewSet
from rest_framework.authtoken.serializers import AuthTokenSerializer
from .serializers import UserSerializer, RegisterSerializer
from rest_framework.exceptions import APIException
from rest_framework import generics, permissions, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from django.core.mail import send_mail 
import time
from django.shortcuts import get_object_or_404, redirect
from rest_framework import mixins, generics
from rest_framework.exceptions import AuthenticationFailed
from datetime import datetime


class view_all(mixins.ListModelMixin, viewsets.GenericViewSet):   
    queryset =  profile.objects.all()
    serializer_class = UserSerializer
    
    
    
class sign_up(mixins.CreateModelMixin, viewsets.GenericViewSet):
    serializer_class = RegisterSerializer

    def create(self, request, *args, **kwargs):
        try:
            serializer = self.get_serializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            user = serializer.save()
            
     
            refresh = RefreshToken.for_user(user)
            access_token = str(refresh.access_token)

            # Get the expiration time from the payload
            expiration_timestamp = refresh.access_token['exp']
            expiration_datetime = datetime.utcfromtimestamp(expiration_timestamp)
            current_datetime = datetime.utcnow()
            token = {
                'access': access_token,
                'expires_at': expiration_datetime.strftime('%Y-%m-%d %H:%M:%S'),  # Include expiration time in the response
                'current_time': current_datetime.strftime('%Y-%m-%d %H:%M:%S'),
            }

            user.refresh_token = access_token
            user.save()

            return Response({
                "token": token,
            })
        except APIException as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": "An unexpected error occurred"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class Login(mixins.CreateModelMixin, viewsets.GenericViewSet):
    serializer_class = AuthTokenSerializer
    def create(self, request, *args, **kwargs):
        try:
            serializer = self.get_serializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            user = serializer.validated_data['user']
            refresh = RefreshToken.for_user(user)
            
            expiration_timestamp = refresh.access_token['exp']
            expiration_datetime = datetime.utcfromtimestamp(expiration_timestamp)
            current_datetime = datetime.utcnow()
            return Response({
                'access': str(refresh.access_token),
                'expires_at': expiration_datetime.strftime('%Y-%m-%d %H:%M:%S'), 
                'current_time': current_datetime.strftime('%Y-%m-%d %H:%M:%S'),
            })
            
        except AuthenticationFailed as e:
            return Response({'error': 'Authentication failed'}, status=status.HTTP_401_UNAUTHORIZED)
        except Exception as e:
            # Handle generic exceptions
            return Response({'error': 'An unexpected error occurred'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class RefreshJWT(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        try:
            # Refresh the access token
            refresh = RefreshToken.for_user(request.user)
            access_token = str(refresh.access_token)
            # Retrieve user details
            user_profile = profile.objects.get(id=request.user.id)
            serialized_user = UserSerializer(user_profile).data

            return Response({
                "token": access_token,
                "user": serialized_user,
            })
        except profile.DoesNotExist:
            return Response({
                "error": "User profile not found"
            }, status=status.HTTP_404_NOT_FOUND)

