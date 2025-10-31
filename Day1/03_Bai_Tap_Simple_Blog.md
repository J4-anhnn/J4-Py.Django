# Bài Tập Day 1: Simple Django Blog
## CRUD Application với Django

---

## Mục Tiêu Học Tập

Sau khi hoàn thành bài tập này, bạn sẽ có thể:

1. ✅ Tạo và cấu hình Django project từ đầu
2. ✅ Định nghĩa Models với relationships
3. ✅ Tạo và áp dụng migrations
4. ✅ Implement CRUD operations (Create, Read, Update, Delete)
5. ✅ Sử dụng Django templates với inheritance
6. ✅ Configure URLs và routing
7. ✅ Làm việc với Django Admin
8. ✅ Implement basic styling với CSS

---

## Yêu Cầu Bài Tập

### 1. Models

Tạo 2 models: **Category** và **Post**

#### Category Model
```python
- name: CharField, max 100 ký tự, unique
- slug: SlugField, max 100 ký tự, unique
- description: TextField, có thể để trống
- created_at: DateTimeField, tự động set khi tạo
```

#### Post Model
```python
- title: CharField, max 200 ký tự
- slug: SlugField, max 200 ký tự, unique
- author: ForeignKey to User
- category: ForeignKey to Category (nullable)
- content: TextField
- excerpt: CharField, max 300 ký tự (tóm tắt ngắn)
- status: CharField với choices ['draft', 'published']
- created_at: DateTimeField, tự động set
- updated_at: DateTimeField, tự động update
```

### 2. Views (Function-Based Views)

Implement các views sau:

#### a. List Views
- `post_list`: Hiển thị tất cả posts đã publish, có pagination (10 posts/page)
- `category_list`: Hiển thị tất cả categories

#### b. Detail Views
- `post_detail`: Hiển thị chi tiết một post
- `category_detail`: Hiển thị category và các posts thuộc category đó

#### c. Create Views
- `post_create`: Form tạo post mới
- `category_create`: Form tạo category mới

#### d. Update Views
- `post_update`: Form chỉnh sửa post
- `category_update`: Form chỉnh sửa category

#### e. Delete Views
- `post_delete`: Xác nhận và xóa post
- `category_delete`: Xác nhận và xóa category

### 3. Templates

Tạo template structure:

```
blog/templates/blog/
├── base.html                 # Base template
├── post_list.html           # List all posts
├── post_detail.html         # Post detail
├── post_form.html           # Create/Edit post
├── post_confirm_delete.html # Confirm delete post
├── category_list.html       # List categories
├── category_detail.html     # Category detail
├── category_form.html       # Create/Edit category
└── category_confirm_delete.html  # Confirm delete category
```

#### Template Requirements:
- ✅ Sử dụng template inheritance (extends base.html)
- ✅ Navigation menu trong base.html
- ✅ Display messages (success, error)
- ✅ Pagination cho post list
- ✅ Form validation errors

### 4. URLs

Configure URLs với namespace `blog`:

```
/                              -> post_list
/post/<slug>/                  -> post_detail
/post/create/                  -> post_create
/post/<slug>/edit/             -> post_update
/post/<slug>/delete/           -> post_delete
/categories/                   -> category_list
/category/<slug>/              -> category_detail
/category/create/              -> category_create
/category/<slug>/edit/         -> category_update
/category/<slug>/delete/       -> category_delete
```

### 5. Django Admin

Configure admin panel:

#### Category Admin
- Display: name, slug, created_at
- Search: name
- Filters: created_at
- Prepopulated: slug from name

#### Post Admin
- Display: title, author, category, status, created_at
- Search: title, content
- Filters: status, category, created_at
- Prepopulated: slug from title
- List editable: status

### 6. Forms

Tạo ModelForms:

#### PostForm
- Fields: title, category, content, excerpt, status
- Widgets: Textarea cho content và excerpt
- Validation: title phải unique, content tối thiểu 100 ký tự

#### CategoryForm
- Fields: name, description
- Validation: name phải unique

### 7. Static Files và Styling

Tạo basic CSS:

```
blog/static/blog/css/
└── style.css
```

#### Style Requirements:
- ✅ Responsive layout
- ✅ Navigation bar
- ✅ Card-style cho posts
- ✅ Form styling
- ✅ Button styles
- ✅ Message alerts styling

---

## Hướng Dẫn Thực Hiện

### Bước 1: Setup Project

```bash
# Tạo virtual environment
python -m venv venv
source venv/bin/activate  # Mac/Linux
# venv\Scripts\activate   # Windows

# Install Django
pip install django
pip freeze > requirements.txt

# Tạo project
django-admin startproject blog_project .

# Tạo app
python manage.py startapp blog

# Register app trong settings.py
```

### Bước 2: Tạo Models

```bash
# Edit blog/models.py
# Tạo Category và Post models

# Tạo migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate
```

### Bước 3: Configure Admin

```bash
# Edit blog/admin.py
# Register models và customize admin

# Tạo superuser
python manage.py createsuperuser
```

