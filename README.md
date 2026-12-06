# 🎓 StudIQ AI — Smart Academic Summarizer & Interactive Quiz Generator

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.38%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Gemini AI](https://img.shields.io/badge/Google%20Gemini-2.5%20Flash-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Local%20Storage-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

**StudIQ AI** adalah aplikasi asisten pembelajaran berbasis kecerdasan buatan (*Artificial Intelligence*) yang dirancang untuk membantu mahasiswa dan dosen mengubah dokumen kuliah berformat **PDF** maupun tautan video pembelajaran **YouTube** menjadi ringkasan terstruktur, kuis evaluasi otomatis, serta ruang tanya jawab kontekstual (*Contextual Q&A*).

---

## ✨ Fitur Utama

- **📄 Multi-Source Input (PDF & YouTube):**
  - Ekstraksi teks otomatis dari dokumen modul, jurnal, maupun slide kuliah berformat `.pdf` (hingga 20 MB).
  - Pengambilan transkrip otomatis dari tautan video YouTube bersubtitle serta opsi *fallback* input transkrip manual.
- **📝 Ringkasan AI Multi-Gaya:**
  - **Bullet Points:** Poin-poin terstruktur lengkap dengan subjudul, kesimpulan utama, dan glosarium istilah penting.
  - **TL;DR:** Intisari super singkat untuk ulasan cepat sebelum ujian.
  - **ELI5 (*Explain Like I'm 5*):** Penjelasan konsep kompleks menggunakan analogi bahasa yang sederhana dan mudah dipahami.
- **🧠 Generator Kuis Interaktif Otomatis:**
  - Menghasilkan 5–15 soal pilihan ganda dengan pilihan tingkat kesulitan (*Easy*, *Medium*, *Hard*).
  - Penilaian otomatis (skor `0–100`) lengkap dengan pembahasan mendalam dan referensi halaman/segmen sumber materi.
- **💬 Asisten Tanya Materi (TF-IDF + Gemini RAG):**
  - Pencarian relevansi potongan teks menggunakan algoritma **TF-IDF Cosine Similarity** (*Scikit-learn*) sebelum dijawab oleh Gemini AI, sehingga jawaban tetap akurat dan berlandaskan materi.
- **📊 Analisis Efisiensi Waktu Baca:**
  - Menghitung persentase reduksi kata serta estimasi menit waktu baca yang berhasil dihemat berdasarkan kecepatan baca pengguna.
- **📤 Ekspor Dokumen Siap Cetak:**
  - Mengunduh paket ringkasan beserta soal kuis ke dalam format **PDF (`.pdf`)** dan **Microsoft Word (`.docx`)**, dengan opsi menyertakan atau menyembunyikan kunci jawaban.
- **🗂️ Arsip Riwayat Lokal (SQLite):**
  - Seluruh sesi pembelajaran tersimpan secara persisten di database SQLite (`studiq_history.db`) sehingga dapat dibuka kembali kapan saja.

---

## 🏗️ Arsitektur Proyek

Aplikasi ini dibangun menggunakan pendekatan **Modular Layered Architecture** untuk memisahkan antarmuka pengguna, logika layanan AI, validasi skema data, dan penyimpanan lokal:

```text
StudIQ-AI/
├── .streamlit/
│   └── config.toml                 # Konfigurasi tema gelap & server Streamlit
├── pages/
│   ├── 01_Dashboard.py             # Halaman utama, ringkasan metrik & akses cepat
│   ├── 02_Materi_Baru.py           # Studio unggah PDF / YouTube & konfigurasi AI
│   ├── 03_Ruang_Belajar.py         # Workspace belajar (Overview, Ringkasan, Kuis, Q&A, Export)
│   └── 04_Riwayat.py               # Manajemen arsip materi tersimpan di SQLite
├── src/
│   └── studiq/
│       ├── models/                 # Skema validasi struktur JSON (Pydantic v2)
│       ├── repositories/           # Operasi CRUD database SQLite (history_repository.py)
│       ├── services/               # Layanan inti (PDF, YouTube, AI, Quiz, QA, Metrics, Export)
│       ├── ui/                     # Desain Vibrant Aurora CSS, Sidebar & Komponen UI
│       └── utils/                  # Validator file/URL & helper pemrosesan teks
├── tests/                          # Unit testing menggunakan Pytest
├── app.py                          # Entry point aplikasi Streamlit
├── requirements.txt                # Daftar dependensi Python
└── README.md                       # Dokumentasi proyek
```

---

## 🛠️ Teknologi yang Digunakan

| Komponen | Teknologi / Pustaka |
| :--- | :--- |
| **Antarmuka Web (UI/UX)** | Streamlit, Custom HTML/CSS (*Vibrant Aurora Dark UI*), Material Icons |
| **Model Bahasa (LLM)** | Google GenAI SDK (`gemini-2.5-flash`) |
| **Validasi Data** | Pydantic v2 |
| **Ekstraksi Materi** | `PyPDF2`, `youtube-transcript-api` |
| **Pencarian Konteks Q&A** | `scikit-learn` (`TfidfVectorizer` & `cosine_similarity`) |
| **Pembuatan Dokumen** | `reportlab` (PDF) & `python-docx` (Word) |
| **Penyimpanan Lokal** | SQLite3 |
| **Pengujian** | `pytest` |

---

## 🚀 Panduan Instalasi & Menjalankan Aplikasi

### 1. Kloning Repositori
```bash
git clone https://github.com/username-anda/studiq-ai.git
cd studiq-ai
```

### 2. Buat & Aktifkan Virtual Environment
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instal Dependensi
```bash
pip install -r requirements.txt
```

### 4. Konfigurasi Gemini API Key (Opsional)
Dapatkan API Key gratis melalui [Google AI Studio](https://aistudio.google.com/apikey). Anda dapat memasukkannya langsung melalui kolom di sidebar aplikasi saat berjalan, atau menyimpannya secara permanen di `.streamlit/secrets.toml`:
```toml
GEMINI_API_KEY = "AIzaSyYourApiKeyHere"
```

### 5. Jalankan Aplikasi
```bash
streamlit run app.py
```
Aplikasi akan terbuka secara otomatis pada browser di alamat `http://localhost:8501`.

---

## 🧪 Menjalankan Pengujian (Unit Tests)

Untuk memastikan seluruh modul layanan inti berjalan dengan baik, jalankan perintah berikut:
```bash
pytest
```

---

## 📌 Catatan Sebelum Push ke GitHub

Pastikan berkas sensitif dan berkas lokal sementara tidak ikut terunggah ke repositori publik dengan menambahkan baris berikut pada `.gitignore`:
```gitignore
.venv/
__pycache__/
*.pyc
.streamlit/secrets.toml
studiq_history.db
```

---

## 📄 Lisensi

Proyek ini dikembangkan untuk keperluan akademik dan pembelajaran. Silakan gunakan dan kembangkan lebih lanjut sesuai kebutuhan.