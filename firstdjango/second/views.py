from django.shortcuts import render

# Create your views here.
def result(request):
    message = "Hello, world. You're at the second result."
    return render(request, 'second/result.html', {'message': message})