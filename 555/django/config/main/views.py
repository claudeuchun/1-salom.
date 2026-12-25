from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse('salommm')

def about(request):
    return HttpResponse('SALOM BOLAJONLAR')

def django(request):
    return HttpResponse('man djangoni organyapman')

def roblox(request):
    return HttpResponse('men robloxman')
