from django.urls import path, include
from django.contrib import admin

urlpatterns = [
    path('admin/', admin.site.urls),
    path('escola/',       include('escola.urls')),
    path('investigacao/', include('investigacao.urls')),
    path('restaurante/',  include('restaurante.urls')),
]