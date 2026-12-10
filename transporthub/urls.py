
from transporthub import views
from django.urls import path, include

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('loginpage/', views.loginpage, name='loginpage'),
    path('checklogin/', views.checklogin, name='checklogin'),
    path('registration/', views.registration, name='registration'),
    path('administrator/', include('administrator.urls')),
    path('passenger/', include('passenger.urls')),
]
