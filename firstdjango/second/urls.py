from django.urls import path
from second import views

urlpatterns = [
    path('', views.result, name='result'),
    path('list/', views.list, name='list'),
    path('create/', views.create, name='create'),
    path('confirm/', views.confirm, name='confirm'),
] 