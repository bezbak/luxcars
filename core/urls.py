from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from apps.settings.urls import api_urlpatterns as settings_api
from apps.cars.urls import api_urlpatterns as cars_api

api_v1_urlpatterns = [
    path('', include(settings_api)),
    path('cars/', include(cars_api)),

]

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.settings.urls')),
    path('cars/', include('apps.cars.urls')),
    path('api/v1/', include(api_v1_urlpatterns))
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
