from django.urls import path
from .views import CarDetailAPIView, car_detail, car_list,CarListAPIView

api_urlpatterns = [
    path("<slug:slug>/", CarDetailAPIView.as_view()),
    path("", CarListAPIView.as_view()),
]
urlpatterns = [
    path("<slug:slug>/", car_detail, name='car_detail'),
    path('', car_list, name='cars_list'),
]
