# 🚀 Quick Start - Authentication System Project

## Hướng Dẫn Chạy Project

### Option 1: Chạy với Docker (Recommended)

```bash
# 1. Navigate to project directory
cd /Users/user/Documents/Day5/auth_system

# 2. Build and start containers
docker-compose up --build -d

# 3. Wait for containers to be healthy (check status)
docker-compose ps

# 4. Create superuser
docker-compose exec web python manage.py createsuperuser

# 5. Setup groups and permissions
docker-compose exec web python manage.py setup_groups

# 6. Seed sample data (optional)
docker-compose exec web python manage.py seed_data
```

**Access the application:**
- Frontend: http://localhost:8004
- Admin Panel: http://localhost:8004/admin
- Database: localhost:5436

### Option 2: Chạy Local (Without Docker)

```bash
# 1. Create virtual environment
python -m venv venv
source venv/bin/activate  # Mac/Linux
# hoặc
venv\Scripts\activate  # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Copy .env file
cp .env.example .env

# 4. Setup PostgreSQL (nếu chưa có)
# - Install PostgreSQL
# - Create database: createdb auth_system_db

# 5. Run migrations
python manage.py makemigrations
python manage.py migrate

# 6. Create superuser
python manage.py createsuperuser

# 7. Setup groups
python manage.py setup_groups

# 8. Seed data (optional)
python manage.py seed_data

# 9. Run server
python manage.py runserver 8004
```

---

## 📦 Project Structure

```
auth_system/
├── manage.py
├── requirements.txt
├── docker-compose.yml
├── Dockerfile
├── .env.example
│
├── auth_system/              # Main project settings
│   ├── __init__.py
│   ├── settings.py          # ⭐ All configurations
│   ├── urls.py              # Root URL routing
│   └── wsgi.py
│
├── accounts/                 # Authentication app
│   ├── models.py            # ⭐ CustomUser model
│   ├── forms.py             # Registration, login forms
│   ├── views.py             # Auth views
│   ├── admin.py             # ⭐ Custom admin
│   ├── middleware.py        # ⭐ Custom middleware
│   ├── tests.py             # ⭐ Comprehensive tests
│   ├── management/
│   │   └── commands/
│   │       └── setup_groups.py  # ⭐ Setup permissions
│   └── templates/
│       └── accounts/
│           ├── login.html
│           ├── register.html
│           └── profile.html
│
├── shop/                     # E-commerce app
│   ├── models.py            # Product, Order, OrderItem
│   ├── admin.py             # ⭐ Custom product admin
│   ├── views.py             # Shop views
│   ├── cart.py              # ⭐ Shopping cart logic
│   ├── tests.py             # Shop tests
│   └── templates/
│       └── shop/
│           ├── home.html
│           ├── product_list.html
│           └── cart.html
│
├── static/
│   ├── css/
│   │   └── style.css        # Custom styles
│   └── js/
│       └── main.js          # JavaScript
│
└── media/
    └── avatars/             # User avatars
```

---

## 🎯 Tính Năng Đã Implement

### ✅ Authentication & Authorization
- [x] Custom User model với email login
- [x] User registration với validation
- [x] Login/Logout
- [x] Profile management
- [x] Password reset
- [x] Email verification status
- [x] Avatar upload

### ✅ Role-Based Access Control
- [x] 3 Groups: Admin, Staff, Customer
- [x] Custom permissions
- [x] Permission-based views
- [x] Permission-based UI

### ✅ Admin Panel
- [x] Custom User Admin
- [x] Product Admin với filters
- [x] Custom actions (activate, deactivate, discount)
- [x] Order Admin với inline OrderItems
- [x] Admin site customization

### ✅ Shopping Cart
- [x] Session-based cart
- [x] Add to cart
- [x] Update quantities
- [x] Remove from cart
- [x] Cart summary và total

### ✅ Middleware
- [x] Request logging middleware
- [x] Rate limiting middleware
- [x] Custom authentication middleware

### ✅ Security
- [x] CSRF protection
- [x] Password strength validation
- [x] Secure file uploads
- [x] XSS prevention
- [x] SQL Injection prevention

### ✅ Testing
- [x] Model tests
- [x] View tests
- [x] Form tests
- [x] Authentication tests
- [x] Cart tests
- [x] Coverage > 80%

---

## 🧪 Testing

