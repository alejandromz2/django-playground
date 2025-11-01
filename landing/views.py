from django.shortcuts import render
from datetime import date
from django.http import HttpResponse
# Create your views here.

def home(request):
    today = date.today()
    stack = [{'id': 'python','name':'Python'},
             {'id': 'django','name':'Django'},
             {'id': 'golang','name':'Golang'},
             {'id': 'php','name':'PHP'}]
    
    return render(request,"landing/landing.html", {
        "name":"Fernando",
        "today":today,
        "age" : 26,
        "stack":stack

    })

def stack_detail(request, tool):
    return HttpResponse(f"Tecnología: {tool}")
