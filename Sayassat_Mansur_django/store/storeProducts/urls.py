from django.urls import path 

from storeProducts.views import index, products, basket_add, basket_remove, product_detail
app_name = 'storeProducts'

urlpatterns = [
    path('', index, name='index'),
    path('products/', products, name='products'),
    path('products/category/<int:category_id>/', products, name='category'),
    path('products/page/<int:page_number>/', products, name='paginator'),
    path('basket/add/<int:product_id>/', basket_add, name='basket_add'),
    path('basket/remove/<int:basket_id>/', basket_remove, name='basket_remove'),
    path('product/<int:product_id>/', product_detail, name='details'),
    path('products/category/<int:category_id>/paginator/<int:page_number>/', products, name='category_page')
]