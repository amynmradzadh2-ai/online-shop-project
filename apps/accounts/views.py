from django.shortcuts import render, redirect
from django.views.generic import View
from utils import send_top_code
from .forms import UserRegistrationForm, VerifyCodeForm
import random
from django.contrib import messages
from .models import OtpCode, User


class UserRegisterView(View):
    form_class = UserRegistrationForm
    def get(self,request):
        form = self.form_class
        return render(request, 'accounts/register.html', {'form':form})
    def post(self,request):
        form = self.form_class(request.POST)
        if form.is_valid():
            random_code = random.randint(1000-9999)
            send_top_code(form.cleaned_data['phone'],random_code)
            OtpCode.objects.create(phone_number = form.cleaned_data['phone'], code=random_code)
            request.session['user_registration_info'] = {
                'email': form.cleaned_data['email'],
                'full_name': form.cleaned_data['full_name'],
                'password': form.cleaned_data['password'],
            }
            messages.success(request, 'کد ارسال شد')
            return redirect('accounts:verify_code')
        return redirect('home:home')

class VerifyCodeView(View):
    def get(self,request):
        form = self.form_class
        return render(request, 'accounts/verify.html', {'form':form})
    def post(self,request):
        user_session = request.session.get['user_registration_info']
        code_instance = OtpCode.objects.get(phone_number = user_session['phone'])
        form = self.form_class(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            if cd['code'] == code_instance.code:
                User.objects.create_user(user_session['phone_number'], user_session['email'], user_session['password'], user_session['full_name'])
                code_instance.delete()
                messages.success(request, 'ثبت نام موفق')
                return redirect('home:home')
            else:
                messages.error(request, 'کد اشتباه است')
                return redirect('accounts:verify_code')
        return redirect('home:home')



