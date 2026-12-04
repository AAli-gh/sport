from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [
    path('', TemplateView.as_view(template_name='home/index.html'), name='home'),
    path('api/secure/', include('secure.urls')),
    path('admin/', admin.site.urls),
]
