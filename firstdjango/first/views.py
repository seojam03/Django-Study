from django.shortcuts import render
from django.http import HttpResponse

from django.template import loader

from datetime import datetime

# Create your views here.
def index(request):
    template = loader.get_template('index.html')
    context = {
        'message': "Hello, world. You're at the first index.",
        'current_time': datetime.now(),
    }
    return HttpResponse(template.render(context, request))


def select(request):
    message = "Hello, world. You're at the first select."
    return HttpResponse(message)


def result(request):
    message = "Hello, world. You're at the first result."
    return HttpResponse(message)


def self(request, param=None):
    message = "Hello, world. You're at the first self."
    if param:
        message += f" The parameter is: {param}"
    return HttpResponse(message)