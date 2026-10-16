from django.urls import path
from secure import views
from django.urls import include, path
from rest_framework import routers
from .views import *
from . import views
from rest_framework_simplejwt import views as jwt_views
from django.urls import path



router = routers.DefaultRouter()


router.register(r'view_all', view_all)
router.register(r'sign_up', sign_up ,basename='sign_up')
router.register(r'Login', Login ,basename='Login')
router.register(r'TicketShop',TicketShop ,basename='TicketShop')
router.register(r'ticketshop_get',ticketshop_get ,basename='ticketshop_get')
router.register(r'exercises', ExerciseViewSet, basename='exercises')
router.register(r'workout_programs', WorkoutProgramViewSet, basename='workout_programs')
router.register(r'articles', ArticleViewSet, basename='articles')
router.register(r'reservations', ReservationViewSet, basename='reservations')


urlpatterns = [
    path('Getuser/',Getuser.as_view(), name='Getuser'),
    path('', include(router.urls)),
]



    # path('UserProfileAPIView/', UserProfileAPIView.as_view(), name='UserProfileAPIView'),
    # path('sending_email/', sending_email.as_view(), name='sending_email'),