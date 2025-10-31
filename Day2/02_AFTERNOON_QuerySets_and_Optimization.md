# Django QuerySets and Database Optimization - Afternoon Session (4h)

## 📚 Table of Contents
1. [Working with Django Shell](#working-with-django-shell)
2. [QuerySets and Database Queries](#querysets-and-database-queries)
3. [Model Relationships in Practice](#model-relationships-in-practice)
4. [Database Optimization Basics](#database-optimization-basics)

---

## 1. Working with Django Shell

### 1.1 Django Shell là gì?

**Django Shell** là interactive Python console với Django environment được load sẵn.

### 1.2 Starting Django Shell

```bash
# Standard Django shell
python manage.py shell

# Enhanced shell with IPython (nếu đã cài)
python manage.py shell
# hoặc
python manage.py shell -i ipython

# Shell Plus (django-extensions) - auto-import models
python manage.py shell_plus
```

### 1.3 Basic Shell Operations

```python
# Import models
from shop.models import Category, Product, Order, OrderItem

# Import User model
from django.contrib.auth.models import User

# Import utilities
from django.utils import timezone
from decimal import Decimal

# Create object
category = Category.objects.create(name='Electronics', slug='electronics')

# Get object
product = Product.objects.get(id=1)

# Update object
product.price = Decimal('999.99')
product.save()

# Delete object
product.delete()

# Check object
print(product)
print(product.name)
print(product.__dict__)  # Xem tất cả attributes
```

### 1.4 Shell Tips & Tricks

```python
# Reload module khi code thay đổi
import importlib
from shop import models
importlib.reload(models)

# Pretty print QuerySet
from pprint import pprint
products = Product.objects.all()
pprint(products.values())

# Xem SQL query
print(products.query)

# Reset database trong shell (CẨN THẬN!)
Product.objects.all().delete()

# Bulk operations
products = [
    Product(name='Product 1', price=100),
    Product(name='Product 2', price=200),
]
Product.objects.bulk_create(products)

# Exit shell
exit()  # hoặc Ctrl+D
```

### 1.5 Useful Shell Commands

```python
# 1. Count objects
Product.objects.count()

# 2. Check if exists
Product.objects.filter(name='iPhone').exists()

# 3. Get first/last
Product.objects.first()
Product.objects.last()

# 4. Get latest
Product.objects.latest('created_at')

# 5. Get or create
product, created = Product.objects.get_or_create(
    name='iPhone 15',
    defaults={'price': 999, 'stock': 100}
)
print(f"Created: {created}")

# 6. Update or create
product, created = Product.objects.update_or_create(
    name='iPhone 15',
    defaults={'price': 899}  # Update giá nếu đã tồn tại
)

# 7. In bulk update
Product.objects.filter(category__name='Electronics').update(is_active=True)

# 8. Delete in bulk
Product.objects.filter(stock=0).delete()
```

---

## 2. QuerySets and Database Queries

### 2.1 QuerySet là gì?

**QuerySet** là một collection của database queries. QuerySets are **lazy** - chỉ hit database khi bạn thực sự cần data.

```python
# QuerySet được tạo nhưng CHƯA hit database
products = Product.objects.all()  # No query yet

# Database được hit khi iterate
for product in products:  # NOW query executes
    print(product.name)
```

### 2.2 Basic QuerySet Methods

#### **all() - Get all objects**
```python
products = Product.objects.all()
# SQL: SELECT * FROM shop_product;
```

#### **filter() - Get objects matching conditions**
```python
# Single condition
active_products = Product.objects.filter(is_active=True)
# SQL: SELECT * FROM shop_product WHERE is_active = true;

# Multiple conditions (AND)
products = Product.objects.filter(is_active=True, stock__gt=0)
# SQL: SELECT * FROM shop_product WHERE is_active = true AND stock > 0;

# Chaining filters
products = Product.objects.filter(is_active=True).filter(stock__gt=0)
# Same result as above
```

#### **exclude() - Exclude objects**
```python
# Get products NOT in Electronics category
products = Product.objects.exclude(category__name='Electronics')
# SQL: SELECT * FROM shop_product WHERE category_id NOT IN 
#      (SELECT id FROM shop_category WHERE name = 'Electronics');
```

#### **get() - Get single object**
```python
# Get by primary key
product = Product.objects.get(id=1)
product = Product.objects.get(pk=1)  # Same as above

# Get by unique field
product = Product.objects.get(slug='iphone-15-pro')

# ⚠️ Raises DoesNotExist if not found
try:
    product = Product.objects.get(id=999)
except Product.DoesNotExist:
    print("Product not found")

# ⚠️ Raises MultipleObjectsReturned if multiple objects
try:
    product = Product.objects.get(category__name='Electronics')
except Product.MultipleObjectsReturned:
    print("Multiple products found")
```

### 2.3 Field Lookups

Django cung cấp nhiều lookups để query flexible.

#### **Comparison Lookups**
```python
# Greater than
Product.objects.filter(price__gt=100)  # price > 100

# Greater than or equal
Product.objects.filter(price__gte=100)  # price >= 100

# Less than
Product.objects.filter(stock__lt=10)  # stock < 10

# Less than or equal
Product.objects.filter(stock__lte=10)  # stock <= 10

# In list
Product.objects.filter(id__in=[1, 2, 3, 4, 5])

# Range
Product.objects.filter(price__range=(100, 500))  # 100 <= price <= 500
```

#### **String Lookups**
```python
# Exact match (case-sensitive)
Product.objects.filter(name__exact='iPhone 15 Pro')

# Case-insensitive exact
Product.objects.filter(name__iexact='iphone 15 pro')

# Contains
Product.objects.filter(name__contains='iPhone')  # LIKE '%iPhone%'

# Case-insensitive contains
Product.objects.filter(name__icontains='iphone')

# Starts with
Product.objects.filter(name__startswith='iPhone')

# Ends with
Product.objects.filter(name__endswith='Pro')

# Regex
Product.objects.filter(name__regex=r'^iPhone \d+')
Product.objects.filter(name__iregex=r'^iphone \d+')  # Case-insensitive
```

#### **Date/Time Lookups**
```python
from datetime import date, datetime

# Date exact
Product.objects.filter(created_at__date=date(2025, 10, 30))

# Year
Product.objects.filter(created_at__year=2025)

# Month
Product.objects.filter(created_at__month=10)

# Day
Product.objects.filter(created_at__day=30)

# Week day (1=Sunday, 7=Saturday)
Product.objects.filter(created_at__week_day=2)  # Monday

# Date range
Product.objects.filter(created_at__date__range=(
    date(2025, 1, 1),
    date(2025, 12, 31)
))

# Greater than date
Product.objects.filter(created_at__gte=datetime(2025, 10, 1))
```

#### **NULL Lookups**
```python
# Is NULL
Product.objects.filter(description__isnull=True)

# Is NOT NULL
Product.objects.filter(description__isnull=False)
```

### 2.4 Complex Queries with Q Objects

**Q objects** cho phép complex queries với OR, NOT logic.

```python
from django.db.models import Q

# OR condition
Product.objects.filter(Q(price__lt=100) | Q(stock__gt=100))
# SQL: WHERE (price < 100 OR stock > 100)

# AND condition (same as multiple filter)
Product.objects.filter(Q(price__lt=100) & Q(is_active=True))
# SQL: WHERE (price < 100 AND is_active = true)

# NOT condition
Product.objects.filter(~Q(category__name='Electronics'))
# SQL: WHERE NOT (category_name = 'Electronics')

# Complex nested conditions
Product.objects.filter(
    Q(category__name='Electronics') & 
    (Q(price__lt=500) | Q(stock__gt=50))
)
# SQL: WHERE category_name = 'Electronics' AND (price < 500 OR stock > 50)

# Dynamic query building
filters = Q()
if search_term:
    filters |= Q(name__icontains=search_term)
if category:
    filters &= Q(category=category)
products = Product.objects.filter(filters)
```

### 2.5 F Expressions

**F expressions** cho phép reference field values trong queries.

```python
from django.db.models import F

# Compare two fields
Product.objects.filter(discount_price__lt=F('price'))
# SQL: WHERE discount_price < price

# Math operations
Product.objects.filter(stock__gt=F('sold_count') * 2)
# SQL: WHERE stock > sold_count * 2

# Update based on current value
Product.objects.all().update(price=F('price') * 1.1)  # Tăng 10%
# SQL: UPDATE shop_product SET price = price * 1.1

# String concatenation
from django.db.models.functions import Concat
from django.db.models import Value

Product.objects.update(
    full_name=Concat(F('name'), Value(' - '), F('category__name'))
)
```

### 2.6 Ordering

```python
# Ascending order
Product.objects.order_by('price')

# Descending order
Product.objects.order_by('-price')

# Multiple fields
Product.objects.order_by('category', '-price')

# Random order
Product.objects.order_by('?')

# By related field
Product.objects.order_by('category__name')

# Reverse existing order
Product.objects.all().reverse()
```

### 2.7 Limiting Results

```python
# First 5 products
Product.objects.all()[:5]
# SQL: SELECT * FROM shop_product LIMIT 5;

# Products 10-20
Product.objects.all()[10:20]
# SQL: SELECT * FROM shop_product LIMIT 10 OFFSET 10;

# First product
Product.objects.first()

# Last product
Product.objects.last()

# Latest by date
Product.objects.latest('created_at')

# Earliest by date
Product.objects.earliest('created_at')
```

### 2.8 Aggregation

```python
from django.db.models import Count, Sum, Avg, Max, Min

# Count all products
count = Product.objects.count()

# Count by filter
active_count = Product.objects.filter(is_active=True).count()

# Aggregate functions
stats = Product.objects.aggregate(
    total=Count('id'),
    avg_price=Avg('price'),
    max_price=Max('price'),
    min_price=Min('price'),
    total_stock=Sum('stock')
)
# Returns: {'total': 100, 'avg_price': 299.99, ...}

# Group by (annotate)
from django.db.models import Count

categories = Category.objects.annotate(
    product_count=Count('products')
)
for category in categories:
    print(f"{category.name}: {category.product_count} products")
```

### 2.9 Values and Values_list

```python
# Get dictionaries instead of model instances
products = Product.objects.values('id', 'name', 'price')
# [{'id': 1, 'name': 'iPhone', 'price': 999}, ...]

# Get tuples
products = Product.objects.values_list('id', 'name', 'price')
# [(1, 'iPhone', 999), (2, 'MacBook', 1999), ...]

# Get single field as flat list
names = Product.objects.values_list('name', flat=True)
# ['iPhone', 'MacBook', 'iPad', ...]

# Named tuples
products = Product.objects.values_list('id', 'name', named=True)
for product in products:
    print(product.id, product.name)
```

---

## 3. Model Relationships in Practice

### 3.1 Following Relationships (Forward)

#### **ForeignKey (Many-to-One)**
```python
# Get product's category
product = Product.objects.get(id=1)
category = product.category  # Single object
print(category.name)

# Query through relationship
products = Product.objects.filter(category__name='Electronics')
# SQL: JOIN shop_category ON ...

# Multiple levels
products = Product.objects.filter(category__parent__name='Technology')

# Access without hitting database (if already loaded)
product = Product.objects.select_related('category').get(id=1)
print(product.category.name)  # No additional query
```

#### **OneToOneField**
```python
# Get user's profile
user = User.objects.get(username='john')
profile = user.profile  # Single object
print(profile.bio)

# Query through relationship
users = User.objects.filter(profile__bio__icontains='developer')
```

#### **ManyToManyField**
```python
# Get article's tags
article = Article.objects.get(id=1)
tags = article.tags.all()  # QuerySet
for tag in tags:
    print(tag.name)

# Query through relationship
articles = Article.objects.filter(tags__name='Python')

# Count related objects
tag_count = article.tags.count()

# Check if exists
has_python_tag = article.tags.filter(name='Python').exists()
```

### 3.2 Reverse Relationships

#### **ForeignKey Reverse**
```python
# Get category's products
category = Category.objects.get(name='Electronics')
products = category.products.all()  # Using related_name
# OR
products = category.product_set.all()  # Default name

# Filter reverse relationship
active_products = category.products.filter(is_active=True)

# Count
product_count = category.products.count()

# Exists
has_products = category.products.exists()
```

#### **OneToOneField Reverse**
```python
# Get profile's user
profile = Profile.objects.get(id=1)
user = profile.user  # Single object
```

#### **ManyToManyField Reverse**
```python
# Get tag's articles
tag = Tag.objects.get(name='Python')
articles = tag.articles.all()  # Using related_name
# OR
articles = tag.article_set.all()  # Default name
```

### 3.3 Adding/Removing Related Objects

#### **ForeignKey**
```python
# Add (assign)
product.category = category
product.save()

# Remove (set to NULL if allowed)
product.category = None
product.save()
```

#### **ManyToManyField**
```python
article = Article.objects.get(id=1)

# Add single object
tag = Tag.objects.get(name='Python')
article.tags.add(tag)

# Add multiple objects
tags = Tag.objects.filter(name__in=['Python', 'Django'])
article.tags.add(*tags)

# Add by ID
article.tags.add(1, 2, 3)

# Remove
article.tags.remove(tag)

# Clear all
article.tags.clear()

# Set (replace all)
new_tags = Tag.objects.filter(name__in=['Python', 'Django'])
article.tags.set(new_tags)
```

#### **Through Model**
```python
student = Student.objects.get(name='John')
course = Course.objects.get(name='Django 101')

# Create with through model
enrollment = Enrollment.objects.create(
    student=student,
    course=course,
    grade='A+'
)

# Access through relationship
enrollments = student.enrollment_set.all()
for e in enrollments:
    print(f"{e.course.name}: {e.grade}")
```

### 3.4 Prefetching Related Objects

#### **select_related() - For ForeignKey and OneToOne**

```python
# ❌ BAD: N+1 queries problem
products = Product.objects.all()
for product in products:
    print(product.category.name)  # Query for EACH product!
# Queries: 1 (products) + N (categories) = 101 queries for 100 products

# ✅ GOOD: Single JOIN query
products = Product.objects.select_related('category').all()
for product in products:
    print(product.category.name)  # No additional queries!
# Queries: 1 (products JOIN categories)

# Multiple relationships
orders = Order.objects.select_related('user', 'shipping_address').all()

# Nested relationships
products = Product.objects.select_related('category__parent').all()
```

#### **prefetch_related() - For ManyToMany and Reverse ForeignKey**

```python
# ❌ BAD: N+1 queries
articles = Article.objects.all()
for article in articles:
    print(article.tags.all())  # Query for EACH article!

# ✅ GOOD: 2 queries total
articles = Article.objects.prefetch_related('tags').all()
for article in articles:
    print(article.tags.all())  # No additional queries!
# Queries: 1 (articles) + 1 (all tags)

# Reverse ForeignKey
categories = Category.objects.prefetch_related('products').all()
for category in categories:
    for product in category.products.all():  # No additional queries!
        print(product.name)
```

#### **Prefetch() for Advanced Prefetching**

```python
from django.db.models import Prefetch

# Prefetch with filter
categories = Category.objects.prefetch_related(
    Prefetch(
        'products',
        queryset=Product.objects.filter(is_active=True),
        to_attr='active_products'  # Custom attribute name
    )
).all()

for category in categories:
    print(category.active_products)  # Filtered products

# Multiple prefetches
articles = Article.objects.prefetch_related(
    Prefetch('tags', queryset=Tag.objects.order_by('name')),
    Prefetch('comments', queryset=Comment.objects.filter(is_approved=True))
).all()
```

---

## 4. Database Optimization Basics

### 4.1 Query Optimization Principles

#### **1. Minimize Database Hits**

```python
# ❌ BAD: Multiple queries
product = Product.objects.get(id=1)
category = product.category
parent = category.parent

# ✅ GOOD: Single query with joins
product = Product.objects.select_related('category__parent').get(id=1)
```

#### **2. Use only() and defer()**

```python
# only(): Load only specified fields
products = Product.objects.only('id', 'name', 'price')
# Deferred fields will trigger query when accessed

# defer(): Load all fields EXCEPT specified
products = Product.objects.defer('description', 'image')
# Useful when you have large text/binary fields

# ⚠️ Accessing deferred field hits database
product = products.first()
print(product.description)  # Additional query!
```

#### **3. Bulk Operations**

```python
# ❌ BAD: Multiple INSERT queries
for i in range(1000):
    Product.objects.create(name=f'Product {i}', price=100)
# 1000 queries!

# ✅ GOOD: Single INSERT
products = [Product(name=f'Product {i}', price=100) for i in range(1000)]
Product.objects.bulk_create(products)
# 1 query!

# Bulk update
products = Product.objects.filter(category__name='Electronics')
products.update(is_featured=True)
# 1 query instead of multiple saves

# ❌ BAD: Update in loop
for product in products:
    product.is_featured = True
    product.save()  # N queries!
```

#### **4. Use count() instead of len()**

```python
# ❌ BAD: Loads all objects into memory
products = Product.objects.all()
count = len(products)  # Loads ALL products!

# ✅ GOOD: Database count
count = Product.objects.count()  # SELECT COUNT(*) query
```

#### **5. Use exists() instead of count()**

```python
# ❌ BAD: Count all objects
if Product.objects.filter(stock=0).count() > 0:
    print("Out of stock products exist")

# ✅ GOOD: Stop at first match
if Product.objects.filter(stock=0).exists():
    print("Out of stock products exist")
```

### 4.2 Database Indexes

Indexes tăng tốc queries nhưng làm chậm writes.

```python
class Product(models.Model):
    name = models.CharField(max_length=200)
    sku = models.CharField(max_length=50, db_index=True)  # Single field index
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        indexes = [
            # Single field index
            models.Index(fields=['name']),
            
            # Compound index (multiple fields)
            models.Index(fields=['category', 'is_active']),
            
            # Descending index
            models.Index(fields=['-created_at']),
            
            # Named index
            models.Index(fields=['sku'], name='product_sku_idx'),
        ]

# When to use indexes:
# ✅ Fields used in WHERE clauses
# ✅ Fields used in ORDER BY
# ✅ Foreign keys (automatic in Django)
# ✅ Fields used in JOIN conditions
# ❌ Small tables
# ❌ Fields with low cardinality (few unique values)
```

### 4.3 Query Debugging

#### **Using django-debug-toolbar**

```python
# Install
pip install django-debug-toolbar

# settings.py
INSTALLED_APPS = [
    # ...
    'debug_toolbar',
]

MIDDLEWARE = [
    'debug_toolbar.middleware.DebugToolbarMiddleware',
    # ...
]

INTERNAL_IPS = ['127.0.0.1']
```

#### **Logging Queries**

```python
# settings.py
LOGGING = {
    'version': 1,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'loggers': {
        'django.db.backends': {
            'handlers': ['console'],
            'level': 'DEBUG',
        },
    },
}
```

#### **Manual Query Inspection**

```python
from django.db import connection

# View queries executed
products = Product.objects.filter(is_active=True)
print(products.query)  # View SQL

# View all queries in current request
print(connection.queries)

# Count queries
from django.test.utils import override_settings
from django.db import reset_queries

reset_queries()
# ... your code ...
print(len(connection.queries))  # Number of queries executed
```

### 4.4 Common Performance Issues

#### **N+1 Query Problem**

```python
# ❌ PROBLEM: 1 query for orders + N queries for users
orders = Order.objects.all()
for order in orders:
    print(order.user.username)  # Query for each order!

# ✅ SOLUTION: Use select_related
orders = Order.objects.select_related('user').all()
for order in orders:
    print(order.user.username)  # No additional queries
```

#### **Fetching Too Much Data**

```python
# ❌ PROBLEM: Load all fields and all rows
products = Product.objects.all()
names = [p.name for p in products]

# ✅ SOLUTION: Use values_list
names = Product.objects.values_list('name', flat=True)
```

#### **Unnecessary Ordering**

```python
# ❌ PROBLEM: Meta.ordering always applies
class Product(models.Model):
    class Meta:
        ordering = ['-created_at']  # Always sorts!

# ✅ SOLUTION: Clear ordering when not needed
products = Product.objects.order_by()  # Remove default ordering
count = products.count()  # Faster count
```

### 4.5 Caching Strategies

#### **QuerySet Caching**

```python
# ❌ BAD: Multiple evaluations
products = Product.objects.all()
print(products.count())  # Query 1
for p in products:       # Query 2
    print(p.name)

# ✅ GOOD: Single evaluation
products = list(Product.objects.all())  # Query 1
print(len(products))     # No query
for p in products:       # No query
    print(p.name)
```

#### **Django Cache Framework**

```python
from django.core.cache import cache

# Get featured products (expensive query)
def get_featured_products():
    products = cache.get('featured_products')
    if products is None:
        products = list(Product.objects.filter(
            is_featured=True
        ).select_related('category')[:10])
        cache.set('featured_products', products, 60*15)  # 15 minutes
    return products

# Invalidate cache when product updated
def save(self, *args, **kwargs):
    super().save(*args, **kwargs)
    cache.delete('featured_products')
```

### 4.6 Raw SQL (When Necessary)

```python
# For very complex queries, raw SQL might be better
products = Product.objects.raw('''
    SELECT p.*, COUNT(oi.id) as order_count
    FROM shop_product p
    LEFT JOIN shop_orderitem oi ON p.id = oi.product_id
    GROUP BY p.id
    HAVING COUNT(oi.id) > 10
    ORDER BY order_count DESC
''')

for product in products:
    print(f"{product.name}: {product.order_count} orders")

# Or use extra()
products = Product.objects.extra(
    select={'order_count': 'SELECT COUNT(*) FROM shop_orderitem WHERE product_id = shop_product.id'},
).filter(order_count__gt=10)
```

---

## 📝 Practice Exercises

### Exercise 1: Query Practice
```python
# TODO: Write queries for:
# 1. Get products priced between $100-$500
# 2. Get categories with more than 10 products
# 3. Get orders from last 30 days with total > $1000
```

### Exercise 2: Optimization
```python
# TODO: Optimize this code
orders = Order.objects.all()
for order in orders:
    print(f"Order {order.id}:")
    print(f"  User: {order.user.username}")
    for item in order.items.all():
        print(f"  - {item.product.name}: ${item.price}")
```

### Exercise 3: Complex Query
```python
# TODO: Find products that:
# - Are active
# - Have stock > 0
# - Belong to categories with parent 'Electronics'
# - Have been ordered at least 5 times
# - Average rating > 4.0
```

---

## 🎯 Key Takeaways

1. ✅ **Django Shell** để test queries interactively
2. ✅ **QuerySets are lazy** - chỉ execute khi cần
3. ✅ **Field lookups** (__gt, __contains, etc.) cho flexible queries
4. ✅ **Q objects** cho complex logic (OR, NOT)
5. ✅ **select_related** cho ForeignKey, **prefetch_related** cho M2M
6. ✅ **Avoid N+1 queries** - luôn prefetch relationships
7. ✅ **Use indexes** cho frequently queried fields
8. ✅ **Bulk operations** thay vì loops
9. ✅ **Monitor queries** với debug toolbar

---

## 📚 Resources

- [QuerySet API Reference](https://docs.djangoproject.com/en/stable/ref/models/querysets/)
- [Database Optimization](https://docs.djangoproject.com/en/stable/topics/db/optimization/)
- [django-debug-toolbar](https://django-debug-toolbar.readthedocs.io/)
