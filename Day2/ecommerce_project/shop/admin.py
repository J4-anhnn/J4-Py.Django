"""
Django Admin configuration cho shop app
Đăng ký và tùy chỉnh hiển thị cho các models
"""

from django.contrib import admin
from .models import Category, Product, Order, OrderItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """
    Admin cho Category model
    - Hiển thị: name, slug, created_at
    - Tìm kiếm: name, description
    - Filter: created_at
    - Prepopulated slug từ name
    """
    list_display = ['name', 'slug', 'created_at', 'updated_at']
    list_filter = ['created_at', 'updated_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['name']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """
    Admin cho Product model
    - Hiển thị: name, category, price, stock, is_active
    - Tìm kiếm: name, description
    - Filter: category, is_active, created_at
    - Prepopulated slug từ name
    """
    list_display = ['name', 'category', 'price', 'stock', 'is_active', 'created_at']
    list_filter = ['category', 'is_active', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['price', 'stock', 'is_active']
    ordering = ['-created_at']
    list_per_page = 20


class OrderItemInline(admin.TabularInline):
    """
    Inline admin cho OrderItem
    Hiển thị items của order ngay trong Order admin page
    """
    model = OrderItem
    extra = 1
    raw_id_fields = ['product']
    fields = ['product', 'quantity', 'price']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """
    Admin cho Order model
    - Hiển thị: order id, user, status, total_amount, created_at
    - Tìm kiếm: user username, shipping_address
    - Filter: status, created_at
    - Inline: OrderItem (hiển thị items trong order)
    """
    list_display = ['id', 'user', 'status', 'total_amount', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['user__username', 'user__email', 'shipping_address']
    list_editable = ['status']
    ordering = ['-created_at']
    inlines = [OrderItemInline]
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Thông tin đơn hàng', {
            'fields': ('user', 'status', 'total_amount')
        }),
        ('Địa chỉ và ghi chú', {
            'fields': ('shipping_address', 'notes')
        }),
        ('Thời gian', {
            'fields': ('created_at', 'updated_at')
        }),
    )


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    """
    Admin cho OrderItem model
    - Hiển thị: order, product, quantity, price
    - Tìm kiếm: product name, order id
    - Filter: order
    """
    list_display = ['order', 'product', 'quantity', 'price', 'get_total']
    list_filter = ['order__status']
    search_fields = ['product__name', 'order__id']
    raw_id_fields = ['order', 'product']
    
    def get_total(self, obj):
        """Hiển thị tổng tiền của item"""
        return f"{obj.get_total():.2f}"
    get_total.short_description = 'Tổng tiền'


# Tùy chỉnh Django Admin site headers
admin.site.site_header = "E-commerce Admin"
admin.site.site_title = "E-commerce Admin Portal"
admin.site.index_title = "Chào mừng đến với E-commerce Admin"
