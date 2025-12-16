from django.shortcuts import render, get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Review, Contact, Main, UniqueText, PageContent
from apps.cars.models import Brend, Category, Car
from .serializers import (
    ReviewSerializer,
    ContactSerializer
)
from apps.cars.serializers import CategorySerializer, BrandSerializer


def index(request):
    brends = Brend.objects.all()
    categories = Category.objects.all()
    cars = Car.objects.all()
    main = Main.objects.last()  # Без [-1], чтобы не было ошибки если пусто
    unique_texts = UniqueText.objects.all()
    context = {
        'brends': brends,
        'categories': categories,
        'cars': cars,
        'main': main,
        'unique_texts': unique_texts
    }
    return render(request, 'index.html', context)


class ReviewListAPIView(APIView):
    def get(self, request):
        reviews = Review.objects.filter(is_active=True)
        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data)


class ContactAPIView(APIView):
    def get(self, request):
        contact = Contact.objects.first()
        serializer = ContactSerializer(contact)
        return Response(serializer.data)


class CategoryListAPIView(APIView):
    def get(self, request):
        categories = Category.objects.all()
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data)


class BrandListAPIView(APIView):
    def get(self, request):
        brands = Brend.objects.all()
        serializer = BrandSerializer(brands, many=True)
        return Response(serializer.data)


def categories(request):
    categories = Category.objects.all()
    cars = Car.objects.all()[:6]
    return render(request, 'categories.html', {'categories': categories, 'cars': cars})


def brends(request):
    brends = Brend.objects.all()
    cars = Car.objects.all()[:6]
    return render(request, 'brends.html', {'brends': brends, 'cars': cars})


def all_categories(request):
    categories = Category.objects.all()
    cars = Car.objects.all()[:6]
    brands = Brend.objects.all()
    return render(request, "categories.html", {"categories": categories, "brands": brands, "cars": cars})


def all_brands(request):

    brands = Brend.objects.all()
    categories = Category.objects.all()
    cars = Car.objects.all()[:6]
    return render(request, "brands.html", {"brands": brands, "categories": categories, "cars": cars})


def cars_by_category(request, slug):
    category = Category.objects.get(slug=slug)
    cars = Car.objects.filter(category=category)
    brands = Brend.objects.all()
    categories = Category.objects.all()
    return render(request, "catalog.html", {
        "cars": cars,
        "category": category,
        "brands": brands,
        "categories": categories,
        "filter_mode": "category"
    })


def cars_by_brand(request, brand_id):
    brand = Brend.objects.get(id=brand_id)
    cars = Car.objects.filter(brand=brand)
    categories = Category.objects.all()
    brands = Brend.objects.all()
    return render(request, "catalog.html", {
        "cars": cars,
        "brand": brand,
        "brands": brands,
        "categories": categories,
        "filter_mode": "brand"
    })


def about(request):
    about = get_object_or_404(PageContent, page='about')
    return render(request, "about.html", {"about": about})


def contacts(request):
    contacts = get_object_or_404(PageContent, page='contacts')
    return render(request, "contacts.html", {"contacts": contacts})
