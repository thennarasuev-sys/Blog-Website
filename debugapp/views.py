from django.shortcuts import render,redirect
from django.http import HttpResponse
import logging
from .models import Post,AboutUs
from django.http import Http404
from django.core.paginator import Paginator
from .form import ContactForm, LoginForm,RegisterForm,ForgotPasswordForm,ResetPasswordForm
from django.contrib import messages
from django.contrib.auth import authenticate,login as auth_login,logout as auth_logout
from django.contrib.auth.models import User
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode,urlsafe_base64_decode
from django.utils.encoding import force_bytes
from django.contrib.sites.shortcuts import get_current_site
from django.template.loader import render_to_string
from django.core.mail import send_mail
from django.utils.encoding import force_str

def index(request):
    blog_title = "Latest Post Demo"
    all_posts = Post.objects.all()

    paginator = Paginator(all_posts,5)
    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)
    return render(request,'debugapp/index.html',{'blog_title':blog_title,"page_obj":page_obj})

def detail(request, post_id):
    
    try:
        post = Post.objects.get(pk=post_id)
        related_post = Post.objects.filter(category = post.category).exclude(pk = post.id)

    except Post.DoesNotExist:
        raise Http404("Post Doesn't Exist!")

    return render(request, 'debugapp/detail.html', {'post':post,'related_post':related_post})


def old_url_redirect(request):
    return redirect("new_url")

def new_url_view(request):
    return HttpResponse("This is the new url")

# def contact_view(request):
#     if request.method == "POST":
#         form = ContactForm(request.POST)
#         # form.cleaned_data["name"]
#         logger = logging.getLogger("TESTING")
#         if form.is_valid():
#             logger.debug(f'POST data is {form.cleaned_data["name"]} {form.cleaned_data["email"]}{form.cleaned_data["message"]}')
#         else:
#             logger.debug("Form validation is failed")
#         return render(request, 'debugapp/contact.html',{"form":form})
#     return render(request, 'debugapp/contact.html')

def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        logger = logging.getLogger("TESTING")
        if form.is_valid():
            logger.debug(f'POST data is {form.cleaned_data["name"]} {form.cleaned_data["email"]}{form.cleaned_data["message"]}')
            success_message = "Your Email Has been Send"
            return render(request, 'debugapp/contact.html', {"form": form,"success_message":success_message})

        else:
            logger.debug("Form validation is failed")
        return render(request, 'debugapp/contact.html', {"form": form,"name":name,"email":email,"message":message})

    # FIX: send empty form during GET request
    form = ContactForm()
    return render(request, 'debugapp/contact.html', {"form": form})

def about_view(request):
    about_obj = AboutUs.objects.first()

    if about_obj is None or not about_obj.content:
        about_content = "Default Content is here !"
    else:
        about_content = about_obj.content

    return render(request, 'debugapp/about.html', {"about_content": about_content})


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)  # user data create
            user.set_password(form.cleaned_data["password"])
            user.save() 
            messages.success(request,"Registration Successfull. You Can login")
            return redirect("/login")
    else:
        form = RegisterForm()
    return render(request,"debugapp/register.html",{"form":form})


def login(request):
    form = LoginForm()
    if request.method == "POST":
        # Login form
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]
            user = authenticate(username=username,password=password)
            if user is not None:
                auth_login(request,user)
                print("LOGIN SUCCESS")
                return redirect("/dashboard") # redirect to dashboard error
            
    return render(request,"debugapp/login.html",{"form":form})


def dashboard(request):
    blog_title = "My Post"
    return render(request,"debugapp/dashboard.html",{"blog_title":blog_title})

def logout(request):
    auth_logout(request)
    return redirect("index")

def forgot_password(request):
    form = ForgotPasswordForm()

    if request.method == "POST":
        form = ForgotPasswordForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]

            users = User.objects.filter(email=email)
            if not users.exists():
                messages.error(request, "No user found with this email.")
                return render(request, "debugapp/forgot_password.html", {"form": form})

            user = users.first()  # Prevent MultipleObjectsReturned

            token = default_token_generator.make_token(user)
            uid = urlsafe_base64_encode(force_bytes(user.pk))

            current_site = get_current_site(request)
            domain = current_site.domain

            subject = "Reset Password Requested"
            message = render_to_string(
                "debugapp/reset_password_email.html",
                {"domain": domain, "uid": uid, "token": token},
            )

            send_mail(subject, message, "noreply@example.com", [email])
            messages.success(request, "Password reset email has been sent!")

    return render(request, "debugapp/forgot_password.html", {"form": form})



def reset_password(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is None or not default_token_generator.check_token(user, token):
        messages.error(request, "The password reset link is invalid or expired.")
        return redirect("forgot_password")

    if request.method == "POST":
        form = ResetPasswordForm(request.POST)
        if form.is_valid():
            new_password = form.cleaned_data["new_password"]
            confirm_password = form.cleaned_data["confirm_password"]

            if new_password != confirm_password:
                messages.error(request, "Passwords do not match.")
                return render(request, "debugapp/reset_password.html", {"form": form})

            user.set_password(new_password)
            user.save()
            messages.success(request, "Your password has been reset successfully.")
            return redirect("login")
    else:
        form = ResetPasswordForm()

    return render(request, "debugapp/reset_password.html", {"form": form})