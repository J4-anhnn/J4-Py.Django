# 🎤 KỊCH BẢN TRÌNH BÀY PROJECT - AUTH SYSTEM

## 📋 MỤC LỤC TRÌNH BÀY

1. [Giới thiệu tổng quan](#1-giới-thiệu-tổng-quan)
2. [Kiến trúc hệ thống](#2-kiến-trúc-hệ-thống)
3. [Docker setup](#3-docker-setup)
4. [Django configuration](#4-django-configuration)
5. [Database models](#5-database-models)
6. [Authentication system](#6-authentication-system)
7. [Authorization & Permissions](#7-authorization--permissions)
8. [Frontend & Templates](#8-frontend--templates)
9. [Admin panel](#9-admin-panel)
10. [Demo live](#10-demo-live)
11. [Security features](#11-security-features)
12. [Kết luận](#12-kết-luận)

---

## 1. GIỚI THIỆU TỔNG QUAN

### 🎯 Mở đầu (2 phút)

**Script:**
```
"Xin chào mọi người! Hôm nay em xin trình bày về project Authentication System 
mà em đã xây dựng với Django.

Project này là một hệ thống xác thực và phân quyền người dùng hoàn chỉnh, 
kết hợp với tính năng quản lý sản phẩm cơ bản.

Mục tiêu chính:
- Xây dựng hệ thống authentication an toàn
- Implement role-based access control
- Tạo admin panel tùy chỉnh
- Áp dụng best practices trong Django

Công nghệ sử dụng:
✅ Django 4.2.7 - Python web framework
✅ PostgreSQL 15 - Relational database
✅ Docker & Docker Compose - Containerization
✅ Bootstrap 5 - Frontend framework

Em sẽ trình bày theo flow từ cơ sở hạ tầng đến application layer, 
rồi demo trực tiếp các tính năng."
```

**Slide/Screen:** 
- Project structure tree
- Technology stack icons
- Architecture diagram

---

## 2. KIẾN TRÚC HỆ THỐNG

### 🏗️ Architecture Overview (3 phút)

**Script:**
```
"Đầu tiên, em xin giới thiệu kiến trúc tổng quan của hệ thống.

[Vẽ hoặc show diagram]

Hệ thống gồm 3 layers chính:

1. PRESENTATION LAYER - Browser Client
   - User tương tác qua web browser
   - Gửi HTTP requests
   - Nhận HTML responses

2. APPLICATION LAYER - Django Web Server
   - Container: auth_system_web
   - Port: 8004 (external) → 8000 (internal)
   - Xử lý business logic
   - Render templates
   - Handle authentication

3. DATA LAYER - PostgreSQL Database
   - Container: auth_system_db
   - Port: 5436 (external) → 5432 (internal)
   - Store users, products, sessions
   - ACID compliance

Điểm đặc biệt:
✅ Containerized - Dễ deploy, portable
✅ Separated concerns - Mỗi layer có trách nhiệm riêng
✅ Scalable - Có thể scale từng layer độc lập
✅ Docker networking - Containers communicate qua internal network
```

**Show:**
```
┌─────────────────────────────────────────────┐
│              Browser (Client)               │
└─────────────────┬───────────────────────────┘
                  │ HTTP Request (Port 8004)
                  ▼
┌─────────────────────────────────────────────┐
│         Docker: auth_system_web             │
│  ┌────────────────────────────────────┐    │
│  │        Django Application          │    │
│  │  ├─ URL Router                    │    │
│  │  ├─ Middleware                    │    │
│  │  ├─ Views                         │    │
│  │  ├─ Models (ORM)                  │    │
│  │  └─ Templates                     │    │
│  └────────────────────────────────────┘    │
└─────────────────┬───────────────────────────┘
                  │ SQL Queries (Internal network)
                  ▼
┌─────────────────────────────────────────────┐
│         Docker: auth_system_db              │
│         PostgreSQL Database                 │
└─────────────────────────────────────────────┘
```

---

## 3. DOCKER SETUP

### 🐳 Docker Configuration (5 phút)

**Script - Part 1: docker-compose.yml:**
```
"Bây giờ em sẽ đi vào chi tiết Docker setup.

[Mở file docker-compose.yml]

Em sử dụng Docker Compose để orchestrate 2 services:
```

**Show docker-compose.yml và giải thích:**
```yaml
services:
  # SERVICE 1: PostgreSQL Database
  db:
    image: postgres:15-alpine        # ← Alpine version: nhẹ, chỉ ~5MB
    container_name: auth_system_db   # ← Tên container cố định
    environment:
      POSTGRES_DB: auth_system_db    # ← Database name
      POSTGRES_USER: postgres         # ← Default user
      POSTGRES_PASSWORD: postgres     # ⚠️ Production: dùng secrets
    ports:
      - "5436:5432"                   # ← Host:Container mapping
                                      #    Dùng 5436 để tránh conflict
    volumes:
      - pgdata_auth:/var/lib/postgresql/data  # ← Persist data
    healthcheck:                      # ← Health monitoring
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 5s                    # Check mỗi 5 giây
      timeout: 5s
      retries: 5                      # Retry 5 lần
```

**Script - Part 2:**
```
"Điểm quan trọng ở đây là HEALTHCHECK.

Tại sao cần healthcheck?
- Web container phải đợi database ready
- Nếu không có, web sẽ crash vì "Connection refused"
- Healthcheck đảm bảo db sẵn sàng trước khi start web

Bây giờ là web service:
```

```yaml
  # SERVICE 2: Django Web App
  web:
    build: .                          # ← Build from Dockerfile
    container_name: auth_system_web
    command: bash -c "                # ← Startup commands
      python manage.py makemigrations &&
      python manage.py migrate &&
      python manage.py runserver 0.0.0.0:8000
    "
    volumes:
      - .:/app                        # ← Mount code for hot reload
    ports:
      - "8004:8000"                   # ← External:Internal
    environment:                      # ← Environment variables
      - SECRET_KEY=django-insecure-development-key
      - DEBUG=True
      - DATABASE_NAME=auth_system_db
      - DATABASE_USER=postgres
      - DATABASE_PASSWORD=postgres
      - DATABASE_HOST=db              # ← Service name, NOT localhost!
      - DATABASE_PORT=5432
    depends_on:                       # ← Dependency management
      db:
        condition: service_healthy    # ← Wait for health check
```

**Script - Part 3: Dockerfile:**
```
"Bây giờ xem Dockerfile để hiểu web container được build như thế nào:

[Mở Dockerfile]
```

**Show Dockerfile:**
```dockerfile
FROM python:3.11-slim              # ← Base image: Python 3.11 slim

WORKDIR /app                       # ← Working directory

COPY requirements.txt .            # ← Copy dependencies first
RUN pip install --no-cache-dir -r requirements.txt  # ← Install

COPY . .                           # ← Copy source code

EXPOSE 8000                        # ← Document port (không thực sự open)

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
```

**Script - Part 4:**
```
"Docker layering strategy:
1. Base image (python:3.11-slim)
2. Install dependencies (cached nếu requirements.txt không đổi)
3. Copy code (chỉ rebuild layer này khi code thay đổi)

Lợi ích:
✅ Build nhanh với Docker cache
✅ Reproducible - Build giống nhau mọi lúc
✅ Isolated - Không conflict với system packages

Để start hệ thống:
```

**Show terminal:**
```bash
# Stop all containers
docker stop $(docker ps -q)

# Build và start
docker-compose up --build -d

# Check status
docker-compose ps

# Result:
# ✅ db: Up (healthy)
# ✅ web: Up
```

---

## 4. DJANGO CONFIGURATION

### ⚙️ Settings.py Deep Dive (7 phút)

**Script - Part 1: Core Settings:**
```
"Bây giờ em đi vào Django configuration - trái tim của project.

[Mở auth_system/settings.py]

File này control toàn bộ behavior của Django application.
Em sẽ giải thích từng section:
```

**Show settings.py - Section 1: Security:**
```python
# SECTION 1: SECURITY SETTINGS
SECRET_KEY = config('SECRET_KEY', default='django-insecure-dev-key')
DEBUG = config('DEBUG', default=True, cast=bool)

# ALLOWED_HOSTS - Bảo vệ Host Header attacks
if DEBUG:
    ALLOWED_HOSTS = ['*']  # Development: accept all
else:
    ALLOWED_HOSTS = config('ALLOWED_HOSTS', 
                          default='localhost,127.0.0.1').split(',')
```

**Script:**
```
"Security best practices:
1. SECRET_KEY từ environment variable - không commit vào git
2. DEBUG = False trong production
3. ALLOWED_HOSTS restrict trong production

Tại sao ALLOWED_HOSTS quan trọng?
- Django check HTTP Host header
- Ngăn chặn Host Header Injection attacks
- Example attack: attacker gửi Host: evil.com → Django tin đó là domain thật
```

**Show settings.py - Section 2: Installed Apps:**
```python
# SECTION 2: INSTALLED APPS
INSTALLED_APPS = [
    # Django built-in apps
    'django.contrib.admin',        # Admin panel
    'django.contrib.auth',         # Authentication framework
    'django.contrib.contenttypes', # Content type system
    'django.contrib.sessions',     # Session framework
    'django.contrib.messages',     # Messaging framework
    'django.contrib.staticfiles',  # Static file management
    
    # Custom apps
    'accounts',                    # Authentication & User management
    'shop',                        # E-commerce features
]
```

**Script:**
```
"INSTALLED_APPS define các apps được activate.

Order matters!
- Built-in apps trước
- Custom apps sau
- Một số apps phụ thuộc apps khác (e.g., admin cần auth)

Custom apps:
- accounts: Handle authentication, user profile, permissions
- shop: Product management, shopping features
```

**Show settings.py - Section 3: Middleware:**
```python
# SECTION 3: MIDDLEWARE
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',      # ⭐ CSRF protection
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
```

**Script:**
```
"Middleware là gì?
- Các lớp xử lý giữa request và response
- Chạy theo thứ tự từ trên xuống (request)
- Chạy ngược lại từ dưới lên (response)

Flow:
Request → Security → Sessions → Common → CSRF → Auth → View
View → Auth → CSRF → Common → Sessions → Security → Response

Key middleware:
1. SecurityMiddleware: Set security headers
2. SessionMiddleware: Load session data
3. CsrfViewMiddleware: Protect CSRF attacks
4. AuthenticationMiddleware: Attach user to request

Example: Mỗi request, AuthMiddleware:
- Đọc session ID từ cookie
- Load user từ database
- Gắn vào request.user
- View có thể dùng request.user ngay
```

**Show settings.py - Section 4: Database:**
```python
# SECTION 4: DATABASE
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': config('DATABASE_NAME', default='auth_system_db'),
        'USER': config('DATABASE_USER', default='postgres'),
        'PASSWORD': config('DATABASE_PASSWORD', default='postgres'),
        'HOST': config('DATABASE_HOST', default='localhost'),
        'PORT': config('DATABASE_PORT', default='5432'),
    }
}
```

**Script:**
```
"Database configuration:
- Engine: postgresql (production-ready, ACID compliant)
- Credentials từ environment variables
- HOST='db' trong Docker (service name)
- PORT=5432 (internal port, không phải 5436)

Tại sao PostgreSQL?
✅ ACID compliance
✅ Advanced features (JSON, full-text search)
✅ Scalable
✅ Django ORM fully support

Alternative: SQLite (dev only), MySQL, MariaDB
```

**Show settings.py - Section 5: Custom User:**
```python
# SECTION 5: AUTHENTICATION
AUTH_USER_MODEL = 'accounts.CustomUser'
```

**Script:**
```
"Đây là setting CỰC KỲ quan trọng!

AUTH_USER_MODEL define User model nào sẽ dùng.
- Default: django.contrib.auth.models.User
- Em override: accounts.CustomUser

⚠️ PHẢI SET NGAY TỪ ĐẦU PROJECT!
- Nếu đã migrate rồi mới đổi → disaster
- Phải rebuild database

Tại sao custom User?
- Add thêm fields: phone, address, avatar, etc.
- Email login thay vì username
- Flexible cho future requirements
```

**Show settings.py - Section 6: Password Validators:**
```python
# SECTION 6: PASSWORD SECURITY
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
        'OPTIONS': {'min_length': 8},
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]
```

**Script:**
```
"4 password validators:

1. UserAttributeSimilarityValidator
   - Password không được giống username, email, first_name
   - Example: username='john', password='john123' → ❌

2. MinimumLengthValidator
   - Minimum 8 characters
   - Configurable qua OPTIONS

3. CommonPasswordValidator
   - Check against list of 20,000 common passwords
   - 'password123', '12345678', 'qwerty' → ❌

4. NumericPasswordValidator
   - Password không được toàn số
   - '12345678' → ❌

Password được hash bằng PBKDF2 (default):
- PBKDF2-SHA256 với 600,000 iterations
- Salt random
- Không thể reverse
```

**Show settings.py - Section 7: Sessions:**
```python
# SECTION 7: SESSION MANAGEMENT
SESSION_ENGINE = 'django.contrib.sessions.backends.db'
SESSION_COOKIE_AGE = 1209600  # 2 weeks (in seconds)
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SECURE = not DEBUG  # True in production (HTTPS)
CSRF_COOKIE_SECURE = not DEBUG
```

**Script:**
```
"Session configuration:

1. SESSION_ENGINE = 'db'
   - Store session data trong PostgreSQL
   - Alternative: cache, file, signed_cookies
   - DB: persistent, secure, scalable

2. SESSION_COOKIE_AGE = 1209600
   - 2 weeks = 14 days × 24 hours × 60 minutes × 60 seconds
   - User tự động logout sau 2 weeks
   - Slide với mỗi request (rolling expiration)

3. SESSION_COOKIE_HTTPONLY = True
   - Cookie không access được từ JavaScript
   - Prevent XSS attacks
   - document.cookie cannot read session cookie

4. SESSION_COOKIE_SECURE = True (production)
   - Cookie chỉ gửi qua HTTPS
   - Prevent man-in-the-middle attacks
   - Auto enable khi DEBUG=False

Session flow:
- Login → Django tạo session → Lưu vào DB
- Response: Set-Cookie: sessionid=xyz123
- Future requests: Cookie: sessionid=xyz123
- Django lookup session → Load user
```

---

## 5. DATABASE MODELS

### 📊 Models Deep Dive (8 phút)

**Script - Part 1: CustomUser Model:**
```
"Bây giờ em sẽ nói về Database models - cách Django định nghĩa database schema.

[Mở accounts/models.py]

Em bắt đầu với CustomUser model:
```

**Show accounts/models.py:**
```python
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.db import models
import datetime

class CustomUser(AbstractUser):
    """Custom User model với email login"""
    
    # Inherited fields từ AbstractUser:
    # - username, password, first_name, last_name
    # - email, is_staff, is_active, is_superuser
    # - date_joined, last_login
    
    # Custom fields:
    email = models.EmailField(unique=True)
    phone = models.CharField(
        max_length=20, 
        blank=True,
        validators=[RegexValidator(
            r'^\+?1?\d{9,15}$',
            message="Phone: '+999999999'. Up to 15 digits."
        )]
    )
    address = models.TextField(blank=True)
    avatar = models.ImageField(
        upload_to='avatars/', 
        blank=True, 
        null=True
    )
    is_verified = models.BooleanField(default=False)
    date_of_birth = models.DateField(null=True, blank=True)
    
    class Meta:
        ordering = ['-date_joined']  # Newest first
    
    def __str__(self):
        return self.email or self.username
```

**Script:**
```
"Giải thích chi tiết:

1. Inheritance: AbstractUser
   - AbstractUser là Django's base User model
   - Có sẵn username, password, email, etc.
   - Em chỉ cần add thêm fields

2. Email field:
   - unique=True: Không duplicate
   - EmailField: Auto validate email format
   - Có thể dùng email để login

3. Phone field với Validator:
   - RegexValidator check format
   - Pattern: ^\+?1?\d{9,15}$
     + \+? : Optional plus sign
     + 1? : Optional 1 (country code)
     + \d{9,15} : 9-15 digits
   - Example valid: +84123456789, 0123456789
   - Example invalid: abc123, 12345

4. Avatar field:
   - ImageField: Validate image files
   - upload_to='avatars/': Save vào media/avatars/
   - Pillow library required (đã có trong requirements.txt)

5. Meta class:
   - ordering = ['-date_joined']: Sort by newest
   - Minus sign = descending order

6. __str__ method:
   - Hiển thị khi print(user)
   - Dùng trong admin panel
   - Return email hoặc username
```

**Show utility methods:**
```python
    def get_full_name(self):
        """Return full name"""
        full_name = f"{self.first_name} {self.last_name}"
        return full_name.strip() or self.username
    
    @property
    def age(self):
        """Calculate age from date_of_birth"""
        if self.date_of_birth:
            today = datetime.date.today()
            return today.year - self.date_of_birth.year - (
                (today.month, today.day) < 
                (self.date_of_birth.month, self.date_of_birth.day)
            )
        return None
```

**Script:**
```
"Utility methods:

1. get_full_name()
   - Concatenate first_name + last_name
   - Fallback to username nếu empty
   - Dùng trong templates: {{ user.get_full_name }}

2. age property
   - @property: Call như attribute (user.age, không phải user.age())
   - Calculate age correctly (account for birthday not yet passed this year)
   - Return None nếu không có date_of_birth

Database table generated:
```

**Show SQL:**
```sql
CREATE TABLE accounts_customuser (
    id SERIAL PRIMARY KEY,
    password VARCHAR(128),
    last_login TIMESTAMP,
    is_superuser BOOLEAN,
    username VARCHAR(150) UNIQUE,
    first_name VARCHAR(150),
    last_name VARCHAR(150),
    email VARCHAR(254) UNIQUE,
    is_staff BOOLEAN,
    is_active BOOLEAN,
    date_joined TIMESTAMP,
    phone VARCHAR(20),
    address TEXT,
    avatar VARCHAR(100),
    is_verified BOOLEAN,
    date_of_birth DATE
);

CREATE INDEX accounts_customuser_email_idx ON accounts_customuser(email);
CREATE INDEX accounts_customuser_username_idx ON accounts_customuser(username);
```

**Script - Part 2: Product Model:**
```
"Bây giờ sang Product model:

[Mở shop/models.py]
```

**Show shop/models.py:**
```python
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
```

**Script:**
```
"Product model highlights:

1. Slug field:
   - URL-friendly version of name
   - 'iPhone 15 Pro' → 'iphone-15-pro'
   - unique=True: Mỗi product có slug riêng
   - Dùng trong URLs: /products/iphone-15-pro/

2. Price với Validator:
   - DecimalField: Chính xác cho tiền (không dùng FloatField!)
   - max_digits=10: Tổng số digits
   - decimal_places=2: Số chữ số sau dấu phẩy
   - Example: 99999999.99
   - MinValueValidator(0): Không cho giá âm

3. Stock với Validator:
   - IntegerField: Số nguyên
   - Không cho negative stock

4. Timestamps:
   - created_at: auto_now_add=True → Set khi tạo, không đổi
   - updated_at: auto_now=True → Update mỗi lần save

5. Meta - Indexes:
   - Index on 'slug': Fast lookups by slug
   - Composite index on ['is_active', '-created_at']:
     + Query: Product.objects.filter(is_active=True).order_by('-created_at')
     + Index giúp query này cực nhanh
   - Quan trọng khi có nhiều records
```

**Show utility methods:**
```python
    @property
    def is_in_stock(self):
        return self.stock > 0
    
    @property
    def stock_status(self):
        if self.stock == 0:
            return 'Out of Stock'
        elif self.stock < 10:
            return 'Low Stock'
        return 'In Stock'
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
```

**Script:**
```
"Utility methods:

1. is_in_stock property:
   - Simple boolean check
   - Dùng trong templates: {% if product.is_in_stock %}

2. stock_status property:
   - Return human-readable status
   - Business logic: < 10 = Low Stock
   - Dùng trong admin panel

3. save() override:
   - Auto-generate slug từ name
   - Chỉ generate nếu chưa có slug
   - slugify(): Built-in Django utility
   - Example: 'MacBook Pro M3' → 'macbook-pro-m3'
```

---

## 6. AUTHENTICATION SYSTEM

### 🔐 Authentication Flow (6 phút)

**Script:**
```
"Bây giờ em sẽ nói về Authentication system - cách user đăng ký và đăng nhập.

[Show diagram trước]
```

**Show diagram:**
```
REGISTRATION FLOW:
┌──────────┐  1. GET /register/   ┌─────────┐
│ Browser  │─────────────────────>│  View   │
└──────────┘                       └────┬────┘
     ▲                                  │
     │ 2. HTML form                     │ 3. Create form
     │◄─────────────────────────────────┘
     │
     │ 4. POST (username, email, pass)
     │────────────────────────────────>┌─────────┐
                                       │  View   │
                                       └────┬────┘
                                            │ 5. Validate
                                            ▼
                                       ┌─────────┐
                                       │  Form   │
                                       └────┬────┘
                                            │ 6. Save
                                            ▼
                                       ┌──────────┐
                                       │ Database │
                                       └────┬─────┘
                                            │ 7. User created
     ┌──────────────────────────────────────┘
     │ 8. Auto login + redirect
     ▼
┌──────────┐
│ Browser  │
└──────────┘
```

**Script - Part 1: Registration Form:**
```
"Bắt đầu với Registration Form:

[Mở accounts/forms.py]
```

**Show accounts/forms.py:**
```python
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    """Form đăng ký user"""
    email = forms.EmailField(required=True)
    
    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'first_name', 'last_name', 
                  'password1', 'password2')
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control', 
                'placeholder': 'Username'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control', 
                'placeholder': 'Email'
            }),
            # ... other fields
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control', 
            'placeholder': 'Password'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control', 
            'placeholder': 'Confirm Password'
        })
    
    def clean_email(self):
        """Normalize and validate email"""
        email = self.cleaned_data.get('email')
        if email:
            email = email.lower().strip()
            if CustomUser.objects.filter(email=email).exists():
                raise forms.ValidationError(
                    "This email address is already in use."
                )
        return email
```

**Script:**
```
"Form explanation:

1. Inheritance: UserCreationForm
   - Django's built-in registration form
   - Có sẵn username, password1, password2 validation
   - Password1 == password2 check tự động

2. Meta class:
   - model: Specify CustomUser
   - fields: Define fields hiển thị
   - widgets: Customize HTML rendering
     + Add Bootstrap classes
     + Add placeholders

3. __init__ override:
   - Customize password fields
   - Không thể dùng widgets trong Meta cho password fields
   - Phải update trong __init__

4. clean_email() custom validation:
   - Django auto call clean_<fieldname>() methods
   - Normalize: lowercase, strip spaces
   - Check duplicate: Query database
   - Raise ValidationError nếu duplicate
   - Return cleaned value

Validations tự động:
✅ Username: Unique, alphanumeric
✅ Email: Valid format, unique (từ clean_email)
✅ Password1 == Password2
✅ Password strength (từ AUTH_PASSWORD_VALIDATORS trong settings)
```

**Script - Part 2: Registration View:**
```
"Bây giờ xem View xử lý registration:

[Mở accounts/views.py]
```

**Show accounts/views.py:**
```python
def register(request):
    """View đăng ký"""
    if request.method == 'POST':
        # User submitted form
        form = CustomUserCreationForm(request.POST)
        
        if form.is_valid():
            # All validations passed
            user = form.save(commit=False)  # Don't save yet
            user.email = user.email.lower()  # Normalize
            user.save()  # Now save to database
            
            login(request, user)  # Auto login
            messages.success(
                request, 
                f'Welcome {user.username}! Registration successful!'
            )
            return redirect('home')
        else:
            # Validation failed
            messages.error(
                request, 
                'Please correct the errors below.'
            )
    else:
        # GET request - show empty form
        form = CustomUserCreationForm()
    
    return render(request, 'accounts/register.html', {'form': form})
```

**Script:**
```
"View explanation:

1. HTTP Method check:
   - GET: Show empty form
   - POST: Process form data

2. Form processing:
   - Create form instance với request.POST data
   - form.is_valid(): Trigger all validations
     + Field-level validation
     + clean_<field>() methods
     + Model validators

3. Save strategy:
   - commit=False: Create instance nhưng chưa save DB
   - Có thể modify trước khi save
   - Example: Normalize email
   - user.save(): Persist to database

4. Auto login:
   - login(request, user): Django's login function
   - Create session
   - Set session cookie
   - Better UX - không cần login lại

5. Messages framework:
   - messages.success(): Success message
   - messages.error(): Error message
   - Hiển thị trong template (base.html có code)

6. Redirect:
   - return redirect('home'): Redirect to home page
   - 'home': URL name (defined trong urls.py)

Password hashing:
- Django tự động hash password
- Không bao giờ store plain text
- PBKDF2-SHA256 algorithm
```

**Script - Part 3: Login Flow:**
```
"Login flow đơn giản hơn vì Django có built-in view:

[Mở accounts/urls.py]
```

**Show accounts/urls.py:**
```python
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    
    path('login/', auth_views.LoginView.as_view(
        template_name='accounts/login.html'
    ), name='login'),
    
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    path('profile/', views.profile, name='profile'),
]
```

**Script:**
```
"URL configuration:

1. register/: Custom view (đã nói ở trên)

2. login/: Django's LoginView
   - Built-in class-based view
   - Handle GET (show form) và POST (process login)
   - template_name: Specify custom template
   - Default: registration/login.html

3. logout/: Django's LogoutView
   - Simple logout
   - Clear session
   - Redirect to home (từ LOGOUT_REDIRECT_URL trong settings)

4. profile/: Custom view (sẽ nói sau)

Login flow internally:
```

```
POST /accounts/login/
  ↓
LoginView receives username + password
  ↓
authenticate(username=username, password=password)
  ↓
Hash password with same algorithm
  ↓
Compare with hashed password in database
  ↓
Match? → Create session → Set cookie → Redirect
No match? → Show error
```

---

## 7. AUTHORIZATION & PERMISSIONS

### 🔑 Permissions System (7 phút)

**Script - Part 1: Django Permissions Model:**
```
"Authentication = WHO you are
Authorization = WHAT you can do

Django có built-in permissions system. Em sẽ giải thích:

[Show diagram]
```

**Show diagram:**
```
┌─────────────────────────────────────────┐
│           PERMISSION MODEL              │
└─────────────────────────────────────────┘
                  │
          ┌───────┴───────┐
          │               │
          ▼               ▼
   ┌───────────┐    ┌──────────┐
   │   User    │    │  Group   │
   └─────┬─────┘    └────┬─────┘
         │               │
         └───────┬───────┘
                 │
                 ▼
          ┌─────────────┐
          │ Permission  │
          └─────────────┘
                 │
                 ▼
          ┌─────────────┐
          │   Model     │
          └─────────────┘
```

**Script:**
```
"Django permissions:

Mỗi Model tự động có 4 permissions:
1. view_<model>: Can view
2. add_<model>: Can add
3. change_<model>: Can change
4. delete_<model>: Can delete

Example Product model:
- shop.view_product
- shop.add_product
- shop.change_product
- shop.delete_product

Format: <app>.<action>_<model>

Permissions có thể assign cho:
- User directly
- Group (recommended)

Em sử dụng Group-based permissions:
```

**Show setup_groups.py:**
```python
from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from shop.models import Product

class Command(BaseCommand):
    help = 'Setup user groups and permissions'
    
    def handle(self, *args, **kwargs):
        # Create groups
        admin_group, _ = Group.objects.get_or_create(name='Admin')
        staff_group, _ = Group.objects.get_or_create(name='Staff')
        customer_group, _ = Group.objects.get_or_create(name='Customer')
        
        # Get Product permissions
        product_ct = ContentType.objects.get_for_model(Product)
        
        view_product = Permission.objects.get(
            codename='view_product', 
            content_type=product_ct
        )
        add_product = Permission.objects.get(
            codename='add_product', 
            content_type=product_ct
        )
        change_product = Permission.objects.get(
            codename='change_product', 
            content_type=product_ct
        )
        delete_product = Permission.objects.get(
            codename='delete_product', 
            content_type=product_ct
        )
        
        # Assign permissions to groups
        admin_group.permissions.set([
            view_product, 
            add_product, 
            change_product, 
            delete_product
        ])
        
        staff_group.permissions.set([
            view_product, 
            change_product
        ])
        
        customer_group.permissions.set([
            view_product
        ])
        
        self.stdout.write(
            self.style.SUCCESS('Successfully created groups and permissions')
        )
```

**Script:**
```
"Management command explanation:

1. get_or_create():
   - Try to get existing group
   - If not exist, create new
   - Idempotent: Chạy nhiều lần không lỗi

2. ContentType system:
   - Django's way to reference models
   - product_ct = reference to Product model
   - Cần để query permissions

3. Permission assignment:
   Admin Group:
   ✅ view_product
   ✅ add_product
   ✅ change_product
   ✅ delete_product
   
   Staff Group:
   ✅ view_product
   ✅ change_product
   ❌ add_product
   ❌ delete_product
   
   Customer Group:
   ✅ view_product
   ❌ add_product
   ❌ change_product
   ❌ delete_product

4. permissions.set():
   - Replace all permissions
   - Alternative: add(), remove()

Run command:
```

```bash
docker-compose exec web python manage.py setup_groups
```

**Script - Part 2: Permission Checks:**
```
"Sử dụng permissions trong code:
```

**Show example:**
```python
# 1. In views - Decorator
from django.contrib.auth.decorators import permission_required

@permission_required('shop.add_product', raise_exception=True)
def add_product(request):
    # Only users với permission 'add_product' có thể vào
    # raise_exception=True: Return 403 Forbidden nếu không có permission
    # Default: Redirect to login
    pass

# 2. In views - Manual check
def some_view(request):
    if request.user.has_perm('shop.add_product'):
        # User has permission
        pass
    else:
        # User doesn't have permission
        return HttpResponseForbidden()

# 3. In templates
{% if perms.shop.add_product %}
    <button>Add Product</button>
{% else %}
    <p>You don't have permission to add products.</p>
{% endif %}

# 4. Check multiple permissions
if request.user.has_perms(['shop.add_product', 'shop.change_product']):
    # User has both permissions
    pass
```

**Script:**
```
"Permission check flow:
```

```
User makes request
  ↓
Middleware loads user
  ↓
View checks permission: user.has_perm('shop.add_product')
  ↓
Django query:
  1. Check user.is_superuser? → True = has all permissions
  2. Check user's direct permissions
  3. Check user's groups' permissions
  ↓
Return True/False
  ↓
Allow/Deny access
```

---

## 8. FRONTEND & TEMPLATES

### 🎨 Template System (5 phút)

**Script:**
```
"Bây giờ nói về Frontend - cách render HTML.

Django sử dụng Template engine riêng: Django Template Language (DTL)

[Mở templates/base.html]
```

**Show templates/base.html - Part 1:**
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{% block title %}Auth System{% endblock %}</title>
    
    <!-- Bootstrap CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.10.0/font/bootstrap-icons.css">
    
    {% block extra_css %}{% endblock %}
</head>
```

**Script:**
```
"Template syntax:

1. {% block title %}...{% endblock %}
   - Define block có thể override
   - Child templates có thể replace content
   - Example: register.html set title = "Register"

2. {% block extra_css %}{% endblock %}
   - Empty block
   - Child templates có thể add extra CSS

3. Bootstrap CDN:
   - Load Bootstrap CSS từ CDN
   - Production: Nên host local hoặc CDN có cache
   - Bootstrap Icons: Icon font
```

**Show templates/base.html - Part 2:**
```html
<body>
    <nav class="navbar navbar-expand-lg navbar-dark bg-primary">
        <div class="container">
            <a class="navbar-brand" href="{% url 'home' %}">
                <i class="bi bi-shield-lock"></i> Auth System
            </a>
            <div class="navbar-nav ms-auto">
                {% if user.is_authenticated %}
                    <li class="nav-item dropdown">
                        <a class="nav-link dropdown-toggle" href="#" 
                           data-bs-toggle="dropdown">
                            <i class="bi bi-person-circle"></i> {{ user.username }}
                        </a>
                        <ul class="dropdown-menu">
                            <li><a class="dropdown-item" href="{% url 'profile' %}">
                                Profile
                            </a></li>
                            {% if user.is_staff %}
                                <li><a class="dropdown-item" href="{% url 'admin:index' %}">
                                    Admin Panel
                                </a></li>
                            {% endif %}
                            <li><a class="dropdown-item" href="{% url 'logout' %}">
                                Logout
                            </a></li>
                        </ul>
                    </li>
                {% else %}
                    <li class="nav-item">
                        <a class="nav-link" href="{% url 'login' %}">Login</a>
                    </li>
                {% endif %}
            </div>
        </div>
    </nav>
```

**Script:**
```
"Template tags explanation:

1. {% url 'home' %}
   - Generate URL từ URL name
   - Reverse URL lookup
   - Benefit: Nếu URL pattern thay đổi, không cần update templates

2. {% if user.is_authenticated %}
   - Conditional rendering
   - user: Auto available trong templates (từ AuthenticationMiddleware)
   - is_authenticated: Check nếu user đã login

3. {{ user.username }}
   - Variable rendering
   - Double curly braces {{ }}
   - Auto escape HTML (XSS protection)

4. {% if user.is_staff %}
   - Nested condition
   - Show admin link chỉ cho staff users

Template context:
- request: HTTP request object
- user: Current user (từ middleware)
- perms: User permissions
- messages: Flash messages
- Custom context từ views
```

**Show templates/base.html - Part 3:**
```html
    <!-- Messages -->
    {% if messages %}
        {% for message in messages %}
            <div class="alert alert-{{ message.tags }} alert-dismissible">
                {% if message.tags == 'success' %}
                    <i class="bi bi-check-circle"></i>
                {% elif message.tags == 'error' %}
                    <i class="bi bi-exclamation-triangle"></i>
                {% endif %}
                {{ message }}
                <button type="button" class="btn-close" 
                        data-bs-dismiss="alert"></button>
            </div>
        {% endfor %}
    {% endif %}
    
    <!-- Main Content -->
    <main class="container my-4">
        {% block content %}{% endblock %}
    </main>
```

**Script:**
```
"More template features:

1. {% for message in messages %}
   - Loop through messages
   - messages: From Django's messages framework
   - Set in views: messages.success(), messages.error()

2. {{ message.tags }}
   - Message level: success, error, warning, info
   - Bootstrap classes: alert-success, alert-error

3. {% block content %}
   - Main content block
   - Child templates must override này

Template inheritance example:
```

**Show accounts/register.html:**
```html
{% extends 'base.html' %}

{% block title %}Register{% endblock %}

{% block content %}
<h2>Register</h2>
<form method="post">
    {% csrf_token %}
    {{ form.as_p }}
    <button type="submit" class="btn btn-primary">Register</button>
</form>
{% endblock %}
```

**Script:**
```
"Child template:

1. {% extends 'base.html' %}
   - Inherit from base.html
   - Get navbar, footer, Bootstrap automatically

2. {% block title %}...{% endblock %}
   - Override title block
   - Result: <title>Register</title>

3. {% csrf_token %}
   - CSRF protection token
   - Required cho mọi POST forms
   - Django check token on submission

4. {{ form.as_p }}
   - Render form as paragraphs
   - Alternatives: as_table, as_ul, manual
   - Auto render với widgets đã config trong forms.py

Benefits của template inheritance:
✅ DRY - Define layout once
✅ Consistent UI across pages
✅ Easy maintenance
✅ Override specific blocks only
```

---

## 9. ADMIN PANEL

### 🎛️ Django Admin (4 phút)

**Script:**
```
"Django Admin là killer feature của Django.
Tự động generate admin interface từ models.

[Mở accounts/admin.py]
```

**Show accounts/admin.py:**
```python
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    """Custom admin cho CustomUser"""
    list_display = ('email', 'username', 'first_name', 
                   'last_name', 'is_staff', 'is_verified')
    list_filter = ('is_staff', 'is_superuser', 'is_verified', 'date_joined')
    search_fields = ('email', 'username', 'first_name', 'last_name')
    ordering = ('-date_joined',)
    
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Info', {
            'fields': ('phone', 'address', 'date_of_birth', 
                      'avatar', 'is_verified')
        }),
    )
```

**Script:**
```
"Admin customization:

1. @admin.register(CustomUser)
   - Decorator để register model với admin
   - Alternative: admin.site.register(CustomUser, CustomUserAdmin)

2. Inherit UserAdmin:
   - UserAdmin: Django's built-in User admin
   - Có sẵn features: password change, permissions, etc.
   - Em chỉ cần customize

3. list_display:
   - Columns hiển thị trong list view
   - Tuple of field names hoặc methods
   - Clickable để sort

4. list_filter:
   - Sidebar filters
   - Quick filtering by field values

5. search_fields:
   - Enable search box
   - Search across specified fields
   - Case-insensitive search

6. ordering:
   - Default sorting
   - Minus sign = descending

7. fieldsets:
   - Organize fields in edit form
   - Add custom fieldset 'Additional Info'
   - Keep default fieldsets từ UserAdmin

Result: Professional admin interface for User management
```

**Show shop/admin.py:**
```python
from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'stock', 'is_active', 
                   'created_at', 'stock_status')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('price', 'stock', 'is_active')
    
    @admin.display(description='Stock Status')
    def stock_status(self, obj):
        if obj.stock == 0:
            return '🔴 Out of stock'
        elif obj.stock < 10:
            return '🟡 Low stock'
        return '🟢 In stock'
```

**Script:**
```
"Product admin features:

1. prepopulated_fields:
   - Auto-generate slug from name
   - Type name → slug auto fill
   - JavaScript-based

2. list_editable:
   - Edit fields directly trong list view
   - Không cần vào detail page
   - Quick bulk edits

3. Custom display method - stock_status:
   - @admin.display decorator
   - description: Column header
   - Method receives obj (Product instance)
   - Return formatted value
   - Can return HTML (mark_safe)

4. Emojis trong admin:
   - Visual indicators
   - Better UX
   - 🔴 Out, 🟡 Low, 🟢 In stock

Admin features tự động:
✅ CRUD operations
✅ Pagination
✅ Sorting
✅ Filtering
✅ Search
✅ Bulk actions (delete)
✅ Change history
✅ Permissions check
```

---

## 10. DEMO LIVE

### 🎬 Live Demonstration (10 phút)

**Script:**
```
"Bây giờ em sẽ demo trực tiếp các tính năng.

[Mở browser: http://localhost:8004]
```

**Demo Step 1: Homepage:**
```
"Đây là homepage với Bootstrap UI:

✅ Navbar responsive với dropdown
✅ 8 featured products
✅ Footer
✅ Icons (Bootstrap Icons)

[Scroll page để show]

Responsive design:
[Resize browser → show mobile view]
✅ Hamburger menu
✅ Stacked layout
✅ Touch-friendly
```

**Demo Step 2: Registration:**
```
"Test registration flow:

[Click Register link]

Form có:
✅ Bootstrap styling (từ forms.py widgets)
✅ Placeholders
✅ Client-side validation (HTML5)

[Fill form:]
Username: demo_user
Email: demo@example.com
Password: DemoPass123!
Confirm: DemoPass123!

[Submit]

✅ Success message với icon
✅ Auto login (check navbar shows username)
✅ Redirect to home
✅ Dropdown menu với username

Database check:
```

```bash
docker-compose exec -T db psql -U postgres -d auth_system_db -c "SELECT username, email FROM accounts_customuser WHERE username='demo_user';"
```

**Demo Step 3: Login as Admin:**
```
"Test admin permissions:

[Logout → Login]
Username: admin
Password: admin123

[Login successful]

Navbar shows: admin dropdown với Admin Panel link

[Click Admin Panel]

Admin dashboard:
✅ Users management
✅ Groups
✅ Products

[Click Users]
✅ List all users
✅ Search box works
✅ Filters work (is_staff, is_verified)
✅ Can edit any user

[Click Products]
✅ List all products
✅ Stock status column với emojis
✅ List editable: Can edit price, stock inline
✅ Add Product button ← Admin có permission

[Click Add Product]
Name: Demo Product
Description: Test product
Price: 99.99
Stock: 5
✅ Slug auto-generated

[Save]
✅ Product created
✅ Appears in list
```

**Demo Step 4: Login as Staff:**
```
"Test staff permissions:

[Logout → Login as staff]
Username: staff
Password: staff123

[Go to admin panel]
✅ Can access admin
✅ Can see Products

[Click Products]
✅ Can see list
❌ NO "Add Product" button (no permission)

[Click on a product to edit]
✅ Can edit price, stock
✅ Save button works

[Try to delete]
❌ No delete option visible
```

**Demo Step 5: Login as Customer:**
```
"Test customer restrictions:

[Logout → Login as customer]
Username: customer
Password: customer123

[Try to go to /admin/]
❌ Permission Denied (403 Forbidden)

[Go to /products/]
✅ Can view products
✅ Search works
✅ Sort works
```

**Demo Step 6: Product Search & Sort:**
```
"Demo advanced features:

[Go to /products/]

Test Search:
[Type 'iPhone' in search box]
✅ Instant filter to iPhone 15 Pro

[Clear search, type 'Pro']
✅ Shows iPhone 15 Pro, MacBook Pro M3, AirPods Pro

Test Sort:
[Select 'Price: Low to High']
✅ Products reorder: Magic Mouse ($79) first
✅ MacBook Pro M3 ($2499) last

[Select 'Name: A-Z']
✅ Alphabetical order

Test Pagination:
[Currently 8 products, page size = 12]
✅ No pagination needed yet
✅ Would appear if >12 products
```

**Demo Step 7: Profile Edit:**
```
"Test profile management:

[Login as any user → Go to Profile]

Current info displayed:
- Username
- Email
- Name
- Phone
- Address

[Click Edit or POST form]
First Name: Updated
Last Name: Name
Phone: +84123456789

[Try invalid phone]
Phone: abc123
❌ Validation error: "Phone number must be..."

[Fix and save]
✅ Success message
✅ Data updated
✅ Reload page → Changes persist
```

---

## 11. SECURITY FEATURES

### 🔒 Security Implementation (4 phút)

**Script:**
```
"Em đã implement nhiều security features:
```

**Security Feature 1: Password Hashing**
```
"1. PASSWORD HASHING

[Show database]
```

```bash
docker-compose exec -T db psql -U postgres -d auth_system_db -c "SELECT username, password FROM accounts_customuser LIMIT 1;"
```

```
Result:
username | password
---------+------------------------------------------------------------------------
admin    | pbkdf2_sha256$600000$xyz...abc

Giải thích:
- Algorithm: PBKDF2-SHA256
- Iterations: 600,000 (slow = harder to bruteforce)
- Salt: Random per user
- Cannot reverse: One-way function
- Same password → Different hashes (vì salt khác)

Security benefits:
✅ Database breach không expose passwords
✅ Rainbow table attacks useless
✅ Slow hashing = slow bruteforce
```

**Security Feature 2: CSRF Protection**
```
"2. CSRF PROTECTION

[Mở browser DevTools → Network]
[Go to register page → View source]

<form method="post">
    <input type="hidden" name="csrfmiddlewaretoken" 
           value="xyz...abc">
    <!-- form fields -->
</form>

CSRF token:
- Random value per session
- Embedded trong form
- Submitted với form data
- Django verify token on POST

Attack scenario blocked:
```

```
Evil site: <form action="https://victim.com/transfer" method="post">
    <input name="amount" value="1000">
</form>
<script>document.forms[0].submit();</script>
```

```
User visits evil site while logged in to victim.com
Form submits to victim.com
❌ Django rejects: No valid CSRF token
✅ Attack blocked

CsrfViewMiddleware:
- Check POST, PUT, DELETE requests
- Verify csrfmiddlewaretoken in form
- Reject if missing or invalid
```

**Security Feature 3: SQL Injection Prevention**
```
"3. SQL INJECTION PREVENTION

Django ORM automatically escapes parameters:

# Python code:
username = request.POST.get('username')
User.objects.filter(username=username)

# Generated SQL (SAFE):
SELECT * FROM users WHERE username = %s
# Parameter passed separately, properly escaped

# NOT generated (DANGEROUS):
SELECT * FROM users WHERE username = 'admin' OR '1'='1'

Django uses parameterized queries:
✅ Parameters không concatenate vào SQL string
✅ Database engine handles escaping
✅ SQL injection impossible với ORM

Manual queries (raw SQL):
# Still safe với params:
User.objects.raw(
    "SELECT * FROM users WHERE username = %s", 
    [username]
)
```

**Security Feature 4: XSS Prevention**
```
"4. XSS PREVENTION

Django auto-escapes template variables:

# Template:
{{ user.description }}

# If user.description = '<script>alert("XSS")</script>'
# Rendered HTML:
&lt;script&gt;alert(&quot;XSS&quot;)&lt;/script&gt;

Result: Hiển thị as text, không execute

Escape characters:
< → &lt;
> → &gt;
& → &amp;
" → &quot;
' → &#x27;

Mark safe (khi cần HTML):
from django.utils.safestring import mark_safe
html = mark_safe('<b>Bold text</b>')

⚠️ Only use với trusted content!
```

**Security Feature 5: Secure Cookies**
```
"5. SECURE COOKIES

Settings:
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SECURE = True (production)

HTTPONLY:
- Cookie không access được từ JavaScript
- document.cookie cannot read sessionid
- Prevent XSS cookie theft

SECURE:
- Cookie chỉ gửi qua HTTPS
- Man-in-the-middle attacks useless
- HTTP connections: No cookie sent

Settings applied:
✅ Development: SECURE = False (no HTTPS)
✅ Production: SECURE = True (enforce HTTPS)
```

---

## 12. KẾT LUẬN

### 🎯 Wrap Up (3 phút)

**Script:**
```
"Tóm tắt những gì em đã trình bày:

[Slide với bullet points]

1. ARCHITECTURE:
   ✅ 3-tier architecture
   ✅ Docker containerization
   ✅ Separated concerns
   ✅ Scalable design

2. BACKEND:
   ✅ Django MTV pattern
   ✅ Custom User model
   ✅ Role-based permissions
   ✅ Management commands
   ✅ Database optimization (indexes, validators)

3. FRONTEND:
   ✅ Bootstrap 5 responsive design
   ✅ Template inheritance
   ✅ Dynamic content rendering
   ✅ User-friendly interface

4. SECURITY:
   ✅ Password hashing (PBKDF2)
   ✅ CSRF protection
   ✅ SQL injection prevention
   ✅ XSS prevention
   ✅ Secure cookies
   ✅ Permission checks

5. FEATURES:
   ✅ User registration & login
   ✅ Profile management
   ✅ Product management
   ✅ Search & sort
   ✅ Pagination
   ✅ Admin panel
   ✅ Messages framework

TECHNICAL IMPROVEMENTS:
Before → After
- Security: 6/10 → 9/10
- UI/UX: 3/10 → 8/10
- Features: 5/10 → 8/10
- Overall: 7/10 → 9/10

KEY TAKEAWAYS:
1. Django là powerful framework với nhiều built-in features
2. Security phải được prioritize từ đầu
3. ORM giúp code clean và safe
4. Admin panel tiết kiệm thời gian development
5. Docker giúp consistent environment

NEXT STEPS:
- Add email verification
- Implement password reset
- REST API với Django REST Framework
- Shopping cart checkout
- Payment integration
- Deploy to production

Em cảm ơn mọi người đã lắng nghe!
Có câu hỏi gì em sẵn sàng trả lời ạ.
```

---

## 📊 TIPS KHI TRÌNH BÀY

### Preparation:
1. ✅ Test demo trước
2. ✅ Backup database
3. ✅ Prepare browser tabs
4. ✅ Clear browser cache
5. ✅ Open terminal sẵn
6. ✅ Code editor ready

### During Presentation:
1. 🎤 Nói chậm, rõ ràng
2. 👀 Eye contact với audience
3. ⏸️ Pause sau mỗi section
4. 🤔 Đợi questions
5. 📱 Tắt notifications

### Visual Aids:
1. 📊 Diagrams
2. 💻 Code highlighting
3. 🎨 Browser demo
4. 🗄️ Database queries
5. 📸 Screenshots backup

### Time Management:
- Intro: 2 min
- Architecture: 3 min
- Docker: 5 min
- Django Config: 7 min
- Models: 8 min
- Auth: 6 min
- Permissions: 7 min
- Templates: 5 min
- Admin: 4 min
- Live Demo: 10 min
- Security: 4 min
- Conclusion: 3 min
**Total: ~64 minutes**

### Backup Plans:
- ❌ Demo fails? → Show screenshots
- ❌ Network issues? → Offline mode
- ❌ Time runs out? → Skip less important parts
- ❌ Tough questions? → Note for later

---

**Good luck với presentation! 🎉**
