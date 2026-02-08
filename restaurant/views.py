from django.shortcuts import render, get_object_or_404
from .models import MenuItem


def home(request):
    """Halaman beranda"""
    return render(request, 'restaurant/home.html')


def about(request):
    """Halaman About"""
    return render(request, 'restaurant/about.html')


def menu(request):
    """Halaman menu - menampilkan semua item menu dalam urutan abjad"""
    menu_items = MenuItem.objects.all().order_by('name')
    context = {
        'menu_items': menu_items
    }
    return render(request, 'restaurant/menu.html', context)


def menu_item(request, pk):
    """Halaman detail menu item"""
    item = get_object_or_404(MenuItem, pk=pk)
    context = {
        'item': item
    }
    return render(request, 'restaurant/menu_item.html', context)


def book(request):
    """Halaman Book/Reservasi"""
    return render(request, 'restaurant/book.html')
