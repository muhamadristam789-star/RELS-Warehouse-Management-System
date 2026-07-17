document.addEventListener('DOMContentLoaded', function () {
  // 1. FOOD & BEVERAGES AUTOMATION
  const jenisBarangSelect = document.querySelector('#id_jenis_barang');
  const lokasiBarangField = document.querySelector('.field-gudang_lokasi .readonly');
  if (jenisBarangSelect && lokasiBarangField) {
    function updateMakananGudang() {
      if (jenisBarangSelect.value === 'CAIR') {
        lokasiBarangField.textContent = 'Warehouse A';
        lokasiBarangField.style.color = '#2980b9';
      } else if (jenisBarangSelect.value === 'PADAT') {
        lokasiBarangField.textContent = 'Warehouse B';
        lokasiBarangField.style.color = '#27ae60';
      } else {
        lokasiBarangField.textContent = '-';
        lokasiBarangField.style.color = '#333';
      }
      lokasiBarangField.style.fontWeight = 'bold';
    }
    jenisBarangSelect.addEventListener('change', updateMakananGudang);
    updateMakananGudang();
  }

  // 2. FRESH PRODUCE AUTOMATION
  const jenisKomoditasSelect = document.querySelector('#id_jenis_komoditas');
  const lokasiKomoditasField = document.querySelector('.field-gudang_lokasi .readonly');
  if (jenisKomoditasSelect && lokasiKomoditasField) {
    function updateBuahGudang() {
      if (jenisKomoditasSelect.value === 'DINGIN') {
        lokasiKomoditasField.textContent = 'Warehouse A (Chiller)';
        lokasiKomoditasField.style.color = '#2980b9';
      } else if (jenisKomoditasSelect.value === 'RUANGAN') {
        lokasiKomoditasField.textContent = 'Warehouse B (Dry Ambient)';
        lokasiKomoditasField.style.color = '#27ae60';
      } else {
        lokasiKomoditasField.textContent = '-';
        lokasiKomoditasField.style.color = '#333';
      }
      lokasiKomoditasField.style.fontWeight = 'bold';
    }
    jenisKomoditasSelect.addEventListener('change', updateBuahGudang);
    updateBuahGudang();
  }

  // 3. FASHION & APPAREL AUTOMATION
  const kategoriGenderSelect = document.querySelector('#id_kategori_gender');
  const lokasiPakaianField = document.querySelector('.field-gudang_lokasi .readonly');
  if (kategoriGenderSelect && lokasiPakaianField) {
    function updatePakaianGudang() {
      if (kategoriGenderSelect.value === 'PRIA') {
        lokasiPakaianField.textContent = 'Warehouse C (Men Fashion)';
        lokasiPakaianField.style.color = '#e67e22';
      } else if (kategoriGenderSelect.value === 'WANITA') {
        lokasiPakaianField.textContent = 'Warehouse D (Women Fashion)';
        lokasiPakaianField.style.color = '#9b59b6';
      } else {
        lokasiPakaianField.textContent = '-';
        lokasiPakaianField.style.color = '#333';
      }
      lokasiPakaianField.style.fontWeight = 'bold';
    }
    kategoriGenderSelect.addEventListener('change', updatePakaianGudang);
    updatePakaianGudang();
  }
});
