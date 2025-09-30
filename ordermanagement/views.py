from django.shortcuts import render, redirect
from .models import *
from .forms import *

# Create your views here.


# def Home(request):

#     return render(request, "index.html")


def CustomerList(request):
    context = {"allcustomer": Customer.objects.all()}
    return render(request, "customer.html", context)


def CustomerAdd(request):
    context = {"custosmer_form": Customer_form()}
    if request.method == "POST":
        # print(request.POST)
        customerForm = Customer_form(request.POST)
        if customerForm.is_valid:
            customerForm.save()
    return render(request, "customeradd.html", context)


def CustomerUpdate(request, id):
    select_customer = Customer.objects.get(id=id)
    print(select_customer)
    context = {"custosmer_form": Customer_form(instance=select_customer)}
    if request.method == "POST":
        customerForm = Customer_form(request.POST, instance=select_customer)
        if customerForm.is_valid:
            customerForm.save()
            return redirect('customer')

    return render(request, "customeradd.html", context)


def CustomerDelete(request, id):
    select_customer = Customer.objects.get(id=id)
    select_customer.delete()
    return redirect("customer")
