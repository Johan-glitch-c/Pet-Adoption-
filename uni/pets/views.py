from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request, "index.html")


def about(request):
    return render(request, "about.html")

def adopt(request):
    return render(request, "adopt.html")

def catalog(request):
    return render(request, "catalog.html")