import random
from src.domain.entities import Berita, HasilAnalisis
from src.domain.interfaces import ModelNLP

class MockIndoBERT(ModelNLP):
    def prediksi(self, berita: Berita) -> HasilAnalisis:
        # Ini hanya simulasi. Nanti akan diganti dengan logika PyTorch/Transformers
        daftar_motif = ["Tekanan Ekonomi", "Masalah Keluarga", "Perundungan", "Depresi"]
        motif_terpilih = random.choice(daftar_motif)
        
        return HasilAnalisis(
            motif=motif_terpilih, 
            skor_kepercayaan=0.85 # Simulasi akurasi 85%
        )