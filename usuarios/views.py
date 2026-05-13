
from django.shortcuts import redirect
from django.contrib.auth import authenticate, login

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login

def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            if user.is_staff:
                return redirect('admin_dashboard')
            else:
                return redirect('dashboard')

    return render(request, 'login.html')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # 🔥 redirección según rol
            if user.is_staff:
                return redirect('admin_dashboard')
            else:
                return redirect('dashboard')

    return redirect('home')


from django.contrib.auth import logout

def logout_view(request):
    logout(request)
    return redirect('home')


from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


@login_required
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')

from django.http import HttpResponseForbidden

@login_required
def admin_dashboard(request):
    if not request.user.is_staff:
        return HttpResponseForbidden("No tienes acceso a esta página")

    return render(request, 'admin_dashboard.html')


from django.contrib.auth import get_user_model

User = get_user_model()
from django.contrib import messages

def register_view(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        # validar contraseñas
        if password1 != password2:
            messages.error(request, 'Las contraseñas no coinciden')
            return redirect('register')

        # validar usuario existente
        if User.objects.filter(username=username).exists():
            messages.error(request, 'El usuario ya existe')
            return redirect('register')

        # crear usuario
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1
        )

        login(request, user)

        return redirect('dashboard')

    return render(request, 'register.html')