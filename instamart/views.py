from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def grocories(request):
    return HttpResponse('have a dark choco')