"""Uji koneksi ke Neon. Jalankan dengan:  python tes_koneksi.py"""
import tomllib
from pathlib import Path

import psycopg2

berkas = Path(__file__).parent / ".streamlit" / "secrets.toml"
if not berkas.exists():
    print("GAGAL: file .streamlit\\secrets.toml belum dibuat.")
    raise SystemExit(1)

url = tomllib.loads(berkas.read_text(encoding="utf-8"))["neon"]["url"]
try:
    koneksi = psycopg2.connect(url, connect_timeout=15)
    cur = koneksi.cursor()
    cur.execute("SELECT COUNT(*), MIN(tahun), MAX(tahun) FROM jambu_mete_pusat")
    n, awal, akhir = cur.fetchone()
    print(f"BERHASIL: tabel jambu_mete_pusat berisi {n} baris, tahun {awal} sampai {akhir}.")
    koneksi.close()
except Exception as galat:
    print("GAGAL:", type(galat).__name__)
    print(str(galat)[:300])
