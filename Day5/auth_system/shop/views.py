from django.shortcuts import render
from .models import Product


def home(request):
    """Trang chủ"""
    products = Product.objects.filter(is_active=True)[:8]
    return render(request, 'shop/home.html', {'products': products})


def product_list(request):
    """Danh sách sản phẩm"""
    products = Product.objects.filter(is_active=True)
    return render(request, 'shop/product_list.html', {'products': products})
