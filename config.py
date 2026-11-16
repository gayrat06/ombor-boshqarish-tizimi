"""Ombor tizimi sozlamalari."""
import os

DB_FAYL = os.environ.get("OMBOR_DB", "ombor.db")
MAX_MIQDOR = 10000      # bitta kirim/chiqimda kiritiladigan eng katta miqdor
