from django.urls import path
from .views import list_products
from .views import product_detail
from .views import create_product
from .views import add_to_cart, cart_detail, remove_from_cart



urlpatterns = [
    path("products/", list_products, name="product_list"),
    path("products/<int:id>/", product_detail, name="product_detail"),
    path("products/upload/", create_product, name="create_product"),
    path('add-to-cart/<int:id>/', add_to_cart, name='add_to_cart'),
    path('cart/', cart_detail, name='cart_detail'),
    path('remove-from-cart/<int:id>/', remove_from_cart, name='remove_from_cart'),
]