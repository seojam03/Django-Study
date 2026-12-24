from django.http import HttpResponseRedirect
from django.shortcuts import render
from search_restaurant.models import Restaurant
from django.core.paginator import Paginator
from search_restaurant.forms import RestaurantForm

# Create your views here.
def list(request):
    restaurants = Restaurant.objects.all()
    paginator = Paginator(restaurants, 10)  # Show 10 restaurants per page

    page = request.GET.get('page') ## search_restaurant/list?page=1
    items = paginator.get_page(page)

    context = {
        'restaurants' : items
    }
    return render(request, 'search_restaurant/list.html', context)


def create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        address = request.POST.get('address')
        phone_number = request.POST.get('phone_number')

        form = RestaurantForm({
            'name': name,
            'address': address,
            'phone_number': phone_number
        })
        if form.is_valid():
            form.save()
        return HttpResponseRedirect('/search_restaurant/list/')

    form = RestaurantForm()
    
    return render(request, 'search_restaurant/create.html', {'form': form})
