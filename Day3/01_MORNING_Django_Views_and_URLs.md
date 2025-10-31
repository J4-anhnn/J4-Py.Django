# Django Views and URLs - Morning Session (4h)

## 📚 Table of Contents
1. [Function-based Views vs Class-based Views](#function-based-views-vs-class-based-views)
2. [URL Patterns and Routing](#url-patterns-and-routing)
3. [Request/Response Objects](#requestresponse-objects)
4. [View Decorators](#view-decorators)

---

## 1. Function-based Views vs Class-based Views

### 1.1 Views là gì?

**View** là một Python function hoặc class nhận web request và trả về web response. Views chứa business logic của application.

```
┌─────────────┐       ┌─────────────┐       ┌─────────────┐
│   Browser   │ ────> │    View     │ ────> │  Template   │
│  (Request)  │       │  (Logic)    │       │  (HTML)     │
└─────────────┘ <──── └─────────────┘ <──── └─────────────┘
                      (Response)
```

### 1.2 Function-Based Views (FBV)

#### **Basic FBV**

```python
from django.http import HttpResponse
from django.shortcuts import render
from .models import Product

# Simple view returning text
def hello(request):
    return HttpResponse("Hello, World!")

# View rendering template
def product_list(request):
    products = Product.objects.all()
    context = {'products': products}
    return render(request, 'shop/product_list.html', context)

# View with parameters
def product_detail(request, product_id):
    product = Product.objects.get(id=product_id)
    return render(request, 'shop/product_detail.html', {'product': product})
```

#### **FBV Advantages**
- ✅ Đơn giản, dễ hiểu
- ✅ Explicit - rõ ràng từng bước
- ✅ Dễ debug
- ✅ Tốt cho logic đơn giản

#### **FBV Disadvantages**
- ❌ Code lặp lại nhiều
- ❌ Khó tái sử dụng
- ❌ Logic phức tạp dài dòng

### 1.3 Class-Based Views (CBV)

#### **Basic CBV**

```python
from django.views import View
from django.views.generic import ListView, DetailView
from django.shortcuts import render
from .models import Product

# Using generic View
class ProductListView(View):
    def get(self, request):
        products = Product.objects.all()
        return render(request, 'shop/product_list.html', {'products': products})
    
    def post(self, request):
        # Handle POST request
        pass

# Using generic ListView
class ProductListView(ListView):
    model = Product
    template_name = 'shop/product_list.html'
    context_object_name = 'products'

# Using generic DetailView
class ProductDetailView(DetailView):
    model = Product
    template_name = 'shop/product_detail.html'
    context_object_name = 'product'
```

#### **CBV Advantages**
- ✅ Tái sử dụng code cao
- ✅ Generic views giảm boilerplate
- ✅ Inheritance và Mixins
- ✅ Tổ chức code tốt hơn

#### **CBV Disadvantages**
- ❌ Phức tạp hơn FBV
- ❌ Khó debug
- ❌ Learning curve cao

### 1.4 Generic Class-Based Views

Django cung cấp nhiều generic views cho các use cases phổ biến.

#### **Display Views**

```python
from django.views.generic import ListView, DetailView

# ListView - Hiển thị danh sách objects
class ProductListView(ListView):
    model = Product
    template_name = 'shop/product_list.html'
    context_object_name = 'products'
    paginate_by = 10  # Pagination
    ordering = ['-created_at']  # Ordering
    
    def get_queryset(self):
        # Custom queryset
        queryset = super().get_queryset()
        return queryset.filter(is_active=True)
    
    def get_context_data(self, **kwargs):
        # Add extra context
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        return context

# DetailView - Hiển thị chi tiết 1 object
class ProductDetailView(DetailView):
    model = Product
    template_name = 'shop/product_detail.html'
    context_object_name = 'product'
    
    def get_object(self, queryset=None):
        # Custom object retrieval
        obj = super().get_object(queryset)
        # Log view count, check permissions, etc.
        obj.view_count += 1
        obj.save()
        return obj
```

#### **Editing Views**

```python
from django.views.generic import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy

# CreateView - Tạo object mới
class ProductCreateView(CreateView):
    model = Product
    template_name = 'shop/product_form.html'
    fields = ['name', 'price', 'category', 'description']
    success_url = reverse_lazy('product-list')
    
    def form_valid(self, form):
        # Custom logic before saving
        form.instance.created_by = self.request.user
        return super().form_valid(form)

# UpdateView - Update object
class ProductUpdateView(UpdateView):
    model = Product
    template_name = 'shop/product_form.html'
    fields = ['name', 'price', 'category', 'description']
    success_url = reverse_lazy('product-list')

# DeleteView - Xóa object
class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'shop/product_confirm_delete.html'
    success_url = reverse_lazy('product-list')
```

#### **Date-Based Views**

```python
from django.views.generic.dates import ArchiveIndexView, YearArchiveView

class PostArchiveView(ArchiveIndexView):
    model = Post
    date_field = 'published_date'
    template_name = 'blog/post_archive.html'

class PostYearArchiveView(YearArchiveView):
    model = Post
    date_field = 'published_date'
    template_name = 'blog/post_year_archive.html'
```

### 1.5 Mixins

Mixins thêm functionality vào CBVs thông qua inheritance.

```python
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import CreateView, UpdateView

# LoginRequiredMixin - Yêu cầu login
class ProductCreateView(LoginRequiredMixin, CreateView):
    model = Product
    fields = ['name', 'price']
    login_url = '/login/'  # Redirect nếu chưa login

# UserPassesTestMixin - Custom permission check
class ProductUpdateView(UserPassesTestMixin, UpdateView):
    model = Product
    fields = ['name', 'price']
    
    def test_func(self):
        # Only owner can edit
        obj = self.get_object()
        return obj.created_by == self.request.user

# Custom Mixin
class SetUserMixin:
    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)

class ProductCreateView(LoginRequiredMixin, SetUserMixin, CreateView):
    model = Product
    fields = ['name', 'price']
```

### 1.6 FBV vs CBV - When to Use?

| Use Case | Recommendation |
|----------|----------------|
| Simple view | FBV |
| CRUD operations | CBV (Generic Views) |
| Complex custom logic | FBV |
| Multiple HTTP methods | CBV |
| Code reuse needed | CBV + Mixins |
| API endpoints | CBV (DRF) |

---

## 2. URL Patterns and Routing

### 2.1 URL Configuration

Django sử dụng URLconf để map URLs đến views.

#### **Project-level URLs (myproject/urls.py)**

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('shop/', include('shop.urls')),  # Include app URLs
    path('blog/', include('blog.urls')),
    path('api/', include('api.urls')),
]
```

#### **App-level URLs (shop/urls.py)**

```python
from django.urls import path
from . import views

app_name = 'shop'  # Namespace

urlpatterns = [
    # FBV
    path('', views.product_list, name='product-list'),
    path('product/<int:pk>/', views.product_detail, name='product-detail'),
    
    # CBV
    path('products/', views.ProductListView.as_view(), name='product-list'),
    path('product/<int:pk>/', views.ProductDetailView.as_view(), name='product-detail'),
]
```

### 2.2 Path Converters

Django cung cấp path converters để capture URL parameters.

```python
from django.urls import path
from . import views

urlpatterns = [
    # str - matches any non-empty string (default)
    path('category/<str:slug>/', views.category_detail),
    # Example: /category/electronics/
    
    # int - matches zero or positive integer
    path('product/<int:id>/', views.product_detail),
    # Example: /product/123/
    
    # slug - matches slug string (letters, numbers, hyphens, underscores)
    path('post/<slug:slug>/', views.post_detail),
    # Example: /post/my-first-post/
    
    # uuid - matches UUID
    path('order/<uuid:order_id>/', views.order_detail),
    # Example: /order/550e8400-e29b-41d4-a716-446655440000/
    
    # path - matches any string including slashes
    path('file/<path:filepath>/', views.file_view),
    # Example: /file/documents/2025/report.pdf
]
```

### 2.3 Custom Path Converters

```python
# converters.py
class YearConverter:
    regex = '[0-9]{4}'
    
    def to_python(self, value):
        return int(value)
    
    def to_url(self, value):
        return str(value)

# urls.py
from django.urls import path, register_converter
from . import views, converters

register_converter(converters.YearConverter, 'yyyy')

urlpatterns = [
    path('articles/<yyyy:year>/', views.year_archive),
    # Example: /articles/2025/
]
```

### 2.4 Regular Expression Patterns

Dùng `re_path()` cho complex patterns.

```python
from django.urls import re_path
from . import views

urlpatterns = [
    # Phone number: (123) 456-7890
    re_path(r'^phone/(?P<number>\(\d{3}\) \d{3}-\d{4})/$', views.phone_detail),
    
    # Date: YYYY-MM-DD
    re_path(r'^archive/(?P<year>[0-9]{4})/(?P<month>[0-9]{2})/$', views.month_archive),
    
    # Optional parameters
    re_path(r'^search/(?P<query>.+)?/$', views.search),
]
```

### 2.5 URL Naming and Reverse

```python
# urls.py
from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    path('', views.product_list, name='product-list'),
    path('product/<int:pk>/', views.product_detail, name='product-detail'),
    path('category/<slug:slug>/', views.category_detail, name='category-detail'),
]

# In views.py
from django.urls import reverse
from django.shortcuts import redirect

def my_view(request):
    # Reverse URL by name
    url = reverse('shop:product-list')  # /shop/
    
    # With parameters
    url = reverse('shop:product-detail', kwargs={'pk': 1})  # /shop/product/1/
    url = reverse('shop:category-detail', args=['electronics'])  # /shop/category/electronics/
    
    # Redirect
    return redirect('shop:product-list')

# In templates
# {% url 'shop:product-list' %}
# {% url 'shop:product-detail' pk=product.id %}
```

### 2.6 Including Multiple URL Patterns

```python
# main urls.py
from django.urls import path, include

urlpatterns = [
    # Method 1: Include app URLs
    path('shop/', include('shop.urls')),
    
    # Method 2: Include tuple with namespace
    path('blog/', include(('blog.urls', 'blog'), namespace='blog')),
    
    # Method 3: Include list of patterns
    path('api/', include([
        path('products/', views.api_product_list),
        path('orders/', views.api_order_list),
    ])),
]
```

---

## 3. Request/Response Objects

### 3.1 HttpRequest Object

Django tự động tạo `HttpRequest` object cho mỗi request.

```python
def my_view(request):
    # Request method
    if request.method == 'GET':
        pass
    elif request.method == 'POST':
        pass
    
    # GET parameters (?name=John&age=30)
    name = request.GET.get('name')  # 'John'
    age = request.GET.get('age', 18)  # 30, default 18
    all_params = request.GET.dict()  # {'name': 'John', 'age': '30'}
    
    # POST data (form submissions)
    username = request.POST.get('username')
    password = request.POST.get('password')
    
    # Files
    uploaded_file = request.FILES.get('file')
    if uploaded_file:
        content = uploaded_file.read()
        filename = uploaded_file.name
    
    # Headers
    user_agent = request.META.get('HTTP_USER_AGENT')
    referer = request.META.get('HTTP_REFERER')
    
    # User
    user = request.user
    if user.is_authenticated:
        username = user.username
    
    # Session
    request.session['cart'] = [1, 2, 3]
    cart = request.session.get('cart', [])
    
    # Cookies
    theme = request.COOKIES.get('theme', 'light')
    
    # Full URL
    full_url = request.build_absolute_uri()  # http://example.com/path/
    path = request.path  # /path/
    
    # Request body (for API)
    import json
    data = json.loads(request.body)
```

### 3.2 Request Attributes

```python
def my_view(request):
    # HTTP Method
    request.method  # 'GET', 'POST', 'PUT', 'DELETE', etc.
    
    # Path
    request.path  # '/shop/products/'
    request.path_info  # '/shop/products/' (same as path)
    request.get_full_path()  # '/shop/products/?page=2'
    
    # Host
    request.get_host()  # 'example.com' or 'example.com:8000'
    
    # Scheme
    request.scheme  # 'http' or 'https'
    request.is_secure()  # True if HTTPS
    
    # User
    request.user  # User object or AnonymousUser
    
    # AJAX check
    request.is_ajax()  # Deprecated in Django 3.1+
    # Use: request.headers.get('X-Requested-With') == 'XMLHttpRequest'
    
    # Content type
    request.content_type  # 'application/json'
    
    # Encoding
    request.encoding  # 'utf-8'
```

### 3.3 HttpResponse Object

View phải return `HttpResponse` object.

```python
from django.http import HttpResponse, JsonResponse, FileResponse, StreamingHttpResponse
from django.shortcuts import render, redirect

def my_view(request):
    # Simple text response
    return HttpResponse("Hello, World!")
    
    # HTML response
    html = "<h1>Hello</h1><p>World</p>"
    return HttpResponse(html, content_type='text/html')
    
    # JSON response
    data = {'name': 'John', 'age': 30}
    return JsonResponse(data)
    
    # JSON with list
    data = [1, 2, 3]
    return JsonResponse(data, safe=False)
    
    # Render template
    context = {'name': 'John'}
    return render(request, 'template.html', context)
    
    # Redirect
    return redirect('product-list')
    return redirect('/products/')
    
    # File download
    response = HttpResponse(file_content, content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="report.pdf"'
    return response
    
    # Streaming response (large files)
    def file_iterator(file_path, chunk_size=8192):
        with open(file_path, 'rb') as f:
            while True:
                chunk = f.read(chunk_size)
                if not chunk:
                    break
                yield chunk
    
    return StreamingHttpResponse(file_iterator('/path/to/large/file.zip'))
```

### 3.4 Response Attributes

```python
from django.http import HttpResponse

response = HttpResponse("Hello")

# Status code
response.status_code = 200  # 200, 404, 500, etc.

# Headers
response['Content-Type'] = 'text/plain'
response['X-Custom-Header'] = 'value'

# Cookies
response.set_cookie('theme', 'dark', max_age=3600)  # 1 hour
response.delete_cookie('theme')

# Content
response.content = b"New content"
response.write("Append content")
```

### 3.5 HTTP Status Codes

```python
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseBadRequest
from django.http import HttpResponseForbidden, HttpResponseServerError

def my_view(request):
    # 200 OK
    return HttpResponse("Success")
    
    # 201 Created
    return HttpResponse("Created", status=201)
    
    # 204 No Content
    return HttpResponse(status=204)
    
    # 301 Moved Permanently
    return HttpResponsePermanentRedirect('/new-url/')
    
    # 302 Found (Temporary Redirect)
    return redirect('/temp-url/')
    
    # 400 Bad Request
    return HttpResponseBadRequest("Invalid data")
    
    # 401 Unauthorized
    return HttpResponse("Unauthorized", status=401)
    
    # 403 Forbidden
    return HttpResponseForbidden("Access denied")
    
    # 404 Not Found
    return HttpResponseNotFound("Page not found")
    
    # 500 Internal Server Error
    return HttpResponseServerError("Server error")
```

### 3.6 Shortcuts

```python
from django.shortcuts import render, redirect, get_object_or_404, get_list_or_404

def product_detail(request, pk):
    # Get object or return 404
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'product.html', {'product': product})
    
    # Equivalent to:
    try:
        product = Product.objects.get(pk=pk)
    except Product.DoesNotExist:
        raise Http404("Product not found")

def category_products(request, slug):
    # Get list or 404
    products = get_list_or_404(Product, category__slug=slug)
    return render(request, 'products.html', {'products': products})
```

---

## 4. View Decorators

### 4.1 Built-in Decorators

#### **@require_http_methods**

```python
from django.views.decorators.http import require_http_methods, require_GET, require_POST

# Allow only specific HTTP methods
@require_http_methods(["GET", "POST"])
def my_view(request):
    if request.method == 'GET':
        return render(request, 'form.html')
    else:  # POST
        # Process form
        return redirect('success')

# Allow only GET
@require_GET
def list_view(request):
    return render(request, 'list.html')

# Allow only POST
@require_POST
def create_view(request):
    # Process POST data
    return redirect('success')
```

#### **@login_required**

```python
from django.contrib.auth.decorators import login_required

@login_required
def profile(request):
    return render(request, 'profile.html')

@login_required(login_url='/accounts/login/')
def dashboard(request):
    return render(request, 'dashboard.html')

# Redirect to custom URL if not logged in
@login_required(redirect_field_name='next')
def settings(request):
    return render(request, 'settings.html')
```

#### **@permission_required**

```python
from django.contrib.auth.decorators import permission_required

# Single permission
@permission_required('shop.add_product')
def create_product(request):
    return render(request, 'create_product.html')

# Multiple permissions (all required)
@permission_required(['shop.add_product', 'shop.change_product'])
def manage_product(request):
    return render(request, 'manage_product.html')

# Custom handling when permission denied
@permission_required('shop.delete_product', raise_exception=True)
def delete_product(request, pk):
    # Will raise 403 if no permission
    product = get_object_or_404(Product, pk=pk)
    product.delete()
    return redirect('product-list')
```

#### **@user_passes_test**

```python
from django.contrib.auth.decorators import user_passes_test

def is_staff_user(user):
    return user.is_staff

@user_passes_test(is_staff_user)
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')

# With redirect
@user_passes_test(lambda u: u.is_superuser, login_url='/access-denied/')
def superuser_view(request):
    return render(request, 'superuser.html')
```

### 4.2 Cache Decorators

```python
from django.views.decorators.cache import cache_page, never_cache

# Cache view for 15 minutes
@cache_page(60 * 15)
def product_list(request):
    products = Product.objects.all()
    return render(request, 'products.html', {'products': products})

# Never cache this view
@never_cache
def real_time_data(request):
    data = get_real_time_data()
    return JsonResponse(data)
```

### 4.3 CSRF Protection

```python
from django.views.decorators.csrf import csrf_exempt, csrf_protect

# Exempt from CSRF check (use carefully!)
@csrf_exempt
def api_endpoint(request):
    # API endpoint that accepts POST without CSRF token
    return JsonResponse({'status': 'ok'})

# Force CSRF check (even if globally disabled)
@csrf_protect
def sensitive_form(request):
    return render(request, 'sensitive_form.html')
```

### 4.4 Custom Decorators

```python
from functools import wraps
from django.shortcuts import redirect
from django.http import HttpResponse

# Simple decorator
def ajax_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return HttpResponse('This is an AJAX endpoint', status=400)
        return view_func(request, *args, **kwargs)
    return wrapper

@ajax_required
def ajax_endpoint(request):
    return JsonResponse({'data': 'value'})

# Decorator with parameters
def group_required(*group_names):
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect('login')
            if not request.user.groups.filter(name__in=group_names).exists():
                return HttpResponse('Forbidden', status=403)
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator

@group_required('Editors', 'Admins')
def edit_content(request):
    return render(request, 'edit.html')

# Timing decorator
import time

def timing_decorator(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        start = time.time()
        response = view_func(request, *args, **kwargs)
        duration = time.time() - start
        print(f"{view_func.__name__} took {duration:.2f} seconds")
        return response
    return wrapper

@timing_decorator
def slow_view(request):
    # Slow operation
    return render(request, 'page.html')
```

### 4.5 Stacking Decorators

```python
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

# Order matters! Bottom-up execution
@login_required
@require_POST
def create_order(request):
    # Must be logged in AND POST method
    return JsonResponse({'status': 'created'})

# With multiple decorators
@login_required
@permission_required('shop.add_product')
@require_http_methods(["GET", "POST"])
def product_form(request):
    if request.method == 'GET':
        return render(request, 'product_form.html')
    else:
        # Process form
        return redirect('product-list')
```

### 4.6 Method Decorators for CBVs

```python
from django.utils.decorators import method_decorator
from django.views.generic import View
from django.contrib.auth.decorators import login_required

# Decorate single method
class ProfileView(View):
    @method_decorator(login_required)
    def get(self, request):
        return render(request, 'profile.html')

# Decorate entire class
@method_decorator(login_required, name='dispatch')
class DashboardView(View):
    def get(self, request):
        return render(request, 'dashboard.html')

# Multiple decorators
decorators = [login_required, permission_required('shop.view_product')]

@method_decorator(decorators, name='dispatch')
class ProductListView(ListView):
    model = Product
    template_name = 'products.html'
```

---

## 📝 Practice Exercises

### Exercise 1: Create Views
```python
# TODO: Create FBV and CBV for:
# 1. Product list with pagination
# 2. Product detail with related products
# 3. Product create/update/delete
```

### Exercise 2: URL Routing
```python
# TODO: Create URL patterns for:
# 1. /products/ - list
# 2. /product/<slug>/ - detail
# 3. /product/<id>/edit/ - edit
# 4. /category/<slug>/products/ - category products
```

### Exercise 3: Custom Decorators
```python
# TODO: Create decorators for:
# 1. API authentication
# 2. Rate limiting
# 3. Logging requests
```

---

## 🎯 Key Takeaways

1. ✅ **FBV** đơn giản cho logic cơ bản, **CBV** tốt cho CRUD và reusability
2. ✅ **Generic views** giảm boilerplate code
3. ✅ **URL patterns** map URLs đến views với parameters
4. ✅ **Request object** chứa tất cả thông tin về request
5. ✅ **Response object** định nghĩa response trả về client
6. ✅ **Decorators** thêm functionality vào views (auth, permissions, caching)
7. ✅ **Mixins** extend CBV functionality thông qua inheritance

---

## 📚 Resources

- [Django Views Documentation](https://docs.djangoproject.com/en/stable/topics/http/views/)
- [Class-Based Views](https://docs.djangoproject.com/en/stable/topics/class-based-views/)
- [URL Dispatcher](https://docs.djangoproject.com/en/stable/topics/http/urls/)
- [Request/Response Objects](https://docs.djangoproject.com/en/stable/ref/request-response/)
- [View Decorators](https://docs.djangoproject.com/en/stable/topics/http/decorators/)
