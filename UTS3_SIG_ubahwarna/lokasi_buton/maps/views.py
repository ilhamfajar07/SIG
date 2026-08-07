import json
from django.http import JsonResponse

from django.shortcuts import render, redirect, get_object_or_404
from .models import Lokasi
from .forms import LokasiForm


def index(request):

    edit_data = None

    # PROSES SIMPAN / UPDATE DULU
    if request.method == "POST":

        lokasi_id = request.POST.get("lokasi_id")

        if lokasi_id:
            lokasi = get_object_or_404(Lokasi, id=lokasi_id)
            form = LokasiForm(request.POST, instance=lokasi)
        else:
            form = LokasiForm(request.POST)

        if form.is_valid():

            lokasi = form.save(commit=False)

            if lokasi.jenis == "point":
                lokasi.koordinat = ""

            else:
                lokasi.latitude = None
                lokasi.longitude = None
                lokasi.kategori = None

            lokasi.save()
            return redirect("index")

        else:
            print(form.errors)

    # BARU PROSES EDIT
    elif request.GET.get("edit"):

        edit_data = get_object_or_404(
            Lokasi,
            id=request.GET.get("edit")
        )

        form = LokasiForm(instance=edit_data)

    else:
        form = LokasiForm()

    lokasi = Lokasi.objects.all()

    # Siapkan data koordinat untuk Polyline dan Polygon
    for item in lokasi:

        if item.jenis != "point" and item.koordinat:

            titik = []

            baris_koordinat = item.koordinat.strip().split("\n")

            for baris in baris_koordinat:

                try:
                    lat, lng = baris.split(",")

                    titik.append([
                        float(lat.strip()),
                        float(lng.strip())
                    ])

                except ValueError:
                    pass

            item.koordinat_json = json.dumps(titik)

        else:

            item.koordinat_json = "[]"

    return render(request, "maps/index.html", {
        "form": form,
        "lokasi": lokasi,
        "edit_data": edit_data
    })


def hapus_lokasi(request, id):
    lokasi = get_object_or_404(Lokasi, id=id)
    lokasi.delete()
    return redirect("index")

def ubah_warna(request):

    if request.method == "POST":

        data = json.loads(request.body)

        lokasi = Lokasi.objects.get(id=data["id"])

        lokasi.warna = data["warna"]

        lokasi.save()

        return JsonResponse({
            "status":"ok"
        })

    return JsonResponse({
        "status":"error"
    })