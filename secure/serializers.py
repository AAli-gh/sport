from rest_framework import serializers
from .models import profile, Ticket, Exercise, WorkoutProgram, Article, Reservation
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

class TicketSerializers(serializers.ModelSerializer):
    class Meta:
        model =  Ticket
        fields = ('day_name', 'gender', 'Pool_price', 'Massage_price', 'quantity', 'start_time', 'end_time')
    
    def to_representation(self, instance):
        representation = super().to_representation(instance)
        quantity = representation.get('quantity', 0)

        # Modify the output based on the quantity value
        representation['is_sold_out'] = quantity == 0
        representation['availability_status'] = 'Sold Out' if quantity == 0 else 'Available'

        return representation


class ExerciseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exercise
        fields = '__all__'


class WorkoutProgramSerializer(serializers.ModelSerializer):
    exercises_detail = ExerciseSerializer(source='exercises', many=True, read_only=True)

    class Meta:
        model = WorkoutProgram
        fields = '__all__'


class ArticleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = '__all__'


class ReservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = '__all__'