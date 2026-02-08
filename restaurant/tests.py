from django.test import TestCase
from .models import MenuItem


class MenuItemTestCase(TestCase):
    """Test case untuk MenuItem model"""
    
    def setUp(self):
        MenuItem.objects.create(
            name="Test Dish",
            price=10.99,
            description="Test description"
        )
    
    def test_menu_item_creation(self):
        """Test bahwa menu item dapat dibuat"""
        item = MenuItem.objects.get(name="Test Dish")
        self.assertEqual(item.price, 10.99)
        self.assertEqual(item.description, "Test description")
