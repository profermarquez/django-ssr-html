from django.urls import path
from . import views

urlpatterns = [
    path('', views.pokemon_list, name='pokemon_list'),
    path('detail/<int:pk>/', views.pokemon_detail, name='pokemon_detail'),
]