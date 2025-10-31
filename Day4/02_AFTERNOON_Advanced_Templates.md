# Advanced Templates and Media - Afternoon Session (4h)

## 📚 Table of Contents
1. [Template Context Processors](#template-context-processors)
2. [Custom Template Tags](#custom-template-tags)
3. [Media Files Handling](#media-files-handling)
4. [Frontend Integration Basics](#frontend-integration-basics)

---

## 1. Template Context Processors

### 1.1 What are Context Processors?

**Context processors** automatically add variables to every template context.

```python
# settings.py
TEMPLATES = [{
    'OPTIONS': {
        'context_processors': [
            'django.template.context_processors.debug',
            'django.template.context_processors.request',
            'django.contrib.auth.context_processors.auth',
            'django.contrib.messages.context_processors.messages',
            'myapp.context_processors.site_settings',  # Custom
        ],
    },
}]
```

### 1.2 Built-in Context Processors

```python
# Available in all templates:
{{ user }}            # from auth context processor
{{ request }}         # from request context processor
{{ messages }}        # from messages context processor
{{ MEDIA_URL }}       # from media context processor
{{ STATIC_URL }}      # from static context processor
```

### 1.3 Custom Context Processors

```python
# myapp/context_processors.py
from .models import Category

def site_settings(request):
    """Add site-wide variables to all templates"""
    return {
        'SITE_NAME': 'My E-Commerce',
        'categories': Category.objects.all(),
        'cart_count': request.session.get('cart_count', 0),
    }

def navigation(request):
    """Add navigation data"""
    return {
        'nav_categories': Category.objects.filter(is_active=True)[:5],
        'current_path': request.path,
    }
```

**Usage in templates:**
```django
{# Available in ALL templates automatically #}
<h1>{{ SITE_NAME }}</h1>

<nav>
    {% for cat in categories %}
        <a href="{% url 'category' cat.slug %}">{{ cat.name }}</a>
    {% endfor %}
</nav>

<span class="cart-count">{{ cart_count }}</span>
```

---

## 2. Custom Template Tags

### 2.1 Creating Custom Tags

```python
# myapp/templatetags/shop_tags.py
from django import template
from myapp.models import Product

register = template.Library()

# Simple tag
@register.simple_tag
def get_featured_products(count=4):
    """Get featured products"""
    return Product.objects.filter(is_featured=True)[:count]

# Usage: {% get_featured_products 5 as featured %}

# Tag with as variable
@register.simple_tag
def multiply(a, b):
    return a * b

# Usage: {% multiply 5 10 as result %}

# Filter
@register.filter
def currency(value):
    """Format as currency"""
    return f"${value:,.2f}"

# Usage: {{ price|currency }}

# Inclusion tag (renders template)
@register.inclusion_tag('shop/product_card.html')
def show_product_card(product):
    return {'product': product}

# Usage: {% show_product_card product %}
```

### 2.2 Using Custom Tags

```django
{% load shop_tags %}

{# Simple tag #}
{% get_featured_products 4 as featured %}
{% for product in featured %}
    <div>{{ product.name }}</div>
{% endfor %}

{# Filter #}
<p>Price: {{ product.price|currency }}</p>

{# Inclusion tag #}
{% show_product_card product %}
```

---

## 3. Media Files Handling

### 3.1 Configuration

```python
# settings.py
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

```python
# urls.py (development only)
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # ... your patterns
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

### 3.2 Model with Image Fields

```python
# models.py
class Product(models.Model):
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='products/')
    # File saved to: media/products/filename.jpg
    
class Category(models.Model):
    name = models.CharField(max_length=100)
    icon = models.ImageField(upload_to='categories/%Y/%m/')
    # File saved to: media/categories/2025/10/filename.jpg
```

### 3.3 Using Media Files in Templates

```django
{# Display uploaded image #}
{% if product.image %}
    <img src="{{ product.image.url }}" alt="{{ product.name }}">
{% else %}
    {% load static %}
    <img src="{% static 'images/placeholder.png' %}" alt="No image">
{% endif %}

{# Image properties #}
{{ product.image.url }}     {# /media/products/image.jpg #}
{{ product.image.name }}    {# products/image.jpg #}
{{ product.image.size }}    {# File size in bytes #}
```

### 3.4 Handling File Uploads

```python
# forms.py
class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'image']

# views.py
def upload_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)  # Important: request.FILES
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = ProductForm()
    return render(request, 'upload.html', {'form': form})
```

```django
{# Template #}
<form method="post" enctype="multipart/form-data">
    {% csrf_token %}
    {{ form.as_p }}
    <button type="submit">Upload</button>
</form>
```

---

## 4. Frontend Integration Basics

### 4.1 Responsive Design with CSS

```css
/* static/css/responsive.css */

/* Mobile first approach */
.container {
    width: 100%;
    padding: 0 1rem;
}

.products-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 1rem;
}

/* Tablet */
@media (min-width: 768px) {
    .container {
        max-width: 720px;
        margin: 0 auto;
    }
    
    .products-grid {
        grid-template-columns: repeat(2, 1fr);
    }
}

/* Desktop */
@media (min-width: 1024px) {
    .container {
        max-width: 960px;
    }
    
    .products-grid {
        grid-template-columns: repeat(4, 1fr);
    }
}
```

### 4.2 JavaScript Integration

```javascript
// static/js/cart.js
class Cart {
    constructor() {
        this.items = [];
        this.loadFromStorage();
    }
    
    addItem(productId, quantity) {
        this.items.push({id: productId, qty: quantity});
        this.saveToStorage();
        this.updateBadge();
    }
    
    saveToStorage() {
        localStorage.setItem('cart', JSON.stringify(this.items));
    }
    
    loadFromStorage() {
        const data = localStorage.getItem('cart');
        this.items = data ? JSON.parse(data) : [];
    }
    
    updateBadge() {
        document.querySelector('.cart-count').textContent = this.items.length;
    }
}

const cart = new Cart();
```

```django
{# Template #}
{% load static %}
<script src="{% static 'js/cart.js' %}"></script>
<script>
    document.querySelectorAll('.add-to-cart').forEach(btn => {
        btn.addEventListener('click', (e) => {
            const productId = e.target.dataset.productId;
            cart.addItem(productId, 1);
        });
    });
</script>
```

### 4.3 AJAX Requests

```javascript
// static/js/ajax-cart.js
function addToCart(productId) {
    fetch('/cart/add/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': getCookie('csrftoken')
        },
        body: JSON.stringify({product_id: productId, quantity: 1})
    })
    .then(response => response.json())
    .then(data => {
        updateCartCount(data.cart_count);
        showMessage('Added to cart!');
    });
}

function getCookie(name) {
    const value = `; ${document.cookie}`;
    const parts = value.split(`; ${name}=`);
    if (parts.length === 2) return parts.pop().split(';').shift();
}
```

### 4.4 Using Frontend Frameworks

**Option 1: CDN (Quick)**
```django
{% load static %}
<!DOCTYPE html>
<html>
<head>
    {# Bootstrap CSS #}
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="{% static 'css/custom.css' %}">
</head>
<body>
    {% block content %}{% endblock %}
    
    {# Bootstrap JS #}
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
```

**Option 2: Local Files**
```
static/
├── css/
│   ├── bootstrap.min.css
│   └── custom.css
└── js/
    ├── bootstrap.bundle.min.js
    └── main.js
```

### 4.5 Practical Example - Product Card Component

```django
{# templates/shop/partials/product_card.html #}
{% load static shop_tags %}

<div class="product-card" data-product-id="{{ product.id }}">
    <div class="product-image">
        {% if product.image %}
            <img src="{{ product.image.url }}" alt="{{ product.name }}" loading="lazy">
        {% else %}
            <img src="{% static 'images/placeholder.png' %}" alt="No image">
        {% endif %}
    </div>
    
    <div class="product-info">
        <h3 class="product-name">{{ product.name|truncatewords:5 }}</h3>
        <p class="product-price">{{ product.price|currency }}</p>
        
        {% if product.stock > 0 %}
            <button class="btn btn-primary add-to-cart" data-product-id="{{ product.id }}">
                Add to Cart
            </button>
        {% else %}
            <button class="btn btn-secondary" disabled>Out of Stock</button>
        {% endif %}
    </div>
</div>
```

```css
/* static/css/components/product-card.css */
.product-card {
    border: 1px solid #e0e0e0;
    border-radius: 8px;
    overflow: hidden;
    transition: transform 0.3s, box-shadow 0.3s;
}

.product-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 4px 12px rgba(0,0,0,0.15);
}

.product-image img {
    width: 100%;
    height: 200px;
    object-fit: cover;
}

.product-info {
    padding: 1rem;
}

.product-name {
    font-size: 1.1rem;
    margin-bottom: 0.5rem;
}

.product-price {
    font-size: 1.25rem;
    font-weight: bold;
    color: #2563eb;
}

@media (max-width: 768px) {
    .product-image img {
        height: 150px;
    }
}
```

---

## 🎯 Key Takeaways

1. ✅ **Context processors** add data to ALL templates
2. ✅ **Custom tags** extend template functionality
3. ✅ **Media files** handle user uploads với `ImageField`
4. ✅ **Responsive design** với CSS media queries
5. ✅ **JavaScript** enhances interactivity
6. ✅ **AJAX** enables dynamic updates
7. ✅ **Frontend frameworks** speed up development

---

## 📚 Resources

- [Context Processors](https://docs.djangoproject.com/en/stable/ref/templates/api/#built-in-template-context-processors)
- [Custom Template Tags](https://docs.djangoproject.com/en/stable/howto/custom-template-tags/)
- [File Uploads](https://docs.djangoproject.com/en/stable/topics/http/file-uploads/)
- [Managing Static Files](https://docs.djangoproject.com/en/stable/howto/static-files/)
