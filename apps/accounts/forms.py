from django import forms
from .models import User
from django.core.exceptions import ValidationError
from django.contrib.auth.forms import ReadOnlyPasswordHashField


class  UserCreationForm(forms.ModelForm):
    password1 = forms.CharField(label='Password', widget=forms.PasswordInput)
    password2 = forms.CharField(label='Password confirmation', widget=forms.PasswordInput)
    class Meta:
        model = User
        fields = ['email' , 'phone_number' , 'full_name']
    def clean_password2(self):
        cd = self.cleaned_data
        if cd['password1'] and cd['password2'] and cd['password1'] != cd['password2']:
            raise ValidationError("Passwords don't match")
        return cd['password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
        return user

class UserChangeForm(forms.ModelForm):
    password = ReadOnlyPasswordHashField(help_text = "you cant change password using <a href=\"../password/\"this forma>.")
    class Meta:
        model = User
        fields = ['email' , 'phone_number' , 'full_name' , 'password']





class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField()
    full_name = forms.CharField(label = 'Full Name' )
    phone_number = forms.CharField(max_length = 11)
    password1 = forms.CharField(label='Password', widget=forms.PasswordInput)
    password2 = forms.CharField(label='Password confirmation', widget=forms.PasswordInput)


class VerifyCodeForm(forms.Form):
    code = forms.CharField()