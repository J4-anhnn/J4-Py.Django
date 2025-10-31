# User Management System - Day 3 Project

## 🚀 Quick Start

### 1. Build và chạy project

```bash
cd /Users/user/Documents/Day3/user_management
docker-compose up --build
```

### 2. Access Application

- **Homepage**: http://localhost:8002
- **Register**: http://localhost:8002/register/
- **Login**: http://localhost:8002/login/
- **Admin**: http://localhost:8002/admin/

### 3. Tạo Superuser (Optional)

```bash
docker-compose exec web python manage.py createsuperuser
```

## 📋 Features Implemented

✅ **User Registration**
- Username, email, password validation
- Auto-login after registration
- Email uniqueness check

✅ **User Login/Logout**
- Django authentication
- Success/error messages
- Redirect after login

✅ **User Profile**
- View user information
- Avatar display (default initial if no avatar)
- Bio and phone number
- Member since date

✅ **Profile Update**
- Update username, email, name
- Update bio and phone
- Avatar upload
- Form validation

## 🏗️ Project Structure

```
user_management/
├── docker-compose.yml       # Docker configuration
├── Dockerfile              # Docker image
├── requirements.txt        # Python dependencies
├── .env                   # Environment variables
├── manage.py              # Django management
├── user_management/       # Project settings
│   ├── settings.py       # Configuration
│   ├── urls.py           # Main URLs
│   └── wsgi.py           # WSGI
└── accounts/             # Main app
    ├── models.py         # UserProfile model
    ├── forms.py          # Registration & Profile forms
    ├── views.py          # All views (FBV)
    ├── urls.py           # App URLs
    ├── admin.py          # Admin configuration
    └── templates/        # HTML templates
        └── accounts/
            ├── base.html
            ├── home.html
            ├── register.html
            ├── login.html
            ├── profile.html
            └── profile_update.html
```

## 🔧 Technologies Used

- **Django 4.2.7** - Web framework
- **PostgreSQL 15** - Database
- **Docker & Docker Compose** - Containerization
- **Pillow** - Image handling
- **python-decouple** - Environment config

## 📱 Pages Overview

### 1. Home (`/`)
- Welcome page
- Feature showcase
- Links to register/login

### 2. Register (`/register/`)
- Registration form
- Username, email, password fields
- Form validation
- Auto-login after success

### 3. Login (`/login/`)
- Login form
- Username & password
- Error messages
- Redirect to profile

### 4. Profile (`/profile/`)
- User information display
- Avatar (or default initial)
- Bio, phone, email
- Member since date
- Edit profile button

### 5. Profile Update (`/profile/update/`)
- Update user info
- Update profile info
- Upload avatar
- Form validation

## 🎨 Design Features

- **Gradient background** (purple-blue)
- **Card-based layout**
- **Responsive navigation**
- **Form styling** with focus effects
- **Success/Error messages**
- **Avatar display** (circular)
- **Clean typography**

## 🔐 Security Features

- CSRF protection
- Password hashing
- Login required decorators
- Email validation
- Password strength validation

## 📝 Testing Checklist

- [ ] Register new user
- [ ] Login with valid credentials
- [ ] Login with invalid credentials
- [ ] View profile
- [ ] Update profile information
- [ ] Upload avatar
- [ ] Logout
- [ ] Access protected pages without login

## 🐳 Docker Commands

```bash
# Start containers
docker-compose up

# Start in detached mode
docker-compose up -d

# Stop containers
docker-compose down

# View logs
docker-compose logs -f web

# Access database
docker-compose exec db psql -U usermgmt_user -d usermgmt_db

# Run migrations
docker-compose exec web python manage.py migrate

# Create superuser
docker-compose exec web python manage.py createsuperuser
```

## 💡 Tips

1. **Default credentials**: Register a new account or create superuser
2. **Avatar**: Upload any image file (PNG, JPG, etc.)
3. **Password**: Must be at least 8 characters
4. **Database**: PostgreSQL on port 5434 (external)

## 🎓 What You Learned

1. ✅ Django authentication system
2. ✅ User registration and login
3. ✅ OneToOne relationships (User -> UserProfile)
4. ✅ Django Forms and ModelForms
5. ✅ File uploads (avatar)
6. ✅ Template inheritance
7. ✅ URL routing
8. ✅ Login required decorator
9. ✅ Messages framework
10. ✅ Docker deployment

## 🚀 Next Steps

- Add password change functionality
- Add email verification
- Add user dashboard with statistics
- Add profile picture cropping
- Add social authentication
- Add password reset via email

---

**Enjoy your User Management System! 🎉**
