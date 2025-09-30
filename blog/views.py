from django.shortcuts import render, redirect
from .forms import *
from .models import *


def Home(request):

    return render(request, "index.html")


def AddProduct(request):

    context = {"product_form": Product_form()}
    if request.method == "POST":
        print(request.POST)
        productForm = Product_form(request.POST)
        if productForm.is_valid:
            productForm.save()
    return render(request, "addproduct.html", context)


def GetProduct(request):
    all_products = {"allProducts": Product.objects.all()}
    # print(all_products)
    return render(request, "product.html", all_products)


def UpdateProduct(request, id):
    select_product = Product.objects.get(id=id)
    print(select_product)
    context = {"product_form": Product_form(instance=select_product)}
    if request.method == "POST":
        productForm = Product_form(request.POST, instance=select_product)
        if productForm.is_valid:
            productForm.save()
            return redirect("product")

    return render(request, "addproduct.html", context)


def DeleteProduct(request, id):
    select_product = Product.objects.get(id=id)
    select_product.delete()

    return redirect("product")


def Profile(request):
    data = {
        "name": "Abishek",
        "age": 25,
        "hobbies": ["coding", "gaming", "reading"],
        "address": {
            "city": "Chennai",
            "state": "Tamil Nadu",
            "country": "India",
        },
    }
    return render(request, "profile.html", data)


def About(request):
    return render(request, "about.html")
