from django import template
from shop.models import Product

register = template.Library()


@register.filter
def currency(value):
    """Format price as currency"""
    try:
        return f"${float(value):,.2f}"
    except (ValueError, TypeError):
        return value


@register.simple_tag
def get_featured_products(count=4):
    """Get featured products"""
    return Product.objects.filter(is_featured=True, is_active=True)[:count]


@register.inclusion_tag('shop/partials/product_card.html')
def product_card(product):
    """Render product card"""
    return {'product': product}
