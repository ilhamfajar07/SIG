from django.db import models
from django.db import models

class Geometri(models.Model):
    nama_lokasi = models.CharField(max_length=100, blank=True, null=True)
    jenis = models.CharField(max_length=50, blank=True, null=True)
    warna = models.CharField(max_length=20, default='#3388ff')
    koordinat = models.TextField() # Menyimpan data koordinat polygon (biasanya dalam format JSON string)

    def __str__(self):
        return self.nama_lokasi or "Geometri Tanpa Nama"
# Create your models here.
class mahasiswa(models.Model):
    nama = models.CharField(max_length=100)
    nim = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.nama} - {self.nim}"

from django.db import models

class Desa(models.Model):
    nama = models.CharField(max_length=100)

    def __str__(self):
        return self.nama


from django.db import models

class Geometri(models.Model):
    # Ubah opsi pilihan sesuai kebutuhan filter baru
    JENIS = (
        ("Sekolah", "Sekolah"),
        ("Kampus", "Kampus"),
        ("Masjid", "Masjid"),
        ("Benteng", "Benteng"),
        ("Gereja", "Gereja"),
    )

    nama = models.CharField(max_length=100)
    jenis = models.CharField(max_length=20, choices=JENIS)
    geometry = models.JSONField()

    # Warna khusus untuk Polygon (format hex, contoh: #3388ff)
    warna = models.CharField(
        max_length=7,
        default="#3388ff",
        blank=True
    )

    def __str__(self):
        return f"{self.nama} ({self.jenis})"