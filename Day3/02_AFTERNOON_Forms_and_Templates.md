# Django Forms and Templates - Afternoon Session (4h)

## 📚 Table of Contents
1. [Django Forms and Form Handling](#django-forms-and-form-handling)
2. [Template Rendering](#template-rendering)
3. [HTTP Methods and Status Codes](#http-methods-and-status-codes)
4. [Error Handling in Views](#error-handling-in-views)

---

## 1. Django Forms and Form Handling

### 1.1 Forms là gì?

**Django Forms** xử lý form rendering, validation, và cleaning data một cách tự động.

```
┌──────────────┐      ┌──────────────┐      ┌──────────────┐
│   Browser    │ ───> │     Form     │ ───> │   Database   │
│   (Input)    │      │ (Validation) │      │    (Save)    │
└──────────────┘ <─── └──────────────┘      └──────────────┘
              (Errors)
```

### 1.2 Form Types

#### **Django Form (forms.Form)**

```python
from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    subject = forms.CharField(max_length=200)
    message = forms.CharField(widget=forms.Textarea)
    
    def clean_name(self):
        """Custom validation for name field"""
        name = self.cleaned_data.get('name')
        if len(name) < 3:
            raise forms.ValidationError("Name must be at least 3 characters")
        return name
    
    def clean(self):
        """Cross-field validation"""
        cleaned_data = super().clean()
        subject = cleaned_data.get('subject')
        message = cleaned_data.get('message')
        
        if subject and message and subject.lower() in message.lower():
            raise forms.ValidationError("Subject cannot be in message")
        
        return cleaned_data
```

#### **ModelForm (forms.ModelForm)**

ModelForm tự động tạo form từ Model.

```python
from django import forms
from .models import Product, Category

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price', 'category', 'description', 'image']
        # hoặc exclude = ['created_at', 'updated_at']
        # hoặc fields = '__all__'
        
        labels = {
            'name': 'Product Name',
            'price': 'Price (USD)',
        }
        
        help_texts = {
            'name': 'Enter the product name',
            'price': 'Enter price in USD',
        }
        
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4, 'cols': 50}),
            'price': forms.NumberInput(attrs={'step': '0.01'}),
        }
        
        error_messages = {
            'name': {
                'required': 'Product name is required',
                'max_length': 'Name is too long',
            }
        }
    
    def clean_price(self):
        """Custom validation"""
        price = self.cleaned_data.get('price')
        if price <= 0:
            raise forms.ValidationError("Price must be greater than 0")
        return price
```

### 1.3 Form Fields

```python
from django import forms

class CompleteForm(forms.Form):
    # Text fields
    name = forms.CharField(max_length=100, required=True)
    email = forms.EmailField()
    url = forms.URLField()
    slug = forms.SlugField()
    
    # Number fields
    age = forms.IntegerField(min_value=0, max_value=150)
    price = forms.DecimalField(max_digits=10, decimal_places=2)
    rating = forms.FloatField(min_value=0, max_value=5)
    
    # Choice fields
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    gender = forms.ChoiceField(choices=GENDER_CHOICES)
    
    # Multiple choice
    INTERESTS = [
        ('sports', 'Sports'),
        ('music', 'Music'),
        ('reading', 'Reading'),
    ]
    interests = forms.MultipleChoiceField(choices=INTERESTS)
    
    # Boolean
    agree_terms = forms.BooleanField(required=True)
    newsletter = forms.BooleanField(required=False)
    
    # Date/Time
    birth_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    appointment = forms.DateTimeField()
    start_time = forms.TimeField()
    
    # File fields
    avatar = forms.ImageField()
    document = forms.FileField()
    
    # Related model fields (for ModelForm)
    category = forms.ModelChoiceField(queryset=Category.objects.all())
    tags = forms.ModelMultipleChoiceField(queryset=Tag.objects.all())
```

### 1.4 Form Widgets

Widgets định nghĩa cách field được render trong HTML.

```python
from django import forms

class StyledForm(forms.Form):
    # Text input
    name = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your name',
        })
    )
    
    # Textarea
    message = forms.CharField(
        widget=forms.Textarea(attrs={
            'rows': 5,
            'class': 'form-control',
        })
    )
    
    # Password
    password = forms.CharField(widget=forms.PasswordInput())
    
    # Hidden input
    user_id = forms.IntegerField(widget=forms.HiddenInput())
    
    # Select dropdown
    country = forms.ChoiceField(
        choices=[('us', 'USA'), ('uk', 'UK')],
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    # Radio buttons
    gender = forms.ChoiceField(
        choices=[('M', 'Male'), ('F', 'Female')],
        widget=forms.RadioSelect()
    )
    
    # Checkboxes
    interests = forms.MultipleChoiceField(
        choices=[('sports', 'Sports'), ('music', 'Music')],
        widget=forms.CheckboxSelectMultiple()
    )
    
    # Date picker
    birth_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'})
    )
```

### 1.5 Form Handling in Views

#### **Function-Based View**

```python
from django.shortcuts import render, redirect
from .forms import ContactForm, ProductForm

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Access cleaned data
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            
            # Process data (send email, save to DB, etc.)
            # send_email(name, email, ...)
            
            return redirect('success')
    else:
        form = ContactForm()
    
    return render(request, 'contact.html', {'form': form})

def product_create_view(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)  # FILES for images
        if form.is_valid():
            product = form.save(commit=False)  # Don't save yet
            product.created_by = request.user
            product.save()  # Now save
            form.save_m2m()  # Save many-to-many relationships
            return redirect('product-detail', pk=product.pk)
    else:
        form = ProductForm()
    
    return render(request, 'product_form.html', {'form': form})

def product_update_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('product-detail', pk=product.pk)
    else:
        form = ProductForm(instance=product)  # Populate with existing data
    
    return render(request, 'product_form.html', {'form': form})
```

#### **Class-Based View**

```python
from django.views.generic.edit import FormView, CreateView, UpdateView
from django.urls import reverse_lazy

class ContactFormView(FormView):
    template_name = 'contact.html'
    form_class = ContactForm
    success_url = reverse_lazy('success')
    
    def form_valid(self, form):
        # Process form data
        name = form.cleaned_data['name']
        email = form.cleaned_data['email']
        # send_email(name, email, ...)
        return super().form_valid(form)

class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'product_form.html'
    success_url = reverse_lazy('product-list')
    
    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)

class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'product_form.html'
    success_url = reverse_lazy('product-list')
```

### 1.6 Form Validation

```python
from django import forms
from django.core.exceptions import ValidationError

class RegistrationForm(forms.Form):
    username = forms.CharField(max_length=150)
    email = forms.EmailField()
    password1 = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(widget=forms.PasswordInput, label="Confirm Password")
    age = forms.IntegerField()
    
    # Field-level validation
    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise ValidationError("Username already exists")
        if len(username) < 3:
            raise ValidationError("Username must be at least 3 characters")
        return username
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise ValidationError("Email already registered")
        return email
    
    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age < 18:
            raise ValidationError("You must be at least 18 years old")
        return age
    
    # Cross-field validation
    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get('password1')
        password2 = cleaned_data.get('password2')
        
        if password1 and password2 and password1 != password2:
            raise ValidationError("Passwords don't match")
        
        if password1 and len(password1) < 8:
            raise ValidationError("Password must be at least 8 characters")
        
        return cleaned_data
```

### 1.7 Formsets

Formsets cho phép xử lý nhiều forms cùng lúc.

```python
from django.forms import formset_factory, modelformset_factory

# Regular formset
class ItemForm(forms.Form):
    name = forms.CharField()
    quantity = forms.IntegerField()

ItemFormSet = formset_factory(ItemForm, extra=3)

def manage_items(request):
    if request.method == 'POST':
        formset = ItemFormSet(request.POST)
        if formset.is_valid():
            for form in formset:
                if form.cleaned_data:
                    name = form.cleaned_data['name']
                    quantity = form.cleaned_data['quantity']
                    # Process data
    else:
        formset = ItemFormSet()
    
    return render(request, 'manage_items.html', {'formset': formset})

# Model formset
ProductFormSet = modelformset_factory(
    Product,
    fields=['name', 'price', 'stock'],
    extra=2,
    can_delete=True
)

def manage_products(request):
    if request.method == 'POST':
        formset = ProductFormSet(request.POST)
        if formset.is_valid():
            formset.save()
            return redirect('product-list')
    else:
        formset = ProductFormSet(queryset=Product.objects.filter(is_active=True))
    
    return render(request, 'manage_products.html', {'formset': formset})
```

---

## 2. Template Rendering

### 2.1 Django Template Language (DTL)

#### **Variables**

```django
{# templates/product_detail.html #}
<!DOCTYPE html>
<html>
<head>
    <title>{{ product.name }}</title>
</head>
<body>
    <h1>{{ product.name }}</h1>
    <p>Price: ${{ product.price }}</p>
    <p>Stock: {{ product.stock }}</p>
    
    {# Accessing related objects #}
    <p>Category: {{ product.category.name }}</p>
    
    {# Dictionary access #}
    <p>{{ data.key }}</p>
    
    {# List access #}
    <p>{{ items.0 }}</p>
    
    {# Method calls (no parentheses) #}
    <p>{{ product.get_absolute_url }}</p>
</body>
</html>
```

#### **Filters**

```django
{# String filters #}
{{ name|upper }}              {# UPPERCASE #}
{{ name|lower }}              {# lowercase #}
{{ name|title }}              {# Title Case #}
{{ text|truncatewords:30 }}   {# First 30 words #}
{{ text|truncatechars:100 }}  {# First 100 chars #}
{{ html|safe }}               {# Don't escape HTML #}
{{ html|escape }}             {# Escape HTML #}

{# Number filters #}
{{ price|floatformat:2 }}     {# 99.99 #}
{{ number|add:5 }}            {# Add 5 #}

{# Date filters #}
{{ date|date:"Y-m-d" }}       {# 2025-10-30 #}
{{ date|date:"F j, Y" }}      {# October 30, 2025 #}
{{ datetime|time:"H:i" }}     {# 14:30 #}
{{ date|timesince }}          {# "2 days ago" #}

{# List filters #}
{{ items|length }}            {# Count items #}
{{ items|first }}             {# First item #}
{{ items|last }}              {# Last item #}
{{ items|join:", " }}         {# Join with comma #}
{{ items|slice:":5" }}        {# First 5 items #}

{# Default values #}
{{ value|default:"N/A" }}     {# Show "N/A" if empty #}
{{ value|default_if_none:"N/A" }}  {# Show "N/A" if None #}

{# Chain filters #}
{{ text|lower|truncatewords:20 }}
```

#### **Tags**

```django
{# Conditionals #}
{% if user.is_authenticated %}
    <p>Welcome, {{ user.username }}!</p>
{% elif user.is_anonymous %}
    <p>Please log in</p>
{% else %}
    <p>Error</p>
{% endif %}

{# Comparisons #}
{% if age >= 18 %}
    <p>Adult</p>
{% endif %}

{% if name == "John" and age > 25 %}
    <p>Matched</p>
{% endif %}

{# For loops #}
{% for product in products %}
    <div>
        <h3>{{ product.name }}</h3>
        <p>${{ product.price }}</p>
    </div>
{% empty %}
    <p>No products available</p>
{% endfor %}

{# Loop variables #}
{% for item in items %}
    {{ forloop.counter }}      {# 1, 2, 3, ... #}
    {{ forloop.counter0 }}     {# 0, 1, 2, ... #}
    {{ forloop.revcounter }}   {# Countdown #}
    {{ forloop.first }}        {# True on first iteration #}
    {{ forloop.last }}         {# True on last iteration #}
{% endfor %}

{# URL generation #}
<a href="{% url 'product-detail' pk=product.id %}">View</a>
<a href="{% url 'category-products' slug='electronics' %}">Electronics</a>

{# Static files #}
{% load static %}
<link rel="stylesheet" href="{% static 'css/style.css' %}">
<img src="{% static 'images/logo.png' %}" alt="Logo">

{# CSRF token (for forms) #}
<form method="post">
    {% csrf_token %}
    {{ form.as_p }}
    <button type="submit">Submit</button>
</form>

{# Comments #}
{# This is a comment #}
{% comment %}
    Multi-line
    comment
{% endcomment %}

{# Include other templates #}
{% include 'partials/header.html' %}
{% include 'partials/product_card.html' with product=product %}

{# Template blocks (for inheritance) #}
{% block content %}
    Default content
{% endblock %}

{# With tag (create context variables) #}
{% with total=products.count %}
    <p>Total products: {{ total }}</p>
{% endwith %}
```

### 2.2 Template Inheritance

#### **Base Template (base.html)**

```django
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}My Site{% endblock %}</title>
    
    {% load static %}
    <link rel="stylesheet" href="{% static 'css/style.css' %}">
    
    {% block extra_css %}{% endblock %}
</head>
<body>
    <header>
        {% include 'partials/navbar.html' %}
    </header>
    
    <main>
        {% block content %}
        {% endblock %}
    </main>
    
    <footer>
        {% include 'partials/footer.html' %}
    </footer>
    
    <script src="{% static 'js/main.js' %}"></script>
    {% block extra_js %}{% endblock %}
</body>
</html>
```

#### **Child Template (product_list.html)**

```django
{% extends 'base.html' %}
{% load static %}

{% block title %}Products - {{ block.super }}{% endblock %}

{% block extra_css %}
    <link rel="stylesheet" href="{% static 'css/products.css' %}">
{% endblock %}

{% block content %}
    <h1>Products</h1>
    
    <div class="products-grid">
        {% for product in products %}
            <div class="product-card">
                <img src="{{ product.image.url }}" alt="{{ product.name }}">
                <h3>{{ product.name }}</h3>
                <p>${{ product.price }}</p>
                <a href="{% url 'product-detail' pk=product.id %}">View Details</a>
            </div>
        {% empty %}
            <p>No products available</p>
        {% endfor %}
    </div>
    
    {# Pagination #}
    {% if is_paginated %}
        <div class="pagination">
            {% if page_obj.has_previous %}
                <a href="?page=1">First</a>
                <a href="?page={{ page_obj.previous_page_number }}">Previous</a>
            {% endif %}
            
            <span>Page {{ page_obj.number }} of {{ page_obj.paginator.num_pages }}</span>
            
            {% if page_obj.has_next %}
                <a href="?page={{ page_obj.next_page_number }}">Next</a>
                <a href="?page={{ page_obj.paginator.num_pages }}">Last</a>
            {% endif %}
        </div>
    {% endif %}
{% endblock %}

{% block extra_js %}
    <script src="{% static 'js/products.js' %}"></script>
{% endblock %}
```

### 2.3 Template Context

```python
from django.shortcuts import render
from .models import Product, Category

def product_list(request):
    # Simple context
    context = {
        'products': Product.objects.all(),
        'title': 'All Products',
    }
    return render(request, 'products.html', context)

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    
    # Complex context
    context = {
        'product': product,
        'related_products': Product.objects.filter(
            category=product.category
        ).exclude(pk=pk)[:4],
        'categories': Category.objects.all(),
        'user_has_purchased': request.user.orders.filter(
            items__product=product
        ).exists() if request.user.is_authenticated else False,
    }
    return render(request, 'product_detail.html', context)
```

### 2.4 Custom Template Tags and Filters

#### **Custom Filter (templatetags/custom_filters.py)**

```python
from django import template

register = template.Library()

@register.filter
def multiply(value, arg):
    """Multiply value by arg"""
    return value * arg

@register.filter
def currency(value):
    """Format as currency"""
    return f"${value:,.2f}"

# Usage in template:
# {% load custom_filters %}
# {{ price|currency }}  {# $99.99 #}
# {{ quantity|multiply:price }}
```

#### **Custom Template Tag (templatetags/custom_tags.py)**

```python
from django import template
from shop.models import Category

register = template.Library()

@register.simple_tag
def get_categories():
    """Get all categories"""
    return Category.objects.all()

@register.inclusion_tag('partials/category_menu.html')
def show_categories():
    """Render category menu"""
    return {'categories': Category.objects.all()}

# Usage in template:
# {% load custom_tags %}
# {% get_categories as categories %}
# {% show_categories %}
```

---

## 3. HTTP Methods and Status Codes

### 3.1 HTTP Methods

```python
from django.http import JsonResponse, HttpResponse
from django.views import View
from django.views.decorators.http import require_http_methods

# Function-based view with different methods
@require_http_methods(["GET", "POST", "PUT", "DELETE"])
def product_api(request, pk=None):
    if request.method == 'GET':
        # Retrieve products
        if pk:
            product = get_object_or_404(Product, pk=pk)
            data = {'id': product.id, 'name': product.name}
        else:
            products = Product.objects.all()
            data = {'products': list(products.values())}
        return JsonResponse(data)
    
    elif request.method == 'POST':
        # Create new product
        import json
        data = json.loads(request.body)
        product = Product.objects.create(**data)
        return JsonResponse({'id': product.id}, status=201)
    
    elif request.method == 'PUT':
        # Update product
        import json
        data = json.loads(request.body)
        product = get_object_or_404(Product, pk=pk)
        for key, value in data.items():
            setattr(product, key, value)
        product.save()
        return JsonResponse({'status': 'updated'})
    
    elif request.method == 'DELETE':
        # Delete product
        product = get_object_or_404(Product, pk=pk)
        product.delete()
        return JsonResponse({'status': 'deleted'}, status=204)

# Class-based view
class ProductAPIView(View):
    def get(self, request, pk=None):
        # GET request handling
        if pk:
            product = get_object_or_404(Product, pk=pk)
            return JsonResponse({'id': product.id, 'name': product.name})
        products = Product.objects.all()
        return JsonResponse({'products': list(products.values())})
    
    def post(self, request):
        # POST request handling
        import json
        data = json.loads(request.body)
        product = Product.objects.create(**data)
        return JsonResponse({'id': product.id}, status=201)
    
    def put(self, request, pk):
        # PUT request handling
        import json
        data = json.loads(request.body)
        product = get_object_or_404(Product, pk=pk)
        for key, value in data.items():
            setattr(product, key, value)
        product.save()
        return JsonResponse({'status': 'updated'})
    
    def delete(self, request, pk):
        # DELETE request handling
        product = get_object_or_404(Product, pk=pk)
        product.delete()
        return HttpResponse(status=204)
```

### 3.2 HTTP Status Codes

```python
from django.http import (
    HttpResponse,
    JsonResponse,
    HttpResponseRedirect,
    HttpResponseBadRequest,
    HttpResponseForbidden,
    HttpResponseNotFound,
    HttpResponseServerError
)

def status_code_examples(request):
    # 2xx Success
    return HttpResponse("OK", status=200)  # OK
    return HttpResponse("Created", status=201)  # Created
    return HttpResponse(status=204)  # No Content
    
    # 3xx Redirection
    return HttpResponseRedirect('/new-url/')  # 302 Found
    return HttpResponse(status=301)  # 301 Moved Permanently
    
    # 4xx Client Errors
    return HttpResponseBadRequest("Invalid data")  # 400
    return HttpResponse("Unauthorized", status=401)  # 401
    return HttpResponseForbidden("Access denied")  # 403
    return HttpResponseNotFound("Not found")  # 404
    return HttpResponse("Method not allowed", status=405)  # 405
    
    # 5xx Server Errors
    return HttpResponseServerError("Server error")  # 500
    return HttpResponse("Service unavailable", status=503)  # 503

# Practical example
def api_create_product(request):
    if request.method != 'POST':
        return JsonResponse(
            {'error': 'Method not allowed'},
            status=405
        )
    
    try:
        import json
        data = json.loads(request.body)
        
        # Validation
        if not data.get('name'):
            return JsonResponse(
                {'error': 'Name is required'},
                status=400
            )
        
        # Check permission
        if not request.user.has_perm('shop.add_product'):
            return JsonResponse(
                {'error': 'Permission denied'},
                status=403
            )
        
        # Create product
        product = Product.objects.create(**data)
        
        return JsonResponse(
            {'id': product.id, 'name': product.name},
            status=201
        )
        
    except json.JSONDecodeError:
        return JsonResponse(
            {'error': 'Invalid JSON'},
            status=400
        )
    except Exception as e:
        return JsonResponse(
            {'error': 'Server error'},
            status=500
        )
```

---

## 4. Error Handling in Views

### 4.1 Try-Except Blocks

```python
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.db import IntegrityError
from .models import Product

def product_detail(request, pk):
    try:
        product = Product.objects.get(pk=pk)
        return render(request, 'product_detail.html', {'product': product})
    except Product.DoesNotExist:
        return render(request, '404.html', status=404)
    except Exception as e:
        return render(request, '500.html', {'error': str(e)}, status=500)

def create_product(request):
    try:
        if request.method == 'POST':
            form = ProductForm(request.POST)
            if form.is_valid():
                product = form.save()
                return redirect('product-detail', pk=product.pk)
    except IntegrityError:
        # Duplicate entry, unique constraint violation
        return render(request, 'product_form.html', {
            'form': form,
            'error': 'Product already exists'
        })
    except ValueError as e:
        # Invalid data type
        return render(request, 'product_form.html', {
            'form': form,
            'error': f'Invalid data: {str(e)}'
        })
    except Exception as e:
        # General error
        return render(request, 'product_form.html', {
            'form': form,
            'error': 'An error occurred. Please try again.'
        })
```

### 4.2 Custom Error Pages

#### **404 Error (templates/404.html)**

```django
{% extends 'base.html' %}

{% block title %}Page Not Found{% endblock %}

{% block content %}
    <div class="error-page">
        <h1>404 - Page Not Found</h1>
        <p>The page you're looking for doesn't exist.</p>
        <a href="{% url 'home' %}">Go Home</a>
    </div>
{% endblock %}
```

#### **500 Error (templates/500.html)**

```django
{% extends 'base.html' %}

{% block title %}Server Error{% endblock %}

{% block content %}
    <div class="error-page">
        <h1>500 - Server Error</h1>
        <p>Something went wrong on our end.</p>
        <a href="{% url 'home' %}">Go Home</a>
    </div>
{% endblock %}
```

#### **Enable Custom Error Pages (settings.py)**

```python
# settings.py
DEBUG = False  # Must be False for custom error pages
ALLOWED_HOSTS = ['*']  # Add your domain

# Optional: Custom handlers
handler404 = 'myapp.views.custom_404'
handler500 = 'myapp.views.custom_500'
```

### 4.3 Error Handler Views

```python
# views.py
def custom_404(request, exception):
    return render(request, '404.html', {
        'path': request.path,
        'exception': str(exception),
    }, status=404)

def custom_500(request):
    return render(request, '500.html', status=500)

def custom_403(request, exception):
    return render(request, '403.html', {
        'exception': str(exception),
    }, status=403)

def custom_400(request, exception):
    return render(request, '400.html', {
        'exception': str(exception),
    }, status=400)
```

### 4.4 Logging Errors

```python
import logging
from django.shortcuts import render
from django.http import JsonResponse

logger = logging.getLogger(__name__)

def product_view(request, pk):
    try:
        product = Product.objects.get(pk=pk)
        return render(request, 'product.html', {'product': product})
    except Product.DoesNotExist:
        logger.warning(f"Product {pk} not found")
        return render(request, '404.html', status=404)
    except Exception as e:
        logger.error(f"Error in product_view: {str(e)}", exc_info=True)
        return render(request, '500.html', status=500)

# Configure logging in settings.py
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'file': {
            'level': 'ERROR',
            'class': 'logging.FileHandler',
            'filename': 'errors.log',
            'formatter': 'verbose',
        },
        'console': {
            'level': 'INFO',
            'class': 'logging.StreamHandler',
            'formatter': 'verbose',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file', 'console'],
            'level': 'INFO',
            'propagate': True,
        },
        'myapp': {
            'handlers': ['file', 'console'],
            'level': 'DEBUG',
            'propagate': False,
        },
    },
}
```

### 4.5 API Error Responses

```python
from django.http import JsonResponse
from functools import wraps

def api_error_handler(view_func):
    """Decorator to handle API errors"""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        try:
            return view_func(request, *args, **kwargs)
        except ValueError as e:
            return JsonResponse(
                {'error': 'Invalid input', 'detail': str(e)},
                status=400
            )
        except PermissionError as e:
            return JsonResponse(
                {'error': 'Permission denied', 'detail': str(e)},
                status=403
            )
        except Exception as e:
            logger.error(f"API error: {str(e)}", exc_info=True)
            return JsonResponse(
                {'error': 'Server error'},
                status=500
            )
    return wrapper

@api_error_handler
def api_product_detail(request, pk):
    product = Product.objects.get(pk=pk)
    return JsonResponse({
        'id': product.id,
        'name': product.name,
        'price': str(product.price),
    })
```

---

## 📝 Practice Exercises

### Exercise 1: Create Forms
```python
# TODO: Create forms for:
# 1. User registration with validation
# 2. Product creation with image upload
# 3. Contact form with email sending
```

### Exercise 2: Templates
```python
# TODO: Create templates with:
# 1. Base template with navbar and footer
# 2. Product list with pagination
# 3. Product detail with related products
```

### Exercise 3: Error Handling
```python
# TODO: Implement:
# 1. Custom 404 and 500 pages
# 2. API error responses with proper status codes
# 3. Logging for all errors
```

---

## 🎯 Key Takeaways

1. ✅ **Django Forms** handle validation, rendering, and cleaning automatically
2. ✅ **ModelForms** tạo forms từ models, giảm code duplication
3. ✅ **Templates** sử dụng DTL với variables, filters, và tags
4. ✅ **Template inheritance** tái sử dụng layout với blocks
5. ✅ **HTTP methods** (GET, POST, PUT, DELETE) cho RESTful APIs
6. ✅ **Status codes** communicate response state (200, 404, 500, etc.)
7. ✅ **Error handling** với try-except, custom error pages, và logging

---

## 📚 Resources

- [Django Forms](https://docs.djangoproject.com/en/stable/topics/forms/)
- [ModelForms](https://docs.djangoproject.com/en/stable/topics/forms/modelforms/)
- [Templates](https://docs.djangoproject.com/en/stable/topics/templates/)
- [Template Language](https://docs.djangoproject.com/en/stable/ref/templates/language/)
- [HTTP Status Codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
