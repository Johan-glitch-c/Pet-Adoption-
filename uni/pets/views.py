from django.shortcuts import render
from .models import Pets, Types
# Create your views here.

def index(request):
    pets = Pets.objects.select_related("type_of_animal").order_by("-pk")[:3]
    return render(request, "index.html", {"pets": pets})


def about(request):
    return render(request, "about.html")

def adopt(request):
    return render(request, "adopt.html")

def catalog(request):
    pets = Pets.objects.select_related("type_of_animal").order_by("pk")

    context = {
        'pets': pets,
        'species_list': Types.objects.order_by('pk'),
    }
    return render(request, "catalog.html", context)
