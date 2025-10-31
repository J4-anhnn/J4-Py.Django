# Django Templates and Static Files - Morning Session (4h)

## 📚 Table of Contents
1. [Django Template Language (DTL)](#django-template-language-dtl)
2. [Template Inheritance and Blocks](#template-inheritance-and-blocks)
3. [Template Tags and Filters](#template-tags-and-filters)
4. [Static Files Management](#static-files-management)

---

## 1. Django Template Language (DTL)

### 1.1 What is DTL?

**Django Template Language** là template engine của Django, cho phép embed Python-like code trong HTML để generate dynamic content.

```
┌─────────────┐      ┌─────────────┐      ┌─────────────┐
│   View      │ ───> │  Template   │ ───> │   HTML      │
│  (Context)  │      │    (DTL)    │      │  (Output)   │
└─────────────┘      └─────────────┘      └─────────────┘
```

### 1.2 Template Syntax Basics

#### **Variables**

```django
{# Basic variable #}
{{ variable }}

{# Object attribute #}
{{ user.username }}
{{ product.name }}

{# Dictionary key #}
{{ dict.key }}

{# List index #}
{{ list.0 }}

{# Method call (no parentheses) #}
{{ object.get_absolute_url }}

{# Chained attributes #}
{{ user.profile.bio }}
{{ product.category.name }}
```

#### **Comments**

```django
{# Single line comment #}

{% comment %}
Multi-line
comment
{% endcomment %}

{# Comments are not rendered in HTML #}
```

### 1.3 Template Context

```python
# views.py
from django.shortcuts import render

def product_detail(request, pk):
    product = Product.objects.get(pk=pk)
    
    context = {
        'product': product,
        'title': f'{product.name} - Product Detail',
        'categories': Category.objects.all(),
        'related_products': Product.objects.filter(
            category=product.category
        ).exclude(pk=pk)[:4],
        'is_available': product.stock > 0,
        'price_formatted': f'${product.price:,.2f}',
    }
    
    return render(request, 'products/detail.html', context)
```

```django
{# templates/products/detail.html #}
<h1>{{ product.name }}</h1>
<p>{{ product.description }}</p>
<p>Price: {{ price_formatted }}</p>

{% if is_available %}
    <button>Add to Cart</button>
{% else %}
    <p>Out of Stock</p>
{% endif %}
```

### 1.4 Control Structures

#### **If Statement**

```django
{% if user.is_authenticated %}
    <p>Welcome, {{ user.username }}!</p>
{% elif user.is_anonymous %}
    <p>Please log in</p>
{% else %}
    <p>Unknown user</p>
{% endif %}

{# Comparison operators #}
{% if age >= 18 %}
    <p>Adult</p>
{% endif %}

{% if product.price < 100 %}
    <span class="cheap">Budget-friendly</span>
{% elif product.price < 500 %}
    <span class="medium">Mid-range</span>
{% else %}
    <span class="expensive">Premium</span>
{% endif %}

{# Boolean operators #}
{% if user.is_authenticated and user.is_staff %}
    <a href="/admin/">Admin Panel</a>
{% endif %}

{% if product.is_featured or product.on_sale %}
    <span class="badge">Special</span>
{% endif %}

{# Negation #}
{% if not user.is_authenticated %}
    <a href="/login/">Login</a>
{% endif %}

{# Checking existence #}
{% if variable %}
    <p>Variable exists and is truthy</p>
{% endif %}

{# in operator #}
{% if 'admin' in user.groups %}
    <p>You are an admin</p>
{% endif %}
```

#### **For Loop**

```django
{# Basic loop #}
<ul>
{% for product in products %}
    <li>{{ product.name }} - ${{ product.price }}</li>
{% endfor %}
</ul>

{# Empty case #}
<ul>
{% for product in products %}
    <li>{{ product.name }}</li>
{% empty %}
    <li>No products available</li>
{% endfor %}
</ul>

{# Loop variables #}
{% for item in items %}
    {{ forloop.counter }}      {# 1, 2, 3, ... #}
    {{ forloop.counter0 }}     {# 0, 1, 2, ... #}
    {{ forloop.revcounter }}   {# Countdown from end #}
    {{ forloop.first }}        {# True on first iteration #}
    {{ forloop.last }}         {# True on last iteration #}
    {{ forloop.parentloop }}   {# Parent loop (for nested) #}
{% endfor %}

{# Practical example #}
<table>
{% for product in products %}
    <tr class="{% if forloop.first %}first{% endif %} {% if forloop.last %}last{% endif %}">
        <td>{{ forloop.counter }}</td>
        <td>{{ product.name }}</td>
        <td>${{ product.price }}</td>
    </tr>
{% endfor %}
</table>

{# Nested loops #}
{% for category in categories %}
    <h2>{{ category.name }}</h2>
    <ul>
    {% for product in category.products.all %}
        <li>{{ product.name }}</li>
    {% endfor %}
    </ul>
{% endfor %}
```

---

## 2. Template Inheritance and Blocks

### 2.1 Why Template Inheritance?

Template inheritance giúp:
- ✅ Tránh code duplication
- ✅ Maintainability cao
- ✅ Consistent layout
- ✅ Easy updates

### 2.2 Base Template Pattern

#### **Base Template (base.html)**

```django
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}My Site{% endblock %}</title>
    
    {% load static %}
    <link rel="stylesheet" href="{% static 'css/base.css' %}">
    
    {% block extra_css %}{% endblock %}
</head>
<body>
    <header>
        {% include 'partials/navbar.html' %}
    </header>
    
    <main>
        {% block content %}
            <p>Default content</p>
        {% endblock %}
    </main>
    
    <aside>
        {% block sidebar %}{% endblock %}
    </aside>
    
    <footer>
        {% include 'partials/footer.html' %}
    </footer>
    
    <script src="{% static 'js/main.js' %}"></script>
    {% block extra_js %}{% endblock %}
</body>
</html>
```

### 2.3 Child Templates

#### **Method 1: Override Blocks**

```django
{% extends 'base.html' %}

{% block title %}Products - {{ block.super }}{% endblock %}

{% block content %}
    <h1>Our Products</h1>
    
    <div class="products-grid">
        {% for product in products %}
            <div class="product-card">
                <h3>{{ product.name }}</h3>
                <p>${{ product.price }}</p>
            </div>
        {% endfor %}
    </div>
{% endblock %}
```

#### **Method 2: Multiple Levels of Inheritance**

```django
{# templates/base.html #}
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}Site{% endblock %}</title>
</head>
<body>
    {% block content %}{% endblock %}
</body>
</html>

{# templates/shop/base_shop.html #}
{% extends 'base.html' %}

{% block content %}
    <div class="shop-container">
        <div class="shop-sidebar">
            {% block sidebar %}
                {# Default sidebar #}
            {% endblock %}
        </div>
        <div class="shop-main">
            {% block shop_content %}{% endblock %}
        </div>
    </div>
{% endblock %}

{# templates/shop/product_list.html #}
{% extends 'shop/base_shop.html' %}

{% block sidebar %}
    <h3>Categories</h3>
    <ul>
        {% for cat in categories %}
            <li>{{ cat.name }}</li>
        {% endfor %}
    </ul>
{% endblock %}

{% block shop_content %}
    <h1>Products</h1>
    {# Product list here #}
{% endblock %}
```

### 2.4 Block Features

#### **block.super**

```django
{# Parent template #}
{% block title %}My Site{% endblock %}

{# Child template #}
{% block title %}Products - {{ block.super }}{% endblock %}
{# Output: "Products - My Site" #}
```

#### **Named Endblock**

```django
{% block content %}
    <p>Content here</p>
{% endblock content %}
{# Makes it easier to track blocks #}
```

#### **Empty Blocks**

```django
{# Optional blocks that child can fill #}
{% block sidebar %}{% endblock %}
{% block extra_css %}{% endblock %}
{% block extra_js %}{% endblock %}
```

### 2.5 Include Tag

```django
{# Include partial templates #}
{% include 'partials/navbar.html' %}
{% include 'partials/footer.html' %}

{# Include with context #}
{% include 'partials/product_card.html' with product=product %}

{# Include with extra variables #}
{% include 'partials/button.html' with text='Click Me' class='btn-primary' %}

{# Include only if exists #}
{% include 'optional_template.html' %}
```

### 2.6 Practical Example

**Project Structure:**
```
templates/
├── base.html                 # Main base
├── partials/
│   ├── navbar.html
│   ├── footer.html
│   └── product_card.html
└── shop/
    ├── base_shop.html       # Shop-specific base
    ├── product_list.html
    └── product_detail.html
```

**base.html:**
```django
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}E-Commerce{% endblock %}</title>
    {% load static %}
    <link rel="stylesheet" href="{% static 'css/style.css' %}">
    {% block extra_css %}{% endblock %}
</head>
<body>
    {% include 'partials/navbar.html' %}
    
    {% if messages %}
        <div class="messages">
            {% for message in messages %}
                <div class="alert alert-{{ message.tags }}">
                    {{ message }}
                </div>
            {% endfor %}
        </div>
    {% endif %}
    
    {% block content %}{% endblock %}
    
    {% include 'partials/footer.html' %}
    
    {% block extra_js %}{% endblock %}
</body>
</html>
```

---

## 3. Template Tags and Filters

### 3.1 Built-in Tags

#### **URL Tag**

```django
{# Basic URL #}
<a href="{% url 'home' %}">Home</a>

{# With arguments #}
<a href="{% url 'product-detail' pk=product.id %}">View</a>
<a href="{% url 'category-products' slug='electronics' %}">Electronics</a>

{# With namespace #}
<a href="{% url 'shop:product-list' %}">Products</a>

{# As variable #}
{% url 'product-detail' pk=product.id as product_url %}
<a href="{{ product_url }}">View Product</a>
```

#### **Static Tag**

```django
{% load static %}

{# CSS #}
<link rel="stylesheet" href="{% static 'css/style.css' %}">

{# JavaScript #}
<script src="{% static 'js/main.js' %}"></script>

{# Images #}
<img src="{% static 'images/logo.png' %}" alt="Logo">

{# As variable #}
{% static 'images/banner.jpg' as banner %}
<div style="background-image: url('{{ banner }}')"></div>
```

#### **With Tag**

```django
{# Create temporary variables #}
{% with total=products.count %}
    <p>Total products: {{ total }}</p>
    {% if total > 100 %}
        <p>Wow, so many products!</p>
    {% endif %}
{% endwith %}

{# Multiple variables #}
{% with alpha=1 beta=2 %}
    {{ alpha }} + {{ beta }} = {{ alpha|add:beta }}
{% endwith %}
```

#### **Now Tag**

```django
{# Current date/time #}
{% now "Y-m-d H:i" %}
{# Output: 2025-10-30 14:30 #}

{% now "F j, Y" %}
{# Output: October 30, 2025 #}
```

#### **CSRF Token**

```django
<form method="post">
    {% csrf_token %}
    {# Form fields #}
</form>
```

### 3.2 Built-in Filters

#### **String Filters**

```django
{# Upper/Lower case #}
{{ name|upper }}              {# JOHN #}
{{ name|lower }}              {# john #}
{{ name|title }}              {# John Doe #}
{{ name|capfirst }}           {# John #}

{# Truncate #}
{{ text|truncatewords:30 }}   {# First 30 words #}
{{ text|truncatechars:100 }}  {# First 100 chars #}
{{ text|truncatechars_html:100 }}  {# Preserves HTML #}

{# Default values #}
{{ value|default:"N/A" }}
{{ value|default_if_none:"No value" }}

{# String operations #}
{{ text|length }}             {# String length #}
{{ text|wordcount }}          {# Word count #}
{{ text|slice:":5" }}         {# First 5 chars #}
{{ text|slugify }}            {# URL-safe slug #}
{{ text|linebreaks }}         {# Convert \n to <p> #}
{{ text|linebreaksbr }}       {# Convert \n to <br> #}
```

#### **Number Filters**

```django
{# Formatting #}
{{ price|floatformat:2 }}     {# 99.99 #}
{{ number|floatformat }}      {# Auto decimal places #}

{# Math operations #}
{{ value|add:5 }}             {# value + 5 #}
{{ value|add:-5 }}            {# value - 5 #}

{# Divisibility #}
{{ value|divisibleby:3 }}     {# True/False #}
```

#### **Date Filters**

```django
{# Date formatting #}
{{ date|date:"Y-m-d" }}       {# 2025-10-30 #}
{{ date|date:"F j, Y" }}      {# October 30, 2025 #}
{{ date|date:"D M j" }}       {# Wed Oct 30 #}

{# Time formatting #}
{{ datetime|time:"H:i" }}     {# 14:30 #}
{{ datetime|time:"g:i A" }}   {# 2:30 PM #}

{# Relative time #}
{{ date|timesince }}          {# "2 days ago" #}
{{ date|timeuntil }}          {# "in 3 hours" #}
{{ date|timesince:other_date }}  {# Time between dates #}
```

#### **List Filters**

```django
{# List operations #}
{{ list|length }}             {# Count items #}
{{ list|first }}              {# First item #}
{{ list|last }}               {# Last item #}
{{ list|join:", " }}          {# Join with separator #}
{{ list|slice:":5" }}         {# First 5 items #}
{{ list|random }}             {# Random item #}

{# Unique items #}
{{ list|unordered_list }}     {# Convert to <ul> #}
```

#### **HTML Filters**

```django
{# Escaping #}
{{ html|safe }}               {# Don't escape HTML #}
{{ html|escape }}             {# Escape HTML entities #}
{{ html|escapejs }}           {# Escape for JavaScript #}

{# URL encoding #}
{{ url|urlencode }}           {# URL-safe encoding #}

{# Striptags #}
{{ html|striptags }}          {# Remove all HTML tags #}
```

### 3.3 Chaining Filters

```django
{# Multiple filters #}
{{ text|lower|truncatewords:20 }}
{{ name|default:"Anonymous"|title }}
{{ date|date:"Y-m-d"|default:"No date" }}

{# Complex example #}
{{ product.name|truncatewords:10|title }}
{{ product.description|striptags|truncatechars:100 }}
```

### 3.4 Filter Arguments

```django
{# Colon for arguments #}
{{ value|default:"N/A" }}
{{ text|truncatewords:30 }}
{{ list|join:", " }}
{{ date|date:"Y-m-d H:i" }}

{# Multiple arguments (rare) #}
{{ value|slice:"1:5" }}
```

---

## 4. Static Files Management

### 4.1 Static Files Configuration

#### **settings.py**

```python
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Static files (CSS, JavaScript, Images)
STATIC_URL = '/static/'

# Development - additional static directories
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]

# Production - collected static files
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Static file finders
STATICFILES_FINDERS = [
    'django.contrib.staticfiles.finders.FileSystemFinder',
    'django.contrib.staticfiles.finders.AppDirectoriesFinder',
]
```

### 4.2 Project Structure

```
myproject/
├── static/                   # Project-level static files
│   ├── css/
│   │   ├── base.css
│   │   └── style.css
│   ├── js/
│   │   ├── main.js
│   │   └── utils.js
│   └── images/
│       ├── logo.png
│       └── banner.jpg
├── myapp/
│   └── static/              # App-level static files
│       └── myapp/
│           ├── css/
│           ├── js/
│           └── images/
└── staticfiles/             # Collected static (production)
```

### 4.3 Using Static Files in Templates

```django
{% load static %}

<!DOCTYPE html>
<html>
<head>
    {# CSS #}
    <link rel="stylesheet" href="{% static 'css/base.css' %}">
    <link rel="stylesheet" href="{% static 'css/style.css' %}">
    <link rel="stylesheet" href="{% static 'myapp/css/app.css' %}">
</head>
<body>
    {# Images #}
    <img src="{% static 'images/logo.png' %}" alt="Logo">
    <img src="{% static 'myapp/images/icon.png' %}" alt="Icon">
    
    {# Background image in CSS #}
    {% static 'images/banner.jpg' as banner %}
    <div style="background-image: url('{{ banner }}')"></div>
    
    {# JavaScript #}
    <script src="{% static 'js/main.js' %}"></script>
    <script src="{% static 'myapp/js/app.js' %}"></script>
</body>
</html>
```

### 4.4 Static File Organization Best Practices

```
static/
├── css/
│   ├── base.css              # Base styles
│   ├── components/
│   │   ├── buttons.css
│   │   ├── forms.css
│   │   └── cards.css
│   └── pages/
│       ├── home.css
│       └── products.css
├── js/
│   ├── main.js               # Main JavaScript
│   ├── modules/
│   │   ├── cart.js
│   │   └── search.js
│   └── vendor/
│       └── jquery.min.js     # Third-party libraries
└── images/
    ├── common/               # Shared images
    │   ├── logo.png
    │   └── favicon.ico
    └── products/             # Product images
        └── placeholder.png
```

### 4.5 Collecting Static Files (Production)

```bash
# Collect all static files into STATIC_ROOT
python manage.py collectstatic

# Skip confirmation prompt
python manage.py collectstatic --noinput

# Clear existing files first
python manage.py collectstatic --clear --noinput
```

### 4.6 Serving Static Files

#### **Development**

```python
# settings.py
DEBUG = True

# Django automatically serves static files
# No additional configuration needed
```

#### **Production with Nginx**

```nginx
server {
    listen 80;
    server_name example.com;
    
    location /static/ {
        alias /path/to/staticfiles/;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }
    
    location / {
        proxy_pass http://127.0.0.1:8000;
    }
}
```

### 4.7 CDN Integration

```python
# settings.py
STATIC_URL = 'https://cdn.example.com/static/'

# Or use django-storages for S3/CloudFront
AWS_S3_CUSTOM_DOMAIN = 'cdn.example.com'
STATIC_URL = f'https://{AWS_S3_CUSTOM_DOMAIN}/static/'
```

### 4.8 Static File Versioning

```python
# settings.py
# Adds hash to filename for cache busting
STATICFILES_STORAGE = 'django.contrib.staticfiles.storage.ManifestStaticFilesStorage'

# Example output:
# style.css → style.abc123.css
```

### 4.9 Practical Example

**base.html:**
```django
{% load static %}
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>{% block title %}E-Commerce{% endblock %}</title>
    
    {# Favicon #}
    <link rel="icon" href="{% static 'images/favicon.ico' %}">
    
    {# Base CSS #}
    <link rel="stylesheet" href="{% static 'css/base.css' %}">
    <link rel="stylesheet" href="{% static 'css/components/navbar.css' %}">
    
    {# Page-specific CSS #}
    {% block extra_css %}{% endblock %}
</head>
<body>
    <nav class="navbar">
        <img src="{% static 'images/logo.png' %}" alt="Logo" class="logo">
        {# Navbar content #}
    </nav>
    
    {% block content %}{% endblock %}
    
    {# Base JavaScript #}
    <script src="{% static 'js/vendor/jquery.min.js' %}"></script>
    <script src="{% static 'js/main.js' %}"></script>
    
    {# Page-specific JavaScript #}
    {% block extra_js %}{% endblock %}
</body>
</html>
```

**product_list.html:**
```django
{% extends 'base.html' %}
{% load static %}

{% block extra_css %}
    <link rel="stylesheet" href="{% static 'css/pages/products.css' %}">
{% endblock %}

{% block content %}
    <div class="products-grid">
        {% for product in products %}
            <div class="product-card">
                {% if product.image %}
                    <img src="{{ product.image.url }}" alt="{{ product.name }}">
                {% else %}
                    <img src="{% static 'images/products/placeholder.png' %}" alt="No image">
                {% endif %}
                <h3>{{ product.name }}</h3>
                <p>${{ product.price }}</p>
            </div>
        {% endfor %}
    </div>
{% endblock %}

{% block extra_js %}
    <script src="{% static 'js/modules/products.js' %}"></script>
{% endblock %}
```

---

## 📝 Practice Exercises

### Exercise 1: Template Inheritance
```django
# TODO: Create a 3-level inheritance structure:
# base.html → shop_base.html → product_list.html
```

### Exercise 2: Custom Filters
```django
# TODO: Use filters to:
# 1. Format prices with currency symbol
# 2. Truncate long descriptions
# 3. Format dates consistently
```

### Exercise 3: Static Files
```django
# TODO: Organize static files into:
# - Base CSS
# - Component CSS
# - Page-specific CSS/JS
```

---

## 🎯 Key Takeaways

1. ✅ **DTL** syntax: `{{ }}` for variables, `{% %}` for tags
2. ✅ **Template inheritance** reduces duplication với `{% extends %}`
3. ✅ **Blocks** define customizable sections
4. ✅ **Include** reuses partial templates
5. ✅ **Filters** transform data: `{{ value|filter }}`
6. ✅ **Tags** add logic: `{% if %}`, `{% for %}`
7. ✅ **Static files** serve CSS, JS, images với `{% static %}`
8. ✅ **collectstatic** gathers files for production

---

## 📚 Resources

- [Django Template Language](https://docs.djangoproject.com/en/stable/ref/templates/language/)
- [Built-in Tags and Filters](https://docs.djangoproject.com/en/stable/ref/templates/builtins/)
- [Static Files](https://docs.djangoproject.com/en/stable/howto/static-files/)
- [Template Inheritance](https://docs.djangoproject.com/en/stable/ref/templates/language/#template-inheritance)
