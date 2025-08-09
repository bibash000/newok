from django.shortcuts import render
from .models import Bibash

def index(request):
    s=Bibash.objects.all()
    return render(request, 'index.html', {'z': s})