from django.urls import path
from search_restaurant import views

urlpatterns = [
    path('list/', views.list, name='restaurant_list'),
    path('create/', views.create, name='restaurant_create'),
    path('update/<int:restaurant_id>/', views.update, name='restaurant_update'),
    path('detail/<int:restaurant_id>/', views.detail, name='restaurant_detail'),
    path('delete/<int:restaurant_id>/', views.delete, name='restaurant_delete'),

    path('restaurant/<int:restaurant_id>/review/create/', views.review_create, name='review_create'),
    path('restaurant/<int:restaurant_id>/review/delete/<int:review_id>', views.review_delete, name='review_delete'),
    path('review/list/', views.review_list, name='review_list'),
]