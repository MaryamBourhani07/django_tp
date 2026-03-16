from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.models import User,auth
from django.contrib import messages
from django.shortcuts import redirect
from django.contrib.auth import authenticate,login
from django.contrib.auth import logout


# Create your views here.
def index(request):
    name="Maryam"
    context = {
        'name': name,
        'age' : 21,
        'Morocco': 'true'
    }
    return render(request, 'index.html', context)
   
def counter(request):

    text = request.POST['text']
    amounnt_of_words = len(text.split())

    return render(request,'counter.html',{'count': amounnt_of_words})

def register(request):

    if request.method == 'POST':

        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        password2 = request.POST['password2']
        if password == password2:
            if User.objects.filter(email=email).exists():
                messages.info(request,'email exist deja')
                return redirect('register')
            elif User.objects.filter(username=username).exists():
                messages.info(request,'username exist deja')
                return redirect('register')
            else:
                user = User.objects.create_user( username=username,email=email,password=password)
                user.save()
                return redirect('login')
        else:
            messages.info(request,'MDP non identique')
            return redirect('register')
    else:

        return render(request,'register.html')


def login(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(username=username,password=password)

        if user is not None:
            login(request,user)
            return redirect('/')
        else:
            messages.info(request,'cred invalide')

    return render(request,'login.html')

def logout(request):

    auth.logout(request)

    return redirect('index')