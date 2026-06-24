from django import forms
from .models import Comment, User
from django.contrib.auth.forms import UserCreationForm


class CommentForm(forms.ModelForm):


    class Meta:

        model=Comment

        fields=[
            "name",
            "text"
        ]
        
        

class RegisterForm(UserCreationForm):


    class Meta:

        model=User

        fields=[
            "username",
            "password1",
            "password2"
        ]