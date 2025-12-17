from django.shortcuts import render
from .models import Car
from django.db.models import Q


def car_list(request):
    cars = Car.objects.all()

    # Простой поиск
    query = request.GET.get('q')
    if query:
        cars = cars.filter(
            Q(brand__icontains=query) |
            Q(model__icontains=query)
        )

    return render(request, 'car_list.html', {'cars': cars})


def advanced_search(request):
    cars = Car.objects.all()

    # Получаем параметры поиска
    brand = request.GET.get('brand', '')
    min_year = request.GET.get('min_year', '')
    max_year = request.GET.get('max_year', '')
    body_type = request.GET.get('body_type', '')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')

    # Фильтрация
    if brand:
        cars = cars.filter(brand__icontains=brand)
    if min_year:
        cars = cars.filter(year__gte=min_year)
    if max_year:
        cars = cars.filter(year__lte=max_year)
    if body_type:
        cars = cars.filter(body_type=body_type)
    if min_price:
        cars = cars.filter(price__gte=min_price)
    if max_price:
        cars = cars.filter(price__lte=max_price)


    body_types = Car.objects.values_list('body_type', flat=True).distinct()

    return render(request, 'search.html', {
        'cars': cars,
        'body_types': body_types,
    })