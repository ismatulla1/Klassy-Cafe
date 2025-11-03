from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_page, name='home'),
    path('about/', views.about_page, name='about'),
    path('menu/', views.menu_list, name='menu_list'),
    path('chefs/', views.chefs_list, name='chefs_list'),
]
