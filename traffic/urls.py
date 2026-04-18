# urls.py remains the same as the previous answer
from django.urls import path
from . import views

urlpatterns = [
    path('', views.intersection_list, name='intersection_list'),
    path('intersection/<int:intersection_id>/', views.intersection_detail, name='intersection_detail'),
    path('approach/<int:approach_id>/clear_vehicles/', views.clear_vehicles, name='clear_vehicles'),
]