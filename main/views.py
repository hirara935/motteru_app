from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from .models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
import re

def index(request):
    value = "Good bye"
    return render(request, 'main/index.html', context={"value": value})

def home(request):
    return render(request, 'main/home.html')

def sample1(request):
    return render(request, 'sample1.html')

def sample2(request):
    return render(request, 'sample2.html')


def sample(request):
    name = 'ichiro yamada'
    height = 175.5
    weight = 72
    bmi = weight / (height / 100) ** 2
    page_url = 'ホームページ: https://www.google.com/'
    favourite_fruits = [
        'Apple', 'Grape', 'Lemon'
]
    msg = """hello
my name is
ichiro
"""
    msg2 = '1234567890'
    return render(request, 'sample.html', context={
        'name': name,
        'bmi': bmi,
        'page_url': page_url,
        'fruits': favourite_fruits,
        'msg': msg,
        'msg2': msg2,
    })

def portfolio(request):
    return render(request, 'main/portfolio.html')


def login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=email, password=password)
        print(user)

        if user is not None:
            auth_login(request, user)
            return redirect('main:home')

    return render(request, 'main/login.html')

def signup(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')
        nickname = request.POST.get('nickname')
        user_type = request.POST.get('user_type')

        form_data = {
            'email': email,
            'nickname': nickname,
            'user_type': user_type,
        }

        if User.objects.filter(email__iexact=email).exists():
            return render(request, 'main/signup.html', {
                'error': 'このメールアドレスはすでに登録されています',
                'form_data': form_data
            })

        try:
            validate_password(password or '', user=User(username=email, email=email))
        except ValidationError as e:
            return render(request, 'main/signup.html', {
                'error': '\n'.join(e.messages),
                'form_data': form_data
            })

        if not re.search(r'[a-zA-Z]', password) or not re.search(r'[0-9]', password):
            return render(request, 'main/signup.html', {
                'error': 'パスワードには英字と数字の両方を含めてください',
                'form_data': form_data
            })

        if password != password_confirm:
            return render(request, 'main/signup.html', {
                'error': 'パスワードが一致しません',
                'form_data': form_data
            })

        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            nickname=nickname,
            user_type=int(user_type)
        )

        auth_login(request, user)
        return redirect('main:home')

    return render(request, 'main/signup.html')



def logout_view(request):
    if request.method == 'POST':
        auth_logout(request)
        return redirect('main:home')
    return redirect('main:home')

@login_required
def account(request):
    return render(request, 'main/account.html')
