from django.urls import path
from .views import (
    ReviewListAPIView,
    ContactAPIView,
    index,
    categories,
    CategoryListAPIView,
    BrandListAPIView,
    all_categories,
    all_brands,
    cars_by_category,
    cars_by_brand,
    about,
    contacts
)

api_urlpatterns = [
    path("reviews/", ReviewListAPIView.as_view()),
    path("contacts/", ContactAPIView.as_view()),
    path("categories/", CategoryListAPIView.as_view()),
    path("brands/", BrandListAPIView.as_view()),
]
urlpatterns = [
    path('', index, name='index'),
    path('categories/', all_categories, name='all_categories'),
    path('brands/', all_brands, name='all_brands'),
    path('categories/<slug:slug>/', cars_by_category, name='cars_by_category'),
    path('brands/<int:brand_id>/', cars_by_brand, name='cars_by_brand'),
    path('about/', about, name='about'),
    path('contacts/', contacts, name='contacts'),
]
