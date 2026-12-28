from django.urls import path
from search_restaurant import views

urlpatterns = [
    path('list/', views.list, name='restaurant_list'),
    path('create/', views.create, name='restaurant_create'),
    path('update/<int:restaurant_id>/', views.update, name='restaurant_update'),
    path('detail/<int:restaurant_id>/', views.detail, name='restaurant_detail'),
    path('delete/<int:restaurant_id>/', views.delete, name='restaurant_delete'),
]