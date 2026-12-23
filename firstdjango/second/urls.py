from django.urls import path
from second import views

urlpatterns = [
    path('', views.result, name='result'),
] 