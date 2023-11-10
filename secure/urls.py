from django.urls import path
from secure import views
from django.urls import include, path
from rest_framework import routers
from .views import *
from . import views
from rest_framework_simplejwt import views as jwt_views
from django.urls import path



router = routers.DefaultRouter()

router.register(r'sign_up', user1)
router.register(r'view_all', view_all)
# router.register('login', LoginAPI.as_view())


urlpatterns = [
    path('UserProfileAPIView/', UserProfileAPIView.as_view(), name='UserProfileAPIView'),
    path('sending_email/', sending_email.as_view(), name='sending_email'),
    path('login/', Login.as_view(), name='login'),
    path('sign_up2/', Register.as_view(), name='sign_up'),
    path('register/',views.user1.as_view, name ='register'),
    path('all/',views.view_all.as_view, name ='all'), 
    path('', include(router.urls)),
    path('token/', jwt_views.TokenObtainPairView.as_view(), name='login'),
]



