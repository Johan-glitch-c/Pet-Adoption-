from django.shortcuts import render
from .models import Pets
# Create your views here.

def index(request):
    return render(request, "index.html")


def about(request):
    return render(request, "about.html")

def adopt(request):
    return render(request, "adopt.html")

def catalog(request):
    pets = Pets.objects.all()

    context = {
        'pets': pets
    }
    return render(request, "catalog.html", context)