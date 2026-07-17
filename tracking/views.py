from django.shortcuts import render
from django.db.models import Sum
from .models import MakananMinuman, BuahSayur, Pakaian

def dashboard_gudang(request):
    semua_makanan = MakananMinuman.objects.all().order_by('-tanggal_masuk')
    semua_buah_sayur = BuahSayur.objects.all().order_by('-tanggal_masuk')
    semua_pakaian = Pakaian.objects.all().order_by('-tanggal_masuk')
    
    total_cair = MakananMinuman.objects.filter(jenis_barang='CAIR').aggregate(total=Sum('kuantitas'))['total'] or 0
    total_dingin = BuahSayur.objects.filter(jenis_komoditas='DINGIN').aggregate(total=Sum('kuantitas'))['total'] or 0
    total_stok_gudang_a = total_cair + total_dingin

    total_padat = MakananMinuman.objects.filter(jenis_barang='PADAT').aggregate(total=Sum('kuantitas'))['total'] or 0
    total_ruangan = BuahSayur.objects.filter(jenis_komoditas='RUANGAN').aggregate(total=Sum('kuantitas'))['total'] or 0
    total_stok_gudang_b = total_padat + total_ruangan

    total_stok_gudang_c = Pakaian.objects.filter(kategori_gender='PRIA').aggregate(total=Sum('kuantitas'))['total'] or 0
    total_stok_gudang_d = Pakaian.objects.filter(kategori_gender='WANITA').aggregate(total=Sum('kuantitas'))['total'] or 0

    konteks = {
        'semua_makanan': semua_makanan,
        'semua_buah_sayur': semua_buah_sayur,
        'semua_pakaian': semua_pakaian,
        'total_gudang_a': total_stok_gudang_a,
        'total_gudang_b': total_stok_gudang_b,
        'total_gudang_c': total_stok_gudang_c,
        'total_gudang_d': total_stok_gudang_d,
    }
    return render(request, 'tracking/dashboard.html', konteks)
