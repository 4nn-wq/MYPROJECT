from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

from .models import (
    PRODUCT,
    REVIEW
)



class RegisterForm(UserCreationForm):

    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(
            attrs={
                "class":"form-control",
                "placeholder":"Email address"
            }
        )
    )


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


        widgets = {

            "username": forms.TextInput(
                attrs={
                    "class":"form-control",
                    "placeholder":"Username"
                }
            ),

            "password1": forms.PasswordInput(
                attrs={
                    "class":"form-control",
                    "placeholder":"Password"
                }
            ),

            "password2": forms.PasswordInput(
                attrs={
                    "class":"form-control",
                    "placeholder":"Confirm password"
                }
            ),

        }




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


        widgets = {


            "name": forms.TextInput(
                attrs={
                    "class":"form-control",
                    "placeholder":"Product name"
                }
            ),


            "description": forms.Textarea(
                attrs={
                    "class":"form-control",
                    "rows":4,
                    "placeholder":"Describe your product"
                }
            ),


            "price": forms.NumberInput(
                attrs={
                    "class":"form-control",
                    "placeholder":"Price in Ksh"
                }
            ),


            "image": forms.ClearableFileInput(
                attrs={
                    "class":"form-control"
                }
            ),


            "available": forms.CheckboxInput(
                attrs={
                    "class":"form-check-input"
                }
            ),


            "category": forms.Select(
                attrs={
                    "class":"form-select"
                }
            ),


            "quantity": forms.NumberInput(
                attrs={
                    "class":"form-control",
                    "placeholder":"Quantity"
                }
            ),


            "unit": forms.TextInput(
                attrs={
                    "class":"form-control",
                    "placeholder":"kg, crates, bags..."
                }
            ),


            "county": forms.TextInput(
                attrs={
                    "class":"form-control",
                    "placeholder":"County"
                }
            ),


            "delivery_option": forms.Select(
                attrs={
                    "class":"form-select"
                }
            ),

        }





class ReviewForm(forms.ModelForm):

    class Meta:

        model = REVIEW

        fields = [

            "rating",

            "comment",

        ]


        widgets = {

            "rating": forms.Select(
                attrs={
                    "class":"form-select"
                }
            ),


            "comment": forms.Textarea(
                attrs={
                    "class":"form-control",
                    "rows":4,
                    "placeholder":"Write your review..."
                }
            ),

        }