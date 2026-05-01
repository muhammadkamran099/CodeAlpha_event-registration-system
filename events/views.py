from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Event, Registration
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.contrib.auth import authenticate, login
from django.contrib.auth import logout
# Create your views here.


def home(request):
    return render(request, 'events/home.html')

def signup_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        # check if user already exists
        if User.objects.filter(username=username).exists():
            return render(request, 'events/signup.html', {
                'error': 'Username already exists!'
            })

        # create user
        user = User.objects.create_user(username=username, password=password)
        user.save()

        return redirect('login')

    return render(request, 'events/signup.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('event_list')
        else:
            return render(request, 'events/login.html', {'error': 'Invalid credentials'})

    return render(request, 'events/login.html')

def logout_view(request):
    logout(request)
    return redirect('event_list')
@login_required
def event_list(request):
    events = Event.objects.all()

    user_regs = Registration.objects.filter(user=request.user)
    registered_event_ids = [reg.event.id for reg in user_regs]

    return render(request, 'events/event_list.html', {
        'events': events,
        'registered_event_ids': registered_event_ids
    })

def event_detail(request, id):
    event = Event.objects.get(id=id)
    return render(request, 'events/event_detail.html', {'event': event})

@login_required
def register_event(request, id):
    event = Event.objects.get(id=id)
    user = request.user

    Registration.objects.create(user=user, event=event)

    return render(request, 'events/success.html')

@login_required
def my_registrations(request):
    regs = Registration.objects.filter(user=request.user)
    return render(request, 'events/my_registrations.html', {'regs': regs})

@login_required
def cancel_registration(request, id):
    reg = Registration.objects.get(id=id)
    reg.delete()
    return redirect('my_registrations')

