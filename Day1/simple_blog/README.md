# Day 1 - Simple Django Blog

Bài tập thực hành Django Day 1: Xây dựng Simple Blog Application với đầy đủ CRUD operations.

## 📋 Tổng Quan

Project này là một blog application hoàn chỉnh được xây dựng với Django, bao gồm:

- ✅ Models: Category và Post với relationships
- ✅ Views: Function-based views cho tất cả CRUD operations
- ✅ Forms: ModelForms với validation
- ✅ Templates: Template inheritance và responsive design
- ✅ Admin: Customized admin panel
- ✅ Authentication: User authentication và permissions
- ✅ Styling: Clean và modern CSS
- ✅ Docker: Ready-to-run với Docker Compose

## 🚀 Quick Start với Docker

### Prerequisites

- Docker Desktop đã cài đặt
- Git (optional)

### Bước 1: Clone hoặc Download Project

```bash
cd /path/to/Day1/simple_blog
```

### Bước 2: Build và Run với Docker Compose

```bash
# Build images và start containers
docker-compose up --build

# Hoặc chạy ở background
docker-compose up -d --build
```

### Bước 3: Truy Cập Application

- **Blog**: http://localhost:8000
- **Admin**: http://localhost:8000/admin

**Default Admin Account:**
- Username: `admin`
- Password: `admin123`

### Stop Application

```bash
# Stop containers
docker-compose down

# Stop và xóa volumes (xóa database)
docker-compose down -v
```

## 💻 Local Development (Không dùng Docker)

### Prerequisites

- Python 3.11+
- PostgreSQL 15+

### Bước 1: Setup Virtual Environment

```bash
# Tạo virtual environment
python -m venv venv

# Activate
source venv/bin/activate  # Mac/Linux
# venv\Scripts\activate   # Windows
```

### Bước 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Bước 3: Setup PostgreSQL Database

```bash
# Tạo database
createdb blog_db

# Hoặc với psql
psql -U postgres
CREATE DATABASE blog_db;
CREATE USER blog_user WITH PASSWORD 'blog_password';
GRANT ALL PRIVILEGES ON DATABASE blog_db TO blog_user;
```

### Bước 4: Configure Environment

```bash
# Copy .env.example to .env
cp .env.example .env

# Edit .env với database credentials
```

### Bước 5: Run Migrations

```bash
python manage.py migrate
```

### Bước 6: Create Superuser

```bash
python manage.py createsuperuser
```

### Bước 7: Run Development Server

```bash
python manage.py runserver
```

Truy cập http://localhost:8000

## 📁 Project Structure

```
simple_blog/
├── blog_project/          # Django project settings
│   ├── __init__.py
│   ├── settings.py       # Project settings
│   ├── urls.py           # Main URL configuration
│   ├── wsgi.py           # WSGI application
│   └── asgi.py           # ASGI application
├── blog/                  # Blog application
│   ├── migrations/        # Database migrations
│   ├── templates/blog/    # HTML templates
│   ├── __init__.py
│   ├── admin.py          # Admin configuration
│   ├── apps.py           # App configuration
│   ├── forms.py          # Forms definition
│   ├── models.py         # Database models
│   ├── urls.py           # App URL patterns
│   └── views.py          # View functions
├── static/css/           # Static files (CSS)
├── manage.py             # Django management script
├── requirements.txt      # Python dependencies
├── Dockerfile            # Docker configuration
├── docker-compose.yml    # Docker Compose configuration
├── entrypoint.sh         # Docker entrypoint script
├── .env                  # Environment variables
└── README.md             # This file
```

## 🎯 Features

### 1. Post Management

- ✅ Create new blog posts
- ✅ View post list với pagination (10 posts/page)
- ✅ View post detail với related posts
- ✅ Edit posts (only author)
- ✅ Delete posts (only author)
- ✅ Draft và Published status
- ✅ Auto-generate slug từ title
- ✅ Auto-generate excerpt từ content

### 2. Category Management

- ✅ Create categories
- ✅ View category list
- ✅ View posts by category
- ✅ Edit categories
- ✅ Delete categories
- ✅ Auto-generate slug từ name
- ✅ Show post count per category

### 3. User Features

- ✅ User authentication
- ✅ Post ownership (only author can edit/delete)
- ✅ Staff users have full permissions
- ✅ Public can view published posts

