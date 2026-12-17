from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import check_password,make_password
from django.db import transaction
from publictransport import models

def homepage(request):
    return render(request, 'homepage/index.html')

def loginpage(request):
    return render(request, 'loginpage/index.html')



def checklogin(request):

    if request.method == "POST":

        username = request.POST.get('email', '').strip()
        password = request.POST.get('pass', '')

        try:
            udata = models.Users.objects.get(username=username)

            if check_password(password, udata.password):

                if udata.status.lower() != 'active':
                    messages.error(request, "Your account is inactive.")
                    return redirect('loginpage')

                request.session['username'] = udata.username
                request.session['usertype'] = udata.user_type.lower()

                if udata.user_type.lower() == 'admin':
                    return redirect('/administrator/dashboard/')

                elif udata.user_type.lower() == 'passenger':
                    return redirect('/passenger/dashboard/')

                else:
                    messages.error(request, "Invalid user type")

            else:
                messages.error(request, "Invalid password")

        except models.Users.DoesNotExist:
            messages.error(request, "Invalid email")

    return redirect('loginpage')



def registration(request):

    if request.method == 'POST':

        name = request.POST.get('full-name')
        email = request.POST.get('your-email')
        phone = request.POST.get('phone')
        gender = request.POST.get('gender')
        preference = request.POST.get('preference')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not all([name, email, phone, gender, preference,
                    password, confirm_password]):
            messages.error(request, "Please fill all fields!")
            return render(request, 'registration/index.html')

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return render(request, 'registration/index.html')

        if models.Users.objects.filter(username=email).exists():
            messages.error(request, "Email already registered!")
            return render(request, 'registration/index.html')

        if models.PassengerProfile.objects.filter(email_id=email).exists():
            messages.error(request, "Email already registered!")
            return render(request, 'registration/index.html')

        try:
            with transaction.atomic():

                models.Users.objects.create(
                    username=email,
                    password=make_password(password),
                    user_type='passenger',
                    status='active'
                )

                models.PassengerProfile.objects.create(
                    name=name,
                    email_id=email,
                    phone=phone,
                    gender=gender,
                    travel_preference=preference
                )

            messages.success(request, "Registration successful! Please login.")
            return redirect('loginpage')

        except Exception:
            messages.error(request, "Registration failed. Please check database fields.")

    return render(request, 'registration/index.html')
