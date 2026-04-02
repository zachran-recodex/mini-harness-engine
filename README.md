# Mini Harness Engine (2026 Edition) 🚀

Repositori ini adalah sebuah *boilerplate* standar **Harness Engineering** untuk menjalankan dan mengelola operasi AI generatif/agen otonom agar lebih stabil, efisien, dan memiliki kesadaran konteks yang mendalam.

## Daftar Fitur Utama
*   **Agent Loop (`engine/loop.py`)**: Mesin penggerak yang menangani eksekusi otomatis model AI, penanganan fungsi/alat (tool-call), hingga aliran percakapan (*stream*).
*   **Loop Detection (`middleware/loop_detection.py`)**: *Middleware* pelindung agar agen AI tidak terjebak dalam ***doom loops*** (misal: mengedit satu file terus-menerus tanpa hasil).
*   **Context Engineering (`middleware/context_injector.py`)**: Modul yang secara otomatis memetakan lingkungan direktori dan membaca aturan operasi sebelum AI mulai bekerja.
*   **Reasoning Sandwich**: Mendukung strategi pengalihan penalaran tinggi (planning/verifying) ke penalaran rendah (implementasi biasa) untuk meminimalisasi biaya komputasi.

## Struktur Direktori

```text
mini-harness-engine/
├── agents/             # Direktori khusus definisi dan prompt agen spesifik
├── engine/             # Inti dari eksekusi (*Agent Loop*)
├── middleware/         # Filter, proteksi loop, dan kontrol eksekusi kontekstual
├── tools/              # Skrip alat (seperti I/O Berkas, Terminal Shell)
├── AGENTS.md           # [PENTING] Pedoman teknis untuk AI (Single Source of Truth)
└── main.py             # Entry point / file utama
```

## Memulai Cepat

1. Pastikan Anda memiliki Python 3.10+
2. Jika berencana menggunakan alat bawaan ini di proyek Anda, Anda mungkin membutuhkan pustaka validasi (contoh: `pip install pydantic`).
3. Jalankan *engine* utama:

```bash
python main.py
```

## Mengenai `AGENTS.md`
Ini bukan sekadar dokumentasi biasa. File `AGENTS.md` ditujukan langsung **kepada agen AI** yang berjalan dalam kerangka kerja ini. Berkas ini berfungsi sebagai *Single Source of Truth* untuk instruksi meta agar AI memahami arsitektur dan batasan dalam repositori kerja.

---
*Didesain dengan pendekatan Harness Engineering standar tahun 2026.*
