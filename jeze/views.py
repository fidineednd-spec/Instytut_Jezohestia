from django.shortcuts import render

def home(request):
    return render(request, 'jeze/home.html')
