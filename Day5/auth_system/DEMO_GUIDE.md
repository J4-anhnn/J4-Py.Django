# 🎯 HƯỚNG DẪN DEMO CHI TIẾT - AUTH SYSTEM PROJECT

## 📋 MỤC LỤC
1. [Tổng quan hệ thống](#tong-quan-he-thong)
2. [Kiến trúc project](#kien-truc-project)
3. [Chi tiết từng thành phần](#chi-tiet-tung-thanh-phan)
4. [Kịch bản demo](#kich-ban-demo)
5. [Flow hoạt động](#flow-hoat-dong)

---

## 🏗️ TỔNG QUAN HỆ THỐNG

### Mục đích
Project này là một **hệ thống xác thực (Authentication) và phân quyền (Authorization)** kết hợp với một shop nhỏ để demo các tính năng:
- ✅ Đăng ký, đăng nhập user
- ✅ Quản lý profile
- ✅ Phân quyền theo nhóm (Admin, Staff, Customer)
- ✅ Quản lý sản phẩm
- ✅ Admin panel tùy chỉnh

### Công nghệ sử dụng
- **Backend**: Django 4.2.7 (Python web framework)
- **Database**: PostgreSQL 15
- **Container**: Docker + Docker Compose
- **Frontend**: HTML Templates (Django Template Language)

### Kiến trúc
```
Browser (Client)
    ↓
Django Web Server (Port 8004)
    ↓
PostgreSQL Database (Port 5436)
```

---

## 📂 KIẾN TRÚC PROJECT

### Cấu trúc thư mục
```
auth_system/
│
├── manage.py                    # Script chính để chạy Django commands
├── requirements.txt             # Thư viện Python cần thiết
├── docker-compose.yml           # Cấu hình Docker containers
├── Dockerfile                   # Cấu hình build Docker image
│
├── auth_system/                 # ⭐ MAIN PROJECT FOLDER
│   ├── settings.py             # ⭐ Cấu hình toàn bộ project
│   ├── urls.py                 # ⭐ Routing URL chính
│   └── wsgi.py                 # Web server gateway interface
│
├── accounts/                    # ⭐ APP AUTHENTICATION
│   ├── models.py               # Database models (CustomUser)
│   ├── views.py                # Logic xử lý requests
│   ├── forms.py                # Forms đăng ký, login
│   ├── urls.py                 # URL routing cho accounts
│   ├── admin.py                # Tùy chỉnh admin panel
│   ├── management/             # Custom management commands
│   │   └── commands/
│   │       ├── setup_groups.py     # Tạo groups & permissions
│   │       └── seed_data.py        # Tạo sample data
│   └── templates/accounts/     # HTML templates
│       ├── login.html
│       ├── register.html
│       └── profile.html
│
├── shop/                        # ⭐ APP E-COMMERCE
│   ├── models.py               # Database models (Product)
│   ├── views.py                # Logic hiển thị products
│   ├── urls.py                 # URL routing cho shop
│   ├── admin.py                # Tùy chỉnh product admin
│   └── templates/shop/         # HTML templates
│       ├── home.html
│       └── product_list.html
│
├── templates/                   # Shared templates
│   └── base.html               # Template gốc (navbar, layout)
│
├── static/                      # CSS, JavaScript, images
└── media/                       # User uploaded files (avatars, product images)
```

---

## 🔍 CHI TIẾT TỪNG THÀNH PHẦN

### 1️⃣ SETTINGS.PY - Trung tâm cấu hình

**Đường dẫn**: `auth_system/settings.py`

**Chức năng**: File cấu hình toàn bộ project

#### Các phần quan trọng:

```python
# 1. SECRET_KEY - Khóa bí mật để mã hóa
SECRET_KEY = config('SECRET_KEY', default='django-insecure-dev-key')

# 2. DEBUG - Chế độ development (True) hay production (False)
DEBUG = True

# 3. INSTALLED_APPS - Các apps được kích hoạt
INSTALLED_APPS = [
    'django.contrib.admin',      # Admin panel
    'django.contrib.auth',       # Authentication system
    'django.contrib.sessions',   # Session management
    'accounts',                  # Custom authentication app
    'shop',                      # E-commerce app
]

# 4. MIDDLEWARE - Các lớp xử lý giữa request và response
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',  # Bảo vệ CSRF attacks
    'django.contrib.auth.middleware.AuthenticationMiddleware',
]

# 5. DATABASE - Kết nối PostgreSQL
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'auth_system_db',
        'USER': 'postgres',
        'PASSWORD': 'postgres',
        'HOST': 'db',  # Tên service trong docker-compose
        'PORT': '5432',
    }
}

# 6. AUTH_USER_MODEL - Custom User model
AUTH_USER_MODEL = 'accounts.CustomUser'

# 7. PASSWORD VALIDATORS - Yêu cầu mật khẩu mạnh
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': '...MinimumLengthValidator', 'OPTIONS': {'min_length': 8}},
    {'NAME': '...CommonPasswordValidator'},  # Không cho dùng mật khẩu phổ biến
]

# 8. STATIC & MEDIA - Files tĩnh và upload
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

**Tại sao quan trọng?**
- Mọi cấu hình app đều ở đây
- Thay đổi settings có thể ảnh hưởng toàn bộ project
- Security settings bảo vệ ứng dụng

---

### 2️⃣ MODELS.PY - Database Schema

#### A. CustomUser Model (accounts/models.py)

**Chức năng**: Định nghĩa cấu trúc bảng User trong database

```python
from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    """
    Kế thừa AbstractUser (User mặc định của Django)
    và thêm các trường tùy chỉnh
    """
    
    # Các trường mặc định từ AbstractUser:
    # - username (unique)
    # - password (hashed)
    # - first_name, last_name
    # - is_staff (có thể truy cập admin?)
    # - is_active (tài khoản kích hoạt?)
    # - date_joined
    
    # Các trường tùy chỉnh:
    email = models.EmailField(unique=True)          # Email unique
    phone = models.CharField(max_length=20)         # Số điện thoại
    address = models.TextField()                    # Địa chỉ
    avatar = models.ImageField(upload_to='avatars/') # Ảnh đại diện
    is_verified = models.BooleanField(default=False) # Đã verify email?
    date_of_birth = models.DateField()              # Ngày sinh
    
    class Meta:
        ordering = ['-date_joined']  # Sắp xếp theo ngày mới nhất
```

**Database table được tạo ra**:
```sql
CREATE TABLE accounts_customuser (
    id SERIAL PRIMARY KEY,
    username VARCHAR(150) UNIQUE,
    password VARCHAR(128),
    email VARCHAR(254) UNIQUE,
    phone VARCHAR(20),
    address TEXT,
    avatar VARCHAR(100),
    is_verified BOOLEAN,
    date_of_birth DATE,
    ...
);
```

#### B. Product Model (shop/models.py)

```python
class Product(models.Model):
    """Model sản phẩm"""
    name = models.CharField(max_length=200)           # Tên sản phẩm
    slug = models.SlugField(unique=True)              # URL-friendly name
    description = models.TextField()                   # Mô tả
    price = models.DecimalField(max_digits=10, decimal_places=2)  # Giá
    stock = models.IntegerField(default=0)            # Số lượng tồn kho
    image = models.ImageField(upload_to='products/')  # Hình ảnh
    is_active = models.BooleanField(default=True)     # Đang bán?
    created_at = models.DateTimeField(auto_now_add=True)  # Tự động set khi tạo
    
    def save(self, *args, **kwargs):
        """Override save để tự động tạo slug"""
        if not self.slug:
            # Chuyển "iPhone 15 Pro" → "iphone-15-pro"
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
```

**Giải thích các field types**:
- `CharField`: Text ngắn (có giới hạn độ dài)
- `TextField`: Text dài (không giới hạn)
- `EmailField`: Tự động validate email format
- `IntegerField`: Số nguyên
- `DecimalField`: Số thập phân (dùng cho tiền)
- `BooleanField`: True/False
- `DateField`: Ngày tháng
- `ImageField`: File hình ảnh
- `SlugField`: Text dùng cho URL (chỉ chữ thường, số, dấu gạch ngang)

---

### 3️⃣ VIEWS.PY - Logic xử lý requests

**Chức năng**: Nhận HTTP requests, xử lý, trả về HTTP responses

#### A. Register View (accounts/views.py)

```python
from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import CustomUserCreationForm

def register(request):
    """
    View đăng ký user mới
    
    Flow:
    1. User vào /accounts/register/
    2. Nếu GET request: Hiển thị form đăng ký
    3. Nếu POST request: Xử lý dữ liệu form
    """
    
    if request.method == 'POST':
        # User đã submit form
        form = CustomUserCreationForm(request.POST)
        
        if form.is_valid():
            # Data hợp lệ
            user = form.save()          # Lưu user vào database
            login(request, user)        # Tự động đăng nhập
            messages.success(request, 'Registration successful!')
            return redirect('home')     # Chuyển về trang chủ
    else:
        # User vừa vào trang (GET request)
        form = CustomUserCreationForm()
    
    # Render template với form
    return render(request, 'accounts/register.html', {'form': form})
```

**HTTP Request/Response flow**:
```
Browser                          Django Server
   |                                  |
   |  GET /accounts/register/         |
   |--------------------------------->|
   |                                  | → Tạo empty form
   |  HTML form                       | → Render template
   |<---------------------------------|
   |                                  |
   | POST /accounts/register/         |
   | (username, email, password)      |
   |--------------------------------->|
   |                                  | → Validate data
   |                                  | → Lưu vào database
   |  Redirect to home                | → Login user
   |<---------------------------------|
```

#### B. Product List View (shop/views.py)

```python
def product_list(request):
    """
    Hiển thị danh sách sản phẩm
    
    Flow:
    1. Query database lấy products active
    2. Pass data vào template
    3. Template render HTML
    """
    products = Product.objects.filter(is_active=True)
    # SQL: SELECT * FROM shop_product WHERE is_active = TRUE
    
    return render(request, 'shop/product_list.html', {
        'products': products
    })
```

---

### 4️⃣ URLS.PY - Routing system

**Chức năng**: Map URLs với Views

#### Root URLs (auth_system/urls.py)

```python
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),           # /admin/ → Admin panel
    path('accounts/', include('accounts.urls')),  # /accounts/* → accounts app
    path('', include('shop.urls')),            # /* → shop app
]
```

#### Accounts URLs (accounts/urls.py)

```python
urlpatterns = [
    path('register/', views.register, name='register'),
    # URL: /accounts/register/
    # Name: 'register' (dùng trong templates)
    
    path('login/', auth_views.LoginView.as_view(
        template_name='accounts/login.html'
    ), name='login'),
    # URL: /accounts/login/
    # Sử dụng built-in LoginView của Django
    
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('profile/', views.profile, name='profile'),
]
```

**URL Mapping Example**:
```
User truy cập: http://localhost:8004/accounts/register/
         ↓
Django Router: "Tìm pattern match /accounts/register/"
         ↓
Match found: accounts.urls → path('register/', ...)
         ↓
Call: views.register(request)
         ↓
Return: Rendered HTML
```

---

### 5️⃣ FORMS.PY - Xử lý và validate dữ liệu

```python
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    """
    Form đăng ký user
    Kế thừa UserCreationForm (có sẵn username, password1, password2)
    """
    email = forms.EmailField(required=True)
    
    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'first_name', 'last_name', 
                  'password1', 'password2')
    
    # Các validation tự động:
    # - username: unique, alphanumeric
    # - email: valid email format, unique
    # - password1 == password2
    # - password đủ mạnh (theo AUTH_PASSWORD_VALIDATORS)
```

**Form Processing Flow**:
```
1. User submit form
   ↓
2. Form class nhận data: form = CustomUserCreationForm(request.POST)
   ↓
3. Validate: form.is_valid()
   - Check required fields
   - Check field types
   - Check constraints (unique, min_length, etc.)
   - Run custom validators
   ↓
4a. Valid: form.save() → Lưu vào DB
4b. Invalid: form.errors → Hiển thị lỗi
```

---

### 6️⃣ ADMIN.PY - Tùy chỉnh Admin Panel

```python
from django.contrib import admin
from .models import CustomUser, Product

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    """
    Tùy chỉnh giao diện admin cho User
    """
    # Các cột hiển thị trong list view
    list_display = ('email', 'username', 'first_name', 'last_name', 'is_staff')
    
    # Các trường có thể search
    search_fields = ('email', 'username', 'first_name', 'last_name')
    
    # Thêm các trường custom vào form
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Info', {
            'fields': ('phone', 'address', 'date_of_birth', 'avatar', 'is_verified')
        }),
    )

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'stock', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')  # Sidebar filters
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}  # Auto-generate slug
```

---

### 7️⃣ TEMPLATES - Giao diện HTML

#### Base Template (templates/base.html)

```html
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}Auth System{% endblock %}</title>
</head>
<body>
    <!-- Navigation bar -->
    <nav>
        <a href="{% url 'home' %}">Home</a>
        
        {% if user.is_authenticated %}
            <!-- User đã đăng nhập -->
            <span>Hello, {{ user.username }}!</span>
            <a href="{% url 'profile' %}">Profile</a>
            <a href="{% url 'logout' %}">Logout</a>
        {% else %}
            <!-- User chưa đăng nhập -->
            <a href="{% url 'login' %}">Login</a>
            <a href="{% url 'register' %}">Register</a>
        {% endif %}
    </nav>
    
    <!-- Messages (success, error) -->
    {% if messages %}
        {% for message in messages %}
            <div class="alert">{{ message }}</div>
        {% endfor %}
    {% endif %}
    
    <!-- Content từ child templates -->
    <main>
        {% block content %}{% endblock %}
    </main>
