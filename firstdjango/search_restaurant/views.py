from django.http import HttpResponseRedirect
from django.shortcuts import render, get_object_or_404, redirect
from search_restaurant.models import Restaurant, Review
from django.core.paginator import Paginator
from search_restaurant.forms import RestaurantForm, ReviewForm, RestaurantUpdateForm, RestaurantDeleteForm
from django.views.decorators.http import require_POST
from django.db.models import Count, Avg

# Create your views here.
def list(request):
    restaurants = Restaurant.objects.all().annotate(reviews_count=Count('review')).annotate(average_point=Avg('review__point'))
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
        password = request.POST.get('password')
        image = request.POST.get('image')

        form = RestaurantForm({
            'name': name,
            'address': address,
            'phone_number': phone_number,
            'password' : password,
            'image' : image,
        })
        if form.is_valid():
            form.save()
        return HttpResponseRedirect('/search_restaurant/restaurant/list')

    form = RestaurantForm()
    return render(request, 'search_restaurant/create.html', {'form': form})


def update(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id) ## search_restaurant/update/2 이런 식으로 들어온다고 가정했을 때
    # restaurant = Restaurant.objects.get(id=restaurant_id)

    if request.method == 'POST' and 'id' in request.POST:
        form = RestaurantUpdateForm(request.POST, instance=restaurant) ## instance=restaurant를 통해 기존 데이터를 가져와서 수정할 수 있도록 함(instance가 없으면 새로운 PK로 새로운 데이터로 들어감)
        if form.is_valid():
            form.save()
    elif request.method == 'GET':
        # restaurant = Restaurant.object.get(id=restaurant_id) ## search_restaurant/update?id=2 이런 식으로 들어온다고 가정했을 때
        form = RestaurantUpdateForm(instance=restaurant)
        return render(request, 'search_restaurant/update.html', {'form': form})

    return HttpResponseRedirect('/search_restaurant/restaurant/list/')


def detail(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, pk=restaurant_id)
    if request.method == 'GET':
        reviews = Review.objects.filter(restaurant_id=restaurant.id).all()
        return render(request, 'search_restaurant/detail.html', {'restaurant' : restaurant, 'reviews' : reviews})
    return redirect('restaurant_list')


def delete(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, pk=restaurant_id)
    if request.method == 'POST':
        form = RestaurantDeleteForm(request.POST, instance = restaurant)
        if form.is_valid():
            restaurant.delete()
    elif request.method == 'GET':
        form = RestaurantDeleteForm(instance = restaurant)
        return render(request, 'search_restaurant/delete.html', {'form' : form})
    return redirect('restaurant_list')
    

def review_create(request, restaurant_id):
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            new_item = form.save()
            return redirect('restaurant_detail', restaurant_id)

    restaurant = get_object_or_404(Restaurant, pk=restaurant_id)
    form = ReviewForm(initial={'restaurant' : restaurant})
    return render(request, 'search_restaurant/review_create.html', {'form' : form, 'restaurant' : restaurant})


def review_delete(request, restaurant_id, review_id):
    review = get_object_or_404(Review, pk = review_id)
    review.delete()

    return redirect('restaurant_detail', restaurant_id)


def review_list(request):
    reviews = Review.objects.all().select_related('restaurant').order_by('-created_at')
    paginator = Paginator(reviews, 10)

    page = request.GET.get('page')
    pages = paginator.get_page(page)

    context = {
        'reviews' : pages,
    }
    return render(request, 'search_restaurant/review_list.html', context)
