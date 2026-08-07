from django import forms
from .models import Lokasi


class LokasiForm(forms.ModelForm):

    class Meta:
        model = Lokasi

        fields = [
            'nama_lokasi',
            'jenis',
            'latitude',
            'longitude',
            'koordinat',
            'kategori',
            'warna'
        ]

        labels = {
            'nama_lokasi': 'Nama Lokasi',
            'jenis': 'Jenis Geometri',
            'latitude': 'Latitude',
            'longitude': 'Longitude',
            'koordinat': 'Koordinat',
            'kategori': 'Kategori',
            'warna':'Warna',
        }

        widgets = {

            'nama_lokasi': forms.TextInput(attrs={
                'placeholder': 'Masukkan nama lokasi'
            }),

            'jenis': forms.Select(attrs={
                'id': 'jenis'
            }),

            'latitude': forms.NumberInput(attrs={
                'id': 'latitude',
                'step': 'any',
                'placeholder': '-5.465138'
            }),

            'longitude': forms.NumberInput(attrs={
                'id': 'longitude',
                'step': 'any',
                'placeholder': '122.861701'
            }),

            'koordinat': forms.Textarea(attrs={
                'id': 'koordinat',
                'rows': 5,
                'placeholder': 'Contoh:\n-5.465138,122.861701\n-5.466200,122.862400\n-5.467500,122.863800'
            }),

            'kategori': forms.Select(attrs={
                'id': 'kategori'
            }),

            'warna': forms.TextInput(attrs={
                'type': 'color',
                'id': 'warna'
            }),

        }