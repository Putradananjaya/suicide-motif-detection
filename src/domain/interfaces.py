from abc import ABC, abstractmethod
from src.domain.entities import Berita, HasilAnalisis

class ModelNLP(ABC):
    @abstractmethod
    def prediksi(self, berita: Berita) -> HasilAnalisis:
        """Semua model AI yang dipakai harus punya fungsi prediksi ini."""
        pass