</body>
</html>
```

**Django Template Language (DTL)**:
- `{% ... %}`: Logic tags (if, for, block)
- `{{ variable }}`: Output variables
- `{% url 'name' %}`: Generate URL from name

---

### 8️⃣ AUTHENTICATION & AUTHORIZATION

#### Authentication Flow

```
1. User vào /accounts/login/
   ↓
2. Nhập username/password
   ↓
3. POST to /accounts/login/
   ↓
4. Django:
   - Hash password
   - So sánh với hash trong DB
   ↓
5a. Success:
   - Tạo session
   - Lưu session_id vào cookie
   - Redirect to home
   
5b. Fail:
   - Hiển thị lỗi
```

#### Session Management

```
Browser                          Server
   |                                |
   | Login success                  |
   |                                | → Tạo session
   |                                | → session_id = "abc123"
   | Set-Cookie: sessionid=abc123   | → Lưu vào DB
   |<-------------------------------|
   |                                |
   | Request với Cookie             |
   | Cookie: sessionid=abc123       |
   |------------------------------->|
   |                                | → Lookup session
   |                                | → user = session['user_id']
   | Response với user data         | → Xác thực thành công
   |<-------------------------------|
```

#### Permission System

**3 Nhóm người dùng**:

1. **Admin Group**:
   - Tất cả permissions
   - Có thể: view, add, change, delete products
   - Truy cập admin panel

2. **Staff Group**:
   - Permissions: view_product, change_product
   - Không thể: add, delete
   - Truy cập admin panel

3. **Customer Group**:
   - Permission: view_product
   - Không truy cập admin panel

**Code check permission**:
```python
# Trong view
from django.contrib.auth.decorators import permission_required

