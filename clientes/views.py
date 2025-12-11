from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Cliente
from .forms import ClienteForm

# Create your views here.
@login_required
def cadastro_clientes(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('cadastro_clientes')
    else:
        form = ClienteForm()

    clientes = Cliente.objects.all().order_by('-id')

    return render(request, 'clientes/cadastro_clientes.html', {'form': form, 'clientes': clientes})