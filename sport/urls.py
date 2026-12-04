from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView

urlpatterns = [
    path("", TemplateView.as_view(template_name="home/index.html"), name="home"),
    path("api/secure/", include("secure.urls")),
    path("api/club/", include("club.urls")),
    path("admin/", admin.site.urls),
]