@permission_required('shop.add_product')
def add_product(request):
    # Chỉ user có permission 'add_product' mới vào được
    pass

# Trong template
{% if perms.shop.add_product %}
    <button>Add Product</button>
{% endif %}
```

---

### 9️⃣ DOCKER SETUP

#### docker-compose.yml

```yaml
services:
  # PostgreSQL Database
  db:
    image: postgres:15-alpine
    environment:
      POSTGRES_DB: auth_system_db
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
    ports:
      - "5436:5432"  # Host:Container
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 5s
  
  # Django Web App
  web:
    build: .
    command: bash -c "
      python manage.py makemigrations && 
      python manage.py migrate && 
      python manage.py runserver 0.0.0.0:8000
    "
    ports:
      - "8004:8000"  # Truy cập qua localhost:8004
    depends_on:
      db:
        condition: service_healthy  # Đợi DB ready
```

**Startup Flow**:
```
1. docker-compose up
   ↓
2. Start db container
   ↓
3. Wait for healthcheck (pg_isready)
   ↓
4. Start web container
   ↓
5. Run migrations (tạo database tables)
   ↓
6. Run Django server
   ↓
7. Ready at http://localhost:8004
```

---

## 🎬 KỊCH BẢN DEMO

### 🔧 Bước 1: Khởi động hệ thống

```bash
# Stop all containers
docker stop $(docker ps -q)

