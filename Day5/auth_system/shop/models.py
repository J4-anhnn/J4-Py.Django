from django.db import models
from django.core.validators import MinValueValidator
from django.urls import reverse
from django.utils.text import slugify


class Product(models.Model):
    """Model sản phẩm"""
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    price = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(0, message="Price cannot be negative")]
    )
    stock = models.IntegerField(
        default=0,
        validators=[MinValueValidator(0, message="Stock cannot be negative")]
    )
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['slug']),
            models.Index(fields=['is_active', '-created_at']),
        ]
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        """Return canonical URL for product"""
        return reverse('product_list')  # Will update when detail page exists
    
    @property
    def is_in_stock(self):
        """Check if product is in stock"""
        return self.stock > 0
    
    @property
    def stock_status(self):
        """Return stock status as string"""
        if self.stock == 0:
            return 'Out of Stock'
        elif self.stock < 10:
            return 'Low Stock'
        return 'In Stock'
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
