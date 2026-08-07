from django.db import models


class Lokasi(models.Model):

    JENIS = (
        ('point', 'Point'),
        ('polyline', 'Polyline'),
        ('polygon', 'Polygon'),
    )

    KATEGORI = (
        ('wisata', 'Wisata'),
        ('masjid', 'Masjid'),
        ('sekolah', 'Sekolah'),
    )

    warna = models.CharField(
        max_length=20,
        default="#0000ff"
    )

    nama_lokasi = models.CharField(max_length=100)

    jenis = models.CharField(
        max_length=20,
        choices=JENIS,
        default='point'
    )

    latitude = models.FloatField(
        null=True,
        blank=True
    )

    longitude = models.FloatField(
        null=True,
        blank=True
    )

    koordinat = models.TextField(
        null=True,
        blank=True
    )

    kategori = models.CharField(
        max_length=20,
        choices=KATEGORI,
        blank=True,
        null=True
    )

    def __str__(self):
        return self.nama_lokasi