from django.db import models

# ==========================================
# TABLE 1: FOOD & BEVERAGES INVENTORY
# ==========================================
class MakananMinuman(models.Model):
    TYPE_CHOICES = [('CAIR', 'Liquid Item'), ('PADAT', 'Dry/Solid Food')]
    UNIT_CHOICES = [('BOX', 'Box'), ('PCS', 'Pcs'), ('PAK', 'Pack'), ('BOTOL', 'Bottle'), ('LITER', 'Liter')]

    nama_barang = models.CharField(max_length=100, verbose_name="Item Name")
    jenis_barang = models.CharField(max_length=5, choices=TYPE_CHOICES, verbose_name="Item Type")
    satuan = models.CharField(max_length=10, choices=UNIT_CHOICES, default='PCS', verbose_name="Unit")
    kuantitas = models.IntegerField(default=1, verbose_name="Quantity")
    gudang_lokasi = models.CharField(max_length=30, blank=True, verbose_name="Storage Allocation")
    tanggal_masuk = models.DateTimeField(auto_now_add=True, verbose_name="Timestamp In")

    def save(self, *args, **kwargs):
        # Automated business logic routing for food and beverage segregation
        self.gudang_lokasi = 'Warehouse A' if self.jenis_barang == 'CAIR' else 'Warehouse B'
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nama_barang

    class Meta:
        verbose_name = "Food & Beverage"
        verbose_name_plural = "Food & Beverages Inventory"


# ==========================================
# TABLE 2: FRESH PRODUCE INVENTORY
# ==========================================
class BuahSayur(models.Model):
    TYPE_CHOICES = [('DINGIN', 'Cold Storage (Chiller Required)'), ('RUANGAN', 'Ambient Temp (Dry)')]
    UNIT_CHOICES = [('KG', 'Kilogram (Kg)'), ('BOX', 'Box / Crate'), ('IKAT', 'Bundle'), ('PCS', 'Pcs')]

    nama_komoditas = models.CharField(max_length=100, verbose_name="Produce Name")
    jenis_komoditas = models.CharField(max_length=10, choices=TYPE_CHOICES, verbose_name="Storage Requirement")
    satuan = models.CharField(max_length=10, choices=UNIT_CHOICES, default='KG', verbose_name="Unit")
    kuantitas = models.IntegerField(default=1, verbose_name="Quantity")
    gudang_lokasi = models.CharField(max_length=30, blank=True, verbose_name="Storage Allocation")
    tanggal_kadaluwarsa = models.DateField(verbose_name="Expired Date", null=True, blank=True)
    tanggal_masuk = models.DateTimeField(auto_now_add=True, verbose_name="Timestamp In")

    def save(self, *args, **kwargs):
        # Cold-chain storage optimization logic to prevent perishables from spoiling
        self.gudang_lokasi = 'Warehouse A (Chiller)' if self.jenis_komoditas == 'DINGIN' else 'Warehouse B (Dry Ambient)'
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nama_komoditas

    class Meta:
        verbose_name = "Fresh Produce"
        verbose_name_plural = "Fresh Produce Inventory"


# ==========================================
# TABLE 3: FASHION & APPAREL INVENTORY
# ==========================================
class Pakaian(models.Model):
    GENDER_CHOICES = [('PRIA', "Men's Apparel"), ('WANITA', "Women's Apparel")]
    UNIT_CHOICES = [('PCS', 'Pcs / Piece'), ('LUSIN', 'Dozen (12 Pcs)'), ('BOX', 'Carton Box')]

    nama_pakaian = models.CharField(max_length=100, verbose_name="Apparel Name")
    kategori_gender = models.CharField(max_length=10, choices=GENDER_CHOICES, verbose_name="Gender Category")
    satuan = models.CharField(max_length=10, choices=UNIT_CHOICES, default='PCS', verbose_name="Unit")
    kuantitas = models.IntegerField(default=1, verbose_name="Quantity")
    gudang_lokasi = models.CharField(max_length=30, blank=True, verbose_name="Storage Allocation")
    tanggal_masuk = models.DateTimeField(auto_now_add=True, verbose_name="Timestamp In")

    def save(self, *args, **kwargs):
        # Industrial fashion picking warehouse optimization logic
        self.gudang_lokasi = 'Warehouse C (Men Fashion)' if self.kategori_gender == 'PRIA' else 'Warehouse D (Women Fashion)'
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nama_pakaian

    class Meta:
        verbose_name = "Apparel"
        verbose_name_plural = "Fashion & Apparel Inventory"
