# Day 4 - Quick Start Guide

## 🚀 Getting Started

### 1. Navigate to Project Directory
```bash
cd /Users/user/Documents/Day4/ecommerce_shop
```

### 2. Build and Start Docker Containers
```bash
docker-compose up --build -d
```

This will:
- Build the Django web application
- Start PostgreSQL database
- Run migrations automatically
- Create static file directories

### 3. Create Superuser (Admin Account)
```bash
docker-compose exec web python manage.py createsuperuser
```

Follow the prompts to create your admin account.

### 4. Seed Database with Sample Data
```bash
docker-compose exec web python manage.py seed_data
```

This will populate your database with:
- 6 product categories (Electronics, Clothing, Books, Home & Kitchen, Sports, Toys)
- 20+ sample products with realistic data

### 5. Access the Application

**Frontend:** http://localhost:8003

**Admin Panel:** http://localhost:8003/admin

### 6. Test Responsive Design

Open the application in your browser and test responsiveness:

- **Mobile view:** Open DevTools (F12), toggle device toolbar, select mobile device
- **Tablet view:** Select iPad or similar tablet device
- **Desktop view:** Full browser window

## 📱 Features to Test

### Template Features
- ✅ Template inheritance (base.html → all pages)
- ✅ Template tags (for loops, if conditions, url tags)
- ✅ Template filters (currency, date formatting, linebreaks)
- ✅ Custom template tags (featured products)
- ✅ Template includes (product cards, navbar, footer)

### Responsive Design
- ✅ Mobile-first CSS approach
- ✅ Collapsible navigation menu (mobile)
- ✅ Responsive product grid (1→2→3→4 columns)
- ✅ Flexible layouts with CSS Grid and Flexbox
- ✅ Touch-friendly buttons and links

### Functionality
- ✅ Product listing with pagination
- ✅ Product search and filtering
- ✅ Product detail pages with related products
- ✅ Category browsing
- ✅ Add to cart interaction (frontend only)
- ✅ Dynamic cart counter

## 🛠️ Useful Commands

### View Logs
```bash
docker-compose logs -f web
```

### Run Migrations
```bash
docker-compose exec web python manage.py makemigrations
docker-compose exec web python manage.py migrate
```

### Access Django Shell
```bash
docker-compose exec web python manage.py shell
```

### Stop Containers
```bash
docker-compose down
```

### Restart Containers
```bash
docker-compose restart
```

## 📂 Project Structure Overview

```
ecommerce_shop/
├── shop/                          # Main Django app
│   ├── models.py                  # Category and Product models
│   ├── views.py                   # View functions
│   ├── context_processors.py     # Cart count context processor
│   ├── templatetags/
│   │   └── shop_tags.py          # Custom template tags & filters
│   └── templates/
│       ├── base.html             # Base template
│       ├── shop/
│       │   ├── home.html         # Homepage
│       │   ├── product_list.html # Product listing
│       │   ├── product_detail.html # Product detail
│       │   └── partials/         # Reusable components
│       │       ├── navbar.html
│       │       ├── footer.html
│       │       └── product_card.html
├── static/
│   ├── css/
│   │   ├── base.css              # Mobile-first base styles
│   │   └── responsive.css        # Tablet/desktop breakpoints
│   └── js/
│       └── main.js               # JavaScript interactivity
└── media/                         # User uploaded files
```

## 🎯 Learning Objectives

By completing this exercise, you will learn:

1. **Django Template Language (DTL)**
   - Template inheritance with extends and blocks
   - Template tags (if, for, url, include, load)
   - Built-in filters (date, linebreaks, default)
   - Custom template tags and filters

2. **Static Files Management**
   - Organizing CSS and JavaScript files
   - Using {% static %} template tag
   - Serving static files in development

3. **Media Files Handling**
   - Configuring media file uploads
   - Displaying uploaded images
   - Using ImageField in models

4. **Responsive Web Design**
   - Mobile-first CSS approach
   - CSS Grid and Flexbox layouts
   - Media queries for breakpoints
   - Touch-friendly UI elements

5. **Frontend Integration**
   - Linking CSS and JavaScript
   - Event handling with vanilla JavaScript
   - Dynamic content updates
   - Responsive navigation

## 💡 Tips

- Use browser DevTools to inspect elements and test responsive design
- Check the console for JavaScript errors
- Examine the Django debug toolbar for SQL queries and template rendering
- Try modifying CSS variables in base.css to customize colors
- Add your own products through the admin panel

## 📚 Additional Resources

- [Django Template Language Documentation](https://docs.djangoproject.com/en/4.2/ref/templates/language/)
- [MDN CSS Grid Guide](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Grid_Layout)
- [MDN Responsive Design](https://developer.mozilla.org/en-US/docs/Learn/CSS/CSS_layout/Responsive_Design)

## ❓ Troubleshooting

### Port Already in Use
If port 8003 is already in use, modify `docker-compose.yml`:
```yaml
ports:
  - "8004:8000"  # Change external port
```

### Static Files Not Loading
```bash
docker-compose exec web python manage.py collectstatic --noinput
```

### Database Connection Error
```bash
docker-compose down -v  # Remove volumes
docker-compose up --build -d
```

---

**Happy Coding! 🎉**
