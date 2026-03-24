from django.http import HttpResponse
from django.shortcuts import render


def home(request):
    # return HttpResponse("Hello, world. you are at Ra kesh L N Django home page")
    return render(request, 'website/index.html')

def about(request):
    return HttpResponse("Hello, world. you are at Ra kesh L N Django about page")

def contact(request):
    return HttpResponse("Hello, world. you are at Ra kesh L N Django contact page")