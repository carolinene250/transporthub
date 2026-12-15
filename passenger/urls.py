from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='passenger_dashboard'),
    path('account_manage/', views.account_manage, name='account_manage'),
    path('view/', views.view, name='view'),
    path('passenger_routes/', views.passenger_routes, name='passenger_routes'),
    path('passenger_schedules/', views.passenger_schedules, name='passenger_schedules'),
    path('add_booking/', views.add_booking, name='add_booking'),
    path('my_bookings/', views.my_bookings, name='my_bookings'),
]