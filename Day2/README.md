# Django E-commerce Project 🛒

Hệ thống E-commerce đơn giản được xây dựng với Django và PostgreSQL, chạy trên Docker.

## 📋 Tổng quan

Project này là một hệ thống quản lý sản phẩm và đơn hàng cơ bản cho website thương mại điện tử, bao gồm:

- **Category**: Quản lý danh mục sản phẩm
- **Product**: Quản lý sản phẩm (tên, giá, số lượng, hình ảnh)
- **Order**: Quản lý đơn hàng
- **OrderItem**: Chi tiết sản phẩm trong đơn hàng

## 🏗️ Kiến trúc hệ thống

```
django_ecommerce/
├── docker-compose.yml          # Orchestration cho Docker containers
├── Dockerfile                  # Docker image cho Django app
├── requirements.txt            # Python dependencies
├── .env.example               # Template cho environment variables
├── .gitignore                 # Git ignore rules
└── ecommerce_project/         # Django project
    ├── manage.py              # Django management script
    ├── ecommerce_project/     # Project settings
    │   ├── __init__.py
    │   ├── settings.py        # Cấu hình chính
    │   ├── urls.py            # URL routing chính
    │   ├── wsgi.py
    │   └── asgi.py
    └── shop/                  # Django app cho e-commerce
        ├── __init__.py
        ├── models.py          # Database models
        ├── admin.py           # Django admin customization
        ├── views.py           # Views/Controllers
        ├── urls.py            # URL routing
        └── apps.py
```

## 🛠️ Tech Stack

- **Backend**: Django 4.2.7
- **Database**: PostgreSQL 15
- **ORM**: Django ORM
- **Container**: Docker & Docker Compose
- **Admin**: Django Admin
- **API**: Django REST Framework 3.14.0

## 📦 Models (Database Schema)

### 1. Category (Danh mục)
```python
- id: Primary Key
- name: Tên danh mục (unique)
- slug: URL-friendly name (tự động tạo)
- description: Mô tả
- created_at, updated_at: Timestamps
```

### 2. Product (Sản phẩm)
```python
- id: Primary Key
- name: Tên sản phẩm
- slug: URL-friendly name (tự động tạo)
- description: Mô tả chi tiết
- price: Giá (DecimalField, >= 0)
- stock: Số lượng tồn kho (>= 0)
- category: ForeignKey to Category
- image: Hình ảnh sản phẩm (optional)
- is_active: Trạng thái đang bán
- created_at, updated_at: Timestamps
```

### 3. Order (Đơn hàng)
```python
- id: Primary Key
- user: ForeignKey to User
- status: Trạng thái (pending/processing/shipped/delivered/cancelled)
- total_amount: Tổng tiền đơn hàng
- shipping_address: Địa chỉ giao hàng
- notes: Ghi chú
- created_at, updated_at: Timestamps
```

### 4. OrderItem (Chi tiết đơn hàng)
```python
- id: Primary Key
- order: ForeignKey to Order
- product: ForeignKey to Product
- quantity: Số lượng (>= 1)
- price: Giá tại thời điểm mua
```

## 🚀 Cách chạy Project

### Yêu cầu
- Docker Desktop (đã cài đặt và chạy)
- Git (optional)

### Bước 1: Clone hoặc vào thư mục project
```bash
cd django_ecommerce
```

### Bước 2: Build và chạy containers
```bash
# Build Docker images và start containers
docker-compose up --build

# Hoặc chạy trong background
docker-compose up -d --build
```

**Giải thích các bước Docker:**
1. `docker-compose` đọc file `docker-compose.yml`
2. Build Docker image từ `Dockerfile`
3. Tạo 2 containers:
   - `ecommerce_db`: PostgreSQL database
   - `ecommerce_web`: Django application
4. Tạo volumes để persist data
5. Chờ database healthy rồi chạy migrations
6. Start Django development server

### Bước 3: Tạo superuser (admin account)
```bash
# Mở terminal mới và chạy:
docker-compose exec web python ecommerce_project/manage.py createsuperuser

# Nhập thông tin:
# Username: admin
# Email: admin@example.com
# Password: (nhập password của bạn)
```

### Bước 4: Truy cập ứng dụng
- **Homepage**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin
  - Username: admin
  - Password: (password bạn vừa tạo)

## 🎯 Sử dụng Django Admin

### 1. Login vào Admin
- Truy cập: http://localhost:8000/admin
- Login với superuser account

### 2. Tạo dữ liệu mẫu

**Tạo Category:**
1. Click "Danh mục" → "Add"
2. Nhập name (ví dụ: "Electronics")
3. Slug tự động tạo
4. Save

**Tạo Product:**
1. Click "Sản phẩm" → "Add"
2. Nhập thông tin:
   - Name: "iPhone 15 Pro"
   - Description: "Latest iPhone model"
   - Price: 999.99
   - Stock: 100
   - Category: Chọn category vừa tạo
   - Is active: ✓
