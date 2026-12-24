from django.urls import path
from search_restaurant import views

urlpatterns = [
    path('list/', views.list, name='list'),
    path('create/', views.create, name='restaurant_create'),
    path('update/<int:restaurant_id>/', views.update, name='restaurant_update'),
]