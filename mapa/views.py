from django.shortcuts import render
from .models import Finca

def mapa_fincas(request):

    fincas = Finca.objects.all()

    return render(request, 'dashboard.html', {
        'fincas': fincas
    })