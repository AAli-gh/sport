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
import jwt
import time
from django.shortcuts import get_object_or_404, redirect
from rest_framework import mixins, generics
from rest_framework.exceptions import AuthenticationFailed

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
            token = {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
            user.refresh_token = str(refresh)
            user.save()
            return Response({
                "user": UserSerializer(user, context=self.get_serializer_context()).data,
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

            return Response({
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            })

        except AuthenticationFailed as e:
            # Handle authentication-related errors
            return Response({'error': 'Authentication failed'}, status=status.HTTP_401_UNAUTHORIZED)
        
        except Exception as e:
            # Handle generic exceptions
            return Response({'error': 'An unexpected error occurred'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
