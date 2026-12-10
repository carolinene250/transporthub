from django.shortcuts import render, redirect,  get_object_or_404
from publictransport import models



def dashboard(request):
    if not request.session.get('username'):
        return redirect('loginpage')

    return render(request, 'adminpage/admin_inner.html')


def view_passengers(request):
    rlist = models.PassengerProfile.objects.all()
    return render(request, 'view_passenger/passenger.html',
                  {'rlist': rlist})

def view_vehicles(request):
    vlist = models.Vehicles.objects.all()
    return render(request, 'Vehicles/view_vehicles.html',
                  {'vlist': vlist})
def add_vehicle(request):
    return render(request, 'Vehicles/add_vehicles.html')


def save_vehicle(request):
    if request.method == "POST":

        vnumber = request.POST['vnumber']
        vtype = request.POST['vtype']
        capacity = request.POST['capacity']
        availability = request.POST['availability']

        models.Vehicles.objects.create(
            vehicle_number=vnumber,
            vehicle_type=vtype,
            seating_capacity=capacity,
            availability=availability
        )

        return redirect('view_vehicles')

    return redirect('add_vehicle')

def edit_vehicle(request, vehicle_id):

    if not request.session.get('username'):
        return redirect('loginpage')

    v = get_object_or_404(models.Vehicles, vehicle_id=vehicle_id)

    return render(request, 'Vehicles/edit_vehicles.html',
                  {'v': v})

def update_vehicle(request, vehicle_id):

    if not request.session.get('username'):
        return redirect('loginpage')

    if request.method == "POST":

        v = get_object_or_404(models.Vehicles, vehicle_id=vehicle_id)

        v.vehicle_number = request.POST['vnumber']
        v.vehicle_type = request.POST['vtype']
        v.seating_capacity = request.POST['capacity']
        v.availability = request.POST['availability']

        v.save()

    return redirect('view_vehicles')

def delete_vehicle(request, vehicle_id):

    if not request.session.get('username'):
        return redirect('loginpage')

    if request.method == "POST":

        v = get_object_or_404(models.Vehicles, vehicle_id=vehicle_id)
        v.delete()

    return redirect('view_vehicles')

def view_routes(request):

    if not request.session.get('username'):
        return redirect('loginpage')

    rlist = models.Routes.objects.all()

    return render(request, 'view_routes/view_routes.html',
                  {'rlist': rlist})

def add_route(request):

    if not request.session.get('username'):
        return redirect('loginpage')

    return render(request, 'view_routes/add_routes.html')


def save_route(request):

    if not request.session.get('username'):
        return redirect('loginpage')

    if request.method == "POST":

        rname = request.POST['rname']
        source = request.POST['source']
        destination = request.POST['destination']
        status = request.POST['status']

        models.Routes.objects.create(
            route_name=rname,
            source=source,
            destination=destination,
            status=status
        )

    return redirect('view_routes')

def edit_route(request, route_id):

    if not request.session.get('username'):
        return redirect('loginpage')

    r = get_object_or_404(models.Routes, route_id=route_id)

    return render(request, 'view_routes/edit_routes.html', {'r': r})


def update_route(request, route_id):

    if not request.session.get('username'):
        return redirect('loginpage')

    if request.method == "POST":

        r = get_object_or_404(models.Routes, route_id=route_id)

        r.route_name = request.POST['rname']
        r.source = request.POST['source']
        r.destination = request.POST['destination']
        r.status = request.POST['status']

        r.save()

    return redirect('view_routes')


def delete_route(request, route_id):

    if not request.session.get('username'):
        return redirect('loginpage')

    if request.method == "POST":

        r = get_object_or_404(models.Routes, route_id=route_id)

        r.delete()

    return redirect('view_routes')

def view_route_stops(request, route_id):

    if not request.session.get('username'):
        return redirect('loginpage')

    route = get_object_or_404(models.Routes, route_id=route_id)

    slist = models.RouteStops.objects.filter(
        route_id=route_id
    ).order_by('stop_order')

    for s in slist:

        stop = models.Stops.objects.filter(
            stop_id=s.stop_id
        ).first()

        s.stop_name = stop.stop_name if stop else "Unknown Stop"

    return render(request, 'view_routes/view_stops.html',
                  {'route': route, 'slist': slist})

def add_route_stop(request, route_id):

    if not request.session.get('username'):
        return redirect('loginpage')

    route = get_object_or_404(models.Routes, route_id=route_id)

    slist = models.Stops.objects.all()

    return render(request, 'view_routes/add_stops.html',
                  {'route': route, 'slist': slist})


def save_route_stop(request, route_id):

    if not request.session.get('username'):
        return redirect('loginpage')

    if request.method == "POST":

        route = get_object_or_404(
            models.Routes, route_id=route_id
        )

        stop_name = request.POST['stop_name'].strip()
        stop_order = request.POST['stop_order']

        stop, created = models.Stops.objects.get_or_create(
            stop_name=stop_name
        )

        models.RouteStops.objects.create(
            route_id=route.route_id,
            stop_id=stop.stop_id,
            stop_order=stop_order
        )

    return redirect('view_route_stops', route_id=route_id)

def view_schedules(request):

    if not request.session.get('username'):
        return redirect('loginpage')

    slist = models.Schedules.objects.all()

    return render(request, 'schedules/view_schedules.html',
                  {'slist': slist})

def add_schedule(request):
    rlist = models.Routes.objects.all()
    vlist = models.Vehicles.objects.all()

    return render(request, 'schedules/add_schedules.html',
                  {'rlist': rlist, 'vlist': vlist})

def save_schedule(request):
    if request.method == "POST":

        vehicle_id = request.POST['vehicle_id']
        manager_id = request.POST['manager_id']
        departure_time = request.POST['departure_time']
        arrival_time = request.POST['arrival_time']
        operating_day = request.POST['operating_day']

        models.Schedules.objects.create(
            vehicle_id=vehicle_id,
            manager_id=manager_id,
            departure_time=departure_time,
            arrival_time=arrival_time,
            operating_day=operating_day
        )

        return redirect('view_schedules')

    return redirect('add_schedule')


def view_bookings(request):
    blist = models.TicketBooking.objects.all().order_by('-booking_id')

    return render(request, 'booking/view_booking.html',
                  {'blist': blist})


def cancel_booking(request, id):
    if request.method == "POST":
        try:
            booking = models.TicketBooking.objects.get(booking_id=id)

            if booking.booking_status != 'Cancelled':
                booking.booking_status = 'Cancelled'
                booking.save()

        except models.TicketBooking.DoesNotExist:
            pass

    return redirect('view_bookings')


def view_feedback(request):
    flist = models.Feedback.objects.all().order_by('-feedback_id')

    return render(request, 'feedback/view_feedback.html',
                  {'flist': flist})

