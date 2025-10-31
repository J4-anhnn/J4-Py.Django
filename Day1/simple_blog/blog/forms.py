"""
Blog forms for Post and Category
"""
from django import forms
from .models import Post, Category


class PostForm(forms.ModelForm):
    """Form for creating and updating posts"""
    
    class Meta:
        model = Post
        fields = ['title', 'category', 'content', 'excerpt', 'status']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter post title'
            }),
            'category': forms.Select(attrs={
                'class': 'form-control'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 10,
                'placeholder': 'Write your post content here...'
            }),
            'excerpt': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Short summary (max 300 characters)'
            }),
            'status': forms.Select(attrs={
                'class': 'form-control'
            }),
        }
    
    def clean_title(self):
        """Validate title is unique"""
        title = self.cleaned_data.get('title')
        if title:
            # Check if title exists (excluding current instance if updating)
            qs = Post.objects.filter(title=title)
            if self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise forms.ValidationError('A post with this title already exists.')
        return title
    
    def clean_content(self):
        """Validate content has minimum length"""
        content = self.cleaned_data.get('content')
        if content and len(content) < 100:
            raise forms.ValidationError('Content must be at least 100 characters long.')
        return content
    
    def clean_excerpt(self):
        """Validate excerpt length"""
        excerpt = self.cleaned_data.get('excerpt')
        if excerpt and len(excerpt) > 300:
            raise forms.ValidationError('Excerpt cannot exceed 300 characters.')
        return excerpt


class CategoryForm(forms.ModelForm):
    """Form for creating and updating categories"""
    
    class Meta:
        model = Category
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter category name'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Category description (optional)'
            }),
        }
    
    def clean_name(self):
        """Validate category name is unique"""
        name = self.cleaned_data.get('name')
        if name:
            # Check if name exists (excluding current instance if updating)
            qs = Category.objects.filter(name=name)
            if self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise forms.ValidationError('A category with this name already exists.')
        return name
