from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
from .models import Project, Contact
from django.http import FileResponse
import os
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Count
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from .models import Project



def home(request):
    projects = Project.objects.all()

    skills = [
        "Django",
        "Python",
        "Machine Learning",
        "SQL",
        "React",
        "Tailwind",
        "Git",
        "Docker",
        "Power BI", 
        "Tableau",
        "Data Analysis",
        "Advanced Excel",
    ]

    return render(
        request,
        "portfolio/home.html",
        {
            "projects": projects,
            "skills": skills,
        },
    )


def contact_view(request):
    success = False
    error = None

    if request.method == "POST":
        try:
            name = request.POST.get("name")
            email = request.POST.get("email")
            message = request.POST.get("message")

            
            Contact.objects.create(
                name=name,
                email=email,
                message=message,
            )


            send_mail(
                subject=f"New Portfolio Message from {name}",
                message=f"""
You received a new message from your portfolio.

Name: {name}
Email: {email}

Message:
{message}
""",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.EMAIL_HOST_USER],
                fail_silently=False,
            )

            # ================================
            # 📬 AUTO-REPLY TO USER
            # ================================
            send_mail(
                subject="Thanks for contacting Avichal 🚀",
                message=f"""
Hi {name},

Thank you for reaching out! I have received your message and will get back to you soon.

Here is a copy of your message:

"{message}"

Best regards,  
Avichal  
Full Stack Developer & Data Science Enthusiast
""",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=False,
            )

            success = True

        except Exception as e:
            error = str(e)
            print("EMAIL ERROR:", e)

    return render(
        request,
        "portfolio/contact.html",
        {
            "success": success,
            "error": error,
        },
    )

def welcome_view(request):
    return render(request, "portfolio/welcome.html")

from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Project

def is_owner(user):
    return user.is_authenticated and user.is_staff

@login_required
@user_passes_test(is_owner)
def owner_dashboard(request):
    projects = Project.objects.all().order_by('-id')
    return render(request, 'portfolio/owner_dashboard.html', {
        'projects': projects
    })

def is_owner(user):
    return user.is_authenticated and user.is_superuser

def owner_login(request):
    if request.user.is_authenticated and request.user.is_superuser:
        return redirect('owner_dashboard')

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_superuser:
            login(request, user)
            return redirect('owner_dashboard')
        else:
            return render(request, "portfolio/owner_login.html", {
                "error": "Invalid credentials"
            })

    return render(request, "portfolio/owner_login.html")

@login_required
@user_passes_test(is_owner)
def owner_dashboard(request):
    projects = Project.objects.all().order_by("-id")
    return render(request, "portfolio/owner_dashboard.html", {
        "projects": projects
    })