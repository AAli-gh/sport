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


class user1(CreateModelMixin, GenericViewSet):

    queryset = get_user_model().objects.all()
    serializer_class = RegisterSerializer

class view_all(viewsets.ModelViewSet):   
    queryset =  profile.objects.all()
    serializer_class = UserSerializer


class Register(generics.GenericAPIView):
    serializer_class = RegisterSerializer

    def post(self, request, *args, **kwargs):
        try:
            serializer = self.get_serializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            user = serializer.save()
            
            # Generate a JWT token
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
            # Handle any API exceptions that were raised during execution
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            # Handle any other exceptions that were raised during execution
            return Response({"error": "An unexpected error occurred"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
   


class Login(generics.GenericAPIView):
    serializer_class = AuthTokenSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        refresh = RefreshToken.for_user(user)
        # user = request.user
        # serialized_user = UserSerializer(user)

        return Response({
            # 'user info': str(serialized_user.data),
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        })




class sending_email(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        SECRET_KEY = 'my-secret-key'
        payload = {'email': user.email, 'is_confirmed': False}
        expiration_time = 60 * 60 
        token = jwt.encode({'exp': int(time.time()) + expiration_time, **payload}, SECRET_KEY, algorithm='HS256')
        CONFIRMATION_URL = f'http://127.0.0.1:8000/api/secure/UserProfileAPIViewjwt={token.decode()}'
        subject = 'Subject of the Email'
        message = f"""welcome
        Please click this link to confirm your account: {CONFIRMATION_URL} """
        from_email = 'aliemailsenderpy@gmail.com' # Your email address
        recipient_list = [user.email] # The list of recipient email addresses
        send_mail(subject, message, from_email, recipient_list)

        return Response({"detail": f"Email sent for User {user.username}  confirm : {CONFIRMATION_URL} "})


class UserProfileAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user_id = request.user.id
        user = profile.objects.get(id=user_id)
        user.confirm = True 
        user.save()
        serialized_user = UserSerializer(user)
        return Response({
            "detail":f"wellcome you are confirmed",
            })
    

