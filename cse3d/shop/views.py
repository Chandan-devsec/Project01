from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return render(request, 'shop/home.html')

def about(request):
    return render(request, 'shop/about.html')

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        # Here you can handle the form data, e.g., save it to the database or send an email
        return HttpResponse("Thank you for contacting us!")
    return render(request, 'shop/contact.html')


def product_list(request):
    return render(request, 'shop/product_list.html')

def product_detail(request, product_id):
    return render(request, 'shop/product_detail.html', {'product_id': product_id})

def jewelry_category(request, category):
    return render(request, 'shop/jewelry_category.html', {'category': category})