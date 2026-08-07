from django.urls import path
from . import views

urlpatterns=[

    path("",views.input_data,name="input"),

    path("map/",views.map,name="map"),

    path("data/",views.data_peta,name="data"),

    path("hapus-semua/",views.hapus_semua,name="hapus_semua"),

]