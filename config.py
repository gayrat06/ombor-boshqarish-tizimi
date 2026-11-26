"""Ombor tizimi sozlamalari."""
import os

DB_FAYL = os.environ.get("OMBOR_DB", "ombor.db")
MAX_MIQDOR = 10000      # bitta kirim/chiqimda kiritiladigan eng katta miqdor

# Xavfsizlik
MAX_URINISH = 5         # ketma-ket noto'g'ri parol soni
BLOK_DAQIQA = 15        # hisob necha daqiqaga bloklanadi

# Hisobotlar
MIN_QOLDIQ_STANDART = 10
