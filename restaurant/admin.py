from django.contrib import admin
from .models import MenuItem


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    """Admin interface untuk MenuItem"""
    list_display = ['name', 'price', 'description']
    list_filter = ['price']
    search_fields = ['name', 'description']
    ordering = ['name']