# Navigate to project
cd /Users/user/Documents/learn/Day5/auth_system

# Build và start
docker-compose up --build -d

# Kiểm tra containers
docker-compose ps
# Kết quả: db (healthy), web (running)

# Setup groups & permissions
docker-compose exec web python manage.py setup_groups

# Seed sample data (3 users + 8 products)
docker-compose exec web python manage.py seed_data
```

**✅ Checkpoint**: Mở http://localhost:8004 - Thấy trang Home với 8 products

---

### 👤 Bước 2: Test User Registration

**Kịch bản**: Đăng ký user mới

1. Vào http://localhost:8004/accounts/register/
2. Điền form:
   - Username: `john_doe`
   - Email: `john@example.com`
   - First Name: `John`
   - Last Name: `Doe`
   - Password: `SecurePass123`
   - Confirm Password: `SecurePass123`
3. Click "Register"

**Kết quả mong đợi**:
- ✅ Redirect về home page
- ✅ Thấy message "Registration successful!"
- ✅ Navbar hiển thị "Hello, john_doe!"
- ✅ Có nút Profile và Logout

**Kiểm tra database**:
```bash
docker-compose exec db psql -U postgres -d auth_system_db -c "SELECT username, email, is_staff FROM accounts_customuser WHERE username='john_doe';"
```

**Kết quả**:
```
 username | email              | is_staff
