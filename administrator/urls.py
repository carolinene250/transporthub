from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('view_passengers/', views.view_passengers,name='view_passengers'),
    path('view_vehicles/', views.view_vehicles, name='view_vehicles'),
    path('add_vehicle/', views.add_vehicle, name='add_vehicle'),
    path('save_vehicle/', views.save_vehicle, name='save_vehicle'),
    path('edit_vehicle/<int:vehicle_id>/', views.edit_vehicle, name='edit_vehicle'),
    path('update_vehicle/<int:vehicle_id>/', views.update_vehicle, name='update_vehicle'),
    path('delete_vehicle/<int:vehicle_id>/', views.delete_vehicle, name='delete_vehicle'),
    path('view_routes/', views.view_routes, name='view_routes'),
    path('add_route/', views.add_route, name='add_route'),
    path('save_route/', views.save_route, name='save_route'),
    path('edit_route/<int:route_id>/', views.edit_route, name='edit_route'),
    path('update_route/<int:route_id>/', views.update_route, name='update_route'),
    path('delete_route/<int:route_id>/', views.delete_route, name='delete_route'),
    path('view_route_stops/<int:route_id>/',views.view_route_stops, name='view_route_stops'),
    path('add_route_stop/<int:route_id>/', views.add_route_stop, name='add_route_stop'),
    path('save_route_stop/<int:route_id>/', views.save_route_stop, name='save_route_stop'),
    path('view_schedules/', views.view_schedules, name='view_schedules'),
    path('add_schedule/', views.add_schedule, name='add_schedule'),
    path('save_schedule/', views.save_schedule, name='save_schedule'),
    path('view_bookings/', views.view_bookings, name='view_bookings'),
    path('cancel_booking/<int:id>/', views.cancel_booking, name='cancel_booking'),
    path('view_feedback/', views.view_feedback, name='view_feedback'),

    
]