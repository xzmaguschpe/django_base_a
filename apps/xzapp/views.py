from django.shortcuts import render
from django.http import HttpResponse
from .forms import NameForm

def moin(request):
    return HttpResponse('Moin')

def p1(request):
    return render(request, 'xzapp/page1.html')

def p2(request):
    return render(request, 'xzapp/page2.html')

def io(request):
    result = ''

    if request.method == 'POST':

        form = NameForm(request.POST)

        if form.is_valid():
            name = form.cleaned_data['name']
            result = f'Moin {name}'
    else:
        form = NameForm()


    return render(request, 'xzapp/io.html', {'form':form, 'result' : result } )

# Create your views here.