----------+--------------------+----------
 john_doe | john@example.com   | f
```

---

### 🔐 Bước 3: Test Login với các roles

#### A. Login as Admin

1. Vào http://localhost:8004/accounts/logout/ (logout john_doe)
2. Vào http://localhost:8004/accounts/login/
3. Đăng nhập:
   - Username: `admin`
   - Password: `admin123`

**Kết quả**:
- ✅ Redirect về home
- ✅ Navbar: "Hello, admin!"
- ✅ Có thể vào http://localhost:8004/admin/

**Test Admin Panel**:
1. Vào http://localhost:8004/admin/
2. Thấy dashboard với:
   - Users
   - Groups
   - Products
3. Click "Products" → Thấy 8 products
4. Click "Add Product" → Có thể thêm mới ✅
5. Click vào 1 product → Có thể edit ✅
6. Có nút Delete ✅

#### B. Login as Staff

1. Logout admin
2. Login với:
   - Username: `staff`
   - Password: `staff123`

**Test Permissions**:
1. Vào /admin/ → Được vào ✅
2. Click "Products" → Thấy list ✅
3. Click "Add Product" → KHÔNG có nút này ❌ (no permission)
4. Click vào 1 product → Có thể edit ✅
5. KHÔNG có nút Delete ❌

**Giải thích**:
- Staff Group chỉ có `view_product` và `change_product`
- Không có `add_product` và `delete_product`

#### C. Login as Customer

1. Logout staff
2. Login với:
   - Username: `customer`
   - Password: `customer123`

**Test Permissions**:
1. Vào /admin/ → BỊ CHẶN ❌
2. Lý do: Customer không có `is_staff=True`

---

### 📊 Bước 4: Test Product Management

**Với Admin account**:

1. Vào /admin/shop/product/
2. Test **Search**: Tìm "iPhone" → Thấy iPhone 15 Pro
3. Test **Filter**: Filter by "Active" → Thấy tất cả products
4. Test **Add**:
   - Click "Add Product"
   - Name: `Test Product`
   - Description: `This is a test`
   - Price: `99.99`
   - Stock: `5`
   - Check "Is active"
   - Save
5. Test **Edit**:
   - Click vào "Test Product"
   - Đổi price thành `79.99`
   - Save
6. Test **Delete**:
   - Check box "Test Product"
   - Action: "Delete selected products"
   - Confirm

---

### 🔍 Bước 5: Kiểm tra Frontend

#### Home Page (/)

```
URL: http://localhost:8004/
```

**Hiển thị**:
- Navbar với links
- "Welcome to Auth System"
- "Featured Products"
- List 8 products với tên và giá

#### Product List (/products/)

```
URL: http://localhost:8004/products/
```

**Hiển thị**:
- Tất cả products active
- Mỗi product: tên, giá

#### Profile Page (/accounts/profile/)

```
URL: http://localhost:8004/accounts/profile/
Login required!
```

**Hiển thị** (nếu đã login):
- Username
- Email
- Thông tin user

**Nếu chưa login**:
- Redirect to /accounts/login/?next=/accounts/profile/

---

### 🔐 Bước 6: Test Security Features

#### A. CSRF Protection

**Test**:
1. Mở DevTools → Network tab
2. Vào /accounts/register/
3. Xem form HTML source
4. Thấy: `<input type="hidden" name="csrfmiddlewaretoken" value="...">`
5. Submit form → Check request có `csrfmiddlewaretoken`

**Nếu không có CSRF token**:
```
403 Forbidden
CSRF verification failed
```

#### B. Password Hashing

**Kiểm tra DB**:
```bash
docker-compose exec db psql -U postgres -d auth_system_db -c "SELECT username, password FROM accounts_customuser LIMIT 1;"
```

**Kết quả**:
```
username | password
---------+--------------------------------------------------------------------------------
admin    | pbkdf2_sha256$600000$xyz...abc (hashed, không phải plain text!)
```

#### C. Permission-based Access

**Test**:
1. Login as `customer`
2. Thử vào /admin/shop/product/add/
3. Kết quả: 403 Forbidden ❌

---

### 📈 Bước 7: Check Database

```bash
# Connect to database
docker-compose exec db psql -U postgres -d auth_system_db

