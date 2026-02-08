from django.db import models


class MenuItem(models.Model):
    """Model untuk item menu restoran"""
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    description = models.TextField()
    image = models.ImageField(upload_to='menu_images/', blank=True, null=True)
    
    class Meta:
        ordering = ['name']  # Urutan abjad berdasarkan nama
        verbose_name = 'Menu Item'
        verbose_name_plural = 'Menu Items'
    
    def __str__(self):
        return self.name
