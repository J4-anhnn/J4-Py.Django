# Ngày 5 - Authentication System với Admin Panel

## 📚 Tổng Quan

Ngày 5 tập trung vào xây dựng hệ thống xác thực hoàn chỉnh với admin panel tùy chỉnh, permissions, security và testing.

---

## 🎯 Mục Tiêu Học Tập

### Buổi Sáng (4h)
- ✅ Tùy chỉnh Django Admin Interface
- ✅ Implement hệ thống Authentication đầy đủ
- ✅ Quản lý Permissions và Groups
- ✅ Tạo Custom User Models

### Buổi Chiều (4h)
- ✅ Quản lý Sessions
- ✅ Tạo Custom Middleware
- ✅ Áp dụng Security Best Practices
- ✅ Viết Tests cho Django application

---

## 📖 Tài Liệu Lý Thuyết

1. **[Buổi Sáng: Admin & Authentication](01_Buoi_Sang_Admin_Authentication.md)**
   - Django Admin customization
   - User authentication system
   - Permissions và groups
   - Custom user models

2. **[Buổi Chiều: Sessions, Security & Testing](02_Buoi_Chieu_Sessions_Security_Testing.md)**
   - Session management
   - Middleware concepts
   - Security best practices
   - Testing basics

---

## 💻 Bài Tập Thực Hành

### Project: **Advanced E-commerce Authentication System**

Xây dựng hệ thống xác thực và quản trị hoàn chỉnh cho trang thương mại điện tử với các tính năng:

#### Tính Năng Chính:

1. **Custom User Model**
   - Email login thay vì username
   - Thêm fields: phone, địa chỉ, avatar
   - User verification status

2. **Admin Panel Tùy Chỉnh**
   - Product management với inline OrderItems
   - Custom actions (activate, deactivate, discount)
   - Advanced filters và search
   - Custom dashboard

3. **Role-Based Access Control**
   - 3 roles: Admin, Staff, Customer
   - Custom permissions cho từng role
   - Permission-based UI elements

4. **Session Shopping Cart**
   - Add/remove items
   - Update quantities
   - Persist cart data
   - Calculate totals

5. **Security Features**
   - Password strength validation
   - CSRF protection
   - Rate limiting
   - Secure file uploads

6. **Testing Suite**
   - Model tests
   - View tests
   - Form tests
   - Authentication tests
   - 80%+ code coverage

---

## 🚀 Quick Start

### 1. Tạo Project

```bash
cd /Users/user/Documents/Day5
mkdir auth_system && cd auth_system
```

### 2. Setup Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # Mac/Linux
pip install -r requirements.txt
```

### 3. Tạo Database

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Tạo Superuser

```bash
python manage.py createsuperuser
```

### 5. Chạy Server

```bash
python manage.py runserver 8004
```

### 6. Chạy Tests

```bash
python manage.py test
coverage run --source='.' manage.py test
coverage report
```

---

## 📁 Project Structure

```
auth_system/
├── manage.py
├── requirements.txt
├── .env
├── auth_system/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── accounts/                      # Authentication app
│   ├── models.py                  # CustomUser model
│   ├── forms.py                   # Registration, login forms
│   ├── views.py                   # Auth views
│   ├── admin.py                   # Custom user admin
│   ├── middleware.py              # Custom middleware
│   ├── tests.py                   # Authentication tests
│   └── templates/
│       └── accounts/
│           ├── login.html
│           ├── register.html
│           ├── profile.html
│           └── password_reset.html
├── shop/                          # E-commerce app
│   ├── models.py                  # Product, Order, OrderItem
│   ├── admin.py                   # Custom product admin
│   ├── views.py                   # Shop views
│   ├── forms.py                   # Product forms
│   ├── cart.py                    # Shopping cart logic
│   ├── tests.py                   # Shop tests
│   └── templates/
│       └── shop/
│           ├── home.html
│           ├── product_list.html
│           ├── product_detail.html
│           └── cart.html
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
└── media/
    └── uploads/