# List all tables
\dt

# Kết quả:
                     List of relations
 Schema |                Name                | Type  |  Owner   
--------+------------------------------------+-------+----------
 public | accounts_customuser                | table | postgres
 public | accounts_customuser_groups         | table | postgres
 public | auth_group                         | table | postgres
 public | auth_group_permissions             | table | postgres
 public | auth_permission                    | table | postgres
 public | django_migrations                  | table | postgres
 public | django_session                     | table | postgres
 public | shop_product                       | table | postgres

# Check users
SELECT id, username, email, is_staff, is_superuser FROM accounts_customuser;

# Check products
SELECT id, name, price, stock, is_active FROM shop_product;

# Check groups
SELECT u.username, g.name 
FROM accounts_customuser u
JOIN accounts_customuser_groups ug ON u.id = ug.customuser_id
JOIN auth_group g ON ug.group_id = g.id;

# Kết quả:
 username | name     
----------+----------
 admin    | Admin
 staff    | Staff
 customer | Customer

# Exit
\q
```

---

## 🔄 FLOW HOẠT ĐỘNG CHI TIẾT

### 1. Registration Flow

```
┌─────────┐
│ Browser │
└────┬────┘
     │
     │ 1. GET /accounts/register/
     ▼
┌────────────────────────────────┐
│   Django URL Router            │
│   Match: accounts.urls         │
└────────┬───────────────────────┘
         │
         │ 2. Call views.register(request)
         ▼
