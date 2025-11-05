from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from shop.models import Product


class Command(BaseCommand):
    help = 'Setup user groups and permissions'

    def handle(self, *args, **kwargs):
        # Tạo groups
        admin_group, _ = Group.objects.get_or_create(name='Admin')
        staff_group, _ = Group.objects.get_or_create(name='Staff')
        customer_group, _ = Group.objects.get_or_create(name='Customer')

        # Get content type cho Product model
        product_ct = ContentType.objects.get_for_model(Product)

        # Get permissions
        view_product = Permission.objects.get(codename='view_product', content_type=product_ct)
        add_product = Permission.objects.get(codename='add_product', content_type=product_ct)
        change_product = Permission.objects.get(codename='change_product', content_type=product_ct)
        delete_product = Permission.objects.get(codename='delete_product', content_type=product_ct)

        # Admin: tất cả permissions
        admin_group.permissions.set([view_product, add_product, change_product, delete_product])

        # Staff: xem và sửa
        staff_group.permissions.set([view_product, change_product])

        # Customer: chỉ xem
        customer_group.permissions.set([view_product])

        self.stdout.write(self.style.SUCCESS('Successfully created groups and permissions'))
