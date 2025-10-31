# Ngày 1 - Buổi Chiều (4 giờ)
## Django Setup & MVT Pattern Deep Dive

---

## Mục Lục
1. [Setting Up Django Development Environment](#1-setting-up-django-development-environment)
2. [Creating Your First Django Project](#2-creating-your-first-django-project)
3. [Understanding MVT Pattern in Detail](#3-understanding-mvt-pattern-in-detail)
4. [Basic Django Commands](#4-basic-django-commands)
5. [URLs and Routing](#5-urls-and-routing)
6. [Templates and Static Files](#6-templates-and-static-files)

---

## 1. Setting Up Django Development Environment

### 1.1 Prerequisites

**Cài đặt Python:**

```bash path=null start=null
# Kiểm tra Python version
python --version  # hoặc python3 --version
# Cần Python 3.8 trở lên

# Mac (với Homebrew)
brew install python@3.11

# Ubuntu/Debian
sudo apt update
sudo apt install python3.11 python3-pip

# Windows
# Download từ python.org
```

### 1.2 Create Project Directory

```bash path=null start=null
# Tạo thư mục project
mkdir django_blog
cd django_blog

# Tạo virtual environment
python -m venv venv

# Activate virtual environment
# Mac/Linux:
source venv/bin/activate

# Windows:
venv\Scripts\activate

# Verify activation
which python  # Mac/Linux
where python  # Windows
```

### 1.3 Install Django

```bash path=null start=null
# Install Django
pip install django

# Install specific version
pip install django==4.2.7

# Verify installation
python -m django --version
django-admin --version

# Create requirements.txt
pip freeze > requirements.txt
```

### 1.4 Development Tools (Optional but Recommended)

```bash path=null start=null
# Install useful development packages
pip install django-extensions  # Extra management commands
pip install ipython            # Better Python shell
pip install django-debug-toolbar  # Debugging tool

# Update requirements
pip freeze > requirements.txt
```

---

## 2. Creating Your First Django Project

### 2.1 Start New Project

```bash path=null start=null
# Tạo project mới
django-admin startproject myblog .
# Dấu . ở cuối: tạo project trong thư mục hiện tại

# Hoặc không có dấu . sẽ tạo thư mục mới
django-admin startproject myblog
cd myblog

# Cấu trúc sau khi tạo:
# myblog/
# ├── manage.py
# └── myblog/
#     ├── __init__.py
#     ├── settings.py
#     ├── urls.py
#     ├── asgi.py
#     └── wsgi.py
```

### 2.2 Run Development Server

```bash path=null start=null
# Chạy development server
python manage.py runserver

# Chạy trên port khác
python manage.py runserver 8080

# Chạy trên specific IP
python manage.py runserver 0.0.0.0:8000

# Server sẽ chạy tại http://127.0.0.1:8000/
# Truy cập để xem trang welcome
```

### 2.3 Create Django App

```bash path=null start=null
# Tạo app mới
python manage.py startapp blog

# Cấu trúc app blog:
# blog/
# ├── __init__.py
# ├── admin.py
# ├── apps.py
# ├── models.py
# ├── tests.py
# ├── views.py
# └── migrations/
#     └── __init__.py
```

### 2.4 Register App in Settings

```python path=/project/myblog/settings.py start=33
# myblog/settings.py

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'blog',  # Thêm app blog
]
```

---

## 3. Understanding MVT Pattern in Detail

### 3.1 MVT Overview

**Django sử dụng MVT Pattern:**

- **M**odel: Database layer - data structure
- **V**iew: Business logic - xử lý request, trả về response
- **T**emplate: Presentation layer - HTML với template tags

**So sánh với MVC:**
- Django View = Controller (in MVC)
- Django Template = View (in MVC)

### 3.2 Models - Database Layer

**Định nghĩa Model:**

```python path=/project/blog/models.py start=1
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Category(models.Model):
    """Danh mục blog"""
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    
    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
        ordering = ['name']
    
    def __str__(self):
        return self.name

class Post(models.Model):
    """Bài viết blog"""
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
    ]
    
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique_for_date='publish')
    author = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,
        related_name='blog_posts'
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        related_name='posts'
    )
    content = models.TextField()
    publish = models.DateTimeField(default=timezone.now)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='draft'
    )
    
    class Meta:
        ordering = ['-publish']
        indexes = [
            models.Index(fields=['-publish']),
        ]
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        """URL của post"""
        from django.urls import reverse
        return reverse('blog:post_detail', args=[self.slug])

class Comment(models.Model):
    """Bình luận"""
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='comments'
    )
    name = models.CharField(max_length=80)
    email = models.EmailField()
    body = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['created']
    
    def __str__(self):
        return f'Comment by {self.name} on {self.post}'
```

**Field Types phổ biến:**

```python path=null start=null
# Text fields
CharField(max_length=200)          # Short text
TextField()                        # Long text
SlugField(max_length=200)          # URL-friendly text

# Numeric fields
IntegerField()                     # Integer
DecimalField(max_digits=10, decimal_places=2)  # Decimal
FloatField()                       # Float

# Date/Time fields
DateField()                        # Date only
DateTimeField()                    # Date and time
TimeField()                        # Time only

# Boolean
BooleanField()                     # True/False

# Relationships
ForeignKey(Model, on_delete=...)   # Many-to-one
ManyToManyField(Model)             # Many-to-many
OneToOneField(Model, on_delete=...)  # One-to-one

# Other
EmailField()                       # Email validation
URLField()                         # URL validation
ImageField(upload_to='images/')    # Image file
FileField(upload_to='files/')      # Any file
```

**Field Options:**

```python path=null start=null
models.CharField(
    max_length=200,
    unique=True,              # Giá trị unique
    null=True,                # Allow NULL trong database
    blank=True,               # Allow blank trong forms
    default='default value',  # Giá trị mặc định
    choices=CHOICES,          # Dropdown choices
    help_text='Help text',    # Help text trong forms
    verbose_name='Field Name', # Readable name
)
```

### 3.3 Views - Business Logic

**Function-Based Views (FBV):**

```python path=/project/blog/views.py start=1
from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, Http404
from .models import Post, Category
from django.core.paginator import Paginator

def post_list(request):
    """List all published posts"""
    post_list = Post.objects.filter(status='published')
    
    # Pagination
    paginator = Paginator(post_list, 10)  # 10 posts per page
    page_number = request.GET.get('page')
    posts = paginator.get_page(page_number)
    
    return render(request, 'blog/post_list.html', {'posts': posts})

def post_detail(request, slug):
    """Show single post"""
    post = get_object_or_404(Post, slug=slug, status='published')
    comments = post.comments.filter(active=True)
    
    return render(request, 'blog/post_detail.html', {
        'post': post,
        'comments': comments
    })

def post_by_category(request, category_slug):
    """Posts filtered by category"""
    category = get_object_or_404(Category, slug=category_slug)
    posts = Post.objects.filter(category=category, status='published')
    
    return render(request, 'blog/category.html', {
        'category': category,
        'posts': posts
    })
```

**Class-Based Views (CBV):**

```python path=/project/blog/views_cbv.py start=1
from django.views.generic import ListView, DetailView
from .models import Post

class PostListView(ListView):
    """List view với CBV"""
    model = Post
    queryset = Post.objects.filter(status='published')
    context_object_name = 'posts'
    paginate_by = 10
    template_name = 'blog/post_list.html'

class PostDetailView(DetailView):
    """Detail view với CBV"""
    model = Post
    context_object_name = 'post'
    template_name = 'blog/post_detail.html'
    
    def get_queryset(self):
        """Override queryset"""
        return Post.objects.filter(status='published')
    
    def get_context_data(self, **kwargs):
        """Add extra context"""
        context = super().get_context_data(**kwargs)
        context['comments'] = self.object.comments.filter(active=True)
        return context
```

**Common View Patterns:**

```python path=null start=null
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

# GET request - hiển thị form
def create_post(request):
    if request.method == 'GET':
        form = PostForm()
        return render(request, 'blog/create.html', {'form': form})

# POST request - xử lý form submission
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Post created successfully!')
            return redirect('blog:post_detail', slug=post.slug)
    else:
        form = PostForm()
    return render(request, 'blog/create.html', {'form': form})

# Update pattern
def update_post(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('blog:post_detail', slug=post.slug)
    else:
        form = PostForm(instance=post)
    return render(request, 'blog/edit.html', {'form': form, 'post': post})

# Delete pattern
def delete_post(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Post deleted!')
        return redirect('blog:post_list')
    return render(request, 'blog/confirm_delete.html', {'post': post})
```

### 3.4 Templates - Presentation Layer

**Basic Template:**

```html path=/project/blog/templates/blog/base.html start=1
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}My Blog{% endblock %}</title>
    {% load static %}
    <link rel="stylesheet" href="{% static 'blog/css/style.css' %}">
</head>
<body>
    <header>
        <h1>My Blog</h1>
        <nav>
            <a href="{% url 'blog:post_list' %}">Home</a>
            <a href="{% url 'blog:about' %}">About</a>
        </nav>
    </header>
    
    <main>
        {% if messages %}
            <div class="messages">
                {% for message in messages %}
                    <div class="message {{ message.tags }}">
                        {{ message }}
                    </div>
                {% endfor %}
            </div>
        {% endif %}
        
        {% block content %}
        {% endblock %}
    </main>
    
    <footer>
        <p>&copy; 2025 My Blog</p>
    </footer>
</body>
</html>
```

**Template Inheritance:**

```html path=/project/blog/templates/blog/post_list.html start=1
{% extends 'blog/base.html' %}

{% block title %}All Posts - {{ block.super }}{% endblock %}

{% block content %}
<div class="posts">
    <h2>Recent Posts</h2>
    {% if posts %}
        {% for post in posts %}
            <article class="post">
                <h3>
                    <a href="{% url 'blog:post_detail' post.slug %}">
                        {{ post.title }}
                    </a>
                </h3>
                <p class="meta">
                    By {{ post.author.username }} on {{ post.publish|date:"M d, Y" }}
                </p>
                <p>{{ post.content|truncatewords:50 }}</p>
            </article>
        {% endfor %}
        
        <!-- Pagination -->
        {% if posts.has_other_pages %}
            <div class="pagination">
                {% if posts.has_previous %}
                    <a href="?page={{ posts.previous_page_number }}">Previous</a>
                {% endif %}
                
                <span>Page {{ posts.number }} of {{ posts.paginator.num_pages }}</span>
                
                {% if posts.has_next %}
                    <a href="?page={{ posts.next_page_number }}">Next</a>
                {% endif %}
            </div>
        {% endif %}
    {% else %}
        <p>No posts yet.</p>
    {% endif %}
</div>
{% endblock %}
```

**Template Tags và Filters:**

```django path=null start=null
{# Variables #}
{{ variable }}
{{ post.title }}
{{ user.username }}

{# Filters #}
{{ name|lower }}                    {# Lowercase #}
{{ post.content|truncatewords:30 }} {# Truncate #}
{{ post.publish|date:"M d, Y" }}    {# Format date #}
{{ value|default:"N/A" }}           {# Default value #}

{# Tags #}
{% if user.is_authenticated %}
    <p>Welcome, {{ user.username }}!</p>
{% else %}
    <p>Please log in.</p>
{% endif %}

{% for post in posts %}
    <li>{{ post.title }}</li>
    {% empty %}
    <li>No posts.</li>
{% endfor %}

{# URL tag #}
<a href="{% url 'blog:post_detail' post.slug %}">Read more</a>

{# Static files #}
{% load static %}
<img src="{% static 'blog/images/logo.png' %}" alt="Logo">

{# Include #}
{% include 'blog/partials/comment.html' %}

{# Block #}
{% block content %}{% endblock %}
```

---

## 4. Basic Django Commands

### 4.1 Project Management

```bash path=null start=null
# Create project
django-admin startproject myproject

# Create app
python manage.py startapp myapp

# Run development server
python manage.py runserver
python manage.py runserver 8080
python manage.py runserver 0.0.0.0:8000

# Open Django shell
python manage.py shell
python manage.py shell_plus  # with django-extensions

# Create superuser
python manage.py createsuperuser
```

### 4.2 Database Commands

```bash path=null start=null
# Make migrations (detect model changes)
python manage.py makemigrations
python manage.py makemigrations blog  # for specific app

# Show SQL for migration
python manage.py sqlmigrate blog 0001

# Apply migrations
python manage.py migrate
python manage.py migrate blog  # for specific app

# Show migration status
python manage.py showmigrations

# Flush database (delete all data)
python manage.py flush
```

### 4.3 Static Files

```bash path=null start=null
# Collect static files to STATIC_ROOT
python manage.py collectstatic

# Find static files
python manage.py findstatic style.css
```

### 4.4 Useful Commands

```bash path=null start=null
# Check for issues
python manage.py check

# Run tests
python manage.py test
python manage.py test blog  # test specific app

# Show URLs
python manage.py show_urls  # with django-extensions

# Database backup
python manage.py dumpdata > backup.json
python manage.py dumpdata blog > blog_backup.json

# Load data from fixture
python manage.py loaddata backup.json
```

---

## 5. URLs and Routing

### 5.1 Project URLs

```python path=/project/myblog/urls.py start=1
"""Project URL Configuration"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('blog.urls', namespace='blog')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
```

### 5.2 App URLs

```python path=/project/blog/urls.py start=1
"""Blog app URLs"""
from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    # Function-based views
    path('', views.post_list, name='post_list'),
    path('post/<slug:slug>/', views.post_detail, name='post_detail'),
    path('category/<slug:category_slug>/', views.post_by_category, name='post_by_category'),
    path('post/create/', views.create_post, name='create_post'),
    path('post/<slug:slug>/edit/', views.update_post, name='update_post'),
    path('post/<slug:slug>/delete/', views.delete_post, name='delete_post'),
    
    # Class-based views
    # path('', views.PostListView.as_view(), name='post_list'),
    # path('post/<slug:slug>/', views.PostDetailView.as_view(), name='post_detail'),
]
```

### 5.3 URL Patterns

```python path=null start=null
from django.urls import path, re_path

urlpatterns = [
    # Basic path
    path('posts/', views.post_list),
    
    # With parameter
    path('post/<int:id>/', views.post_detail),
    path('post/<slug:slug>/', views.post_by_slug),
    
    # Path converters:
    # str - any text (default)
    # int - integer
    # slug - slug string
    # uuid - UUID
    # path - includes slashes
    
    # Regular expression (advanced)
    re_path(r'^post/(?P<year>[0-9]{4})/$', views.year_archive),
]
```

---

## 6. Templates and Static Files

### 6.1 Template Configuration

```python path=/project/myblog/settings.py start=55
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # Project-wide templates
        'APP_DIRS': True,  # Look for templates in app directories
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]
```

### 6.2 Static Files Configuration

```python path=/project/myblog/settings.py start=118
# Static files (CSS, JavaScript, Images)
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]

# Media files (user uploads)
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

### 6.3 Template Directory Structure

```
myproject/
├── templates/              # Project-wide templates
│   ├── base.html
│   ├── 404.html
│   └── 500.html
└── blog/
    └── templates/          # App-specific templates
        └── blog/
            ├── post_list.html
            ├── post_detail.html
            └── partials/
                └── comment.html
```

### 6.4 Static Files Structure

```
myproject/
├── static/                 # Project-wide static files
│   ├── css/
│   │   └── main.css
│   ├── js/
│   │   └── main.js
│   └── images/
│       └── logo.png
└── blog/
    └── static/             # App-specific static files
        └── blog/
            ├── css/
            │   └── blog.css
            └── js/
                └── blog.js
```

---

## Tóm Tắt

### Key Takeaways:

1. **Django Setup:**
   - Virtual environment
   - Install Django
   - Create project và app

2. **MVT Pattern:**
   - **Models**: Database structure
   - **Views**: Business logic
   - **Templates**: HTML presentation

3. **Commands:**
   - `runserver`, `makemigrations`, `migrate`
   - `createsuperuser`, `shell`
   - `collectstatic`, `test`

4. **URLs:**
   - Project URLs include app URLs
   - URL patterns với parameters
   - Named URLs và reverse resolution

5. **Templates:**
   - Template inheritance
   - Template tags và filters
   - Static files management

---

## Practice Exercise

Tạo một Simple Blog App với:

1. **Models:**
   - Post model (title, content, author, created_at)
   - Category model (name, description)

2. **Views:**
   - List all posts
   - Show post detail
   - Create new post
   - Update post
   - Delete post

3. **Templates:**
   - Base template
   - Post list template
   - Post detail template
   - Create/Edit form template

4. **URLs:**
   - Configure all necessary URLs
   - Use named URLs

---

## Next Steps

Tomorrow (Day 2) chúng ta sẽ học:
- Django Forms in detail
- Form validation
- CRUD operations
- File uploads
- User authentication basics