3. Save

**Tạo Order:**
1. Click "Đơn hàng" → "Add"
2. Chọn user
3. Nhập shipping address
4. Thêm OrderItem inline (product, quantity, price)
5. Save

### 3. Tính năng Admin
- **List view**: Xem danh sách với filters và search
- **Edit inline**: Sửa price, stock ngay tại list view
- **Bulk actions**: Xóa nhiều items cùng lúc
- **Search**: Tìm kiếm theo tên, mô tả
- **Filters**: Lọc theo category, status, date

## 🔧 Docker Commands

### Xem logs
```bash
# Xem logs của tất cả services
docker-compose logs

# Xem logs của Django app
docker-compose logs web

# Follow logs (realtime)
docker-compose logs -f web
```

### Chạy Django commands
```bash
# Make migrations
docker-compose exec web python ecommerce_project/manage.py makemigrations

# Run migrations
docker-compose exec web python ecommerce_project/manage.py migrate

# Create superuser
docker-compose exec web python ecommerce_project/manage.py createsuperuser

# Django shell
docker-compose exec web python ecommerce_project/manage.py shell
```

### Stop và restart
```bash
# Stop containers
docker-compose stop

# Start lại containers đã tồn tại
docker-compose start

# Stop và remove containers
docker-compose down

# Stop và remove containers + volumes (XÓA DATA!)
docker-compose down -v
```

### Truy cập database
```bash
# Access PostgreSQL shell
docker-compose exec db psql -U ecommerce_user -d ecommerce_db

# Một số SQL commands hữu ích:
# \dt                 - List all tables
# \d shop_product     - Describe product table
# SELECT * FROM shop_product;  - Query products
# \q                  - Quit
```

## 📊 Database Schema Relationships

```
User (Django built-in)
  ↓ (1-to-many)
Order
  ↓ (1-to-many)
OrderItem
  ↓ (many-to-1)
Product
  ↓ (many-to-1)
Category
```

## 🔐 Environment Variables

File `.env.example` chứa template cho environment variables:

```env
DEBUG=1
SECRET_KEY=your-secret-key-here
DATABASE_NAME=ecommerce_db
DATABASE_USER=ecommerce_user
DATABASE_PASSWORD=ecommerce_pass123
DATABASE_HOST=db
DATABASE_PORT=5432
```

**Lưu ý**: Trong production, cần:
- Set `DEBUG=0`
- Dùng SECRET_KEY mạnh hơn
- Dùng password database an toàn
- Cấu hình ALLOWED_HOSTS

## 🎓 Concepts và Learning Points

### 1. Docker Compose
- **Service orchestration**: Quản lý nhiều containers
- **Depends_on**: Đảm bảo database start trước Django
- **Volumes**: Persist data và enable hot-reload
- **Networks**: Containers communicate qua network names

### 2. Django Models
- **ORM**: Object-Relational Mapping
- **ForeignKey**: Many-to-one relationships
- **Validators**: Data validation at model level
- **Meta class**: Model metadata (ordering, indexes)
- **Properties**: Computed fields (@property)

### 3. Django Admin
- **ModelAdmin**: Customize admin interface
- **Inline**: Show related objects in parent's page
- **list_display**: Columns to show
- **list_filter**: Sidebar filters
- **search_fields**: Search functionality

### 4. PostgreSQL
- **Persistent storage**: Data không mất khi restart
- **ACID compliance**: Đảm bảo tính toàn vẹn data
- **Relationships**: Foreign keys, indexes

## 🐛 Troubleshooting

### Container không start
```bash
# Check logs
docker-compose logs

# Rebuild from scratch
docker-compose down -v
docker-compose up --build
```

### Database connection error
```bash
# Đảm bảo database container đang chạy
docker-compose ps

# Restart database
docker-compose restart db
```

### Port 8000 đã được sử dụng
```bash
# Tìm process đang dùng port
lsof -i :8000

# Kill process hoặc thay đổi port trong docker-compose.yml
ports:
  - "8001:8000"  # Change 8000 to 8001
```

## 📚 Next Steps

Sau khi hoàn thành project này, bạn có thể:

1. **Thêm Views và Templates**: Tạo frontend pages
2. **REST API**: Implement API với Django REST Framework
3. **Authentication**: User registration, login
4. **Shopping Cart**: Giỏ hàng functionality
5. **Payment Integration**: Tích hợp payment gateway
6. **Testing**: Viết unit tests và integration tests
7. **Deployment**: Deploy lên cloud (AWS, Heroku, DigitalOcean)

## 📝 License

This project is for educational purposes.

---

**Ngày 2 Django Learning** - E-commerce Models & Docker Setup ✅
