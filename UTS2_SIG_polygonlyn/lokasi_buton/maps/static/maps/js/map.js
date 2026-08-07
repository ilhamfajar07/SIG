// =========================
// Membuat Peta
// =========================

var map = L.map('map').setView([-5.3097, 122.9885], 10);

// =========================
// OpenStreetMap
// =========================

L.tileLayer(
    'https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',
    {
        attribution: '© OpenStreetMap'
    }
).addTo(map);

// =========================
// Menyimpan Semua Marker
// =========================

var semuaMarker = [];
var semuaPolyline = [];
var semuaPolygon = [];

// =========================
// Filter Marker
// =========================

function filterMarker() {

    // ===== POINT =====

    semuaMarker.forEach(function(item){
        map.removeLayer(item.marker);
    });

    var tampilPoint = document.getElementById("point").checked;
    var wisata = document.getElementById("wisata").checked;
    var masjid = document.getElementById("masjid").checked;
    var sekolah = document.getElementById("sekolah").checked;

    semuaMarker.forEach(function(item){

        if(item.jenis === "point" && tampilPoint){

            if(item.kategori === "wisata" && wisata){
                item.marker.addTo(map);
            }

            if(item.kategori === "masjid" && masjid){
                item.marker.addTo(map);
            }

            if(item.kategori === "sekolah" && sekolah){
                item.marker.addTo(map);
            }

        }

    });

    // ===== POLYLINE =====

    semuaPolyline.forEach(function(line){
        map.removeLayer(line);
    });

    if(document.getElementById("polyline").checked){

        semuaPolyline.forEach(function(line){
            line.addTo(map);
        });

    }

    // ===== POLYGON =====

    semuaPolygon.forEach(function(poly){
        map.removeLayer(poly);
    });

    if(document.getElementById("polygon").checked){

        semuaPolygon.forEach(function(poly){
            poly.addTo(map);
        });

    }

}


