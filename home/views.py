from django.shortcuts import render
from .models import HomePages, AboutPages, Menu, Chefs

def home_page(request):
    home = HomePages.objects.all()
    return render(request, 'index.html', {'home': home})


def about_page(request):
    about = AboutPages.objects.all()
    return render(request, 'index.html', {'about': about})


def menu_list(request):
    menus = Menu.objects.all()
    return render(request, 'index.html', {'menus': menus})


def chefs_list(request):
    chefs = Chefs.objects.all()
    return render(request, 'index.html', {'chefs': chefs})
