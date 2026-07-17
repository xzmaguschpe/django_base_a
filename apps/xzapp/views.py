from django.shortcuts import render
from django.http import HttpResponse

def moin(request):
    return HttpResponse('Moin')

def p1(request):
    return render(request, 'xzapp/page1.html')

def p2(request):
    return render(request, 'xzapp/page2.html')

def io(request):
    result = ''

    if request.method == 'POST':
        name = request.POST.get('name')
        result = f'Moin {name}'

    return render(request, 'xzapp/io.html', {'result': result})

# Create your views here.
