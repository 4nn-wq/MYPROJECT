from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

from .models import (
    PRODUCT,
    REVIEW
)




class RegisterForm(UserCreationForm):

    email = forms.EmailField(required=True)

    ROLE_CHOICES = [
        ("buyer", "Buyer"),
        ("farmer", "Farmer"),
    ]

    role = forms.ChoiceField(
        choices=ROLE_CHOICES,
        widget=forms.RadioSelect
    )

    class Meta:
        model = User
        fields = (
            "username",
            "email",
            "password1",
            "password2",
            "role",
        )




class ProductForm(forms.ModelForm):

    class Meta:

        model = PRODUCT

        fields = [

            "name",

            "description",

            "price",

            "image",

            "available",

            "category",

            "quantity",

            "unit",

            "county",

            "delivery_option",

        ]




class ReviewForm(forms.ModelForm):

    class Meta:

        model = REVIEW

        fields = [

            "rating",

            "comment",

        ]