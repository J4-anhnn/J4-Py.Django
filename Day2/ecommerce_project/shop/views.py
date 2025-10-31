from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    """Home page view"""
    return HttpResponse("<h1>E-commerce Shop - Home Page</h1><p>Access admin at <a href='/admin'>/admin</a></p>")
