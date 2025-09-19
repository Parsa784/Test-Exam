from django.shortcuts import render, redirect
from .models import Person, Team, Comment, Service
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

# Create your views here.

def Home(request):
    return render(request, 'index.html')

def TEAM(request):
    team = Team.objects.all()
    context = {
        'team' : team
    }

    return render(request, 'team.html', context)

@login_required(login_url = "sign_up_page")
def Contact(request):
    if request.method == "POST":
        F_Name = request.POST.get("F_Name")
        L_Name = request.POST.get("F_Name")
        email = request.POST.get("Email")
        Email = Person.objects.get(email = email)
        Topic = request.POST.get("Topic")
        Message = request.POST.get("Message")
        # Check = request.POST.get("Check")

        Comment.objects.create(
            F_Name = F_Name,
            L_Name = L_Name,
            E_mail = Email,
            topic = Topic,
            message = Message,
            # check = Check
        )




    return render(request, 'Contact-us.html')

def FAQ(request):
    return render(request, 'faq.html')

def Service_detail(request):
    return render(request, 'service-details.html')

def Sign_in(request):
    if request.method == "POST":
        Email = request.POST.get("email")
        Password = request.POST.get("password")
        User = Person.objects.get(email = Email)       
        user = authenticate(username = User.username, email = Email, password = Password)

        if user is not None:
            login(request, user)
            return redirect("home_page")

    return render(request, 'sign-in.html')

def sign_up(request):
    if request.method == "POST":
        Email = request.POST.get("email")
        Name = request.POST.get("Name")
        password = request.POST.get("password")

        User = Person.objects.create(
            email = Email,
            username = Name,
            password = password
        )

        User.set_password(password)
        User.save()


    return render(request, 'sign-up.html')

def Terms_conditions(request):
    return render(request, 'terms-conditions.html')

def Services(request):
    Services = Service.objects.all()
    context = {
        "Service" : Services
    }

    return render(request, 'services.html', context)

def Testimonials(request):
    return render(request, 'testimonials.html')