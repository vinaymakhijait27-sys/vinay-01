from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect
from django.contrib.auth import login,authenticate
from django.contrib.auth.forms import AuthenticationForm
from .models import login
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect, get_object_or_404

from .models import Products
from .forms import ProductForm


# def index_view(request):
#     return render(request, 'myapp\home.html')

def product_list(request):
    products = Products.objects.all()
    return render(request, 'myapp/product_list.html', {'products': products})

from django.contrib.auth import logout
from django.shortcuts import redirect

from django.shortcuts import render
from .models import Products


# def dashboard(request):
#     total_computers = Product.objects.count()
#     under_AMC = Product.objects.filter(status='working').count()
#     out_of_AMC = Product.objects.filter(status='repair').count()
#     disposed = Product.objects.filter(status='disposed').count()

#     context = {
#         'total_computers': total_computers,
#         'under_AMC': under_AMC,
#         'out_of_AMC': out_of_AMC,
#         'disposed': disposed
#     }
#     return render(request, 'myapp/dashboard.html', context)

def dashboard(request):
    return render(request, 'myapp/dashboard.html', {
        'total_computers': 999
    })

def logout_view(request):
    logout(request)
    return redirect('login')  # 'login' is the name in urls.py

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('dashboard')  # use name of home URL
            else:
                messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'myapp/login.html', {'form': form})



def dashboard(request):
    return render(request, 'myapp/dashboard.html')


def home_page(request):
    return render(request,'myapp/home_page.html')

def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('product_list')
            
    else:
        form = ProductForm()

    return render(request, 'myapp/add_product.html', {'form': form}) 

def edit_product(request, registration_number):
    product = get_object_or_404(Products, registration_number=registration_number)

    if request.method == "POST":
        # handle form submission
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm(instance=product)

    return render(request, "myapp/edit_product.html", {"form": form})

def delete_product(request, registration_number):
    product = get_object_or_404(Products, registration_number=registration_number)
    
    if request.method == 'POST':
        product.delete()
        return redirect('product_list')   # redirect back to list after delete
    
    return render(request, 'myapp/confirm_delete.html', {'product': product})
    
