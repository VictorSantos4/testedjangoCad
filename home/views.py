from django.shortcuts import render
from django.http import HttpResponse
from .models import Usuario
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password

# Create your views here.

def home(request):
    if request.method == "GET":
        return render(request, 'home.html')
    
    else:
        nome = request.POST.get('nome')
        senha = request.POST.get('senha')

        user = Usuario(
            nome=nome,
            senha=make_password(senha)
        )
        user.save()

        return HttpResponse("<p style='color:green;'>Conta cadastrada com sucesso!</p>")
    

def login_view(request):
    if request.method == "GET":
        return render(request, "login.html")

    else:
        nome = request.POST.get("nome")
        senha = request.POST.get("senha")

        try:
            user = Usuario.objects.get(nome=nome)

            if check_password(senha, user.senha): 
                messages.success(request, f"Bem-vindo, {user.nome}!")
                return redirect("home")
            else:
                messages.error(request, "Senha incorreta!")
                return redirect("login")

        except Usuario.DoesNotExist:
            messages.error(request, "Usuário não encontrado!")
            return redirect("login")