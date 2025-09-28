from django.shortcuts import render, redirect
from django.contrib.auth.views import LoginView, LogoutView
from .forms import CustomUserCreationForm

# Registro de usuario
def signup_view(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
        else:
            print(form.errors)  # imprime errores en consola
    else:
        form = CustomUserCreationForm()
    return render(request, "usuarios/register.html", {"form": form})

# Login personalizado
class CustomLoginView(LoginView):
    template_name = "usuarios/login.html"

# Logout personalizado
class CustomLogoutView(LogoutView):
    next_page = '/'