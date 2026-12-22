from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def biriyani(request):
    return HttpResponse('have some biriyani with chilled beer')
