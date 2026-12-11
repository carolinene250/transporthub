from django.shortcuts import render, redirect, get_object_or_404
from publictransport import models


def dashboard(request):

    if 'username' not in request.session:
        return redirect('loginpage')

    if request.session.get('usertype') != 'passenger':
        return redirect('loginpage')

    return render(request, 'passengerpage/passenger_layout.html')


from django.contrib import messages
from django.db import transaction


def account_manage(request):

    if 'username' not in request.session:
        return redirect('loginpage')

    if request.session.get('usertype') != 'passenger':
        return redirect('loginpage')

    old_email = request.session['username']

    passenger = get_object_or_404(
        models.PassengerProfile,
        email_id=old_email
    )

    if request.method == 'POST':

        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        gender = request.POST.get('gender', '').strip()
        preference = request.POST.get('travel_preference', '').strip()

        if not all([name, email, phone, gender, preference]):
            messages.error(request, "Please fill all fields.")

        elif len(email) > 20:
            messages.error(request, "Email must not exceed 20 characters.")

        elif models.PassengerProfile.objects.filter(
            email_id=email
        ).exclude(passenger_id=passenger.passenger_id).exists():

            messages.error(request, "Email already exists.")

        elif models.Users.objects.filter(
            username=email
        ).exclude(username=old_email).exists():

            messages.error(request, "Email already exists.")

        else:
            try:
                with transaction.atomic():

                    passenger.name = name
                    passenger.email_id = email
                    passenger.phone = phone
                    passenger.gender = gender
                    passenger.travel_preference = preference
                    passenger.save()

                    models.Users.objects.filter(
                        username=old_email
                    ).update(username=email)

                    request.session['username'] = email

                messages.success(request, "Account updated successfully!")
                return redirect('account_manage')

            except Exception:
                messages.error(request, "Unable to update account.")

    return render(
        request,
        'settings/account_manage.html',
        {'passenger': passenger}
    )

def view(request):

    if 'username' not in request.session:
        return redirect('loginpage')

    if request.session.get('usertype') != 'passenger':
        return redirect('loginpage')

    passenger = get_object_or_404(
        models.PassengerProfile,
        email_id=request.session['username']
    )

    return render(
        request,
        'passenger/view.html',
        {'passenger': passenger}
    )


