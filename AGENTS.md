# Panduan Agen (Harness Engineering 2026)

Repositori ini mengikuti standar desain *harness engineering* untuk operasi AI otonom.

## Aturan Utama
1. Agen harus menggunakan file dan direktori yang relevan dengan tugas yang diemban.
2. Hindari *doom loops* selama pengeditan. Jika *LoopDetectionMiddleware* memberikan peringatan, hentikan, pikirkan ulang strategi, dan jangan paksa rute yang salah.
3. Selalu pertimbangkan "Reasoning Sandwich": manfaatkan penalaran tingkat tinggi untuk perencanaan dan verifikasi, namun penalaran standar untuk implementasi biasa guna efisiensi.
4. Gunakan direktori yang disediakan:
    - `agents/`: Definisi sistem prompt
    - `engine/`: Inti dari Agent Loop
    - `middleware/`: Kontrol eksekusi
    - `tools/`: Implementasi alat eksternal

## Tujuan
- Memastikan agen memiliki kesadaran konteks yang mendalam agar pengambilan keputusannya akurat dan efisien.
