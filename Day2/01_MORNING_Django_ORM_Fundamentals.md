# Django ORM Fundamentals - Morning Session (4h)

## 📚 Table of Contents
1. [Django ORM Fundamentals](#django-orm-fundamentals)
2. [Model Definition and Relationships](#model-definition-and-relationships)
3. [Database Migrations](#database-migrations)
4. [Model Methods and Properties](#model-methods-and-properties)

---

## 1. Django ORM Fundamentals

### 1.1 What is ORM?

**ORM (Object-Relational Mapping)** là một kỹ thuật lập trình cho phép bạn tương tác với database sử dụng object-oriented code thay vì viết SQL thuần.

**Ưu điểm:**
- ✅ Code dễ đọc, dễ maintain
- ✅ Database-agnostic (có thể đổi database dễ dàng)
- ✅ Tránh SQL injection
- ✅ Tích hợp tốt với Python
- ✅ Validation tự động

**So sánh SQL vs Django ORM:**

```python
# SQL thuần
cursor.execute("SELECT * FROM products WHERE price > 100 AND is_active = true")
products = cursor.fetchall()

# Django ORM
products = Product.objects.filter(price__gt=100, is_active=True)
```

### 1.2 Django Model Architecture

```
┌─────────────────────────────────────┐
│         Python Model Class          │
│  (models.py - Your code)            │
└──────────────┬──────────────────────┘
               │
               ↓
┌─────────────────────────────────────┐
│         Django ORM Layer            │
│  (Translation & Query Building)     │
└──────────────┬──────────────────────┘
               │
               ↓
┌─────────────────────────────────────┐
│      Database Backend               │
│  (PostgreSQL, MySQL, SQLite, etc.)  │
└─────────────────────────────────────┘
```

### 1.3 Model là gì?

Model là một Python class đại diện cho một table trong database. Mỗi attribute của class là một column của table.

```python
from django.db import models

class Product(models.Model):
    # Mỗi field = một column trong database
    name = models.CharField(max_length=200)        # VARCHAR(200)
    price = models.DecimalField(max_digits=10, decimal_places=2)  # DECIMAL(10,2)
    stock = models.IntegerField(default=0)         # INTEGER
    created_at = models.DateTimeField(auto_now_add=True)  # TIMESTAMP
```

Tương đương với SQL:
```sql
CREATE TABLE product (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    stock INTEGER DEFAULT 0,
    created_at TIMESTAMP NOT NULL
);
```

---

## 2. Model Definition and Relationships

### 2.1 Common Field Types

#### **String Fields**
```python
# CharField - Chuỗi ngắn (có max_length)
name = models.CharField(max_length=200)

# TextField - Chuỗi dài (không giới hạn)
description = models.TextField()

# EmailField - Validation email tự động
email = models.EmailField()

# URLField - Validation URL
website = models.URLField()

# SlugField - URL-friendly string
slug = models.SlugField(unique=True)
```

#### **Numeric Fields**
```python
# IntegerField - Số nguyên
stock = models.IntegerField()

# DecimalField - Số thập phân chính xác (dùng cho tiền)
price = models.DecimalField(max_digits=10, decimal_places=2)

# FloatField - Số thập phân (ít chính xác hơn)
rating = models.FloatField()

# PositiveIntegerField - Số nguyên dương
quantity = models.PositiveIntegerField()
```

#### **Date/Time Fields**
```python
# DateField - Chỉ ngày
birth_date = models.DateField()

# DateTimeField - Ngày và giờ
created_at = models.DateTimeField(auto_now_add=True)  # Set 1 lần khi tạo
updated_at = models.DateTimeField(auto_now=True)       # Update mỗi lần save

# TimeField - Chỉ giờ
opening_time = models.TimeField()
```

#### **Boolean Fields**
```python
# BooleanField - True/False
is_active = models.BooleanField(default=True)

# NullBooleanField - True/False/None (deprecated, dùng null=True)
is_featured = models.BooleanField(null=True, blank=True)
```

#### **File Fields**
```python
# FileField - File upload
document = models.FileField(upload_to='documents/')

# ImageField - Image upload (có validation)
image = models.ImageField(upload_to='products/%Y/%m/%d/')
```

### 2.2 Field Options (Parameters)

```python
class Product(models.Model):
    # null=True: Cho phép NULL trong database
    # blank=True: Cho phép empty trong form validation
    description = models.TextField(null=True, blank=True)
    
    # default: Giá trị mặc định
    stock = models.IntegerField(default=0)
    
    # unique: Giá trị phải unique trong table
    sku = models.CharField(max_length=50, unique=True)
    
    # choices: Giới hạn giá trị
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('archived', 'Archived'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    
    # db_index: Tạo index để query nhanh hơn
    sku = models.CharField(max_length=50, db_index=True)
    
    # verbose_name: Tên hiển thị (Django admin)
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Giá bán")
    
    # help_text: Hướng dẫn cho user
    stock = models.IntegerField(help_text="Số lượng tồn kho")
```

### 2.3 Model Relationships

#### **ForeignKey (Many-to-One)**

Nhiều records của Model A liên kết với 1 record của Model B.

```python
class Category(models.Model):
    name = models.CharField(max_length=100)

class Product(models.Model):
    name = models.CharField(max_length=200)
    category = models.ForeignKey(
        Category, 
        on_delete=models.CASCADE,  # Xóa Category → xóa tất cả Products
        related_name='products'     # Truy cập ngược: category.products.all()
    )
```

**Relationship:**
```
Category (1) ←─── (Many) Product
Electronics      ← iPhone 15
Electronics      ← MacBook Pro
Clothing         ← T-Shirt
```

**on_delete options:**
```python
# CASCADE: Xóa parent → xóa luôn children
category = models.ForeignKey(Category, on_delete=models.CASCADE)

# PROTECT: Không cho xóa parent nếu còn children
category = models.ForeignKey(Category, on_delete=models.PROTECT)

# SET_NULL: Xóa parent → set children = NULL
category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)

# SET_DEFAULT: Xóa parent → set children = default value
category = models.ForeignKey(Category, on_delete=models.SET_DEFAULT, default=1)

# DO_NOTHING: Không làm gì (có thể gây lỗi database)
category = models.ForeignKey(Category, on_delete=models.DO_NOTHING)
```

#### **OneToOneField (One-to-One)**

1 record của Model A chỉ liên kết với 1 record của Model B.

```python
class User(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField()

class Profile(models.Model):
    user = models.OneToOneField(
        User, 
        on_delete=models.CASCADE,
        related_name='profile'
    )
    bio = models.TextField()
    avatar = models.ImageField(upload_to='avatars/')
    phone = models.CharField(max_length=20)
```

**Relationship:**
```
User (1) ←→ (1) Profile
john         ← John's Profile
jane         ← Jane's Profile
```

**Usage:**
```python
# Forward access
user = User.objects.get(username='john')
bio = user.profile.bio

# Reverse access
profile = Profile.objects.get(id=1)
username = profile.user.username
```

#### **ManyToManyField (Many-to-Many)**

Nhiều records của Model A có thể liên kết với nhiều records của Model B.

```python
class Tag(models.Model):
    name = models.CharField(max_length=50)

class Article(models.Model):
    title = models.CharField(max_length=200)
    tags = models.ManyToManyField(
        Tag,
        related_name='articles',
        blank=True  # Cho phép không có tag
    )
```

**Relationship:**
```
Article         ←→    Tag
Django Tutorial  ←→   Python, Django, Web Dev
Flask Guide      ←→   Python, Flask
React Intro      ←→   JavaScript, React, Web Dev
```

**Django tự động tạo junction table:**
```sql
CREATE TABLE article_tags (
    id SERIAL PRIMARY KEY,
    article_id INTEGER REFERENCES article(id),
    tag_id INTEGER REFERENCES tag(id),
    UNIQUE(article_id, tag_id)
);
```

#### **ManyToMany with Through Model (Custom Junction Table)**

Khi cần thêm thông tin vào relationship:

```python
class Student(models.Model):
    name = models.CharField(max_length=100)

class Course(models.Model):
    name = models.CharField(max_length=200)
    students = models.ManyToManyField(Student, through='Enrollment')

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrolled_date = models.DateField(auto_now_add=True)
    grade = models.CharField(max_length=2)  # A+, A, B+, etc.
    
    class Meta:
        unique_together = ['student', 'course']
```

---

## 3. Database Migrations

### 3.1 Migrations là gì?

**Migrations** là cách Django theo dõi và apply các thay đổi của models vào database schema.

**Migration file** là Python file chứa các operations (tạo table, thêm column, v.v.)

### 3.2 Migration Workflow

```
┌──────────────────┐
│  Change Model    │  1. Sửa models.py
│   (models.py)    │
└────────┬─────────┘
         │
         ↓
┌──────────────────┐
│  makemigrations  │  2. Tạo migration file
│                  │     python manage.py makemigrations
└────────┬─────────┘
         │
         ↓
┌──────────────────┐
│ Migration File   │  3. File trong migrations/ folder
│  (0001_*.py)     │     chứa các operations
└────────┬─────────┘
         │
         ↓
┌──────────────────┐
│     migrate      │  4. Apply vào database
│                  │     python manage.py migrate
└────────┬─────────┘
         │
         ↓
┌──────────────────┐
│    Database      │  5. Schema được update
└──────────────────┘
```

### 3.3 Common Migration Commands

```bash
# Tạo migration files từ model changes
python manage.py makemigrations

# Tạo migration cho specific app
python manage.py makemigrations shop

# Xem SQL sẽ được execute (không apply)
python manage.py sqlmigrate shop 0001

# Apply migrations vào database
python manage.py migrate

# Apply migrations cho specific app
python manage.py migrate shop

# Xem danh sách migrations
python manage.py showmigrations

# Rollback về migration trước đó
python manage.py migrate shop 0001

# Tạo empty migration (để custom operations)
python manage.py makemigrations --empty shop
```

### 3.4 Migration File Structure

```python
# Generated migration file: 0001_initial.py
from django.db import migrations, models

class Migration(migrations.Migration):
    # Dependencies: migrations phải chạy trước
    dependencies = [
        ('auth', '0012_alter_user_first_name_max_length'),
    ]
    
    # Operations: danh sách các thay đổi
    operations = [
        migrations.CreateModel(
            name='Category',
            fields=[
                ('id', models.BigAutoField(primary_key=True)),
                ('name', models.CharField(max_length=100)),
                ('slug', models.SlugField(unique=True)),
            ],
        ),
        migrations.CreateModel(
            name='Product',
            fields=[
                ('id', models.BigAutoField(primary_key=True)),
                ('name', models.CharField(max_length=200)),
                ('price', models.DecimalField(max_digits=10, decimal_places=2)),
                ('category', models.ForeignKey(
                    on_delete=models.CASCADE,
                    to='shop.category'
                )),
            ],
        ),
    ]
```

### 3.5 Common Migration Operations

```python
# Thêm field mới
migrations.AddField(
    model_name='product',
    name='discount',
    field=models.DecimalField(max_digits=5, decimal_places=2, default=0),
)

# Xóa field
migrations.RemoveField(
    model_name='product',
    name='old_field',
)

# Đổi tên field
migrations.RenameField(
    model_name='product',
    old_name='desc',
    new_name='description',
)

# Thay đổi field type/options
migrations.AlterField(
    model_name='product',
    name='price',
    field=models.DecimalField(max_digits=12, decimal_places=2),
)

# Xóa model (table)
migrations.DeleteModel(
    name='OldProduct',
)

# Đổi tên model
migrations.RenameModel(
    old_name='OldProduct',
    new_name='Product',
)
```

### 3.6 Data Migrations

Khi cần migrate data (không chỉ schema):

```python
# Custom data migration
def populate_categories(apps, schema_editor):
    Category = apps.get_model('shop', 'Category')
    Category.objects.bulk_create([
        Category(name='Electronics', slug='electronics'),
        Category(name='Clothing', slug='clothing'),
        Category(name='Books', slug='books'),
    ])

def reverse_populate(apps, schema_editor):
    Category = apps.get_model('shop', 'Category')
    Category.objects.filter(slug__in=['electronics', 'clothing', 'books']).delete()

class Migration(migrations.Migration):
    dependencies = [
        ('shop', '0001_initial'),
    ]
    
    operations = [
        migrations.RunPython(populate_categories, reverse_populate),
    ]
```

### 3.7 Migration Best Practices

```python
# ✅ DO: Always provide defaults for new fields
new_field = models.CharField(max_length=100, default='')

# ❌ DON'T: Add non-nullable field without default
new_field = models.CharField(max_length=100)  # Sẽ bị lỗi nếu có data

# ✅ DO: Make field nullable first, then remove null later
# Migration 1:
field = models.CharField(max_length=100, null=True)
# Migration 2 (sau khi populate data):
field = models.CharField(max_length=100, default='')

# ✅ DO: Use RunPython for complex data transformations
migrations.RunPython(forward_func, reverse_func)

# ❌ DON'T: Edit old migrations (nếu đã apply)
# Tạo migration mới thay vì sửa migration cũ

# ✅ DO: Squash migrations khi có quá nhiều
python manage.py squashmigrations shop 0001 0010
```

---

## 4. Model Methods and Properties

### 4.1 Model Methods

#### **__str__() Method**

Định nghĩa cách object được hiển thị dưới dạng string.

```python
class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    
    def __str__(self):
        return self.name  # "iPhone 15 Pro" thay vì "Product object (1)"
```

#### **get_absolute_url() Method**

Trả về canonical URL cho object.

```python
from django.urls import reverse

class Product(models.Model):
    slug = models.SlugField(unique=True)
    
    def get_absolute_url(self):
        return reverse('product-detail', kwargs={'slug': self.slug})
        # Returns: /products/iphone-15-pro/
```

#### **Custom Instance Methods**

```python
class Order(models.Model):
    items = models.ManyToManyField('OrderItem')
    discount = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    
    def calculate_total(self):
        """Tính tổng tiền đơn hàng"""
        subtotal = sum(item.get_total() for item in self.items.all())
        return subtotal - (subtotal * self.discount / 100)
    
    def apply_discount(self, percentage):
        """Apply discount và save"""
        self.discount = percentage
        self.save()
        return self.calculate_total()
    
    def is_expensive(self):
        """Check if order > $1000"""
        return self.calculate_total() > 1000
```

#### **save() Method Override**

Customize behavior khi save object.

```python
from django.utils.text import slugify

class Product(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    
    def save(self, *args, **kwargs):
        # Auto-generate slug từ name nếu chưa có
        if not self.slug:
            self.slug = slugify(self.name)
        
        # Call parent save()
        super().save(*args, **kwargs)
```

**Advanced save() với validation:**

```python
class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_price = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    
    def save(self, *args, **kwargs):
        # Validation
        if self.discount_price and self.discount_price >= self.price:
            raise ValueError("Discount price must be less than regular price")
        
        # Auto-calculate
        if self.discount_price:
            self.discount_percentage = ((self.price - self.discount_price) / self.price) * 100
        
        super().save(*args, **kwargs)
```

#### **delete() Method Override**

```python
class Product(models.Model):
    name = models.CharField(max_length=200)
    is_deleted = models.BooleanField(default=False)
    
    def delete(self, *args, **kwargs):
        # Soft delete thay vì xóa thật
        self.is_deleted = True
        self.save()
        
    def hard_delete(self):
        # Force delete khỏi database
        super().delete()
```

### 4.2 Properties (@property)

Properties là computed fields - không lưu trong database nhưng có thể access như attribute.

```python
class Product(models.Model):
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    
    @property
    def is_in_stock(self):
        """Check if product có trong stock"""
        return self.stock > 0
    
    @property
    def price_with_tax(self):
        """Tính giá + VAT 10%"""
        return self.price * 1.1
    
    @property
    def stock_status(self):
        """Human-readable stock status"""
        if self.stock == 0:
            return "Out of Stock"
        elif self.stock < 10:
            return "Low Stock"
        else:
            return "In Stock"

# Usage:
product = Product.objects.get(id=1)
print(product.is_in_stock)      # True/False (không cần ())
print(product.price_with_tax)   # 109.99
print(product.stock_status)     # "In Stock"
```

### 4.3 Class Methods (@classmethod)

Methods hoạt động trên class level, không phải instance.

```python
class Product(models.Model):
    name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    
    @classmethod
    def get_active_products(cls):
        """Get all active products"""
        return cls.objects.filter(is_active=True)
    
    @classmethod
    def get_by_category(cls, category_name):
        """Get products by category name"""
        return cls.objects.filter(category__name=category_name)
    
    @classmethod
    def create_product(cls, name, price, category):
        """Factory method to create product"""
        return cls.objects.create(
            name=name,
            price=price,
            category=category
        )

# Usage:
products = Product.get_active_products()
electronics = Product.get_by_category('Electronics')
new_product = Product.create_product('iPhone 16', 999.99, category)
```

### 4.4 Static Methods (@staticmethod)

Methods không cần access class hay instance.

```python
class Product(models.Model):
    @staticmethod
    def calculate_discount(price, percentage):
        """Calculate discount amount"""
        return price * (percentage / 100)
    
    @staticmethod
    def format_price(price):
        """Format price as currency"""
        return f"${price:,.2f}"
    
    @staticmethod
    def validate_sku(sku):
        """Validate SKU format"""
        import re
        pattern = r'^[A-Z]{3}-\d{6}$'  # ABC-123456
        return bool(re.match(pattern, sku))

# Usage (không cần instance):
discount = Product.calculate_discount(100, 10)  # 10.0
formatted = Product.format_price(1234.56)       # "$1,234.56"
valid = Product.validate_sku('ABC-123456')      # True
```

### 4.5 Meta Class Options

```python
class Product(models.Model):
    name = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        # Tên table trong database
        db_table = 'products'
        
        # Ordering mặc định
        ordering = ['-created_at']  # Mới nhất lên đầu
        
        # Verbose names (Django admin)
        verbose_name = 'Sản phẩm'
        verbose_name_plural = 'Sản phẩm'
        
        # Indexes để query nhanh hơn
        indexes = [
            models.Index(fields=['name']),
            models.Index(fields=['created_at']),
        ]
        
        # Unique together constraint
        unique_together = [['name', 'category']]
        
        # Permissions
        permissions = [
            ('can_publish', 'Can publish product'),
            ('can_feature', 'Can feature product'),
        ]
        
        # Abstract model (không tạo table)
        abstract = False
```

### 4.6 Model Managers

Custom managers để tạo reusable querysets.

```python
class ActiveManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_active=True)

class Product(models.Model):
    name = models.CharField(max_length=200)
    is_active = models.BooleanField(default=True)
    
    objects = models.Manager()      # Default manager
    active = ActiveManager()        # Custom manager

# Usage:
Product.objects.all()   # All products
Product.active.all()    # Only active products
```

---

## 📝 Practice Exercises

### Exercise 1: Create Blog Models
```python
# TODO: Create Category, Post, Comment models with proper relationships
```

### Exercise 2: Add Custom Methods
```python
# TODO: Add methods to calculate reading time, get comment count
```

### Exercise 3: Create Migrations
```python
# TODO: Practice creating and applying migrations
```

---

## 🎯 Key Takeaways

1. ✅ **ORM** giúp tương tác database bằng Python code
2. ✅ **Models** định nghĩa structure của data
3. ✅ **Relationships** (ForeignKey, OneToOne, ManyToMany) connect models
4. ✅ **Migrations** track và apply schema changes
5. ✅ **Methods & Properties** thêm business logic vào models
6. ✅ **Meta class** configure model behavior

---

## 📚 Resources

- [Django Models Documentation](https://docs.djangoproject.com/en/stable/topics/db/models/)
- [Model Field Reference](https://docs.djangoproject.com/en/stable/ref/models/fields/)
- [Migrations Documentation](https://docs.djangoproject.com/en/stable/topics/migrations/)
