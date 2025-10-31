# Day 4 - Practical Exercise: Responsive E-Commerce Interface

## 📋 Project Overview

Build a **Responsive Web Interface for E-Commerce System** với:
- ✅ Responsive product listing
- ✅ Product detail pages
- ✅ Category filtering
- ✅ Search functionality
- ✅ Beautiful UI with modern design
- ✅ Mobile-first approach

## 🎯 Learning Objectives

1. Apply **Django Template Language (DTL)**
2. Practice **Template Inheritance**
3. Implement **Responsive Design**
4. Use **Static Files** effectively
5. Handle **Media Files** (product images)
6. Create **Custom Template Tags**
7. Build **Frontend Components**

## 🏗️ Project Structure

```
ecommerce_shop/
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── .env
├── manage.py
├── ecommerce_shop/          # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── shop/                     # Main app
│   ├── models.py            # Product, Category models
│   ├── views.py             # Product list, detail views
│   ├── urls.py
│   ├── templatetags/
│   │   └── shop_tags.py     # Custom tags
│   ├── templates/
│   │   ├── base.html
│   │   ├── home.html
│   │   └── shop/
│   │       ├── product_list.html
│   │       ├── product_detail.html
│   │       └── partials/
│   │           ├── navbar.html
│   │           ├── footer.html
│   │           └── product_card.html
│   └── static/
│       ├── css/
│       │   ├── base.css
│       │   ├── responsive.css
│       │   └── components/
│       │       ├── navbar.css
│       │       ├── product-card.css
│       │       └── footer.css
│       ├── js/
│       │   └── main.js
│       └── images/
│           └── placeholder.png
└── media/                    # User uploaded images
    └── products/
```

## 🚀 Quick Start

### 1. Build và chạy project

```bash
cd /Users/user/Documents/Day4/ecommerce_shop
docker-compose up --build
```

### 2. Access Application

- **Homepage**: http://localhost:8003
- **Products**: http://localhost:8003/products/
- **Admin**: http://localhost:8003/admin/

### 3. Create Sample Data

```bash
docker-compose exec web python manage.py createsuperuser
# Username: admin
# Password: admin

# Login to admin and add products
```

## 📱 Features

### 1. Responsive Product Grid
- Desktop: 4 columns
- Tablet: 2 columns  
- Mobile: 1 column
- Grid with CSS Grid Layout

### 2. Product Cards
- Product image
- Name, price
- Category badge
- Add to cart button
- Hover effects

### 3. Product Detail
- Large product image
- Full description
- Stock status
- Related products
- Breadcrumb navigation

### 4. Navigation
- Responsive navbar
- Category dropdown
- Search bar
- Mobile hamburger menu

### 5. Filtering & Search
- Filter by category
- Search by name
- Sort by price
- Pagination

## 🎨 Design Features

### Colors
- Primary: `#3b82f6` (Blue)
- Secondary: `#8b5cf6` (Purple)
- Success: `#10b981` (Green)
- Danger: `#ef4444` (Red)

### Typography
- Font: Inter, system-ui, sans-serif
- Headings: Bold, larger sizes
- Body: Regular, 16px base

### Components
- Cards with shadow and hover effects
- Buttons with transitions
- Responsive images
- Grid layouts

## 🔧 Technologies

- **Django 4.2.7** - Backend framework
- **PostgreSQL 15** - Database
- **Docker** - Containerization
- **CSS Grid & Flexbox** - Layouts
- **Vanilla JavaScript** - Interactivity

## 📝 Tasks Checklist

### Basic (Required)
- [ ] Setup Docker environment
- [ ] Create Product & Category models
- [ ] Product list view with pagination
- [ ] Product detail view
- [ ] Base template with navbar & footer
- [ ] Responsive CSS
- [ ] Product cards component

### Intermediate (Recommended)
- [ ] Category filtering
- [ ] Search functionality
- [ ] Custom template tags
- [ ] Media file handling
- [ ] Related products
- [ ] Breadcrumbs
- [ ] Loading animations

### Advanced (Optional)
- [ ] Add to cart (localStorage)
- [ ] Product wishlist
- [ ] Image lightbox
- [ ] Lazy loading images
- [ ] Infinite scroll
- [ ] Product reviews

## 🎯 What You'll Learn

1. ✅ Django Template Language (DTL)
2. ✅ Template inheritance with blocks
3. ✅ Custom template tags and filters
4. ✅ Static files organization
5. ✅ Media files handling
6. ✅ Responsive design patterns
7. ✅ CSS Grid and Flexbox
8. ✅ Mobile-first approach
9. ✅ Component-based templates
10. ✅ Modern UI/UX practices

## 💡 Tips

1. **Mobile First**: Start with mobile design, then expand
2. **Component Reuse**: Create reusable template partials
3. **Performance**: Use lazy loading for images
4. **Accessibility**: Add alt text, semantic HTML
5. **SEO**: Use proper heading hierarchy

## 📖 Resources

- [Django Templates](https://docs.djangoproject.com/en/stable/topics/templates/)
- [CSS Grid Guide](https://css-tricks.com/snippets/css/complete-guide-grid/)
- [Responsive Design](https://web.dev/responsive-web-design-basics/)

---

**Let's build something beautiful! 🚀**
