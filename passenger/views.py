from django.shortcuts import render, redirect, get_object_or_404
from publictransport import models
from django.contrib import messages
from django.utils import timezone
from django.db import transaction


def dashboard(request):

    if 'username' not in request.session:
        return redirect('loginpage')

    if request.session.get('usertype') != 'passenger':
        return redirect('loginpage')

    return render(request, 'passengerpage/dashboard.html')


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

    email = request.session.get('username')

    print("SESSION EMAIL:", email)

    print("ALL PASSENGER EMAILS:",
          list(models.PassengerProfile.objects.values_list('email_id', flat=True)))

    passenger = models.PassengerProfile.objects.filter(
        email_id=email
    ).first()

    print("PASSENGER FOUND:", passenger)

    if passenger is None:
        return render(request, 'passenger/view.html', {
            'passenger': None
        })

    return render(request, 'passenger/view.html', {
        'passenger': passenger
    })


def passenger_routes(request):

    if 'username' not in request.session:
        return redirect('loginpage')

    if request.session.get('usertype') != 'passenger':
        return redirect('loginpage')

    routes = models.Routes.objects.all()

    return render(
        request,
        'view_routes/passenger_routes.html',
        {'routes': routes}
    )

def passenger_schedules(request):

    if 'username' not in request.session:
        return redirect('loginpage')

    if request.session.get('usertype') != 'passenger':
        return redirect('loginpage')

    schedules = models.Schedules.objects.all()

    return render(
        request,
        'schedules/passenger_schedules.html',
        {'schedules': schedules}
    )

def add_booking(request):

    if request.session.get('usertype') != 'passenger':
        return redirect('loginpage')

    passenger = models.PassengerProfile.objects.get(
        email_id=request.session['username']
    )

    routes = models.Routes.objects.all()
    schedules = models.Schedules.objects.all()

    if request.method == "POST":

        route_id = request.POST.get('route_id')
        schedule_id = request.POST.get('schedule_id')
        travel_date = request.POST.get('travel_date')
        number_of_ticket = int(request.POST.get('number_of_ticket', 0))

        if number_of_ticket <= 0:
            messages.error(request, "Enter a valid number of tickets.")
            return redirect('book_ticket')

        route = models.Routes.objects.get(route_id=route_id)
        ticket_price = route.ticket_price
        total_amount = ticket_price * number_of_ticket
        with transaction.atomic():

            booking = models.TicketBooking.objects.create(
                passenger_id=passenger.passenger_id,
                route_id=route_id,
                schedule_id=schedule_id,
                booking_date=timezone.localdate(),
                travel_date=travel_date,
                number_of_ticket=number_of_ticket,
                total_amount=total_amount,
                booking_status='Booked'
            )

            for i in range(number_of_ticket):
                models.Tickets.objects.create(
                    booking_id=booking.booking_id,
                    ticket_number=f"TKT{booking.booking_id}{i+1}",
                    ticket_file='',
                    issued=timezone.now()
                )

        messages.success(request, "Ticket booked successfully!")
        return redirect('my_bookings')

    return render(request, 'booking/add_booking.html', {
        'routes': routes,
        'schedules': schedules
    })

def my_bookings(request):

    if request.session.get('usertype') != 'passenger':
        return redirect('loginpage')

    email = request.session.get('username')

    print("SESSION EMAIL:", email)

    passenger = models.PassengerProfile.objects.get(
        email_id=email
    )

    print("PASSENGER ID:", passenger.passenger_id)

    bookings = models.TicketBooking.objects.filter(
        passenger_id=passenger.passenger_id
    ).order_by('-booking_id')

    print("BOOKINGS FOUND:", bookings.count())

    for booking in bookings:
        print("BOOKING ID:", booking.booking_id,
              "PASSENGER ID:", booking.passenger_id)

    return render(request, 'booking/my_booking.html', {
        'bookings': bookings
    })
