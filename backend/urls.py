from django.contrib import admin
from django.urls import path
from api.views import mensagem

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/mensagem/', mensagem),  # endpoint da API
]
