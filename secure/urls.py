from django.urls import path
from secure import views
from django.urls import include, path
from rest_framework import routers
from .views import *
from . import views
from rest_framework_simplejwt import views as jwt_views
from django.urls import path



router = routers.DefaultRouter()

# router.register(r'Login',Login , basename='login')
router.register(r'view_all', view_all)
router.register(r'sign_up', sign_up ,basename='sign_up')
router.register(r'Login', Login ,basename='Login')


urlpatterns = [

    # path('sign_up/', sign_up.as_view(), name='sign_up'),

    path('', include(router.urls)),
]



    # path('UserProfileAPIView/', UserProfileAPIView.as_view(), name='UserProfileAPIView'),
    # path('sending_email/', sending_email.as_view(), name='sending_email'),