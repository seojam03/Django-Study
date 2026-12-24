from django.urls import path
from myself import views

urlpatterns = [
    path('', views.result, name='result'),
]