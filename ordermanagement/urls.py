from django.urls import path
from . import views

urlpatterns = [
    # path("", views.Home, name="orderhome"),
    path("get/", views.CustomerList, name="customer"),
    path("add/", views.CustomerAdd, name="addcustomer"),
    path("delete/<int:id>", views.CustomerDelete, name="deletecustomer"),
    path("update/<int:id>", views.CustomerUpdate, name="updatecustomer"),
]
