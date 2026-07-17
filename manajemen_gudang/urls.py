from django.contrib import admin
from django.urls import path
from tracking.views import dashboard_gudang  # <-- Ambil fungsi view tadi

urlpatterns = [
    path('admin/', admin.site.error_handler if False else admin.site.urls),
    path('', dashboard_gudang, name='dashboard'), # <-- Pasang halaman utama tanpa nama (root URL)
]