### Bước 4: Tạo Forms

```bash
# Tạo blog/forms.py
# Tạo PostForm và CategoryForm
```

### Bước 5: Implement Views

```bash
# Edit blog/views.py
# Implement tất cả views
```

### Bước 6: Configure URLs

```bash
# Tạo blog/urls.py
# Edit blog_project/urls.py để include blog URLs
```

### Bước 7: Tạo Templates

```bash
# Tạo thư mục templates/blog/
# Tạo tất cả template files
```

### Bước 8: Add Static Files

```bash
# Tạo blog/static/blog/css/style.css
# Add CSS styling
```

### Bước 9: Testing

```bash
# Test tất cả CRUD operations
# Test pagination
# Test form validation
# Test admin panel
```

---

## Evaluation Criteria

### Functionality (60%)
- ✅ Models hoạt động đúng (10%)
- ✅ CRUD operations hoạt động (30%)
- ✅ Form validation (10%)
- ✅ Pagination hoạt động (10%)

### Code Quality (20%)
- ✅ Code organization
- ✅ Naming conventions
- ✅ Comments và documentation
- ✅ DRY principle

### UI/UX (10%)
- ✅ User-friendly interface
- ✅ Responsive design
- ✅ Good styling

### Admin Panel (10%)
- ✅ Proper configuration
- ✅ Search và filters
- ✅ List display

---

## Bonus Features (Optional)

Nếu hoàn thành basic requirements, thêm các features:

### 1. Search Functionality
- Search posts by title và content
- Filter posts by category
- Filter posts by status

### 2. Enhanced Features
- Post view counter
- Recently updated posts
- Popular categories (posts count)

### 3. Better UI
- Bootstrap integration
- Improved styling
- Better form layouts

### 4. Image Upload
- Featured image cho posts
- Image preview trong admin
- Image display trong templates

---

## Example Code Snippets

### Model Example

```python
from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
```

### View Example

```python
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Post, Category
from .forms import PostForm

def post_list(request):
    post_list = Post.objects.filter(status='published').order_by('-created_at')
    paginator = Paginator(post_list, 10)
    page_number = request.GET.get('page')
    posts = paginator.get_page(page_number)
    return render(request, 'blog/post_list.html', {'posts': posts})

def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Post created successfully!')
            return redirect('blog:post_detail', slug=post.slug)
    else:
        form = PostForm()
    return render(request, 'blog/post_form.html', {'form': form})
```

### Template Example

```html
{% extends 'blog/base.html' %}

{% block title %}{{ post.title }} - Blog{% endblock %}

{% block content %}
<article class="post-detail">
    <h1>{{ post.title }}</h1>
    <div class="meta">
        <span>By {{ post.author.username }}</span> |
        <span>{{ post.created_at|date:"M d, Y" }}</span> |
        <span>Category: 
            <a href="{% url 'blog:category_detail' post.category.slug %}">
                {{ post.category.name }}
            </a>
        </span>
    </div>
    <div class="content">
        {{ post.content|linebreaks }}
    </div>
    <div class="actions">
        <a href="{% url 'blog:post_update' post.slug %}" class="btn">Edit</a>
        <a href="{% url 'blog:post_delete' post.slug %}" class="btn btn-danger">Delete</a>
        <a href="{% url 'blog:post_list' %}" class="btn">Back to List</a>
    </div>
</article>
{% endblock %}
```

---

## Resources

### Django Documentation
- Models: https://docs.djangoproject.com/en/4.2/topics/db/models/
- Views: https://docs.djangoproject.com/en/4.2/topics/http/views/
- Templates: https://docs.djangoproject.com/en/4.2/topics/templates/
- Forms: https://docs.djangoproject.com/en/4.2/topics/forms/

### Learning Tips
1. Đọc kỹ error messages
2. Use Django shell để test queries
3. Check admin panel sau mỗi model change
4. Test từng feature sau khi implement
5. Commit code thường xuyên

---

## Submission Checklist

Trước khi submit, kiểm tra:

- [ ] Tất cả models đã tạo và migrated
- [ ] CRUD operations hoạt động cho Post và Category
- [ ] Admin panel configured và hoạt động
- [ ] Templates được tạo và styled
- [ ] URLs configured đúng
- [ ] Forms validation hoạt động
- [ ] Pagination hoạt động
- [ ] Messages hiển thị đúng
- [ ] Code clean và có comments
- [ ] README.md với hướng dẫn chạy project
- [ ] requirements.txt updated

---

## Timeline

**Thời gian đề xuất: 4-6 giờ**

- Setup & Models: 1 giờ
- Views & URLs: 1.5 giờ
- Templates: 1.5 giờ
- Styling & Admin: 1 giờ
- Testing & Polish: 1 giờ

---

## Support

Nếu gặp khó khăn:
1. Check error messages carefully
2. Read Django documentation
3. Use Django shell to debug
4. Ask instructor for help

Good luck! 🚀
