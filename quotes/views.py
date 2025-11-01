from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect, Http404
from django.urls import reverse
from datetime import date
# Create your views here.

# Con funciones

days_of_week = {
    "monday": "Pienso, luego existo",
    "tuesday": "La vida es un sueño",
    "wednesday": "El conociemiento es poder",
    "thursday": "Se el cambio que quieres ver",
    "friday":"Solo sé que no sé nada",
    "saturday": "Vive como si fuera el ultimo dia",
    "sunday": "Da un poquito más todos los días"
}

def index(request):
    days = list(days_of_week.keys())
    return render(request, 'quotes/index.html',{
        "days":days
    })


def days_week_with_number(request, day):
    days = list(days_of_week.keys())
    if day > len(days):
        return render(request, '404.html')
    redirect_day = days[day-1]
    redirect_path = reverse("day-quote", args=[redirect_day])
    return HttpResponseRedirect(redirect_path)

def days_week(request, day):
    try:
        quote_text = days_of_week[day]
        return HttpResponse(quote_text)
    except Exception:
        return render(request, '404.html')
        #raise Http404()