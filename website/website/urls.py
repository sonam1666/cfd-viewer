from django.urls import path

from viewer.views import home

urlpatterns = [
    path("", home),
]