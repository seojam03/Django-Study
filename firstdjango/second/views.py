from django.http import HttpResponseRedirect
from django.shortcuts import render
from second.forms import PostForm
from second.models import Post

# Create your views here.
def result(request):
    message = "Hello, world. You're at the second result."
    return render(request, 'second/result.html', {'message': message})


def list(request):
    context = {
        'items' : Post.objects.all()
    }
    return render(request, 'second/list.html', context)


def create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
        return HttpResponseRedirect('/second/list/')
    
    form = PostForm()
    return render(request, 'second/create.html', {'form': form})


def confirm(request):
    form = PostForm(request.POST)
    if form.is_valid():
        return render(request, 'second/confirm.html', {'form': form})
    return HttpResponseRedirect('/second/create/')