from dataclasses import dataclass

@dataclass
class Berita:
    teks: str
    url: str = ""

@dataclass
class HasilAnalisis:
    motif: str
    skor_kepercayaan: float