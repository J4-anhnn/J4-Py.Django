from django.shortcuts import render
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Product


def home(request):
    """Trang chủ"""
    products = Product.objects.filter(is_active=True).order_by('-created_at')[:8]
    return render(request, 'shop/home.html', {'products': products})


def product_list(request):
    """Danh sách sản phẩm với search, sort, và pagination"""
    products = Product.objects.filter(is_active=True)
    
    # Search functionality
    query = request.GET.get('q', '').strip()
    if query:
        products = products.filter(
            Q(name__icontains=query) | 
            Q(description__icontains=query)
        )
    
    # Sort functionality
    sort = request.GET.get('sort', '-created_at')
    allowed_sorts = ['price', '-price', 'name', '-name', 'created_at', '-created_at']
    if sort in allowed_sorts:
        products = products.order_by(sort)
    else:
        products = products.order_by('-created_at')
    
    # Pagination
    paginator = Paginator(products, 12)  # 12 products per page
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)
    
    context = {
        'products': page_obj,
        'query': query,
        'sort': sort,
        'total_products': products.count(),
    }
    return render(request, 'shop/product_list.html', context)
