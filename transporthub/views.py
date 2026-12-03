from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from publictransport import models

def homepage(request):
    return render(request, 'homepage/index.html')

def loginpage(request):
    return render(request, 'loginpage/index.html')

def checklogin(request):

    if request.method == "POST":

        username = request.POST.get('email')
        password = request.POST.get('pass')

        try:
            udata = models.Users.objects.get(username=username)

            if check_password(password, udata.password):

                if udata.user_type == 'admin':

                    request.session['username'] = username

                    return redirect('/administrator/dashboard/')

                else:
                    messages.error(request, "Access denied")

            else:
                messages.error(request, "Invalid password")

        except models.Users.DoesNotExist:
            messages.error(request, "Invalid email")

    return redirect('loginpage')

def registration(request):
    return render(request, 'registration/index.html')