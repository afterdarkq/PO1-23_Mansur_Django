from django.shortcuts import render, HttpResponseRedirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from storeProducts.models import Product, ProductCategory, Basket
from django.core.paginator import Paginator
from .models import Product

def index(request):
    context = {
        'title': 'Store',
        'welcome_message': 'Welcome to my Store!'
    }
    return render(request, 'storeProducts/index.html', context)

def products(request, category_id=None, page_number=1):
    products = Product.objects.filter(category_id=category_id) if category_id else Product.objects.all()

    per_page = 3
    paginator = Paginator(products, per_page)
    products_paginator = paginator.page(page_number)
    context = {
        'title': 'Store - Products', 
        'categories': ProductCategory.objects.all(),
        'products': products_paginator,
        'category_id': category_id,
    }
    return render(request, 'storeProducts/products.html', context)


@login_required
def basket_add(request, product_id):
    product = Product.objects.get(id=product_id)
    baskets = Basket.objects.filter(user=request.user, product=product)
    
    if not baskets.exists():
        Basket.objects.create(user=request.user, product=product, quantity=1)
    else:
        basket = baskets.first()
        basket.quantity += 1
        basket.save()
    return HttpResponseRedirect(request.META['HTTP_REFERER'])

@login_required
def basket_remove(request, basket_id):
    basket = Basket.objects.get(id=basket_id)
    basket.delete()
    return HttpResponseRedirect(request.META['HTTP_REFERER'])

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'storeProducts/details.html', {'product': product})