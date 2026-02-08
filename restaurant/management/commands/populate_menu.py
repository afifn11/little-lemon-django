"""
Management command untuk menambahkan sample menu items
Jalankan dengan: python manage.py populate_menu
"""
from django.core.management.base import BaseCommand
from restaurant.models import MenuItem


class Command(BaseCommand):
    help = 'Populate database with sample menu items'

    def handle(self, *args, **kwargs):
        # Hapus data lama jika ada
        MenuItem.objects.all().delete()
        
        # Data sample menu items
        menu_items = [
            {
                'name': 'Bruschetta',
                'price': 8.50,
                'description': 'Grilled bread rubbed with garlic and topped with diced tomatoes, fresh basil, and olive oil. A classic Italian appetizer that brings the flavors of the Mediterranean to your table.',
            },
            {
                'name': 'Calamari',
                'price': 11.00,
                'description': 'Crispy fried calamari rings served with marinara sauce and lemon wedges. A popular seafood appetizer that is sure to delight.',
            },
            {
                'name': 'Greek Salad',
                'price': 12.00,
                'description': 'Our famous Greek salad of crispy lettuce, peppers, olives, and our Chicago-style feta cheese. Garnished with crispy onion and salty capers.',
            },
            {
                'name': 'Grilled Fish',
                'price': 18.00,
                'description': 'Fresh catch of the day grilled to perfection with lemon and herbs. Served with seasonal vegetables and your choice of rice or potatoes.',
            },
            {
                'name': 'Hummus',
                'price': 6.50,
                'description': 'Creamy chickpea dip blended with tahini, garlic, and lemon juice. Served with warm pita bread and fresh vegetables.',
            },
            {
                'name': 'Lamb Chops',
                'price': 22.00,
                'description': 'Tender lamb chops marinated in Mediterranean spices and grilled to your preference. Served with mint sauce and roasted vegetables.',
            },
            {
                'name': 'Lemon Dessert',
                'price': 7.00,
                'description': 'This comes straight from grandma\'s recipe book. Every last ingredient has been sourced and is as authentic as can be imagined. A refreshing end to your meal.',
            },
            {
                'name': 'Moussaka',
                'price': 15.50,
                'description': 'Traditional Greek casserole with layers of eggplant, ground meat, and béchamel sauce. Baked to golden perfection.',
            },
            {
                'name': 'Pasta Carbonara',
                'price': 14.50,
                'description': 'Classic Italian pasta with eggs, cheese, pancetta, and black pepper. Rich, creamy, and absolutely delicious.',
            },
            {
                'name': 'Seafood Paella',
                'price': 24.00,
                'description': 'Spanish rice dish with fresh seafood including shrimp, mussels, and calamari. Flavored with saffron and Mediterranean spices.',
            },
            {
                'name': 'Spanakopita',
                'price': 10.00,
                'description': 'Traditional Greek spinach pie with feta cheese wrapped in crispy phyllo pastry. A vegetarian delight.',
            },
            {
                'name': 'Tzatziki',
                'price': 5.50,
                'description': 'Cool and creamy yogurt dip with cucumber, garlic, and dill. Perfect accompaniment to any Mediterranean dish.',
            },
        ]
        
        # Buat menu items
        for item_data in menu_items:
            MenuItem.objects.create(**item_data)
            self.stdout.write(
                self.style.SUCCESS(f'Created menu item: {item_data["name"]}')
            )
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {len(menu_items)} menu items!')
        )
