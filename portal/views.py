from django.shortcuts import render
from django.views.decorators.http import require_GET

@require_GET
def home(request):
    return render(request, "portal/home.html")

@require_GET
def about(request):
    return render(request, "portal/about.html")