┌────────────────────────────────┐
│   views.register()             │
│   - Create empty form          │
│   - Render template            │
└────────┬───────────────────────┘
         │
         │ 3. Return HTML
         ▼
┌─────────────────────────────────┐
│   Template: register.html      │
│   - Base layout from base.html │
│   - Form với CSRF token        │
└────────┬────────────────────────┘
         │
         │ 4. Display form
         ▼
┌─────────┐     5. User fill & submit
│ Browser │◄────────────────────────┐
└────┬────┘                         │
     │                              │
     │ 6. POST /accounts/register/  │
     │    (username, email, pass)   │
     ▼                              │
┌────────────────────────────────┐ │
│   views.register()             │ │
│   - Validate form              │ │
│   - form.is_valid()?           │ │
└────────┬───────────────────────┘ │
         │                          │
         │ 7a. Valid               │
         ▼                          │
┌────────────────────────────────┐ │
│   Database                     │ │
│   - Hash password              │ │
│   - INSERT INTO accounts_user  │ │
└────────┬───────────────────────┘ │
         │                          │
         │ 8. User created          │
         ▼                          │
┌────────────────────────────────┐ │
│   login(request, user)         │ │
│   - Create session             │ │
│   - Set sessionid cookie       │ │
└────────┬───────────────────────┘ │
         │                          │
         │ 9. Redirect to home      │
         ▼                          │
┌─────────┐                        │
│ Browser │◄───────────────────────┘
│ /       │
└─────────┘
```

---

### 2. Login Flow

```
User vào /accounts/login/
         ↓
GET request → LoginView (Django built-in)
         ↓
Render login.html với empty form
         ↓
User nhập username + password
         ↓
POST request với credentials
         ↓
LoginView.form_valid():
  1. Get username & password
  2. Hash password
  3. Query DB: SELECT * FROM accounts_customuser WHERE username = ?
  4. Compare hashed passwords
         ↓
     Match?
    ┌─────┴─────┐
    │           │
   YES         NO
    │           │
    ▼           ▼
 Success     Fail
    │           │
    │           └─> Re-render form with error
    │
    ▼
Create session:
  - Generate session_id
  - Store in django_session table
  - Set cookie: sessionid=xyz123
    │
    ▼
Redirect to LOGIN_REDIRECT_URL (/)
```

---

### 3. Permission Check Flow

```
User request /admin/shop/product/add/
         ↓
Django middleware:
  1. SessionMiddleware
     - Read sessionid cookie
     - Load session from DB
     - Get user_id from session
         ↓
  2. AuthenticationMiddleware
     - Load user from DB
     - Set request.user
         ↓
  3. Check permissions:
     - user.has_perm('shop.add_product')?
         ↓
     ┌────┴─────┐
     │          │
    YES        NO
     │          │
     ▼          ▼
  Allow     Deny (403)
     │
     ▼
Call view: add_product()
```

---

### 4. Database Query Flow

**Example**: Get all active products

```python
# Code
products = Product.objects.filter(is_active=True)
```

**Flow**:
```
1. Django ORM builds SQL query
   ↓
   SQL: SELECT * FROM shop_product WHERE is_active = TRUE
   ↓
2. Send to PostgreSQL
   ↓
3. PostgreSQL executes query
   ↓
4. Return rows (raw data)
   ↓
5. Django ORM converts to Python objects
   ↓
6. Return QuerySet of Product instances
```

**With join** (User with groups):
```python
user = User.objects.get(id=1)
groups = user.groups.all()
```

**SQL**:
```sql
SELECT g.* 
FROM auth_group g
JOIN accounts_customuser_groups ug ON g.id = ug.group_id
WHERE ug.customuser_id = 1;
```

---

### 5. Template Rendering Flow

```
View returns: render(request, 'shop/home.html', {'products': products})
         ↓
1. Load template: shop/home.html
   - Extends base.html
         ↓
