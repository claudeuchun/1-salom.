from django.urls import path, include
from .views import *



urlpatterns = [
    path('',home),
    path('about',about),
    path('django',django),
    path('roblox',roblox)

]