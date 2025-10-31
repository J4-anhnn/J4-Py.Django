# Ngày 1 - Buổi Sáng (4 giờ)
## Python Fundamentals & Django Introduction

---

## Mục Lục
1. [Python Fundamentals Review](#1-python-fundamentals-review)
2. [Virtual Environments và Package Management](#2-virtual-environments-và-package-management)
3. [Introduction to Django Framework](#3-introduction-to-django-framework)
4. [Django Project Structure Overview](#4-django-project-structure-overview)

---

## 1. Python Fundamentals Review

### 1.1 Variables và Data Types

**Basic Types:**

```python path=null start=null
# Integers
age = 25
count = 100

# Floats
price = 19.99
temperature = -5.5

# Strings
name = "John Doe"
message = 'Hello World'
multi_line = """
This is a
multi-line string
"""

# Booleans
is_active = True
is_admin = False

# None
result = None
```

**Collections:**

```python path=null start=null
# Lists - có thể thay đổi, có thứ tự
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", True, 3.14]
numbers.append(6)
numbers.remove(3)

# Tuples - không thể thay đổi, có thứ tự
coordinates = (10, 20)
rgb = (255, 0, 128)

# Dictionaries - key-value pairs
person = {
    'name': 'John',
    'age': 30,
    'city': 'New York'
}
person['email'] = 'john@example.com'

# Sets - không có thứ tự, unique values
tags = {'python', 'django', 'web'}
tags.add('database')
```

### 1.2 Functions

**Định nghĩa Functions:**

```python path=null start=null
# Basic function
def greet(name):
    """Hàm chào hỏi đơn giản"""
    return f"Hello, {name}!"

# Function với default parameters
def create_user(username, is_active=True, role='user'):
    return {
        'username': username,
        'is_active': is_active,
        'role': role
    }

# Function với *args và **kwargs
def calculate_total(*prices, tax=0.1):
    """Tính tổng với nhiều giá"""
    subtotal = sum(prices)
    total = subtotal * (1 + tax)
    return total

# Lambda functions
square = lambda x: x ** 2
add = lambda x, y: x + y
```

**List Comprehensions:**

```python path=null start=null
# Basic list comprehension
squares = [x**2 for x in range(10)]

# With condition
evens = [x for x in range(20) if x % 2 == 0]

# Dictionary comprehension
word_lengths = {word: len(word) for word in ['hello', 'world', 'python']}

# Set comprehension
unique_lengths = {len(word) for word in ['hello', 'world', 'hi']}
```

### 1.3 Classes và Object-Oriented Programming

**Basic Class:**

```python path=null start=null
class Person:
    """Class đại diện cho một người"""
    
    # Class variable
    species = 'Homo sapiens'
    
    def __init__(self, name, age):
        """Constructor - khởi tạo object"""
        self.name = name  # Instance variable
        self.age = age
    
    def greet(self):
        """Instance method"""
        return f"Hello, I'm {self.name}"
    
    def birthday(self):
        """Tăng tuổi"""
        self.age += 1
    
    @classmethod
    def from_birth_year(cls, name, birth_year):
        """Class method - tạo instance từ năm sinh"""
        current_year = 2025
        age = current_year - birth_year
        return cls(name, age)
    
    @staticmethod
    def is_adult(age):
        """Static method - không cần instance"""
        return age >= 18
    
    def __str__(self):
        """String representation"""
        return f"Person(name={self.name}, age={self.age})"

# Sử dụng class
john = Person("John", 30)
print(john.greet())  # Hello, I'm John
john.birthday()
print(john.age)  # 31
```

**Inheritance - Kế thừa:**

```python path=null start=null
class Animal:
    """Base class"""
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        """Method sẽ được override"""
        pass

class Dog(Animal):
    """Derived class"""
    def speak(self):
        return f"{self.name} says Woof!"

class Cat(Animal):
    def speak(self):
        return f"{self.name} says Meow!"

# Sử dụng
dog = Dog("Buddy")
cat = Cat("Whiskers")
print(dog.speak())  # Buddy says Woof!
print(cat.speak())  # Whiskers says Meow!
```

**Properties và Decorators:**

```python path=null start=null
class BankAccount:
    """Class với property decorators"""
    
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance  # Private attribute
    
    @property
    def balance(self):
        """Getter - đọc balance"""
        return self._balance
    
    @balance.setter
    def balance(self, amount):
        """Setter - set balance với validation"""
        if amount < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = amount
    
    def deposit(self, amount):
        """Nạp tiền"""
        if amount > 0:
            self._balance += amount
            return True
        return False
    
    def withdraw(self, amount):
        """Rút tiền"""
        if 0 < amount <= self._balance:
            self._balance -= amount
            return True
        return False

# Sử dụng
account = BankAccount("John", 1000)
print(account.balance)  # 1000
account.deposit(500)
print(account.balance)  # 1500
```

### 1.4 Modules và Imports

**Cách import:**

```python path=null start=null
# Import toàn bộ module
import math
print(math.pi)

# Import specific items
from math import pi, sqrt
print(pi)

# Import với alias
import datetime as dt
now = dt.datetime.now()

# Import tất cả (không khuyến khích)
from math import *

# Relative imports (trong package)
from .models import User
from ..utils import helpers
```

**Tạo Module riêng:**

```python path=/project/utils.py start=1
# utils.py
"""Utility functions"""

def format_price(amount):
    """Format số thành giá tiền"""
    return f"${amount:,.2f}"

def validate_email(email):
    """Kiểm tra email hợp lệ"""
    return '@' in email and '.' in email

# Constants
MAX_ITEMS = 100
DEFAULT_TIMEOUT = 30
```

```python path=/project/main.py start=1
# main.py
from utils import format_price, validate_email

price = format_price(1234.56)  # $1,234.56
is_valid = validate_email("user@example.com")  # True
```

---

## 2. Virtual Environments và Package Management

### 2.1 Tại Sao Cần Virtual Environment?

**Vấn đề:**
- Mỗi project cần phiên bản package khác nhau
- Tránh conflict giữa các projects
- Dễ dàng reproduce environment

**Giải pháp:** Virtual Environment - môi trường Python độc lập cho mỗi project

### 2.2 Tạo Virtual Environment

**Với venv (built-in):**

```bash path=null start=null
# Tạo virtual environment
python -m venv venv
python3 -m venv venv

# Kích hoạt
# Mac/Linux:
source venv/bin/activate

# Windows:
venv\Scripts\activate

# Khi activated, prompt sẽ hiện (venv)
(venv) $

# Deactivate
deactivate
```

**Với virtualenv:**

```bash path=null start=null
# Cài đặt virtualenv
pip install virtualenv

# Tạo environment
virtualenv venv
virtualenv -p python3.11 venv  # Chỉ định Python version

# Activate giống như venv
source venv/bin/activate
```

### 2.3 Package Management với pip

**Cài đặt Packages:**

```bash path=null start=null
# Cài package
pip install django
pip install requests==2.28.0  # Chỉ định version
pip install 'django>=4.0,<5.0'  # Version range

# Cài nhiều packages
pip install django requests pillow

# Upgrade package
pip install --upgrade django

# Uninstall
pip uninstall django
```

**Requirements File:**

```bash path=null start=null
# Tạo requirements.txt từ environment hiện tại
pip freeze > requirements.txt

# Cài tất cả packages từ requirements.txt
pip install -r requirements.txt
```

**requirements.txt example:**

```text path=/project/requirements.txt start=1
Django==4.2.7
psycopg2-binary==2.9.9
Pillow==10.1.0
python-decouple==3.8
djangorestframework==3.14.0
```

### 2.4 Best Practices

```bash path=null start=null
# 1. Luôn dùng virtual environment
python -m venv venv
source venv/bin/activate

# 2. Gitignore venv folder
echo "venv/" >> .gitignore
echo "*.pyc" >> .gitignore
echo "__pycache__/" >> .gitignore

# 3. Document dependencies
pip freeze > requirements.txt

# 4. Use specific versions trong production
# requirements.txt:
# Django==4.2.7  (good)
# Django>=4.0     (development only)
```

---

## 3. Introduction to Django Framework

### 3.1 Django Là Gì?

**Django** là một high-level Python web framework giúp phát triển web nhanh và clean.

**Đặc điểm:**
- **Batteries included** - Có sẵn nhiều tính năng
- **DRY principle** - Don't Repeat Yourself
- **MTV Pattern** - Model-Template-View
- **Admin interface** - Tự động tạo admin panel
- **ORM** - Object-Relational Mapping
- **Security** - Built-in protection (CSRF, XSS, SQL Injection)

### 3.2 Django vs Other Frameworks

**Django:**
- Full-featured framework
- Best cho: Large applications, content-heavy sites
- Examples: Instagram, Pinterest, Spotify

**Flask:**
- Micro framework
- Best cho: Small apps, APIs, prototypes
- More flexible nhưng cần tự setup nhiều thứ

**FastAPI:**
- Modern, fast framework
- Best cho: APIs, microservices
- Async support tốt

### 3.3 Khi Nào Dùng Django?

**Phù hợp:**
- ✅ Web applications với database
- ✅ Content management systems
- ✅ E-commerce sites
- ✅ Social networks
- ✅ APIs với Django REST Framework

**Không phù hợp:**
- ❌ Microservices đơn giản (dùng Flask/FastAPI)
- ❌ Real-time applications (dùng Node.js/WebSocket frameworks)
- ❌ Static websites (dùng static site generators)

### 3.4 Django Components

**Core Components:**

1. **Models** - Database layer
2. **Views** - Business logic
3. **Templates** - Presentation layer
4. **URLs** - URL routing
5. **Forms** - Form handling
6. **Admin** - Admin interface
7. **Authentication** - User management
8. **ORM** - Database abstraction

---

## 4. Django Project Structure Overview

### 4.1 Project vs App

**Project:**
- Toàn bộ website/application
- Chứa settings, URLs chính
- Một project có nhiều apps

**App:**
- Module chức năng cụ thể
- Có thể reuse trong nhiều projects
- Ví dụ: blog, shop, accounts

### 4.2 Cấu Trúc Project Điển Hình

```
myproject/
├── manage.py              # CLI tool để quản lý project
├── myproject/             # Project package
│   ├── __init__.py
│   ├── settings.py        # Cấu hình project
│   ├── urls.py            # URL routing chính
│   ├── wsgi.py            # WSGI deployment
│   └── asgi.py            # ASGI deployment
├── blog/                  # App blog
│   ├── __init__.py
│   ├── models.py          # Database models
│   ├── views.py           # View functions
│   ├── urls.py            # App URLs
│   ├── admin.py           # Admin configuration
│   ├── apps.py            # App configuration
│   ├── forms.py           # Forms
│   ├── tests.py           # Tests
│   ├── migrations/        # Database migrations
│   │   └── __init__.py
│   ├── templates/         # HTML templates
│   │   └── blog/
│   └── static/            # CSS, JS, images
│       └── blog/
├── static/                # Project-wide static files
├── media/                 # User uploaded files
├── templates/             # Project-wide templates
└── requirements.txt       # Dependencies
```

### 4.3 File Quan Trọng

**manage.py:**
```python path=/project/manage.py start=1
#!/usr/bin/env python
"""Django's command-line utility"""
import os
import sys

if __name__ == '__main__':
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError("Couldn't import Django") from exc
    execute_from_command_line(sys.argv)
```

**settings.py (simplified):**
```python path=/project/myproject/settings.py start=1
"""Django settings"""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'your-secret-key'
DEBUG = True
ALLOWED_HOSTS = []

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'blog',  # Your app
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'myproject.urls'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = '/static/'
```

**urls.py:**
```python path=/project/myproject/urls.py start=1
"""URL Configuration"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('blog/', include('blog.urls')),
]
```

### 4.4 App Structure

**models.py - Định nghĩa database:**
```python path=/project/blog/models.py start=1
from django.db import models

class Post(models.Model):
    """Blog post model"""
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title
```

**views.py - Business logic:**
```python path=/project/blog/views.py start=1
from django.shortcuts import render
from .models import Post

def post_list(request):
    """Hiển thị danh sách posts"""
    posts = Post.objects.all()
    return render(request, 'blog/post_list.html', {'posts': posts})
```

**urls.py - URL routing:**
```python path=/project/blog/urls.py start=1
from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
]
```

**templates/blog/post_list.html:**
```html path=/project/blog/templates/blog/post_list.html start=1
<!DOCTYPE html>
<html>
<head>
    <title>Blog Posts</title>
</head>
<body>
    <h1>Blog Posts</h1>
    {% for post in posts %}
        <article>
            <h2>{{ post.title }}</h2>
            <p>{{ post.content }}</p>
            <small>{{ post.created_at }}</small>
        </article>
    {% endfor %}
</body>
</html>
```

---

## Tóm Tắt

### Key Takeaways:

1. **Python Fundamentals:**
   - Variables, functions, classes
   - OOP concepts
   - Modules và imports

2. **Virtual Environments:**
   - Tạo isolated environment
   - Quản lý dependencies với pip
   - requirements.txt

3. **Django Framework:**
   - Full-featured web framework
   - Batteries included
   - MTV pattern

4. **Project Structure:**
   - Project vs App
   - Important files (settings, urls, models, views)
   - File organization

---

## Practice Exercises

1. Tạo class `Book` với properties và methods
2. Setup virtual environment cho project mới
3. Install Django và tạo requirements.txt
4. Explore Django documentation

---

## Next Session

Buổi chiều chúng ta sẽ học:
- Setting up Django development environment
- Creating first Django project
- Understanding MVT pattern in detail
- Basic Django commands