### 4. Admin Panel

- ✅ Customized admin interface
- ✅ Search và filters
- ✅ Bulk actions
- ✅ Inline editing
- ✅ Date hierarchy

### 5. UI/UX

- ✅ Responsive design
- ✅ Clean và modern interface
- ✅ Success/error messages
- ✅ Form validation feedback
- ✅ Related posts suggestion

## 🔧 Django Commands

```bash
# Run migrations
python manage.py migrate

# Create migrations
python manage.py makemigrations

# Create superuser
python manage.py createsuperuser

# Run development server
python manage.py runserver

# Django shell
python manage.py shell

# Collect static files
python manage.py collectstatic

# Run tests
python manage.py test blog

# Check for issues
python manage.py check
```

## 📝 Models

### Category Model

```python
- name: CharField(max_length=100, unique=True)
- slug: SlugField(max_length=100, unique=True)
- description: TextField(blank=True)
- created_at: DateTimeField(auto_now_add=True)
```

### Post Model

```python
- title: CharField(max_length=200)
- slug: SlugField(max_length=200, unique=True)
- author: ForeignKey(User, on_delete=CASCADE)
- category: ForeignKey(Category, on_delete=SET_NULL, null=True)
- content: TextField()
- excerpt: CharField(max_length=300, blank=True)
- status: CharField(choices=['draft', 'published'])
- created_at: DateTimeField(auto_now_add=True)
- updated_at: DateTimeField(auto_now=True)
```

## 🌐 URLs

```
/                              # Post list (home)
/post/<slug>/                  # Post detail
/post/create/                  # Create post (login required)
/post/<slug>/edit/             # Edit post (login required)
/post/<slug>/delete/           # Delete post (login required)
/categories/                   # Category list
/category/<slug>/              # Category detail
/category/create/              # Create category (login required)
/category/<slug>/edit/         # Edit category (login required)
/category/<slug>/delete/       # Delete category (login required)
/admin/                        # Admin panel
```

## 🧪 Testing

Project này bao gồm tests cho models, views, và forms.

```bash
# Run all tests
docker-compose exec web python manage.py test

# Run specific app tests
docker-compose exec web python manage.py test blog

# Run with verbose output
docker-compose exec web python manage.py test --verbosity=2
```

## 🐛 Troubleshooting

### Docker Issues

**Problem**: Container won't start
```bash
# Check logs
docker-compose logs web
docker-compose logs db

# Rebuild from scratch
docker-compose down -v
docker-compose up --build
```

**Problem**: Database connection error
```bash
# Ensure database is healthy
docker-compose ps

# Restart services
docker-compose restart
```

### Local Development Issues

**Problem**: Import errors
```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Reinstall requirements
pip install -r requirements.txt
```

**Problem**: Migration errors
```bash
# Reset migrations (development only!)
python manage.py migrate blog zero
python manage.py makemigrations blog
python manage.py migrate
```

## 📚 Learning Resources

### Django Documentation
- Official Docs: https://docs.djangoproject.com/
- Tutorial: https://docs.djangoproject.com/en/4.2/intro/tutorial01/
- Models: https://docs.djangoproject.com/en/4.2/topics/db/models/
- Views: https://docs.djangoproject.com/en/4.2/topics/http/views/
- Forms: https://docs.djangoproject.com/en/4.2/topics/forms/

### Best Practices
- Use virtual environments
- Write meaningful commit messages
- Test your code regularly
- Keep dependencies updated
- Use environment variables for sensitive data

## 🎓 Day 1 Learning Objectives

Sau khi hoàn thành project này, bạn đã học được:

1. ✅ Setup Django project và app
2. ✅ Define models với relationships
3. ✅ Create và apply migrations
4. ✅ Implement CRUD operations
5. ✅ Use Django forms với validation
6. ✅ Work với templates và template inheritance
7. ✅ Configure URLs và routing
8. ✅ Customize Django admin
9. ✅ Handle user authentication
10. ✅ Deploy với Docker

## 🔜 Next Steps

Day 2 sẽ học:
- Class-Based Views (CBV)
- Advanced Forms
- File uploads
- User registration
- Password reset
- Email notifications

## 👨‍💻 Author

Day 1 Django Training Project
2025 - Simple Blog Application

## 📄 License

This project is for educational purposes only.
