from django.shortcuts import render, redirect
from django.http import JsonResponse
import json
from django.contrib import messages
from .models import Geometri


# =========================
# INPUT DATA GEOMETRI
# =========================
def input_data(request):
    if request.method == "POST":
        nama = request.POST.get("nama")
        jenis = request.POST.get("jenis")
        geometry_raw = request.POST.get("geometry", "").strip()
        warna = request.POST.get("warna", "#3388ff").strip()

        # Validasi jika user belum menggambar di peta
        if not geometry_raw:
            # Jika menggunakan django messages, aktifkan baris ini
            # messages.error(request, "Silakan gambar objek di peta")
            return render(request, "input.html", {"error": "Silakan gambar objek"})

        try:
            geometry = json.loads(geometry_raw)
            Geometri.objects.create(
                nama=nama,
                jenis=jenis,
                geometry=geometry,
                warna=warna
            )
            return redirect("input")
        except json.JSONDecodeError:
            return render(request, "input.html", {"error": "Format geometri salah"})

    # ==========================================
    # TARUH KODE NOMOR 2 DI BAGIAN INI:
    # ==========================================
    semua_geometri = Geometri.objects.all()
    
    data_polygon = []
    for g in semua_geometri:
        try:
            # Sesuaikan 'g.geometry' dengan nama field di models.py Anda (bisa 'koordinat' atau 'geometry')
            coords = g.geometry if isinstance(g.geometry, (list, dict)) else json.loads(g.geometry)
        except:
            coords = g.geometry
            
        data_polygon.append({
            'nama_lokasi': g.nama,
            'jenis': g.jenis,
            'warna': g.warna,
            'koordinat': coords
        })

    context = {
        'data_polygon_json': json.dumps(data_polygon)
    }

    return render(request, "input.html", context)
# =========================
# HAPUS SEMUA DATA GEOMETRI
# =========================
def hapus_semua(request):
    Geometri.objects.all().delete()
    return redirect("input")


# =========================
# HALAMAN PETA
# =========================

def map(request):

    nama_lokasi = Geometri.objects.values_list(
        "nama",
        flat=True
    ).distinct()


    return render(
        request,
        "map.html",
        {
            "nama_lokasi": nama_lokasi
        }
    )



# =========================
# DATA GEOJSON UNTUK LEAFLET
# =========================

def data_peta(request):
    nama = request.GET.get("nama")
    jenis = request.GET.getlist("jenis")

    data = Geometri.objects.all()

    if nama:
        data = data.filter(nama=nama)

    # Pastikan list 'jenis' tidak kosong dan tidak hanya berisi string kosong
    if jenis and any(jenis): 
        data = data.filter(jenis__in=jenis)

    hasil = []
    for d in data:
        hasil.append({
            "type": "Feature",
            "properties": {
                "nama": d.nama,
                "jenis": d.jenis,
                "warna": d.warna
            },
            "geometry": d.geometry
        })

    return JsonResponse({
        "type": "FeatureCollection",
        "features": hasil
    })