from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('hapus/<int:id>/', views.hapus_lokasi, name='hapus_lokasi'),
]