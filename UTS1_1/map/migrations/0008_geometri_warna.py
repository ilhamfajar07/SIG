# Generated manually - menambahkan field warna untuk Polygon

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('map', '0007_remove_geometri_desa_geometri_nama_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='geometri',
            name='warna',
            field=models.CharField(blank=True, default='#3388ff', max_length=7),
        ),
    ]
