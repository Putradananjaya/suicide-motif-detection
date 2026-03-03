# 🔍 Sistem Deteksi Motif Berita

Aplikasi web sederhana berbasis Python (menggunakan **Streamlit**) yang dirancang untuk menganalisis teks berita nasional dan mendeteksi kecenderungan motif atau faktor pendorong di balik suatu berita (misalnya pada kasus-kasus tertentu seperti bunuh diri atau insiden lainnya).

Aplikasi ini menggunakan simulasi model Natural Language Processing (NLP), yang saat ini mengimplementasikan **Mock IndoBERT** untuk memberikan prediksi dan skor kepercayaan (confidence score). Cocok sebagai *Proof of Concept* (PoC) sebelum model AI atau NLP yang asli diintegrasikan.

---

## ✨ Fitur Utama
1. **Antarmuka Pengguna Interaktif**: UI sederhana namun fungsional menggunakan Streamlit untuk memudahkan pengguna memasukkan teks berita.
2. **Pemrosesan Teks (NLP)**: Memproses teks panjang secara langsung dan menampilkan hasil kategorisasi motif.
3. **Kategori Motif yang Didukung (Simulasi)**:
   - Tekanan Ekonomi
   - Masalah Keluarga
   - Perundungan
   - Depresi
4. **Indikator Kepercayaan (Confidence Score)**: Menampilkan tingkat keyakinan (akurasi simulasi saat ini di-set pada angka tertentu misalnya 85%) dari model AI terhadap motif yang terdeteksi.
5. **Arsitektur Clean Architecture**: Struktur kode terbagi dengan baik antara `domain`, `use_cases`, dan `infrastructure` yang memudahkan skalabilitas atau penggantian dengan model Machine Learning nyata (PyTorch/Transformers) di masa depan.

---

## 🛠️ Prasyarat (Requirements)
Pastikan sistem Anda sudah memiliki:
- **Python 3.8+**
- **pip** (Python package installer)

---

## 🚀 Langkah-langkah Instalasi & Menjalankan Aplikasi

Ikuti panduan berikut ini untuk menginstal dan menjalankan aplikasi secara lokal:

### 1. Buka Terminal / Command Prompt
Pastikan Anda sudah berada di dalam folder (direktori) utama proyek ini.
```bash
cd /Users/putradananjaya/Intens/suicide-motif-detection
```

### 2. Buat Virtual Environment (Opsional tapi sangat direkomendasikan)
Virtual environment membantu agar dependensi aplikasi ini tidak berbenturan dengan proyek Python Anda lainnya.
```bash
python3 -m venv venv
```

### 3. Aktifkan Virtual Environment
- **Untuk pengguna Mac/Linux:**
  ```bash
  source venv/bin/activate
  ```
- **Untuk pengguna Windows:**
  ```cmd
  venv\Scripts\activate
  ```

### 4. Install Dependensi
Kebutuhan utama (seperti `streamlit`) perlu diinstall baik secara manual maupun lewat file requirements.
*Jika ada file `requirements.txt`*:
```bash
pip install -r requirements.txt
```
*Atau install Streamlit secara langsung*:
```bash
pip install streamlit
```

### 5. Jalankan Aplikasi
Gunakan perintah `streamlit run` untuk memulai server lokal.
```bash
streamlit run app.py
```

### 6. Buka di Browser
Setelah perintah di atas dijalankan, Streamlit akan otomatis membuka tab baru di browser Anda (biasanya di `http://localhost:8501`). Jika tidak terbuka otomatis, Anda bisa mengklik link yang muncul di terminal.

---

## 📂 Struktur Proyek Secara Singkat
- `app.py`: Titik masuk (entry point) aplikasi Streamlit yang mengatur UI.
- `src/domain/`: Menyimpan entitas dan antarmuka utama (rules bisnis).
- `src/use_cases/`: Berisi alur logika aplikasi (seperti analisis teks).
- `src/infrastructure/`: Menampung implementasi konkret seperti integrasi model Machine Learning (`ml_models`), web scraper, dan basis data.