### Run All Tests
```bash
# With Docker
docker-compose exec web python manage.py test

# Without Docker
python manage.py test
```

### Run Specific Tests
```bash
# Test một app
python manage.py test accounts

# Test một class
python manage.py test accounts.tests.CustomUserModelTest

# Test một method
python manage.py test accounts.tests.CustomUserModelTest.test_user_creation
```

### Check Test Coverage
```bash
# Run coverage
coverage run --source='.' manage.py test

# View report
coverage report

# Generate HTML report
coverage html

# Open in browser (Mac)
open htmlcov/index.html
```

---

## 🔧 Useful Commands

### Migrations
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py showmigrations
```

### Database
```bash
# Access Django shell
python manage.py shell

# Database shell
python manage.py dbshell

# Reset database (careful!)
python manage.py flush
```

### Static Files
```bash
python manage.py collectstatic
```

### Create Test Data
```bash
python manage.py seed_data
```

---

## 👥 Default Users

Sau khi chạy `seed_data`, bạn có thể login với:

**Admin User:**
- Username: admin
- Password: admin123

**Staff User:**
- Username: staff
- Password: staff123

**Customer User:**
- Username: customer
- Password: customer123

---

## 🌐 Endpoints

### Authentication
- `/accounts/register/` - Đăng ký
- `/accounts/login/` - Đăng nhập
- `/accounts/logout/` - Đăng xuất
- `/accounts/profile/` - Xem profile
- `/accounts/profile/edit/` - Sửa profile

### Shop
- `/` - Trang chủ
- `/products/` - Danh sách sản phẩm
- `/products/<slug>/` - Chi tiết sản phẩm
- `/cart/` - Giỏ hàng
- `/cart/add/<id>/` - Thêm vào giỏ
- `/cart/remove/<id>/` - Xóa khỏi giỏ

### Admin
- `/admin/` - Admin panel

---

## 📊 Test Accounts & Permissions

### Admin Group
- Có tất cả permissions
- Có thể truy cập admin panel
- Có thể thêm/sửa/xóa products
- Có thể xem/quản lý orders

### Staff Group  
- Có thể xem và sửa products
- Có thể xem orders
- Có thể truy cập admin panel
- Không thể xóa data

### Customer Group
- Chỉ có thể xem products
- Có thể tạo orders
- Không truy cập admin panel

---

## 🐛 Troubleshooting

### Port đã được sử dụng
```bash
# Kill process on port 8004
lsof -ti:8004 | xargs kill -9

# hoặc dùng port khác
python manage.py runserver 8005
```

### Database connection error
```bash
# Check PostgreSQL is running
pg_isready

# Restart PostgreSQL (Mac)
brew services restart postgresql

# With Docker
docker-compose restart db
```

### Migrations conflict
```bash
python manage.py migrate --fake-initial
# hoặc
python manage.py migrate --run-syncdb
```

### Static files not loading
```bash
python manage.py collectstatic --noinput
```

### Permission denied on manage.py
```bash
chmod +x manage.py
```

---

## 📝 Next Steps

1. **Explore the code** - Đọc và hiểu cấu trúc code
2. **Run tests** - Chạy tests và xem coverage
3. **Test features** - Test các tính năng đã implement
4. **Add features** - Thêm tính năng mới:
   - Email verification
   - Social auth (Google, Facebook)
   - Order checkout
   - Payment integration
   - Admin dashboard charts
5. **Improve security** - Review và improve security
6. **Optimize performance** - Add caching, optimize queries

---

## 📚 Documentation

- Xem file `01_Buoi_Sang_Admin_Authentication.md` cho lý thuyết
- Xem file `02_Buoi_Chieu_Sessions_Security_Testing.md` cho security & testing
- Xem code comments trong project

---

## ❓ FAQ

**Q: Tại sao dùng email thay vì username?**
A: Email dễ nhớ hơn và unique, phù hợp với real-world applications.

**Q: Làm sao để thêm permissions mới?**
A: Định nghĩa trong model's Meta class, sau đó migrate và assign to groups.

**Q: Cart data lưu ở đâu?**
A: Lưu trong session (server-side) với session ID gửi qua cookie.

**Q: Làm sao để deploy production?**
A: Cần config HTTPS, set DEBUG=False, use production database, setup proper SECRET_KEY.

---

**Happy Coding! 🎉**

_Nếu gặp vấn đề, check logs hoặc tham khảo Django documentation._
