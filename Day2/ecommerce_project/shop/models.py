"""
Models cho hệ thống E-commerce
Bao gồm: Category, Product, Order, OrderItem
"""

from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from django.utils.text import slugify


class Category(models.Model):
    """
    Model Category - Danh mục sản phẩm
    - name: Tên danh mục (vd: Electronics, Fashion, Food)
    - slug: URL-friendly version của name (tự động tạo từ name)
    - description: Mô tả chi tiết về danh mục
    - created_at: Thời gian tạo (tự động)
    - updated_at: Thời gian cập nhật (tự động)
    """
    name = models.CharField(max_length=200, unique=True, verbose_name="Tên danh mục")
    slug = models.SlugField(unique=True, max_length=200, verbose_name="Slug")
    description = models.TextField(blank=True, verbose_name="Mô tả")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Ngày tạo")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Ngày cập nhật")

    class Meta:
        verbose_name = "Danh mục"
        verbose_name_plural = "Danh mục"
        ordering = ['name']

    def save(self, *args, **kwargs):
        """Override save để tự động tạo slug từ name"""
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Product(models.Model):
    """
    Model Product - Sản phẩm
    - name: Tên sản phẩm
    - slug: URL-friendly version của name
    - description: Mô tả chi tiết sản phẩm
    - price: Giá sản phẩm (DecimalField để chính xác với tiền)
    - stock: Số lượng tồn kho
    - category: Liên kết với Category (ForeignKey)
    - image: Hình ảnh sản phẩm (optional)
    - is_active: Sản phẩm có đang được bán không
    - created_at, updated_at: Timestamps
    """
    name = models.CharField(max_length=200, verbose_name="Tên sản phẩm")
    slug = models.SlugField(unique=True, max_length=200, verbose_name="Slug")
    description = models.TextField(verbose_name="Mô tả")
    price = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name="Giá"
    )
    stock = models.IntegerField(
        validators=[MinValueValidator(0)],
        default=0,
        verbose_name="Số lượng"
    )
    category = models.ForeignKey(
        Category, 
        on_delete=models.CASCADE,
        related_name='products',
        verbose_name="Danh mục"
    )
    image = models.ImageField(
        upload_to='products/%Y/%m/%d/',
        blank=True,
        null=True,
        verbose_name="Hình ảnh"
    )
    is_active = models.BooleanField(default=True, verbose_name="Đang bán")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Ngày tạo")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Ngày cập nhật")

    class Meta:
        verbose_name = "Sản phẩm"
        verbose_name_plural = "Sản phẩm"
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['slug']),
            models.Index(fields=['is_active', '-created_at']),
        ]

    def save(self, *args, **kwargs):
        """Override save để tự động tạo slug từ name"""
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    @property
    def is_in_stock(self):
        """Check xem sản phẩm còn hàng không"""
        return self.stock > 0


class Order(models.Model):
    """
    Model Order - Đơn hàng
    - user: Người đặt hàng (ForeignKey to User)
    - status: Trạng thái đơn hàng (pending, processing, shipped, delivered, cancelled)
    - total_amount: Tổng giá trị đơn hàng
    - shipping_address: Địa chỉ giao hàng
    - notes: Ghi chú thêm
    - created_at, updated_at: Timestamps
    """
    STATUS_CHOICES = [
        ('pending', 'Chờ xử lý'),
        ('processing', 'Đang xử lý'),
        ('shipped', 'Đã gửi hàng'),
        ('delivered', 'Đã giao hàng'),
        ('cancelled', 'Đã hủy'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='orders',
        verbose_name="Khách hàng"
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        verbose_name="Trạng thái"
    )
    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        verbose_name="Tổng tiền"
    )
    shipping_address = models.TextField(verbose_name="Địa chỉ giao hàng")
    notes = models.TextField(blank=True, verbose_name="Ghi chú")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Ngày đặt")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Ngày cập nhật")

    class Meta:
        verbose_name = "Đơn hàng"
        verbose_name_plural = "Đơn hàng"
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', '-created_at']),
            models.Index(fields=['status']),
        ]

    def __str__(self):
        return f"Đơn hàng #{self.id} - {self.user.username}"

    def calculate_total(self):
        """Tính tổng giá trị đơn hàng từ các OrderItem"""
        total = sum(item.get_total() for item in self.items.all())
        self.total_amount = total
        self.save()
        return total


class OrderItem(models.Model):
    """
    Model OrderItem - Chi tiết sản phẩm trong đơn hàng
    - order: Đơn hàng (ForeignKey to Order)
    - product: Sản phẩm (ForeignKey to Product)
    - quantity: Số lượng mua
    - price: Giá tại thời điểm mua (lưu lại để không bị ảnh hưởng khi giá sản phẩm thay đổi)
    """
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items',
        verbose_name="Đơn hàng"
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        verbose_name="Sản phẩm"
    )
    quantity = models.IntegerField(
        validators=[MinValueValidator(1)],
        default=1,
        verbose_name="Số lượng"
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Giá"
    )

    class Meta:
        verbose_name = "Chi tiết đơn hàng"
        verbose_name_plural = "Chi tiết đơn hàng"

    def __str__(self):
        return f"{self.quantity} x {self.product.name}"

    def get_total(self):
        """Tính tổng tiền của item này"""
        return self.quantity * self.price

    def save(self, *args, **kwargs):
        """Override save để tự động set giá từ product nếu chưa có"""
        if not self.price:
            self.price = self.product.price
        super().save(*args, **kwargs)
