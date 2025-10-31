# Ngày 5 - Buổi Chiều (4 giờ)
## Sessions, Middleware, Security & Testing

---

## Mục Lục
1. [Quản Lý Session](#1-quản-lý-session)
2. [Middleware Concepts](#2-middleware-concepts)
3. [Security Best Practices](#3-security-best-practices)
4. [Testing Basics với Django](#4-testing-basics-với-django)

---

## 1. Quản Lý Session

### 1.1 Session Là Gì?

Session cho phép lưu trữ thông tin về người dùng giữa các requests. Django lưu session data ở server và gửi session ID cho client qua cookie.

**Đặc điểm:**
- Lưu trữ dữ liệu tạm thời
- Tự động hết hạn sau thời gian không hoạt động
- An toàn hơn cookies thuần
- Có thể lưu ở database, cache, file, hoặc memory

### 1.2 Sử Dụng Session Cơ Bản

**Đọc và ghi session:**

```python path=/app/myapp/views.py start=1
from django.shortcuts import render

def set_session(request):
    # Lưu dữ liệu vào session
    request.session['user_name'] = 'John Doe'
    request.session['cart_items'] = 5
    request.session['theme'] = 'dark'
    
    return render(request, 'success.html')

def get_session(request):
    # Đọc dữ liệu từ session
    user_name = request.session.get('user_name', 'Guest')
    cart_items = request.session.get('cart_items', 0)
    
    context = {
        'user_name': user_name,
        'cart_items': cart_items
    }
    return render(request, 'profile.html', context)

def delete_session(request):
    # Xóa một key cụ thể
    if 'cart_items' in request.session:
        del request.session['cart_items']
    
    # Hoặc xóa toàn bộ session
    request.session.flush()
    
    return render(request, 'logged_out.html')
```

### 1.3 Session Settings

**Cấu hình trong settings.py:**

```python path=/app/myproject/settings.py start=1
# Session engine - nơi lưu trữ session
SESSION_ENGINE = 'django.contrib.sessions.backends.db'  # Database (mặc định)
# SESSION_ENGINE = 'django.contrib.sessions.backends.cache'  # Cache
# SESSION_ENGINE = 'django.contrib.sessions.backends.cached_db'  # Cache + DB
# SESSION_ENGINE = 'django.contrib.sessions.backends.file'  # File
# SESSION_ENGINE = 'django.contrib.sessions.backends.signed_cookies'  # Cookie

# Thời gian hết hạn session (giây)
SESSION_COOKIE_AGE = 1209600  # 2 tuần (mặc định)

# Session hết hạn khi đóng browser
SESSION_EXPIRE_AT_BROWSER_CLOSE = False

# Tên cookie
SESSION_COOKIE_NAME = 'sessionid'

# Domain cho cookie
SESSION_COOKIE_DOMAIN = None

# Chỉ gửi cookie qua HTTPS
SESSION_COOKIE_SECURE = False  # Set True trong production

# Cookie chỉ accessible từ HTTP (không từ JavaScript)
SESSION_COOKIE_HTTPONLY = True

# SameSite cookie setting
SESSION_COOKIE_SAMESITE = 'Lax'

# Lưu session vào DB mỗi request
SESSION_SAVE_EVERY_REQUEST = False
```

### 1.4 Shopping Cart Với Session

**Ví dụ thực tế:**

```python path=/app/cart/views.py start=1
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Product

def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    # Khởi tạo cart trong session nếu chưa có
    cart = request.session.get('cart', {})
    
    # Thêm sản phẩm vào giỏ
    product_id_str = str(product_id)
    if product_id_str in cart:
        cart[product_id_str]['quantity'] += 1
    else:
        cart[product_id_str] = {
            'name': product.name,
            'price': str(product.price),
            'quantity': 1
        }
    
    # Lưu lại cart vào session
    request.session['cart'] = cart
    request.session.modified = True  # Đánh dấu session đã thay đổi
    
    messages.success(request, f'{product.name} đã được thêm vào giỏ hàng')
    return redirect('product_list')

def view_cart(request):
    cart = request.session.get('cart', {})
    
    # Tính tổng tiền
    total = 0
    for item in cart.values():
        total += float(item['price']) * item['quantity']
    
    context = {
        'cart': cart,
        'total': total
    }
    return render(request, 'cart/view_cart.html', context)

def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id_str = str(product_id)
    
    if product_id_str in cart:
        del cart[product_id_str]
        request.session['cart'] = cart
        request.session.modified = True
        messages.success(request, 'Sản phẩm đã được xóa khỏi giỏ hàng')
    
    return redirect('view_cart')

def clear_cart(request):
    if 'cart' in request.session:
        del request.session['cart']
    messages.success(request, 'Giỏ hàng đã được xóa')
    return redirect('product_list')
```

### 1.5 Session Test và Debug

```python path=/app/myapp/views.py start=50
def test_session(request):
    # Kiểm tra xem session có hoạt động không
    if not request.session.session_key:
        request.session.create()
    
    # Xem tất cả data trong session
    session_data = dict(request.session.items())
    
    # Session key (ID)
    session_key = request.session.session_key
    
    # Thời gian hết hạn
    expiry_age = request.session.get_expiry_age()
    expiry_date = request.session.get_expiry_date()
    
    context = {
        'session_key': session_key,
        'session_data': session_data,
        'expiry_age': expiry_age,
        'expiry_date': expiry_date,
    }
    return render(request, 'test_session.html', context)
```

---

## 2. Middleware Concepts

### 2.1 Middleware Là Gì?

Middleware là các "hooks" vào quá trình xử lý request/response của Django. Chúng chạy trước và sau mỗi view.

**Quy trình:**
```
Request → Middleware 1 → Middleware 2 → View → Middleware 2 → Middleware 1 → Response
```

### 2.2 Django Built-in Middleware

**Trong settings.py:**

```python path=/app/myproject/settings.py start=20
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',  # Security headers
    'django.contrib.sessions.middleware.SessionMiddleware',  # Session support
    'django.middleware.common.CommonMiddleware',  # Common behaviors
    'django.middleware.csrf.CsrfViewMiddleware',  # CSRF protection
    'django.contrib.auth.middleware.AuthenticationMiddleware',  # Auth
    'django.contrib.messages.middleware.MessageMiddleware',  # Messages
    'django.middleware.clickjacking.XFrameOptionsMiddleware',  # Clickjacking protection
]
```

### 2.3 Tạo Custom Middleware

**Middleware đơn giản:**

```python path=/app/myapp/middleware.py start=1
class SimpleMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        # One-time configuration and initialization
    
    def __call__(self, request):
        # Code chạy trước khi view được gọi
        print(f'Request path: {request.path}')
        
        response = self.get_response(request)
        
        # Code chạy sau khi view được gọi
        print(f'Response status: {response.status_code}')
        
        return response
```

**Đăng ký middleware:**

```python path=/app/myproject/settings.py start=40
MIDDLEWARE = [
    # ... middleware khác
    'myapp.middleware.SimpleMiddleware',
]
```

### 2.4 Logging Middleware

**Ghi log mọi request:**

```python path=/app/myapp/middleware.py start=20
import logging
import time

logger = logging.getLogger(__name__)

class RequestLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        # Ghi thời gian bắt đầu
        start_time = time.time()
        
        # Log request
        logger.info(f'Request: {request.method} {request.path}')
        logger.info(f'User: {request.user}')
        logger.info(f'IP: {self.get_client_ip(request)}')
        
        # Xử lý request
        response = self.get_response(request)
        
        # Tính thời gian xử lý
        duration = time.time() - start_time
        
        # Log response
        logger.info(f'Response: {response.status_code}')
        logger.info(f'Duration: {duration:.2f}s')
        
        return response
    
    def get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip
```

### 2.5 Authentication Restriction Middleware

**Chặn user chưa xác thực:**

```python path=/app/myapp/middleware.py start=60
from django.shortcuts import redirect
from django.urls import reverse

class RestrictUnverifiedUsersMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        # Các URL không cần kiểm tra
        self.exempt_urls = [
            reverse('login'),
            reverse('register'),
            reverse('password_reset'),
        ]
    
    def __call__(self, request):
        # Bỏ qua nếu là static files hoặc admin
        if request.path.startswith('/static/') or request.path.startswith('/admin/'):
            return self.get_response(request)
        
        # Bỏ qua các URL exempt
        if request.path in self.exempt_urls:
            return self.get_response(request)
        
        # Kiểm tra user đã xác thực chưa
        if request.user.is_authenticated and not request.user.profile.is_verified:
            return redirect('verify_email')
        
        return self.get_response(request)
```

### 2.6 Rate Limiting Middleware

**Giới hạn số request:**

```python path=/app/myapp/middleware.py start=100
from django.core.cache import cache
from django.http import HttpResponse
import time

class RateLimitMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.rate_limit = 60  # Số requests cho phép
        self.time_window = 60  # Trong 60 giây
    
    def __call__(self, request):
        # Lấy IP của user
        ip = self.get_client_ip(request)
        cache_key = f'rate_limit_{ip}'
        
        # Lấy số request hiện tại
        requests = cache.get(cache_key, [])
        now = time.time()
        
        # Loại bỏ các request cũ (ngoài time window)
        requests = [req_time for req_time in requests if now - req_time < self.time_window]
        
        # Kiểm tra rate limit
        if len(requests) >= self.rate_limit:
            return HttpResponse('Rate limit exceeded. Please try again later.', status=429)
        
        # Thêm request hiện tại
        requests.append(now)
        cache.set(cache_key, requests, self.time_window)
        
        return self.get_response(request)
    
    def get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip
```

---

## 3. Security Best Practices

### 3.1 HTTPS và Security Headers

**Settings cho Production:**

```python path=/app/myproject/settings.py start=60
# HTTPS
SECURE_SSL_REDIRECT = True  # Redirect tất cả HTTP sang HTTPS
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

# HSTS (HTTP Strict Transport Security)
SECURE_HSTS_SECONDS = 31536000  # 1 năm
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

# Cookies
SESSION_COOKIE_SECURE = True  # Chỉ gửi cookie qua HTTPS
CSRF_COOKIE_SECURE = True

# Content Security Policy
CSP_DEFAULT_SRC = ("'self'",)
CSP_SCRIPT_SRC = ("'self'", "'unsafe-inline'")
CSP_STYLE_SRC = ("'self'", "'unsafe-inline'")

# X-Frame-Options
X_FRAME_OPTIONS = 'DENY'  # Chống clickjacking

# X-Content-Type-Options
SECURE_CONTENT_TYPE_NOSNIFF = True

# X-XSS-Protection
SECURE_BROWSER_XSS_FILTER = True
```

### 3.2 CSRF Protection

**Sử Dụng CSRF Token:**

```html path=/app/templates/forms/example.html start=1
<form method="post" action="{% url 'submit_form' %}">
    {% csrf_token %}
    
    <input type="text" name="username">
    <input type="password" name="password">
    <button type="submit">Submit</button>
</form>
```

**AJAX với CSRF:**

```javascript path=/app/static/js/csrf.js start=1
// Lấy CSRF token từ cookie
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

const csrftoken = getCookie('csrftoken');

// Sử dụng trong AJAX request
fetch('/api/endpoint/', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': csrftoken
    },
    body: JSON.stringify({data: 'value'})
});
```

**Exempt CSRF cho API:**

```python path=/app/myapp/views.py start=1
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import json

@csrf_exempt
def api_endpoint(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        # Xử lý data
        return JsonResponse({'status': 'success'})
    return JsonResponse({'error': 'Method not allowed'}, status=405)
```

### 3.3 SQL Injection Prevention

**Cách AN TOÀN (dùng ORM):**

```python path=/app/myapp/views.py start=20
from django.shortcuts import render
from .models import Product

def search_products(request):
    query = request.GET.get('q', '')
    
    # AN TOÀN - Django ORM tự động escape
    products = Product.objects.filter(name__icontains=query)
    
    return render(request, 'products.html', {'products': products})
```

**Cách NGUY HIỂM (raw SQL):**

```python path=null start=null
# ❌ KHÔNG BAO GIỜ LÀM NHƯ NÀY
def search_products_unsafe(request):
    query = request.GET.get('q', '')
    
    # NGUY HIỂM - SQL Injection vulnerability
    sql = f"SELECT * FROM products WHERE name LIKE '%{query}%'"
    products = Product.objects.raw(sql)
    
    return render(request, 'products.html', {'products': products})
```

**Nếu PHẢI dùng raw SQL:**

```python path=/app/myapp/views.py start=40
def search_products_safe(request):
    query = request.GET.get('q', '')
    
    # AN TOÀN - Sử dụng parameterized queries
    sql = "SELECT * FROM products WHERE name LIKE %s"
    products = Product.objects.raw(sql, [f'%{query}%'])
    
    return render(request, 'products.html', {'products': products})
```

### 3.4 XSS Prevention

**Template Auto-escaping:**

```html path=/app/templates/safe_template.html start=1
<!-- AN TOÀN - Django tự động escape HTML -->
<p>{{ user_input }}</p>

<!-- NGUY HIỂM - Không escape (chỉ dùng với trusted data) -->
<p>{{ trusted_html|safe }}</p>

<!-- AN TOÀN - Escape JavaScript -->
<script>
    var username = "{{ user_input|escapejs }}";
</script>
```

**Sanitize User Input:**

```python path=/app/myapp/utils.py start=1
import bleach

def sanitize_html(html_string):
    """
    Loại bỏ các thẻ HTML nguy hiểm
    """
    allowed_tags = ['p', 'b', 'i', 'u', 'em', 'strong', 'a']
    allowed_attributes = {'a': ['href', 'title']}
    
    clean_html = bleach.clean(
        html_string,
        tags=allowed_tags,
        attributes=allowed_attributes,
        strip=True
    )
    
    return clean_html
```

### 3.5 Password Security

**Validate Password Strength:**

```python path=/app/accounts/forms.py start=1
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
import re

class SecureUserCreationForm(UserCreationForm):
    def clean_password1(self):
        password = self.cleaned_data.get('password1')
        
        # Kiểm tra độ dài
        if len(password) < 12:
            raise ValidationError('Mật khẩu phải có ít nhất 12 ký tự')
        
        # Kiểm tra chữ hoa
        if not re.search(r'[A-Z]', password):
            raise ValidationError('Mật khẩu phải có ít nhất 1 chữ hoa')
        
        # Kiểm tra chữ thường
        if not re.search(r'[a-z]', password):
            raise ValidationError('Mật khẩu phải có ít nhất 1 chữ thường')
        
        # Kiểm tra số
        if not re.search(r'\d', password):
            raise ValidationError('Mật khẩu phải có ít nhất 1 số')
        
        # Kiểm tra ký tự đặc biệt
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            raise ValidationError('Mật khẩu phải có ít nhất 1 ký tự đặc biệt')
        
        return password
```

**Password Settings:**

```python path=/app/myproject/settings.py start=80
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
        'OPTIONS': {
            'min_length': 12,
        }
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]
```

### 3.6 File Upload Security

**Validate File Uploads:**

```python path=/app/myapp/forms.py start=1
from django import forms
from django.core.exceptions import ValidationError
import magic
import os

class SecureFileUploadForm(forms.Form):
    file = forms.FileField()
    
    def clean_file(self):
        file = self.cleaned_data.get('file')
        
        # Kiểm tra kích thước file (5MB)
        if file.size > 5 * 1024 * 1024:
            raise ValidationError('File quá lớn (tối đa 5MB)')
        
        # Kiểm tra extension
        ext = os.path.splitext(file.name)[1].lower()
        allowed_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.pdf']
        if ext not in allowed_extensions:
            raise ValidationError(f'Chỉ chấp nhận: {", ".join(allowed_extensions)}')
        
        # Kiểm tra MIME type thực sự (không chỉ dựa vào extension)
        mime = magic.from_buffer(file.read(1024), mime=True)
        file.seek(0)  # Reset file pointer
        
        allowed_mimes = ['image/jpeg', 'image/png', 'image/gif', 'application/pdf']
        if mime not in allowed_mimes:
            raise ValidationError('File type không hợp lệ')
        
        return file
```

---

## 4. Testing Basics với Django

### 4.1 Giới Thiệu Testing

**Tại sao cần testing?**
- Đảm bảo code hoạt động đúng
- Phát hiện bugs sớm
- Dễ refactor code
- Documentation cho code
- Tự tin khi deploy

**Các loại tests:**
- Unit tests - Test từng function/method
- Integration tests - Test các components tương tác
- Functional tests - Test toàn bộ workflow

### 4.2 Unit Tests Cơ Bản

**Test Models:**

```python path=/app/myapp/tests.py start=1
from django.test import TestCase
from .models import Product, Category
from decimal import Decimal

class ProductModelTest(TestCase):
    def setUp(self):
        """Chạy trước mỗi test method"""
        self.category = Category.objects.create(
            name='Electronics',
            slug='electronics'
        )
        self.product = Product.objects.create(
            category=self.category,
            name='Laptop',
            slug='laptop',
            description='A powerful laptop',
            price=Decimal('999.99'),
            stock=10
        )
    
    def test_product_creation(self):
        """Test tạo product"""
        self.assertEqual(self.product.name, 'Laptop')
        self.assertEqual(self.product.price, Decimal('999.99'))
        self.assertEqual(self.product.stock, 10)
    
    def test_product_str(self):
        """Test __str__ method"""
        self.assertEqual(str(self.product), 'Laptop')
    
    def test_is_in_stock(self):
        """Test property is_in_stock"""
        self.assertTrue(self.product.is_in_stock)
        
        # Test khi hết hàng
        self.product.stock = 0
        self.product.save()
        self.assertFalse(self.product.is_in_stock)
    
    def test_stock_status(self):
        """Test stock_status property"""
        self.assertEqual(self.product.stock_status, 'In Stock')
        
        # Test low stock
        self.product.stock = 5
        self.product.save()
        self.assertEqual(self.product.stock_status, 'Low Stock')
        
        # Test out of stock
        self.product.stock = 0
        self.product.save()
        self.assertEqual(self.product.stock_status, 'Out of Stock')
```

### 4.3 Test Views

**Test Function-Based Views:**

```python path=/app/myapp/tests.py start=50
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User

class ProductViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.category = Category.objects.create(name='Electronics', slug='electronics')
        self.product = Product.objects.create(
            category=self.category,
            name='Laptop',
            slug='laptop',
            description='A powerful laptop',
            price=Decimal('999.99'),
            stock=10
        )
    
    def test_product_list_view(self):
        """Test product list page"""
        response = self.client.get(reverse('product-list'))
        
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Laptop')
        self.assertTemplateUsed(response, 'shop/product_list.html')
    
    def test_product_detail_view(self):
        """Test product detail page"""
        url = reverse('product-detail', args=[self.product.slug])
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Laptop')
        self.assertContains(response, '999.99')
    
    def test_product_detail_not_found(self):
        """Test 404 when product not found"""
        url = reverse('product-detail', args=['nonexistent'])
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, 404)
```

### 4.4 Test Forms

```python path=/app/myapp/tests.py start=100
from django.test import TestCase
from .forms import ProductForm

class ProductFormTest(TestCase):
    def test_valid_form(self):
        """Test form hợp lệ"""
        form_data = {
            'name': 'New Product',
            'description': 'Product description',
            'price': '99.99',
            'stock': '10'
        }
        form = ProductForm(data=form_data)
        self.assertTrue(form.is_valid())
    
    def test_invalid_price(self):
        """Test giá không hợp lệ"""
        form_data = {
            'name': 'New Product',
            'description': 'Product description',
            'price': '-10',  # Giá âm
            'stock': '10'
        }
        form = ProductForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('price', form.errors)
    
    def test_empty_form(self):
        """Test form trống"""
        form = ProductForm(data={})
        self.assertFalse(form.is_valid())
        self.assertEqual(len(form.errors), 4)  # 4 required fields
```

### 4.5 Test Authentication

```python path=/app/accounts/tests.py start=1
from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse

class AuthenticationTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_login_success(self):
        """Test đăng nhập thành công"""
        response = self.client.post(reverse('login'), {
            'username': 'testuser',
            'password': 'testpass123'
        })
        
        self.assertEqual(response.status_code, 302)  # Redirect after login
        self.assertTrue(response.wsgi_request.user.is_authenticated)
    
    def test_login_failure(self):
        """Test đăng nhập thất bại"""
        response = self.client.post(reverse('login'), {
            'username': 'testuser',
            'password': 'wrongpassword'
        })
        
        self.assertEqual(response.status_code, 200)  # Stay on login page
        self.assertFalse(response.wsgi_request.user.is_authenticated)
    
    def test_protected_view_requires_login(self):
        """Test view yêu cầu login"""
        response = self.client.get(reverse('profile'))
        
        # Redirect to login page
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)
    
    def test_protected_view_with_login(self):
        """Test view sau khi đăng nhập"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('profile'))
        
        self.assertEqual(response.status_code, 200)
```

### 4.6 Chạy Tests

**Command line:**

```bash path=null start=null
# Chạy tất cả tests
python manage.py test

# Chạy tests của 1 app
python manage.py test myapp

# Chạy 1 test class cụ thể
python manage.py test myapp.tests.ProductModelTest

# Chạy 1 test method cụ thể
python manage.py test myapp.tests.ProductModelTest.test_product_creation

# Chạy với verbose output
python manage.py test --verbosity=2

# Keep database sau khi test (để debug)
python manage.py test --keepdb
```

### 4.7 Test Coverage

**Cài đặt coverage:**

```bash path=null start=null
pip install coverage
```

**Chạy coverage:**

```bash path=null start=null
# Chạy tests với coverage
coverage run --source='.' manage.py test

# Xem report
coverage report

# Tạo HTML report
coverage html

# Mở report trong browser
open htmlcov/index.html
```

### 4.8 Test Best Practices

**Tips:**

1. **Đặt tên test rõ ràng:**
```python path=null start=null
# Tốt
def test_user_can_login_with_valid_credentials(self):
    pass

# Không tốt
def test1(self):
    pass
```

2. **Một test chỉ test một thứ:**
```python path=null start=null
# Tốt - tách thành 2 tests
def test_product_has_correct_name(self):
    self.assertEqual(self.product.name, 'Laptop')

def test_product_has_correct_price(self):
    self.assertEqual(self.product.price, Decimal('999.99'))

# Không tốt - test nhiều thứ
def test_product(self):
    self.assertEqual(self.product.name, 'Laptop')
    self.assertEqual(self.product.price, Decimal('999.99'))
    self.assertEqual(self.product.stock, 10)
```

3. **Sử dụng setUp và tearDown:**
```python path=null start=null
def setUp(self):
    """Chạy trước mỗi test"""
    self.user = User.objects.create_user(username='test', password='test')

def tearDown(self):
    """Chạy sau mỗi test (cleanup)"""
    # Django tự động cleanup database, nhưng có thể dùng cho cleanup khác
    pass
```

---

## Tóm Tắt

### Những Điểm Quan Trọng:

1. **Session Management:**
   - Sử dụng session để lưu trữ data tạm thời
   - Cấu hình session engine phù hợp
   - Implement shopping cart với session
   - Set timeout và security options

2. **Middleware:**
   - Hiểu quy trình request/response
   - Tạo custom middleware cho logging, rate limiting
   - Sử dụng middleware có sẵn của Django
   - Đặt thứ tự middleware đúng

3. **Security:**
   - Bật HTTPS và security headers
   - Sử dụng CSRF protection
   - Tránh SQL Injection (dùng ORM)
   - Prevent XSS với auto-escaping
   - Validate file uploads
   - Enforce strong passwords

4. **Testing:**
   - Viết unit tests cho models, views, forms
   - Test authentication và permissions
   - Sử dụng coverage để đo test coverage
   - Follow test best practices

---

## Bài Tập Thực Hành

1. Implement shopping cart với session và test coverage 100%
2. Tạo custom middleware để log all requests với thời gian xử lý
3. Implement rate limiting middleware (10 requests/minute)
4. Viết comprehensive tests cho authentication system
5. Audit security của project và fix các issues

---

## Tài Liệu Tham Khảo

- [Django Sessions Documentation](https://docs.djangoproject.com/en/4.2/topics/http/sessions/)
- [Django Middleware Documentation](https://docs.djangoproject.com/en/4.2/topics/http/middleware/)
- [Django Security Documentation](https://docs.djangoproject.com/en/4.2/topics/security/)
- [Django Testing Documentation](https://docs.djangoproject.com/en/4.2/topics/testing/)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