2. Process template inheritance:
   - Start with base.html
   - Fill {% block content %} from home.html
         ↓
3. Process context variables:
   - Replace {{ product.name }} with actual data
         ↓
4. Process template tags:
   - {% for product in products %} → Loop
   - {% if user.is_authenticated %} → Conditional
   - {% url 'home' %} → Generate URL
         ↓
5. Generate final HTML string
         ↓
6. Return HttpResponse with HTML
         ↓
7. Send to browser
```

---

## 🎓 GIẢI THÍCH CHO NGƯỜI MỚI

### Django hoạt động như thế nào?

**Django = MTV Pattern**:
- **M**odel: Database layer (models.py)
- **T**emplate: Presentation layer (HTML templates)
- **V**iew: Logic layer (views.py)

```
Request → URLs → View → Model (Database)
                  ↓
              Template → Response
```

### Request-Response Cycle

```
1. User clicks link
   ↓
2. Browser sends HTTP Request
   GET /products/ HTTP/1.1
   Host: localhost:8004
   Cookie: sessionid=xyz123
   ↓
3. Django receives request
   ↓
4. Middleware processing:
   - Parse cookies
   - Load session
   - Authenticate user
   ↓
5. URL Router matches path
   /products/ → shop.views.product_list
   ↓
6. View executes:
   - Query database
   - Process data
   - Render template
   ↓
7. Return HTTP Response
   HTTP/1.1 200 OK
   Content-Type: text/html
   
   <html>...</html>
   ↓
8. Browser renders HTML
```

### Database Migrations

**Tại sao cần migrations?**
- Models (Python code) → Database tables (SQL)
- Migrations = File chứa instructions để tạo/sửa tables

**Process**:
```bash
# 1. Tạo migration file
python manage.py makemigrations

# Django generates: accounts/migrations/0001_initial.py
# Chứa: CreateModel, AddField, etc.

# 2. Apply migration
python manage.py migrate

# Django runs SQL:
# CREATE TABLE accounts_customuser (...);
# CREATE INDEX ...;
```

### Session vs Cookie

**Cookie**:
- Data lưu ở browser
- Kích thước nhỏ (4KB)
- Example: `sessionid=abc123`

**Session**:
- Data lưu ở server (database)
- Kích thước lớn
- Example:
  ```python
  session_data = {
      'user_id': 1,
      'cart': [1, 2, 3],
      'last_login': '2024-10-30'
  }
  ```

**How they work together**:
```
Browser                        Server
   |                              |
   | Cookie: sessionid=abc123     |
   |----------------------------->|
   |                              | Lookup in database:
   |                              | SELECT * FROM django_session
   |                              | WHERE session_key='abc123'
   |                              | 
   |                              | Get: user_id=1
   |                              | Load user data
   | Response với user info       |
   |<-----------------------------|
```

---

## 🎯 KẾT LUẬN

### Các khái niệm chính đã học:

1. **Django Framework**: Web framework với MTV pattern
2. **Authentication**: Xác thực người dùng (login/logout)
3. **Authorization**: Phân quyền (permissions, groups)
4. **ORM**: Object-Relational Mapping (Python ↔ SQL)
5. **Templates**: Dynamic HTML rendering
6. **Admin Panel**: Built-in content management
7. **Docker**: Containerization và orchestration

### Flow hoàn chỉnh của 1 request:

```
Browser → Docker → Django URL Router → Middleware 
→ View → Model → Database → Model → View → Template → Response
```

### Điểm mạnh của project này:

✅ Custom User model với email login  
✅ Role-based permissions (Admin/Staff/Customer)  
✅ Django Admin customization  
✅ Secure password hashing  
✅ CSRF protection  
✅ Session-based authentication  
✅ Docker containerization  
✅ PostgreSQL database  

### Có thể mở rộng:

🔜 Email verification  
🔜 Password reset via email  
🔜 Shopping cart checkout  
🔜 Payment integration  
🔜 REST API (Django REST Framework)  
🔜 Frontend framework (React/Vue)  

---

**Happy Learning! 🎉**
