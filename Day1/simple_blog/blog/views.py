"""
Blog views - Function-Based Views for CRUD operations
"""
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from .models import Post, Category
from .forms import PostForm, CategoryForm


# ============================================================================
# POST VIEWS
# ============================================================================

def post_list(request):
    """List all published posts with pagination"""
    post_list = Post.objects.filter(status='published').select_related('author', 'category')
    
    # Pagination
    paginator = Paginator(post_list, 10)
    page_number = request.GET.get('page')
    posts = paginator.get_page(page_number)
    
    # Get categories for sidebar
    categories = Category.objects.all()
    
    context = {
        'posts': posts,
        'categories': categories,
    }
    return render(request, 'blog/post_list.html', context)


def post_detail(request, slug):
    """Display a single post"""
    post = get_object_or_404(Post, slug=slug, status='published')
    
    # Get related posts from same category
    related_posts = Post.objects.filter(
        category=post.category,
        status='published'
    ).exclude(id=post.id)[:3]
    
    context = {
        'post': post,
        'related_posts': related_posts,
    }
    return render(request, 'blog/post_detail.html', context)


@login_required
def post_create(request):
    """Create a new post"""
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, f'Post "{post.title}" created successfully!')
            return redirect('blog:post_detail', slug=post.slug)
    else:
        form = PostForm()
    
    context = {
        'form': form,
        'action': 'Create',
    }
    return render(request, 'blog/post_form.html', context)


@login_required
def post_update(request, slug):
    """Update an existing post"""
    post = get_object_or_404(Post, slug=slug)
    
    # Only author can edit their own posts
    if post.author != request.user and not request.user.is_staff:
        messages.error(request, 'You can only edit your own posts.')
        return redirect('blog:post_detail', slug=post.slug)
    
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, f'Post "{post.title}" updated successfully!')
            return redirect('blog:post_detail', slug=post.slug)
    else:
        form = PostForm(instance=post)
    
    context = {
        'form': form,
        'post': post,
        'action': 'Update',
    }
    return render(request, 'blog/post_form.html', context)


@login_required
def post_delete(request, slug):
    """Delete a post"""
    post = get_object_or_404(Post, slug=slug)
    
    # Only author can delete their own posts
    if post.author != request.user and not request.user.is_staff:
        messages.error(request, 'You can only delete your own posts.')
        return redirect('blog:post_detail', slug=post.slug)
    
    if request.method == 'POST':
        post_title = post.title
        post.delete()
        messages.success(request, f'Post "{post_title}" deleted successfully!')
        return redirect('blog:post_list')
    
    context = {
        'post': post,
    }
    return render(request, 'blog/post_confirm_delete.html', context)


# ============================================================================
# CATEGORY VIEWS
# ============================================================================

def category_list(request):
    """List all categories"""
    categories = Category.objects.all()
    
    context = {
        'categories': categories,
    }
    return render(request, 'blog/category_list.html', context)


def category_detail(request, slug):
    """Show posts in a category"""
    category = get_object_or_404(Category, slug=slug)
    post_list = Post.objects.filter(
        category=category,
        status='published'
    ).select_related('author')
    
    # Pagination
    paginator = Paginator(post_list, 10)
    page_number = request.GET.get('page')
    posts = paginator.get_page(page_number)
    
    context = {
        'category': category,
        'posts': posts,
    }
    return render(request, 'blog/category_detail.html', context)


@login_required
def category_create(request):
    """Create a new category"""
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save()
            messages.success(request, f'Category "{category.name}" created successfully!')
            return redirect('blog:category_detail', slug=category.slug)
    else:
        form = CategoryForm()
    
    context = {
        'form': form,
        'action': 'Create',
    }
    return render(request, 'blog/category_form.html', context)


@login_required
def category_update(request, slug):
    """Update an existing category"""
    category = get_object_or_404(Category, slug=slug)
    
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, f'Category "{category.name}" updated successfully!')
            return redirect('blog:category_detail', slug=category.slug)
    else:
        form = CategoryForm(instance=category)
    
    context = {
        'form': form,
        'category': category,
        'action': 'Update',
    }
    return render(request, 'blog/category_form.html', context)


@login_required
def category_delete(request, slug):
    """Delete a category"""
    category = get_object_or_404(Category, slug=slug)
    
    if request.method == 'POST':
        category_name = category.name
        category.delete()
        messages.success(request, f'Category "{category_name}" deleted successfully!')
        return redirect('blog:category_list')
    
    context = {
        'category': category,
    }
    return render(request, 'blog/category_confirm_delete.html', context)