```

---

## ✅ Checklist Bài Tập

### Phase 1: Custom User & Admin (Buổi Sáng)

- [ ] Tạo CustomUser model với AbstractUser
- [ ] Thêm fields: email (unique), phone, address, avatar, is_verified
- [ ] Implement custom UserAdmin
- [ ] Tạo registration form với email validation
- [ ] Implement login/logout với email
- [ ] Tạo profile view và update profile

### Phase 2: Permissions & Groups

- [ ] Setup 3 groups: Admin, Staff, Customer
- [ ] Assign permissions cho từng group
- [ ] Tạo management command để setup groups
- [ ] Implement permission checks trong views
- [ ] Show/hide UI elements based on permissions

### Phase 3: Admin Customization

- [ ] Customize ProductAdmin với list_display, filters
- [ ] Thêm custom actions (activate, deactivate, discount)
- [ ] Implement OrderItemInline trong OrderAdmin
- [ ] Tùy chỉnh admin site header và title
- [ ] Thêm custom dashboard widgets

### Phase 4: Sessions & Cart (Buổi Chiều)

- [ ] Implement session-based shopping cart
- [ ] Add to cart functionality
- [ ] Update cart quantities
- [ ] Remove from cart
- [ ] Display cart summary
- [ ] Calculate cart total

### Phase 5: Middleware

- [ ] Tạo RequestLoggingMiddleware
- [ ] Implement RateLimitMiddleware
- [ ] Tạo AuthenticationMiddleware tùy chỉnh
- [ ] Test middleware hoạt động đúng

### Phase 6: Security

- [ ] Enable HTTPS settings
- [ ] Add CSRF protection to forms
- [ ] Implement password strength validation
- [ ] Add file upload validation
- [ ] Secure session configuration
- [ ] Add security headers

### Phase 7: Testing

- [ ] Write model tests (User, Product, Order)
- [ ] Write view tests (authentication, shop)
- [ ] Write form tests
- [ ] Test permissions và groups
- [ ] Test shopping cart logic
- [ ] Achieve 80%+ code coverage

---

## 🎨 Design Requirements

### Responsive UI
- Mobile-first design
- Bootstrap/Tailwind CSS
- Clean and modern interface
- Intuitive navigation

### User Experience
- Clear error messages
- Success notifications
- Loading states
- Form validation feedback

---

## 📊 Models Overview

### CustomUser
```python
- email (EmailField, unique)
- phone (CharField)
- address (TextField)
- avatar (ImageField)
- is_verified (BooleanField)
- date_joined (DateTimeField)
```

### Product
```python
- name (CharField)
- slug (SlugField)
- description (TextField)
- price (DecimalField)
- stock (IntegerField)
- image (ImageField)
- category (ForeignKey)
- is_active (BooleanField)
- created_at (DateTimeField)
```

### Order
```python
- user (ForeignKey to CustomUser)
- status (CharField with choices)
- total (DecimalField)
- created_at (DateTimeField)
- updated_at (DateTimeField)
```

### OrderItem
```python
- order (ForeignKey to Order)
- product (ForeignKey to Product)
- quantity (IntegerField)
- price (DecimalField)
```

---

## 🧪 Testing Strategy

### Unit Tests
- Model methods và properties
- Form validation
- Custom managers

### Integration Tests
- View responses
- Template rendering
- Permission checks

### Functional Tests
- Complete user workflows
- Cart operations
- Order placement

---

## 🔒 Security Checklist

- [ ] HTTPS enabled in production
- [ ] SECRET_KEY in environment variable
- [ ] DEBUG = False in production
- [ ] CSRF protection enabled
- [ ] XSS prevention (auto-escaping)
- [ ] SQL Injection prevention (ORM usage)
- [ ] Strong password requirements
- [ ] File upload validation
- [ ] Rate limiting
- [ ] Secure session configuration

---

## 📈 Performance Considerations

- Use select_related() và prefetch_related() cho queries
- Implement database indexing
- Cache frequently accessed data
- Optimize static files delivery
- Use pagination for large lists

---

## 💡 Tips & Best Practices

1. **Always use environment variables** cho sensitive data
2. **Write tests first** (TDD approach)
3. **Keep views thin** - logic trong models/services
4. **Use Django ORM** thay vì raw SQL
5. **Validate user input** ở cả frontend và backend
6. **Use meaningful variable names**
7. **Comment complex logic**
8. **Follow PEP 8** style guide
9. **Regular git commits** với clear messages
10. **Test trên nhiều browsers**

---

## 🐛 Common Issues & Solutions

### Issue: Migrations conflict
```bash
python manage.py migrate --fake-initial
```

### Issue: Static files not loading
```bash
python manage.py collectstatic
```

### Issue: Permission denied
```bash
chmod +x manage.py
```

### Issue: Port already in use
```bash
lsof -ti:8004 | xargs kill -9
```

---

## 📚 Tài Liệu Tham Khảo

- [Django Documentation](https://docs.djangoproject.com/)
- [Django Admin Documentation](https://docs.djangoproject.com/en/4.2/ref/contrib/admin/)
- [Django Auth Documentation](https://docs.djangoproject.com/en/4.2/topics/auth/)
- [Django Testing Documentation](https://docs.djangoproject.com/en/4.2/topics/testing/)
- [OWASP Security Cheat Sheet](https://cheatsheetseries.owasp.org/)
- [Python Testing with pytest](https://docs.pytest.org/)

---

## 🎓 Learning Outcomes

Sau khi hoàn thành bài tập, bạn sẽ có thể:

✅ Tạo và quản lý custom user models
✅ Tùy chỉnh Django admin interface
✅ Implement role-based access control
✅ Xây dựng secure authentication system
✅ Sử dụng sessions cho shopping cart
✅ Tạo custom middleware
✅ Áp dụng security best practices
✅ Viết comprehensive tests
✅ Deploy Django app an toàn

---

## 🚀 Next Steps (Day 6)

- Django REST Framework basics
- API development
- Token authentication
- Serializers and ViewSets
- API documentation

---

**Happy Coding! 🎉**

_Nếu có thắc mắc, hãy tham khảo tài liệu lý thuyết hoặc Django documentation._
