# Vigenère Cipher + Steganografi (Flask Web App)

## 📖 Deskripsi
Proyek ini merupakan implementasi gabungan antara **algoritma kriptografi klasik Vigenère Cipher** dan **teknik steganografi digital (LSB – Least Significant Bit)**.
Tujuannya adalah untuk menyembunyikan pesan rahasia ke dalam sebuah gambar, sehingga keamanan data menjadi berlapis:
- Pesan **dienkripsi terlebih dahulu** menggunakan Vigenère Cipher 🔐
- Hasil ciphertext kemudian **disisipkan ke dalam gambar** menggunakan metode LSB 🖼️

Aplikasi ini dibangun dengan **Python (Flask)** dan dijalankan di **localhost**.

## ⚙️ Fitur Utama
- Enkripsi pesan teks menggunakan Vigenère Cipher  
- Penyembunyian ciphertext ke dalam gambar (LSB steganografi)  
- Ekstraksi pesan dari gambar hasil steganografi  
- Dekripsi otomatis pesan yang diekstrak  
- Antarmuka web interaktif berbasis Flask  
- Preview hasil gambar langsung di browser  

##  Cara Menjalankan
1. Pastikan Python sudah terinstal.
2. Install dependensi:
   ```bash
   pip install flask pillow
3. Jalankan aplikasi:
   ```bash
   python app.py
4. Buka browser pada alamat http://127.0.0.1:5000
   
   📦 Dependensi
      - Python 3.x
      - Flask
      - Pillow
## 👨‍💻 Kontributor

Dikembangkan oleh **[Rahmat Nailul Fauzi]**

Untuk tugas mata kuliah Kriptografi.
