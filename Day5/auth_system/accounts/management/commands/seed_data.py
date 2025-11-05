from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group
from accounts.models import CustomUser
from shop.models import Product


class Command(BaseCommand):
    help = 'Seed database with sample data'

    def handle(self, *args, **kwargs):
        # Tạo users
        admin_user, created = CustomUser.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@example.com',
                'first_name': 'Admin',
                'last_name': 'User',
                'is_staff': True,
                'is_superuser': True,
            }
        )
        if created:
            admin_user.set_password('admin123')
            admin_user.save()
            admin_group = Group.objects.get(name='Admin')
            admin_user.groups.add(admin_group)
            self.stdout.write(self.style.SUCCESS(f'Created admin user: admin / admin123'))

        staff_user, created = CustomUser.objects.get_or_create(
            username='staff',
            defaults={
                'email': 'staff@example.com',
                'first_name': 'Staff',
                'last_name': 'User',
                'is_staff': True,
            }
        )
        if created:
            staff_user.set_password('staff123')
            staff_user.save()
            staff_group = Group.objects.get(name='Staff')
            staff_user.groups.add(staff_group)
            self.stdout.write(self.style.SUCCESS(f'Created staff user: staff / staff123'))

        customer_user, created = CustomUser.objects.get_or_create(
            username='customer',
            defaults={
                'email': 'customer@example.com',
                'first_name': 'Customer',
                'last_name': 'User',
            }
        )
        if created:
            customer_user.set_password('customer123')
            customer_user.save()
            customer_group = Group.objects.get(name='Customer')
            customer_user.groups.add(customer_group)
            self.stdout.write(self.style.SUCCESS(f'Created customer user: customer / customer123'))

        # Tạo products
        products_data = [
            {'name': 'Laptop Dell XPS 15', 'description': 'Powerful laptop for developers', 'price': 1500.00, 'stock': 10},
            {'name': 'iPhone 15 Pro', 'description': 'Latest iPhone model', 'price': 999.00, 'stock': 20},
            {'name': 'Sony WH-1000XM5', 'description': 'Noise-cancelling headphones', 'price': 399.00, 'stock': 15},
            {'name': 'MacBook Pro M3', 'description': 'Apple Silicon powered laptop', 'price': 2499.00, 'stock': 8},
            {'name': 'Samsung Galaxy S24', 'description': 'Flagship Android phone', 'price': 899.00, 'stock': 25},
            {'name': 'iPad Pro 12.9"', 'description': 'Professional tablet', 'price': 1099.00, 'stock': 12},
            {'name': 'AirPods Pro', 'description': 'Wireless earbuds with ANC', 'price': 249.00, 'stock': 30},
            {'name': 'Magic Mouse', 'description': 'Apple wireless mouse', 'price': 79.00, 'stock': 50},
        ]

        for product_data in products_data:
            product, created = Product.objects.get_or_create(
                name=product_data['name'],
                defaults=product_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created product: {product.name}'))

        self.stdout.write(self.style.SUCCESS('Database seeded successfully!'))
