from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='passenger_dashboard'),
    path('account_manage/', views.account_manage, name='account_manage'),
    path('view/', views.view, name='view'),
]