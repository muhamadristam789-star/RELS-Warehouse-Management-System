from django.contrib import admin
from django.utils.html import format_html
from .models import MakananMinuman, BuahSayur, Pakaian

# Global branding localization parameters for RELS Ecosystem
admin.site.site_header = "RELS Admin Control Center"
admin.site.site_title = "RELS Admin Portal"
admin.site.index_title = "Welcome to RELS Enterprise Control Panel"

@admin.register(MakananMinuman)
class MakananMinumanAdmin(admin.ModelAdmin):
    list_display = ('nama_barang', 'jenis_barang', 'gudang_lokasi', 'kuantitas', 'satuan', 'tombol_kembali_dashboard')
    fields = ['nama_barang', 'jenis_barang', 'satuan', 'kuantitas', 'gudang_lokasi']
    readonly_fields = ('gudang_lokasi',)

    # Injecting async automation scripts into the standard admin form layer
    class Media:
        js = ('tracking/js/gudang_otomatis.js',)

    # Custom HTML button generation for streamlined UX dashboard redirection
    def tombol_kembali_dashboard(self, obj):
        return format_html('<a class="button" style="background-color: #2980b9; color: white; padding: 4px 10px; border-radius: 4px; text-decoration: none; font-weight: bold;" href="{}">🏠 Return to Dashboard</a>', '/')
    tombol_kembali_dashboard.short_description = 'Navigation'

@admin.register(BuahSayur)
class BuahSayurAdmin(admin.ModelAdmin):
    list_display = ('nama_komoditas', 'jenis_komoditas', 'gudang_lokasi', 'kuantitas', 'satuan', 'tanggal_kadaluwarsa', 'tombol_kembali_dashboard')
    fields = ['nama_komoditas', 'jenis_komoditas', 'satuan', 'kuantitas', 'tanggal_kadaluwarsa', 'gudang_lokasi']
    readonly_fields = ('gudang_lokasi',)

    class Media:
        js = ('tracking/js/gudang_otomatis.js',)

    def tombol_kembali_dashboard(self, obj):
        return format_html('<a class="button" style="background-color: #2980b9; color: white; padding: 4px 10px; border-radius: 4px; text-decoration: none; font-weight: bold;" href="{}">🏠 Return to Dashboard</a>', '/')
    tombol_kembali_dashboard.short_description = 'Navigation'

@admin.register(Pakaian)
class PakaianAdmin(admin.ModelAdmin):
    list_display = ('nama_pakaian', 'kategori_gender', 'gudang_lokasi', 'kuantitas', 'satuan', 'tombol_kembali_dashboard')
    fields = ['nama_pakaian', 'kategori_gender', 'satuan', 'kuantitas', 'gudang_lokasi']
    readonly_fields = ('gudang_lokasi',)

    class Media:
        js = ('tracking/js/gudang_otomatis.js',)

    def tombol_kembali_dashboard(self, obj):
        return format_html('<a class="button" style="background-color: #2980b9; color: white; padding: 4px 10px; border-radius: 4px; text-decoration: none; font-weight: bold;" href="{}">🏠 Return to Dashboard</a>', '/')
    tombol_kembali_dashboard.short_description = 'Navigation'
