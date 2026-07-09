from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def tarefas_home(request):
    contexto = {
        "nome" : "Deivid"

    }
    return render(request ,"<h1>pagetarefas/home.html</h1>", content="html")

def tarefas_adicionar(request):
    return render(request, "<h1>pagetarefas/adicionar.html</h1> ")

def tarefas_editar(request):
    return render(request, "<h1>pagetarefas/editar.html</h1> ")

def tarefas_excluir(request):
    return render(request, "<h1>pagetarefas/excluir.html</h1> ")