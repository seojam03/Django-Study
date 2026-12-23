from django.urls import include, path
from first import views

urlpatterns = [
    path('', views.index, name='index'),
    path('select/', views.select, name='select'),
    path('result/', views.result, name='result'),

    path('self/<str:param>/', views.self, name='self'),
]