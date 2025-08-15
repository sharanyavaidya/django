from django.urls import path
from directory import views

urlpatterns = [
    path('home', views.home),
    path('class', views.classmates),  # Use the new name here
]
