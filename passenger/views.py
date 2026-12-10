from django.shortcuts import render, redirect,  get_object_or_404
from publictransport import models

from django.shortcuts import render, redirect


def dashboard(request):

    if 'username' not in request.session:
        return redirect('loginpage')

    if request.session.get('usertype') != 'passenger':
        return redirect('loginpage')

    return render(request, 'passengerpage/passenger_layout.html')


# Create your views here.
