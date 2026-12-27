# RentalKu - Sistem Manajemen Rental Kendaraan

## Cara menjalankan (Windows)

Jalankan dari folder `integrated-web-app`:

    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    copy .env.example .env
    uvicorn backend.main:app --reload

Buka http://127.0.0.1:8000 dan http://127.0.0.1:8000/docs

## Modul Java

    cd java-module/src
    javac Main.java
    java Main 
