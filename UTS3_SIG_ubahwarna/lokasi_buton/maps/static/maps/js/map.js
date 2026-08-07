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
// Menyimpan Semua Layer
// =========================

var semuaMarker = [];
var semuaPolyline = [];
var semuaPolygon = [];

// =========================
// Filter Marker Point
// =========================

function filterMarker() {

    // Hapus semua marker point
    semuaMarker.forEach(function(item){
        map.removeLayer(item.marker);
    });

    var tampilPoint = document.getElementById("point").checked;
    var wisata = document.getElementById("wisata").checked;
    var masjid = document.getElementById("masjid").checked;
    var sekolah = document.getElementById("sekolah").checked;

    semuaMarker.forEach(function(item){

        if(!tampilPoint) return;

        if(item.kategori === "wisata" && wisata){
            item.marker.addTo(map);
        }

        if(item.kategori === "masjid" && masjid){
            item.marker.addTo(map);
        }

        if(item.kategori === "sekolah" && sekolah){
            item.marker.addTo(map);
        }

    });

}

function filterPolyline(){

    semuaPolyline.forEach(function(item){
        map.removeLayer(item.layer);
    });

    let tampilSemua = document.getElementById("polyline").checked;

    if(!tampilSemua){
        return;
    }

    document.querySelectorAll(".polyline-filter").forEach(function(cb){

        if(cb.checked){

            semuaPolyline.forEach(function(item){

                if(item.id == cb.value){
                    item.layer.addTo(map);
                }

            });

        }

    });

}

function filterPolygon(){

    semuaPolygon.forEach(function(item){
        map.removeLayer(item.layer);
    });

    let tampilSemua = document.getElementById("polygon").checked;

    if(!tampilSemua){
        return;
    }

    document.querySelectorAll(".polygon-filter").forEach(function(cb){

        if(cb.checked){

            semuaPolygon.forEach(function(item){

                if(item.id == cb.value){
                    item.layer.addTo(map);
                }

            });

        }

    });

}

