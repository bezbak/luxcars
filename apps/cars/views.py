from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.generics import ListAPIView
from rest_framework.response import Response
from rest_framework import status
from .models import Car
from .serializers import CarDetailSerializer, CarListSerializer


class CarListAPIView(ListAPIView):
    serializer_class = CarListSerializer

    def get_queryset(self):
        queryset = Car.objects.prefetch_related(
            "images").select_related("brand", "category")

        category = self.request.GET.get("category")
        brand = self.request.GET.get("brand")
        price_from = self.request.GET.get("price_from")
        price_to = self.request.GET.get("price_to")

        if category:
            queryset = queryset.filter(category__slug=category)

        if brand:
            queryset = queryset.filter(brand__id=brand)

        if price_from:
            queryset = queryset.filter(price_per_day__gte=price_from)

        if price_to:
            queryset = queryset.filter(price_per_day__lte=price_to)

        return queryset.order_by("-created_at")


class CarDetailAPIView(APIView):
    def get(self, request, slug):
        try:
            car = Car.objects.prefetch_related("images").get(slug=slug)
        except Car.DoesNotExist:
            return Response({"error": "Car not found"}, status=404)

        serializer = CarDetailSerializer(car)
        return Response(serializer.data)


def car_list(request):
    return render(request, "catalog.html")


def car_detail(request, slug):
    return render(request, "detail.html", {"slug": slug})
