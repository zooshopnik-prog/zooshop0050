# account/views.py
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from django.utils.http import url_has_allowed_host_and_scheme
from .forms import UserRegisterForm, UserLoginForm
from django.contrib import messages


FORM_LABELS = {
    'uk': {
        'username': 'Ім’я користувача',
        'password': 'Пароль',
        'email': 'Email',
        'first_name': 'Ім’я',
        'last_name': 'Прізвище',
        'password1': 'Пароль',
        'password2': 'Підтвердження пароля',
    },
    'ru': {
        'username': 'Имя пользователя',
        'password': 'Пароль',
        'email': 'Email',
        'first_name': 'Имя',
        'last_name': 'Фамилия',
        'password1': 'Пароль',
        'password2': 'Подтверждение пароля',
    },
    'en': {
        'username': 'Username',
        'password': 'Password',
        'email': 'Email',
        'first_name': 'First name',
        'last_name': 'Last name',
        'password1': 'Password',
        'password2': 'Password confirmation',
    },
}


def localize_form(form, request):
    labels = FORM_LABELS.get(getattr(request, 'LANGUAGE_CODE', 'uk').split('-')[0], FORM_LABELS['uk'])
    for field_name, label in labels.items():
        if field_name in form.fields:
            form.fields[field_name].label = label
    return form


def user_login(request):
    next_url = request.POST.get('next') or request.GET.get('next')

    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            messages.success(request, 'Вхід виконано успішно!')
            if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
                return redirect(next_url)
            return redirect('shop:product_list')
    else:
        form = UserLoginForm()
    localize_form(form, request)
    return render(request, 'account/login.html', {'form': form, 'next': next_url})


def user_logout(request):
    logout(request)
    messages.info(request, 'Ви вийшли з акаунту.')
    return redirect('account:login')  # корректно указывать namespace


def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Реєстрація успішна! Вас автоматично увійшло в систему.')
            return redirect('shop:product_list')
    else:
        form = UserRegisterForm()
    localize_form(form, request)
    return render(request, 'account/register.html', {'form': form})
