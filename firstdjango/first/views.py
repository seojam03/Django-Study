from django.shortcuts import render
from django.http import HttpResponse

from django.template import loader

from datetime import datetime

import random

# Create your views here.
def index(request):
    context = {
        'message': "Hello, world. You're at the first index.",
        'current_time': datetime.now(),
    }
    return render(request, 'first/index.html', context)


def select(request):
    context = {
        'message': "Hello, world. You're at the first select.",
        'number' : 365,
    }
    return render(request, 'first/select.html', context)


def result(request):
    chosen = request.POST['number']
    context = {
        'numbers' : [chosen, random.randint(1, 128), random.randint(1, 128), random.randint(1, 128), random.randint(1, 128), random.randint(1, 128)],
    }
    return render(request, 'first/result.html', context)


def self(request, param=None):
    message = "Hello, world. You're at the first self."
    if param:
        message += f" The parameter is: {param}"
    return HttpResponse(message)
