from django.shortcuts import render
from django.http import HttpResponse

def moin(request):
    return HttpResponse('Moin')

# Create your views here.
