# Product Requirement Document: Mini-Harness Engine

## 1. Pendahuluan & Tujuan
Tujuan dari proyek ini adalah membangun infrastruktur (**harness**) yang membungkus model AI untuk memberikan "tangan, mata, memori, dan batas keamanan". Harness ini akan mengarahkan kecerdasan model yang tidak terduga menjadi hasil kerja yang produktif melalui sistem kontrol yang ketat.

## 2. Target Pengguna
*   **AI-Native Engineers** yang membutuhkan sistem untuk mengotomatisasi pengkodean atau tugas teknis secara otonom.
*   **Tim Pengembang** yang ingin menerapkan "Zero Human Code" dengan pengawasan berbasis sistem.

## 3. Fitur Utama (The Knobs)
Harness ini akan berfokus pada tiga pilar utama:

### A. Context Engineering (Pilar Informasi)
*   **Auto-Discovery Context:** Saat *startup*, sistem harus otomatis memetakan struktur direktori (`tree`) dan menyuntikkan informasi tersebut ke dalam *prompt*.
*   **Pedoman Proyek:** Secara otomatis membaca dan menerapkan aturan dari file `AGENTS.md` atau `CLAUDE.md` sebagai sumber kebenaran tunggal (*single source of truth*).

### B. Agent Loop & Middleware (Pilar Kontrol)
*   **Streaming Tool-Call Cycle:** Siklus otonom di mana model memutuskan alat apa yang digunakan, dan harness mengeksekusinya secara aman.
*   **Loop Detection Middleware:** Melacak pengeditan file yang berulang. Jika terjadi lebih dari *N* kali edit pada file yang sama, sistem akan memaksa agen untuk mempertimbangkan kembali pendekatannya ("Anti-Doom Loop").
*   **Reasoning Sandwich:** Mengatur penggunaan komputasi penalaran. Menggunakan mode penalaran tinggi (*high reasoning*) untuk perencanaan dan verifikasi, namun beralih ke model yang lebih hemat untuk implementasi kode.

### C. Self-Verification & Governance (Pilar Verifikasi)
*   **Pre-Completion Checklist:** *Middleware* yang mencegat agen sebelum selesai untuk memastikan semua instruksi tugas telah diverifikasi terhadap hasil kerja.
*   **Multi-Level Permissions:** Mode keamanan bertingkat:
    *   **Plan Mode:** Hanya boleh membaca file (tanpa izin menulis).
    *   **Default Mode:** Meminta persetujuan manusia untuk tindakan berisiko (menulis/eksekusi *shell*).

## 4. Arsitektur Teknis
Sistem akan dibangun dengan arsitektur modular yang terdiri dari:
1.  **Engine:** Inti dari *agent loop*.
2.  **Toolkit:** Minimal mencakup alat operasional file (Read, Write, Edit, Glob) dan eksekusi *shell*.
3.  **Hooks:** *Event hooks* (PreToolUse/PostToolUse) untuk memantau perilaku agen.

## 5. Metrik Evaluasi & Observabilitas
Keberhasilan *harness* akan diukur menggunakan kerangka kerja evaluasi otomatis (seperti DeepEval):
*   **Answer Relevancy:** Apakah jawaban benar-benar menjawab pertanyaan pengguna?.
*   **Faithfulness:** Apakah jawaban hanya berdasarkan sumber yang diberikan (anti-halusinasi)?.
*   **Latensi & Token:** Memantau biaya dan waktu eksekusi setiap *loop*.

## 6. Rencana Implementasi (Roadmap)
1.  **Level 1 (Basic):** Implementasi *agent loop* dasar, alat file I/O, dan injeksi file `AGENTS.md`.
2.  **Level 2 (Verification):** Penambahan *Self-verification loop* dan *Pre-commit hooks* untuk validasi kode otomatis.
3.  **Level 3 (Optimization):** Implementasi *Reasoning Sandwich* dan integrasi observabilitas penuh untuk pemantauan performa.