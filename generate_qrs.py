import qrcode
import os

# 1. Daftar URL SOP beserta Halamannya (Disesuaikan dengan FIle_Document_SOP.pdf)
# Format URL diarahkan langsung ke file PDF agar browser otomatis lompat ke halaman yang dituju
daftar_sop = {
    "SOP_1_Buka_Tutup_Halaman_10": "https://wemviafrialdo.github.io/Pengelolaan-laboratorium/FIle_Document_SOP.pdf#page=10",
    "SOP_2_Perawatan_Preventif_Halaman_17": "https://wemviafrialdo.github.io/Pengelolaan-laboratorium/FIle_Document_SOP.pdf#page=17",
    "SOP_3_Backup_Recovery_Halaman_23": "https://wemviafrialdo.github.io/Pengelolaan-laboratorium/FIle_Document_SOP.pdf#page=23",
    "SOP_4_Bahan_Habis_Pakai_Halaman_29": "https://wemviafrialdo.github.io/Pengelolaan-laboratorium/FIle_Document_SOP.pdf#page=29",
    "SOP_5_Mitigasi_Siber_Halaman_35": "https://wemviafrialdo.github.io/Pengelolaan-laboratorium/FIle_Document_SOP.pdf#page=35"
}

# 2. Fungsi untuk membuat QR Code Permanen dan Berkualitas Tinggi
def buat_qr_code(nama_file, url_tujuan):
    print(f"Sedang memproses {nama_file}...")
    
    # Konfigurasi QR Code standar industri (Static & Permanen)
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H, # Ketelitian tinggi (Aman jika ingin ditempel logo di tengah)
        box_size=15, # Resolusi besar dan tajam saat dicetak
        border=4,    # Batas putih di sekitar QR Code
    )
    
    # Memasukkan URL data
    qr.add_data(url_tujuan)
    qr.make(fit=True)
    
    # Membuat gambar QR Code (Hitam dan Putih murni)
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Menyimpan file gambar
    nama_png = f"{nama_file}.png"
    img.save(nama_png)
    print(f"Sukses! Berhasil disimpan sebagai: {nama_png}\n")

# 3. Eksekusi Perulangan untuk Pembuatan Otomatis
if __name__ == "__main__":
    print("=== AUTOMATION QR CODE GENERATOR STARTED ===\n")
    
    # Looping seluruh daftar SOP
    for nama, url in daftar_sop.items():
        buat_qr_code(nama, url)
        
    print("=== SEMUA QR CODE BERHASIL DICETAK SEUMUR HIDUP ===")
    