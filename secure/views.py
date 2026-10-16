from rest_framework.response import Response
from rest_framework import viewsets
from .models import profile, Ticket, Exercise, WorkoutProgram, Article, Reservation
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import (
    UserSerializer, RegisterSerializer, LoginSerializer, TicketSerializers,
    ExerciseSerializer, WorkoutProgramSerializer, ArticleSerializer, ReservationSerializer
)
from rest_framework.exceptions import APIException
from rest_framework import  permissions, status
from rest_framework.permissions import IsAuthenticated,IsAdminUser
from rest_framework.views import APIView
from django.core.mail import send_mail 
from django.http import Http404
import time
from rest_framework import serializers
from django.core.exceptions import ObjectDoesNotExist
from rest_framework import mixins, generics
from rest_framework.exceptions import AuthenticationFailed
from datetime import datetime
import pytz
from django.db import IntegrityError
from django.core.cache import cache
from datetime import date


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
            expiration_timestamp = refresh.access_token['exp']

            tehran_timezone = pytz.timezone('Asia/Tehran')
            expiration_datetime_utc = datetime.utcfromtimestamp(expiration_timestamp)
            expiration_datetime_teheran = expiration_datetime_utc.replace(tzinfo=pytz.utc).astimezone(tehran_timezone)
            expiration_time_teheran = expiration_datetime_teheran.strftime('%H:%M:%S %Z')
            token = {
                'access': access_token,
                'expires_at': expiration_time_teheran,
            }

            user.refresh_token = access_token
            user.save()

            return Response({
                "token": token,
            })
        except APIException as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except IntegrityError as e:
            return Response({"error":"IntegrityError occurred !!"})
        except Exception as e:
            return Response({"error": "An unexpected error occurred"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


    
          
class Login(mixins.CreateModelMixin, viewsets.GenericViewSet):
    serializer_class = LoginSerializer
    def create(self, request, *args, **kwargs):
        try:
            rate_limit_key = f'rate_limit:{request.data.get("username")}' 
            request_count = cache.get(rate_limit_key, 0)
            if request_count >= 5: 
                return Response({'error': 'Too Many Requests'}, status=status.HTTP_429_TOO_MANY_REQUESTS)

            serializer = self.get_serializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            user = serializer.validated_data['user']
            refresh = RefreshToken.for_user(user)

            expiration_timestamp = refresh.access_token['exp']
            tehran_timezone = pytz.timezone('Asia/Tehran')
            expiration_datetime_utc = datetime.utcfromtimestamp(expiration_timestamp)
            expiration_datetime_teheran = expiration_datetime_utc.replace(tzinfo=pytz.utc).astimezone(tehran_timezone)
            expiration_time_teheran = expiration_datetime_teheran.strftime('%H:%M:%S %Z')

            
            cache.set(rate_limit_key, request_count + 1, 160)  

            return Response({
                'access': str(refresh.access_token),
                'expires_at': expiration_time_teheran,
            })
        except ObjectDoesNotExist:
            raise Http404("User profile not found")
        except AuthenticationFailed:
            return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
        except serializers.ValidationError as e:
            return Response({'error': 'Bad Request', 'details': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'error': 'An unexpected error occurred'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class Getuser(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        try:
            user_profile = profile.objects.get(id=request.user.id)
            serialized_user = UserSerializer(user_profile).data

            return Response({
                "data": serialized_user,
            })
        except profile.DoesNotExist:
            return Response({
                "error": "User profile not found"
            }, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'error': 'An unexpected error occurred'})
        
        
#اگه تعداد صفر بود بزنه ترو
class TicketShop(mixins.CreateModelMixin, viewsets.GenericViewSet):
    permission_classes = [IsAdminUser]
    queryset = Ticket.objects.all()
    serializer_class = TicketSerializers

    def create(self, request, *args, **kwargs):
        day_name = request.data.get('day_name')
        gender = request.data.get('gender')

        # Check if the provided day_name and gender combination is valid
        if not self.is_valid_combination(day_name, gender):
            return Response({"error": "Invalid combination of day_name and gender"}, status=status.HTTP_400_BAD_REQUEST)

        # Check if a ticket with the given day_name and gender already exists
        existing_ticket = Ticket.objects.filter(day_name=day_name, gender=gender).first()

        if existing_ticket:
            # If it exists, update the existing ticket
            serializer = self.get_serializer(existing_ticket, data=request.data)
        else:
            # If it doesn't exist, create a new ticket
            serializer = self.get_serializer(data=request.data)

        try:
            serializer.is_valid(raise_exception=True)
            serializer.save()

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except IntegrityError as e:
            return Response({"error":"IntegrityError occurred !!"})
        
        except serializers.ValidationError as e:
            return Response({"error": f"Validation error: {str(e.detail)}"}, status=status.HTTP_400_BAD_REQUEST)
        
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


    def is_valid_combination(self, day_name, gender):
        # Define valid combinations based on your requirements
        valid_combinations = {
            'شنبه': 'M',
            'دوشنبه': 'M',
            'چهارشنبه': 'M',
            'یکشنبه': 'F',
            'سه شنبه': 'F',
            'پنج شنبه': 'F',
            'جمعه': 'MF',
        }
        return gender in valid_combinations.get(day_name, '')
        





class ticketshop_get(mixins.ListModelMixin, viewsets.GenericViewSet): 

    queryset= Ticket.objects.all()
    serializer_class = TicketSerializers
    def list(self, request, *args, **kwargs):
        try:
            # Your existing logic for listing tickets
            queryset = self.filter_queryset(self.get_queryset())
            serializer = self.get_serializer(queryset, many=True)
            return Response(serializer.data)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class ExerciseViewSet(viewsets.ModelViewSet):
    queryset = Exercise.objects.all()
    serializer_class = ExerciseSerializer


class WorkoutProgramViewSet(viewsets.ModelViewSet):
    queryset = WorkoutProgram.objects.all()
    serializer_class = WorkoutProgramSerializer


class ArticleViewSet(viewsets.ModelViewSet):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer


class ReservationViewSet(viewsets.ModelViewSet):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer