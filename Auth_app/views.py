from django.shortcuts import render, redirect

from django.contrib.auth import authenticate, login, logout

from django.contrib.auth.decorators import login_required

from django.contrib import messages

from .models import *


def HomePage(req):


    return render(req, "HomePage.html")



def UserSignupPage(req):
    if req.method=="POST":
        CompanyName=req.POST.get("CompanyName")
        UserName=req.POST.get("UserName")
        Email=req.POST.get("Email")
        Password=req.POST.get("Password")
        ConfirmPassword=req.POST.get("ConfirmPassword")

        exist_User=AuthUserModel.objects.filter(username=UserName).exists()

        if exist_User:
            messages.warning(req, "User Already Exist")
            return redirect("UserSignupPage")

        if Password==ConfirmPassword:
            AuthUserModel.objects.create_user(
                company_name=CompanyName,
                username=UserName,
                email=Email,
                password=Password,
            )
            return redirect("UserLoginPage")
        

        else:
            messages.warning(req, "Invalid Credenttial")
            




    return render(req, "UserSignupPage.html")


def Logout(req):
    logout(req)
    messages.success(req, "Log Out Successfully")

    return redirect("UserLoginPage")


def UserLoginPage(req):
    if req.method=="POST":       
        UserName=req.POST.get("UserName")
        Password=req.POST.get("Password")

        user=authenticate(req, username=UserName, password=Password)

        if user:
            login(req, user)
            messages.success(req, "Login Successfully")
            return redirect("HomePage")
        else:
            messages.warning(req, "Invalid Credential")
            return redirect("UserLoginPage")

    return render(req, "UserLoginPage.html")
