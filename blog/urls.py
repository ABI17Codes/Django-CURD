from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path("", views.Home, name="home"),
    path("profile/", views.Profile, name="profile"),
    path("about/", views.About, name="about"),
    path("add/", views.AddProduct, name="addproduct"),
    path("get/", views.GetProduct, name="product"),
    path("update/<int:id>/", views.UpdateProduct, name="updateproduct"),
    path("delete/<int:id>/", views.DeleteProduct, name="deleteproduct")
]
