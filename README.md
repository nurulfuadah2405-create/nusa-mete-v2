# Nusa Mete

Dashboard jambu mete Nusa Tenggara Timur 2022-2025 (Streamlit + Neon).

Jalankan di komputer (Windows):

    py -3.12 -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    streamlit run app.py

Tanpa `.streamlit/secrets.toml`, aplikasi memakai `data/jambu_mete_pusat.csv`.
Untuk Neon: salin `.streamlit/secrets.toml.example` menjadi `secrets.toml`, isi
connection string, lalu uji dengan `python tes_koneksi.py`.
Jangan unggah secrets.toml ke GitHub.
