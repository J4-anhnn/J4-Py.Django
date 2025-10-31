# Day 3 - Practical Exercise: User Management System

## 📋 Project Overview

Build a simple **User Management System** với các tính năng:
- ✅ User Registration (Đăng ký)
- ✅ User Login/Logout (Đăng nhập/Đăng xuất)
- ✅ User Profile (Trang cá nhân)
- ✅ Profile Update (Cập nhật thông tin)

## 🎯 Learning Objectives

1. Thực hành **Function-based views** và **Class-based views**
2. Sử dụng **Django Forms** và **ModelForms**
3. Làm việc với **Django Authentication**
4. Template rendering và inheritance
5. URL routing và navigation

## 🏗️ Project Structure

```
user_management/
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── manage.py
├── user_management/          # Project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── accounts/                 # App cho user management
    ├── __init__.py
    ├── models.py            # UserProfile model
    ├── forms.py             # Registration, Login, Profile forms
    ├── views.py             # Views
    ├── urls.py              # URL patterns
    └── templates/
        ├── base.html
        ├── home.html
        ├── register.html
        ├── login.html
        └── profile.html
```

## 🚀 Quick Start

### 1. Build và chạy project

```bash
cd Day3/user_management
docker-compose up --build
```

### 2. Access application

- **Homepage**: http://localhost:8000
- **Register**: http://localhost:8000/register/
- **Login**: http://localhost:8000/login/
- **Profile**: http://localhost:8000/profile/ (requires login)

## 📚 Features Details

### 1. User Registration
- Form với username, email, password
- Validation (password confirmation, unique username)
- Auto login sau khi register

### 2. User Login
- Django authentication
- Remember me (optional)
- Redirect về profile sau login

### 3. User Profile
- Hiển thị thông tin user
- Avatar upload
- Bio, phone number
- Update profile form

### 4. Logout
- Clear session
- Redirect về homepage

## 🔧 Implementation Steps

### Step 1: Setup Models
```python
# accounts/models.py
from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(max_length=500, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
```

### Step 2: Create Forms
```python
# accounts/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
```

### Step 3: Create Views
```python
# accounts/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import RegistrationForm

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('profile')
    else:
        form = RegistrationForm()
    return render(request, 'register.html', {'form': form})
```

### Step 4: Setup URLs
```python
# accounts/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile, name='profile'),
]
```

## 📝 Tasks Checklist

### Basic (Required)
- [ ] Setup Docker environment
- [ ] Create UserProfile model
- [ ] Registration form với validation
- [ ] Login/Logout functionality
- [ ] Profile page hiển thị user info
- [ ] Base template với navigation

### Intermediate (Recommended)
- [ ] Profile update form
- [ ] Avatar upload
- [ ] Form validation messages
- [ ] Redirect after login
- [ ] Login required decorator
- [ ] Success messages

### Advanced (Optional)
- [ ] Password change
- [ ] Password reset (email)
- [ ] Email verification
- [ ] User dashboard
- [ ] Profile picture preview
- [ ] Form styling with CSS

## 🎨 UI Requirements

### Minimum Requirements:
- Navigation bar (Home, Register, Login/Logout, Profile)
- Simple, clean forms
- Success/Error messages
- Responsive layout (optional)

### Suggested Pages:
1. **Home**: Welcome page với links to register/login
2. **Register**: Registration form
3. **Login**: Login form
4. **Profile**: User info + update form
5. **Base template**: Shared layout

## 🐛 Testing

### Manual Testing:
1. ✅ Register new user → Should redirect to profile
2. ✅ Login với valid credentials → Success
3. ✅ Login với invalid credentials → Error message
4. ✅ Access profile without login → Redirect to login
5. ✅ Update profile → Changes saved
6. ✅ Logout → Session cleared

## 💡 Tips

1. **Use Django's built-in auth**:
   - `from django.contrib.auth import login, authenticate, logout`
   - `from django.contrib.auth.decorators import login_required`

2. **Forms**:
   - Extend `UserCreationForm` cho registration
   - Dùng `AuthenticationForm` cho login
   - ModelForm cho profile updates

3. **Templates**:
   - Dùng `{% extends 'base.html' %}`
   - `{% if user.is_authenticated %}` để check login
   - `{{ form.as_p }}` để render form nhanh

4. **URLs**:
   - Dùng `reverse_lazy` trong views
   - `{% url 'name' %}` trong templates

## 📖 Resources

- [Django Authentication Docs](https://docs.djangoproject.com/en/stable/topics/auth/)
- [Django Forms](https://docs.djangoproject.com/en/stable/topics/forms/)
- [Class-Based Views](https://docs.djangoproject.com/en/stable/topics/class-based-views/)

## ✨ Example Output

```
Homepage:
┌─────────────────────────────────┐
│  User Management System         │
│  [Home] [Register] [Login]      │
├─────────────────────────────────┤
│  Welcome!                       │
│  Please register or login       │
│  [Register] [Login]             │
└─────────────────────────────────┘

Profile Page (logged in):
┌─────────────────────────────────┐
│  [Home] [Profile] [Logout]      │
├─────────────────────────────────┤
│  User Profile                   │
│  Username: john                 │
│  Email: john@example.com        │
│  Bio: Django developer          │
│  Phone: 123-456-7890            │
│  [Edit Profile]                 │
└─────────────────────────────────┘
```

## 🎓 What You'll Learn

1. ✅ Django authentication system
2. ✅ Forms và validation
3. ✅ FBV vs CBV
4. ✅ Template inheritance
5. ✅ URL routing
6. ✅ User sessions
7. ✅ File uploads (avatar)
8. ✅ Decorators (@login_required)

---

**Good luck và have fun coding! 🚀**
