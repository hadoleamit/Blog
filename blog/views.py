from django.shortcuts import render
from .models import Product
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm  


def product_list(request):
    products = Product.objects.all()
    return render(request, 'blog/index.html', {'products': products})

def product_detail(request, pk):
    product = Product.objects.get(pk=pk)
    return render(request, 'blog/index2.html', {'product': product})

def home(request):
    return HttpResponse('Hello, World!')