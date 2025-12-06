from django.shortcuts import render
from django.http import HttpResponse


def index(request):
    return HttpResponse("ola mundo, voçe esta vendo a primeira tentativa.")

def inicial(request):
    contexto={
        'titulo' : 'Pagina de exemplo00'
    }
    return render(request,'polls/index.html',contexto)

def usuarios(request):
    contexto={
        'titulo' : 'paginas de usuarios'
    }
    return render(request,'polls/index.html',contexto)