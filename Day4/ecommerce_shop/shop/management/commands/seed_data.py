from django.core.management.base import BaseCommand
from shop.models import Category, Product
from decimal import Decimal


class Command(BaseCommand):
    help = 'Seeds the database with sample data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding database...')

        # Clear existing data
        Product.objects.all().delete()
        Category.objects.all().delete()

        # Create categories
        categories_data = [
            {'name': 'Electronics', 'description': 'Gadgets and electronic devices'},
            {'name': 'Clothing', 'description': 'Fashion and apparel'},
            {'name': 'Books', 'description': 'Books and literature'},
            {'name': 'Home & Kitchen', 'description': 'Home appliances and kitchenware'},
            {'name': 'Sports', 'description': 'Sports equipment and accessories'},
            {'name': 'Toys', 'description': 'Toys and games for all ages'},
        ]

        categories = {}
        for cat_data in categories_data:
            category = Category.objects.create(**cat_data)
            categories[cat_data['name']] = category
            self.stdout.write(f'Created category: {category.name}')

        # Create products
        products_data = [
            # Electronics
            {'name': 'Wireless Headphones', 'category': 'Electronics', 'price': 79.99, 'stock': 50, 'is_featured': True,
             'description': 'Premium wireless headphones with noise cancellation and superior sound quality.'},
            {'name': 'Smart Watch', 'category': 'Electronics', 'price': 199.99, 'stock': 30, 'is_featured': True,
             'description': 'Feature-packed smartwatch with fitness tracking and notifications.'},
            {'name': 'Bluetooth Speaker', 'category': 'Electronics', 'price': 49.99, 'stock': 75,
             'description': 'Portable Bluetooth speaker with amazing bass and 12-hour battery life.'},
            {'name': 'Laptop Stand', 'category': 'Electronics', 'price': 39.99, 'stock': 100,
             'description': 'Ergonomic laptop stand for better posture and productivity.'},
            {'name': 'USB-C Hub', 'category': 'Electronics', 'price': 29.99, 'stock': 0,
             'description': '7-in-1 USB-C hub with HDMI, USB ports, and SD card reader.'},

            # Clothing
            {'name': 'Cotton T-Shirt', 'category': 'Clothing', 'price': 19.99, 'stock': 200, 'is_featured': True,
             'description': 'Comfortable 100% cotton t-shirt available in multiple colors.'},
            {'name': 'Denim Jeans', 'category': 'Clothing', 'price': 59.99, 'stock': 80,
             'description': 'Classic fit denim jeans with premium quality fabric.'},
            {'name': 'Winter Jacket', 'category': 'Clothing', 'price': 129.99, 'stock': 40,
             'description': 'Warm and stylish winter jacket perfect for cold weather.'},
            {'name': 'Running Shoes', 'category': 'Clothing', 'price': 89.99, 'stock': 60, 'is_featured': True,
             'description': 'Lightweight running shoes with excellent cushioning and support.'},

            # Books
            {'name': 'Python Programming', 'category': 'Books', 'price': 44.99, 'stock': 50,
             'description': 'Comprehensive guide to Python programming for beginners and experts.'},
            {'name': 'Django for Beginners', 'category': 'Books', 'price': 39.99, 'stock': 45, 'is_featured': True,
             'description': 'Learn Django web development from scratch with practical examples.'},
            {'name': 'The Pragmatic Programmer', 'category': 'Books', 'price': 49.99, 'stock': 35,
             'description': 'Essential reading for software developers and programmers.'},

            # Home & Kitchen
            {'name': 'Coffee Maker', 'category': 'Home & Kitchen', 'price': 79.99, 'stock': 40,
             'description': 'Programmable coffee maker with auto-brew feature.'},
            {'name': 'Blender', 'category': 'Home & Kitchen', 'price': 64.99, 'stock': 55, 'is_featured': True,
             'description': 'Powerful blender perfect for smoothies and food processing.'},
            {'name': 'Kitchen Knife Set', 'category': 'Home & Kitchen', 'price': 89.99, 'stock': 25,
             'description': 'Professional 8-piece kitchen knife set with wooden block.'},

            # Sports
            {'name': 'Yoga Mat', 'category': 'Sports', 'price': 24.99, 'stock': 100,
             'description': 'Non-slip yoga mat with extra cushioning for comfort.'},
            {'name': 'Dumbbell Set', 'category': 'Sports', 'price': 149.99, 'stock': 20, 'is_featured': True,
             'description': 'Adjustable dumbbell set from 5 to 50 pounds.'},
            {'name': 'Tennis Racket', 'category': 'Sports', 'price': 119.99, 'stock': 15,
             'description': 'Professional tennis racket with carbon fiber frame.'},

            # Toys
            {'name': 'LEGO Building Set', 'category': 'Toys', 'price': 59.99, 'stock': 70, 'is_featured': True,
             'description': 'Creative LEGO building set with 1000+ pieces.'},
            {'name': 'Remote Control Car', 'category': 'Toys', 'price': 44.99, 'stock': 50,
             'description': 'High-speed remote control car for indoor and outdoor fun.'},
            {'name': 'Board Game Collection', 'category': 'Toys', 'price': 34.99, 'stock': 60,
             'description': 'Classic board game collection for family fun nights.'},
        ]

        for product_data in products_data:
            category_name = product_data.pop('category')
            product_data['category'] = categories[category_name]
            product_data['price'] = Decimal(str(product_data['price']))
            
            product = Product.objects.create(**product_data)
            self.stdout.write(f'Created product: {product.name}')

        self.stdout.write(self.style.SUCCESS(f'\nSuccessfully seeded database!'))
        self.stdout.write(self.style.SUCCESS(f'Categories: {Category.objects.count()}'))
        self.stdout.write(self.style.SUCCESS(f'Products: {Product.objects.count()}'))
