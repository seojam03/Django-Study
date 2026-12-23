from django.shortcuts import render
from django.http import HttpResponse

from django.template import loader

from datetime import datetime

# Create your views here.
def index(request):
    context = {
        'message': "Hello, world. You're at the first index.",
        'current_time': datetime.now(),
    }
    return render(request, 'index.html', context)


def select(request):
    context = {
        'message': "Hello, world. You're at the first select.",
        'number' : 365,
    }
    return render(request, 'select.html', context)


def result(request):
    template = loader.get_template('result.html')
    context = {
        'message': "Hello, world. You're at the first result.",
        'numbers' : [1, 2, 3, 4, 5],
    }
    return HttpResponse(template.render(context, request))


def self(request, param=None):
    message = "Hello, world. You're at the first self."
    if param:
        message += f" The parameter is: {param}"
    return HttpResponse(message)
