from django.shortcuts import render,redirect
from .models import Product
from .forms import ProductForm
from django.shortcuts import render, get_object_or_404, redirect
from .models import Product


# Create your views here.
def list_products(request):

    products = Product.objects.all()
    return render (request, "catalogue/product_list.html",
    {"products": products})

def product_detail(request,id):
    product = Product.objects.get(id=id)
    return render (request, "catalogue/product_detail.html",
    {"product": product})

def create_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'catalogue/product_form.html', {'form': form})

def add_to_cart(request, id):
     cart = request.session.get('cart', {})
     if str(id) in cart:
            cart[str(id)] += 1
     else:
        cart[str(id)] = 1
     request.session['cart'] = cart
     return redirect('cart_detail')

def cart_detail(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total_amount = sum(Product.objects.get(id=id).price * qty for id, qty in cart.items())
    for product_id, quantity in cart.items():
        product = Product.objects.get(id=product_id)
        cart_items.append({'product': product, 'quantity': quantity})
    return render(request, 'catalogue/cart_detail.html', {'cart_items': cart_items, 'total_amount': total_amount})

def remove_from_cart(request, id):
    cart = request.session.get('cart',{})
    if str(id) in cart:
        del cart[str(id)]
        request.session['cart'] = cart
    return redirect('cart_detail')               
