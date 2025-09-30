from django.forms import ModelForm
from .models import *


class Customer_form(ModelForm):
    class Meta:
        model = Customer
        fields = "__all__"
 