from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from .models import User
from django.contrib.auth.decorators import login_required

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

        if password != password_confirm:
            return render(request, 'main/signup.html', {
                'error': 'パスワードが一致しません'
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
