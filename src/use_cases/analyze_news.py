from src.domain.entities import Berita, HasilAnalisis
from src.domain.interfaces import ModelNLP

class AnalisisBeritaUseCase:
    # Model AI disuntikkan dari luar (Dependency Injection)
    def __init__(self, model: ModelNLP):
        self.model = model

    def jalankan(self, teks_berita: str) -> HasilAnalisis:
        # Di tahap ini, kamu bisa tambahkan kode Sastrawi untuk membersihkan teks nanti
        berita_input = Berita(teks=teks_berita.strip())
        
        # Minta model AI untuk melakukan prediksi
        hasil = self.model.prediksi(berita_input)
        return hasil