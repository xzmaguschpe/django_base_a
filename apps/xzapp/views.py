from django.shortcuts import render, redirect
from django.http import HttpResponse
from .forms import InfoForm
from . models import Info
from django.contrib.auth.decorators import login_required

def moin(request):
    return HttpResponse('Moin')

def p1(request):
    return render(request, 'xzapp/page1.html')

def p2(request):
    return render(request, 'xzapp/page2.html')

def io(request):
    result = ''

    if request.method == 'POST':

        form = InfoForm(request.POST)

        if form.is_valid():
            name = form.cleaned_data['info']
            result = f'Moin {name}'
    else:
        form = InfoForm()


    return render(request, 'xzapp/io.html', {'form':form, 'result' : result } )

'''
def iso(request):
    result=''
    
    if request.method == "POST":

        form = InfoForm(request.POST)

        if form.is_valid():
            info = form.cleaned_data['info']
            Info.objects.create(
                text=info
            )

        result = Info.objects.last()
   
    else:
        form = InfoForm()


    return render(request, 'xzapp/io.html', {'form':form, 'result' : result } )

'''

@login_required
def isou(request):
    result='' 
    form = InfoForm()
    if request.method == "POST":
        Info.objects.create(
            user=request.user,
            text=request.POST["info"]
        )
    else:
        form = InfoForm()


    return render(request, 'xzapp/io.html', {'form':form, 'result' : result } )


@login_required
def info_create(request):
    if request.method == 'POST':
        form = InfoForm(request.POST)

        if form.is_valid():
            Info.objects.create(
                user=request.user,
                text=form.cleaned_data['info']
            )
            return redirect('info_create')  # oder andere Seite
    else:
        form = InfoForm()

    return render(request, 'xzapp/info.html', {'form': form})


@login_required
def get_infos(request):
    '''allinfos = Info.objects.all()
    lastinfo = Info.objects.last()
    infos= {'allinfos':allinfos,
            'lastinfo' : lastinfo
            }'''
    
    
    infos = Info.objects.filter(user=request.user)
    lastinfo = request.user.infos.last()
    print(lastinfo)
    
    return render(request, 'xzapp/showinfos.html',
                   {'infos': infos, 'lastinfo':lastinfo})




