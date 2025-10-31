# Ngày 5 - Buổi Sáng (4 giờ)
## Django Admin, Authentication & Permissions

---

## Mục Lục
1. [Tùy Chỉnh Django Admin](#1-tùy-chỉnh-django-admin)
2. [Hệ Thống Xác Thực Người Dùng](#2-hệ-thống-xác-thực-người-dùng)
3. [Phân Quyền và Nhóm Người Dùng](#3-phân-quyền-và-nhóm-người-dùng)
4. [Custom User Models](#4-custom-user-models)

---

## 1. Tùy Chỉnh Django Admin

### 1.1 Giới Thiệu Django Admin

Django admin là một giao diện quản trị mạnh mẽ được tích hợp sẵn để quản lý dữ liệu ứng dụng. Nó tự động tạo các trang quản trị cho models của bạn.

**Tính Năng Chính:**
- Tự động tạo CRUD operations (Tạo, Đọc, Cập nhật, Xóa)
- Xác thực tích hợp sẵn
- Giao diện có thể tùy chỉnh
- Tìm kiếm và lọc dữ liệu
- Actions để xử lý hàng loạt

### 1.2 Đăng Ký Model Cơ Bản

**Cách đơn giản:**

```python path=/app/myapp/admin.py start=1
from django.contrib import admin
from .models import Product, Category

# Đăng ký đơn giản
admin.site.register(Product)
admin.site.register(Category)
```

### 1.3 Tùy Chỉnh ModelAdmin

**Đăng ký nâng cao với ModelAdmin:**

```python path=/app/myapp/admin.py start=1
from django.contrib import admin
from .models import Product, Category

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # Các trường hiển thị trong danh sách
    list_display = ('name', 'category', 'price', 'stock', 'is_active', 'created_at')
    
    # Các trường có thể click để xem chi tiết
    list_display_links = ('name',)
    
    # Các trường để lọc ở sidebar bên phải
    list_filter = ('category', 'is_active', 'created_at')
    
    # Các trường có thể tìm kiếm
    search_fields = ('name', 'description')
    
    # Trường foreign key với widget đặc biệt
    raw_id_fields = ('category',)
    
    # Tự động tạo slug từ name
    prepopulated_fields = {'slug': ('name',)}
    
    # Điều hướng theo ngày tháng
    date_hierarchy = 'created_at'
    
    # Sắp xếp mặc định
    ordering = ('-created_at',)
    
    # Số items mỗi trang
    list_per_page = 25
    
    # Các trường có thể chỉnh sửa ngay trong list view
    list_editable = ('price', 'stock', 'is_active')
    
    # Các trường chỉ đọc
    readonly_fields = ('created_at', 'updated_at')
    
    # Nhóm các trường trong trang chi tiết
    fieldsets = (
        ('Thông Tin Cơ Bản', {
            'fields': ('name', 'slug', 'category')
        }),
        ('Chi Tiết', {
            'fields': ('description', 'price', 'stock', 'image')
        }),
        ('Trạng Thái', {
            'fields': ('is_active', 'is_featured')
        }),
        ('Thời Gian', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)  # Section có thể thu gọn
        }),
    )
```

### 1.4 Custom Admin Actions

**Actions xử lý hàng loạt:**

```python path=/app/myapp/admin.py start=40
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'is_active')
    actions = ['kich_hoat', 'vo_hieu_hoa', 'ap_dung_giam_gia']
    
    @admin.action(description='Kích hoạt các sản phẩm đã chọn')
    def kich_hoat(self, request, queryset):
        updated = queryset.update(is_active=True)
        self.message_user(request, f'Đã kích hoạt {updated} sản phẩm.')
    
    @admin.action(description='Vô hiệu hóa các sản phẩm đã chọn')
    def vo_hieu_hoa(self, request, queryset):
        updated = queryset.update(is_active=False)
        self.message_user(request, f'Đã vô hiệu hóa {updated} sản phẩm.')
    
    @admin.action(description='Áp dụng giảm giá 10%')
    def ap_dung_giam_gia(self, request, queryset):
        from decimal import Decimal
        for product in queryset:
            product.price = product.price * Decimal('0.9')
            product.save()
        self.message_user(request, f'Đã giảm giá {queryset.count()} sản phẩm.')
```

### 1.5 Inline Models

**Hiển thị models liên quan trong cùng trang:**

```python path=/app/myapp/admin.py start=70
from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):  # hoặc admin.StackedInline
    model = OrderItem
    extra = 1  # Số form trống hiển thị
    fields = ('product', 'quantity', 'price')
    readonly_fields = ('price',)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status', 'total', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('user__username', 'user__email')
    inlines = [OrderItemInline]
    
    fieldsets = (
        ('Thông Tin Đơn Hàng', {
            'fields': ('user', 'status')
        }),
        ('Chi Tiết Thanh Toán', {
            'fields': ('total', 'payment_method', 'paid')
        }),
        ('Vận Chuyển', {
            'fields': ('shipping_address', 'tracking_number')
        }),
    )
```

### 1.6 Tùy Chỉnh Admin Site

**Đổi tên và branding admin:**

```python path=/app/myproject/admin.py start=1
from django.contrib import admin

# Tùy chỉnh tiêu đề admin
admin.site.site_header = "Quản Trị Cửa Hàng"
admin.site.site_title = "Admin Portal"
admin.site.index_title = "Chào Mừng Đến Trang Quản Trị"
```

### 1.7 Custom Form và Widget

```python path=/app/myapp/admin.py start=100
from django import forms
from django.contrib import admin
from .models import Product

class ProductAdminForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = '__all__'
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4, 'cols': 80}),
            'price': forms.NumberInput(attrs={'min': 0, 'step': 0.01}),
        }
    
    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price and price < 0:
            raise forms.ValidationError('Giá không được âm')
        return price

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    form = ProductAdminForm
    list_display = ('name', 'price', 'stock')
```

---

## 2. Hệ Thống Xác Thực Người Dùng

### 2.1 Authentication Có Sẵn Của Django

Django cung cấp hệ thống xác thực hoàn chỉnh ngay từ đầu.

**Các Thành Phần Chính:**
- User model
- Authentication backends
- Mã hóa mật khẩu
- Quản lý session
- Hệ thống phân quyền

### 2.2 Login và Logout Views

**Sử dụng Views có sẵn:**

```python path=/app/myapp/urls.py start=1
from django.urls import path
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
]
```

**Template Đăng Nhập:**

```html path=/app/templates/accounts/login.html start=1
{% extends 'base.html' %}

{% block content %}
<div class="login-container">
    <h2>Đăng Nhập</h2>
    
    <form method="post">
        {% csrf_token %}
        
        {% if form.errors %}
            <div class="alert alert-error">
                Tên đăng nhập hoặc mật khẩu không đúng.
            </div>
        {% endif %}
        
        <div class="form-group">
            <label for="id_username">Tên đăng nhập:</label>
            {{ form.username }}
        </div>
        
        <div class="form-group">
            <label for="id_password">Mật khẩu:</label>
            {{ form.password }}
        </div>
        
        <button type="submit" class="btn btn-primary">Đăng Nhập</button>
        <input type="hidden" name="next" value="{{ next }}">
    </form>
    
    <p>Chưa có tài khoản? <a href="{% url 'register' %}">Đăng ký tại đây</a></p>
</div>
{% endblock %}
```

### 2.3 Đăng Ký Người Dùng

**View Đăng Ký:**

```python path=/app/accounts/views.py start=1
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Tự động đăng nhập sau khi đăng ký
            messages.success(request, 'Đăng ký thành công!')
            return redirect('home')
    else:
        form = UserCreationForm()
    
    return render(request, 'accounts/register.html', {'form': form})
```

**Form Đăng Ký Tùy Chỉnh:**

```python path=/app/accounts/forms.py start=1
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True, label='Email')
    first_name = forms.CharField(max_length=30, label='Tên')
    last_name = forms.CharField(max_length=30, label='Họ')
    
    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'password1', 'password2')
        labels = {
            'username': 'Tên đăng nhập',
            'password1': 'Mật khẩu',
            'password2': 'Xác nhận mật khẩu',
        }
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        if commit:
            user.save()
        return user
```

### 2.4 Đặt Lại Mật Khẩu

**URLs cho Password Reset:**

```python path=/app/myapp/urls.py start=20
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Quy trình đặt lại mật khẩu
    path('password-reset/', 
         auth_views.PasswordResetView.as_view(template_name='accounts/password_reset.html'),
         name='password_reset'),
    
    path('password-reset/done/', 
         auth_views.PasswordResetDoneView.as_view(template_name='accounts/password_reset_done.html'),
         name='password_reset_done'),
    
    path('password-reset-confirm/<uidb64>/<token>/', 
         auth_views.PasswordResetConfirmView.as_view(template_name='accounts/password_reset_confirm.html'),
         name='password_reset_confirm'),
    
    path('password-reset-complete/', 
         auth_views.PasswordResetCompleteView.as_view(template_name='accounts/password_reset_complete.html'),
         name='password_reset_complete'),
]
```

### 2.5 Bảo Vệ Views Với Login Required

**Bảo vệ Function-based Views:**

```python path=/app/myapp/views.py start=1
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

@login_required
def profile(request):
    return render(request, 'accounts/profile.html')

@login_required(login_url='/accounts/login/')
def dashboard(request):
    return render(request, 'dashboard.html')
```

**Class-Based Views:**

```python path=/app/myapp/views.py start=15
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView

class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = 'accounts/profile.html'
    login_url = '/accounts/login/'
```

---

## 3. Phân Quyền và Nhóm Người Dùng

### 3.1 Permissions Mặc Định

Django tự động tạo permissions cho mỗi model:
- `add_modelname` - Quyền thêm
- `change_modelname` - Quyền sửa
- `delete_modelname` - Quyền xóa
- `view_modelname` - Quyền xem

### 3.2 Kiểm Tra Permissions

**Trong Views:**

```python path=/app/myapp/views.py start=30
from django.contrib.auth.decorators import permission_required

@permission_required('myapp.add_product')
def add_product(request):
    # Chỉ user có quyền add_product mới truy cập được
    pass

@permission_required('myapp.delete_product', raise_exception=True)
def delete_product(request, pk):
    # Raise PermissionDenied nếu không có quyền
    pass

# Nhiều permissions (phải có tất cả)
@permission_required(['myapp.change_product', 'myapp.view_product'])
def edit_product(request, pk):
    pass
```

**Trong Templates:**

```html path=/app/templates/products/detail.html start=1
{% if perms.myapp.change_product %}
    <a href="{% url 'edit_product' product.id %}">Sửa</a>
{% endif %}

{% if perms.myapp.delete_product %}
    <a href="{% url 'delete_product' product.id %}">Xóa</a>
{% endif %}

{% if user.is_staff %}
    <a href="{% url 'admin:myapp_product_change' product.id %}">Sửa trong Admin</a>
{% endif %}
```

**Kiểm tra trong code:**

```python path=/app/myapp/views.py start=50
def my_view(request):
    user = request.user
    
    # Kiểm tra 1 permission
    if user.has_perm('myapp.add_product'):
        # Làm gì đó
        pass
    
    # Kiểm tra nhiều permissions
    if user.has_perms(['myapp.change_product', 'myapp.delete_product']):
        # Làm gì đó
        pass
```

### 3.3 Custom Permissions

**Định nghĩa trong Model:**

```python path=/app/myapp/models.py start=1
from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    
    class Meta:
        permissions = [
            ('can_publish_product', 'Có thể xuất bản sản phẩm'),
            ('can_feature_product', 'Có thể đưa sản phẩm lên trang chủ'),
            ('can_discount_product', 'Có thể giảm giá sản phẩm'),
        ]
```

**Sử dụng Custom Permissions:**

```python path=/app/myapp/views.py start=70
from django.contrib.auth.decorators import permission_required

@permission_required('myapp.can_publish_product')
def publish_product(request, pk):
    product = Product.objects.get(pk=pk)
    product.is_published = True
    product.save()
    return redirect('product_detail', pk=pk)
```

### 3.4 Groups (Nhóm)

**Tạo và Quản Lý Groups:**

```python path=/app/myapp/management/commands/setup_groups.py start=1
from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from myapp.models import Product

class Command(BaseCommand):
    help = 'Thiết lập nhóm người dùng và phân quyền'
    
    def handle(self, *args, **options):
        # Tạo các nhóm
        editors = Group.objects.get_or_create(name='Biên Tập Viên')[0]
        viewers = Group.objects.get_or_create(name='Người Xem')[0]
        moderators = Group.objects.get_or_create(name='Kiểm Duyệt Viên')[0]
        
        # Lấy permissions
        content_type = ContentType.objects.get_for_model(Product)
        
        view_permission = Permission.objects.get(
            codename='view_product',
            content_type=content_type
        )
        change_permission = Permission.objects.get(
            codename='change_product',
            content_type=content_type
        )
        delete_permission = Permission.objects.get(
            codename='delete_product',
            content_type=content_type
        )
        
        # Gán quyền cho các nhóm
        viewers.permissions.add(view_permission)
        editors.permissions.add(view_permission, change_permission)
        moderators.permissions.add(view_permission, change_permission, delete_permission)
        
        self.stdout.write(self.style.SUCCESS('Đã thiết lập nhóm và phân quyền thành công'))
```

**Gán User vào Group:**

```python path=null start=null
from django.contrib.auth.models import User, Group

# Thêm user vào nhóm
user = User.objects.get(username='john')
editors_group = Group.objects.get(name='Biên Tập Viên')
user.groups.add(editors_group)

# Xóa user khỏi nhóm
user.groups.remove(editors_group)

# Kiểm tra user có trong nhóm không
if user.groups.filter(name='Biên Tập Viên').exists():
    print('User là biên tập viên')
```

---

## 4. Custom User Models

### 4.1 Tại Sao Cần Custom User Model?

**Lợi Ích:**
- Thêm các trường tùy chỉnh (số điện thoại, địa chỉ, v.v.)
- Dùng email làm username
- Soft delete users
- Kiểm soát tốt hơn dữ liệu người dùng

**⚠️ Quan Trọng:** Nên làm ngay từ đầu dự án!

### 4.2 Mở Rộng User Với OneToOne (Profile Pattern)

**Cách đơn giản - không gặp vấn đề migration:**

```python path=/app/accounts/models.py start=1
from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True, verbose_name='Tiểu sử')
    phone = models.CharField(max_length=20, blank=True, verbose_name='Số điện thoại')
    address = models.TextField(blank=True, verbose_name='Địa chỉ')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name='Ảnh đại diện')
    date_of_birth = models.DateField(null=True, blank=True, verbose_name='Ngày sinh')
    
    def __str__(self):
        return f'Hồ sơ của {self.user.username}'

# Tự động tạo profile khi user được tạo
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()
```

### 4.3 AbstractUser (Khuyên Dùng)

**Mở rộng User của Django:**

```python path=/app/accounts/models.py start=30
from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    # Thêm các trường tùy chỉnh
    email = models.EmailField(unique=True, verbose_name='Email')  # Bắt buộc và duy nhất
    phone = models.CharField(max_length=20, blank=True, verbose_name='Số điện thoại')
    date_of_birth = models.DateField(null=True, blank=True, verbose_name='Ngày sinh')
    bio = models.TextField(blank=True, verbose_name='Tiểu sử')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name='Ảnh đại diện')
    is_verified = models.BooleanField(default=False, verbose_name='Đã xác thực')
    
    # Có thể override các trường có sẵn
    first_name = models.CharField(max_length=50, blank=False, verbose_name='Tên')
    last_name = models.CharField(max_length=50, blank=False, verbose_name='Họ')
    
    class Meta:
        verbose_name = 'Người dùng'
        verbose_name_plural = 'Người dùng'
    
    def __str__(self):
        return self.username
    
    def get_full_name(self):
        return f'{self.first_name} {self.last_name}'
```

**Cấu hình trong Settings:**

```python path=/app/myproject/settings.py start=1
AUTH_USER_MODEL = 'accounts.CustomUser'
```

**Đăng ký Admin:**

```python path=/app/accounts/admin.py start=1
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    # Thêm các trường tùy chỉnh vào admin
    fieldsets = UserAdmin.fieldsets + (
        ('Thông Tin Bổ Sung', {
            'fields': ('phone', 'date_of_birth', 'bio', 'avatar', 'is_verified')
        }),
    )
    
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Thông Tin Bổ Sung', {
            'fields': ('email', 'phone', 'first_name', 'last_name')
        }),
    )
    
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'is_verified')
    search_fields = ('username', 'email', 'first_name', 'last_name', 'phone')
```

### 4.4 AbstractBaseUser (Toàn Quyền Kiểm Soát)

**User hoàn toàn tùy chỉnh:**

```python path=/app/accounts/models.py start=70
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models

class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Email là bắt buộc')
        
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        
        return self.create_user(email, password, **extra_fields)

class CustomUser(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True, verbose_name='Email')
    first_name = models.CharField(max_length=50, verbose_name='Tên')
    last_name = models.CharField(max_length=50, verbose_name='Họ')
    phone = models.CharField(max_length=20, blank=True, verbose_name='Số điện thoại')
    is_active = models.BooleanField(default=True, verbose_name='Đang hoạt động')
    is_staff = models.BooleanField(default=False, verbose_name='Là nhân viên')
    date_joined = models.DateTimeField(auto_now_add=True, verbose_name='Ngày tham gia')
    
    objects = CustomUserManager()
    
    USERNAME_FIELD = 'email'  # Dùng email để đăng nhập
    REQUIRED_FIELDS = ['first_name', 'last_name']  # Bắt buộc khi tạo superuser
    
    class Meta:
        verbose_name = 'Người dùng'
        verbose_name_plural = 'Người dùng'
    
    def __str__(self):
        return self.email
    
    def get_full_name(self):
        return f'{self.first_name} {self.last_name}'
    
    def get_short_name(self):
        return self.first_name
```

---

## Tóm Tắt

### Những Điểm Quan Trọng:

1. **Tùy Chỉnh Admin:**
   - Dùng ModelAdmin cho list display, filters, search
   - Tạo custom actions cho bulk operations
   - Dùng inlines cho related models
   - Tùy chỉnh forms và widgets

2. **Authentication:**
   - Dùng auth views có sẵn của Django
   - Implement registration tùy chỉnh
   - Thêm chức năng reset password
   - Dùng login_required decorator

3. **Permissions:**
   - Kiểm tra quyền trong views và templates
   - Tạo custom permissions
   - Dùng groups cho role-based access
   - Sử dụng permission_required decorator

4. **Custom User Models:**
   - Dùng UserProfile cho mở rộng đơn giản
   - Dùng AbstractUser khi bắt đầu dự án mới
   - Dùng AbstractBaseUser cho toàn quyền kiểm soát
   - Nhớ set AUTH_USER_MODEL từ đầu

---

## Bài Tập Thực Hành

1. Tạo Product admin với custom list display, filters và bulk actions
2. Implement hệ thống đăng ký và đăng nhập hoàn chỉnh
3. Tạo 3 nhóm user (Admin, Editor, Viewer) với quyền phù hợp
4. Xây dựng custom user model với email login và các trường bổ sung

---

## Buổi Tiếp Theo

Buổi chiều chúng ta sẽ học:
- Quản lý session
- Custom middleware
- Security best practices
- Testing Django applications
