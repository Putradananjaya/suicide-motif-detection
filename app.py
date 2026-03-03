import streamlit as st
from src.use_cases.analyze_news import AnalisisBeritaUseCase
from src.infrastructure.ml_models.mock_model import MockIndoBERT

# 1. Setup Arsitektur (Menghubungkan komponen)
# Jika IndoBERT asli sudah siap, kamu cukup ganti baris ini:
model_ai = MockIndoBERT() 
use_case = AnalisisBeritaUseCase(model=model_ai)

# 2. Tampilan UI Streamlit
st.title("🔍 Sistem Deteksi Motif Berita")
st.write("Masukkan teks berita nasional untuk menganalisis kecenderungan motif di baliknya.")

input_teks = st.text_area("Teks Berita:", height=200)

if st.button("Analisis Sekarang"):
    if input_teks:
        with st.spinner('Sedang memproses dengan NLP...'):
            # 3. Jalankan Use Case
            hasil = use_case.jalankan(input_teks)
            
            # 4. Tampilkan Hasil
            st.success("Analisis Selesai!")
            st.metric(label="Motif Terdeteksi", value=hasil.motif)
            st.info(f"Tingkat Kepercayaan Model: {hasil.skor_kepercayaan * 100}%")
    else:
        st.warning("Teks berita tidak boleh kosong.")