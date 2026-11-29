# Antigravity Rules & Knowledge Base: Buku Kerja Praktik PENS

Dokumen ini adalah acuan kerja utama bagi agen AI di workspace `progress-kp` untuk membantu penyusunan Buku Laporan Kerja Praktik (KP) mahasiswa Politeknik Elektronika Negeri Surabaya (PENS).

---

## 1. Profil Praktikan & Konteks Magang

- **Nama Praktikan:** Resty Setya Indrayani
- **NRP:** 3124500021
- **Program Studi:** D3 Teknik Informatika, Departemen Teknik Informatika dan Komputer, PENS
- **Perusahaan / Instansi KP:** PT. Solusi Mudah Satu Mitra Bersama (KOTAKIN GROUP)
- **Peran / Jabatan:** Software Quality Assurance (QA) Intern (Fokus 6 bulan terakhir)
- **Cakupan Tugas Utama Praktikan (Sangat Krusial untuk Bab 1, 3, dan 4):**
  1. **Pengujian Perangkat Lunak (Software Testing):**
     - Eksekusi manual & API testing pada fitur-fitur baru dan regresi.
     - Pembuatan skenario uji (*test case/test suite*), dokumentasi *test result summary*, dan pelaporan tiket *bug/defect* di Jira.
  2. **Penanganan & Validasi Kendala User (User Feedback & Issue Triage):**
     - Menampung komplain pengguna, memvalidasi apakah kendala merupakan penolakan validasi sistem atau bug riil.
     - Menjelaskan arsitektur/alasan validasi dengan bahasa non-teknis kepada user bila bukan bug.
     - Meneruskan ke developer dengan detail *steps to reproduce* bila terkonfirmasi bug.
  3. **Monitoring & Root Cause Analysis (RCA) Error Production:**
     - Memantau error sistem via notifikasi bot Telegram yang terhubung ke **Log Viewer** dan **Laravel Horizon** (antrean/queue & job monitoring).
     - Investigasi error non-wajar (*HTTP 500, SQLSTATE errors, Allowed Memory Size Exhausted, Maximum Execution Time 30s Exceeded*, dsb.).
     - Menelusuri pemicu error dan melakukan *reproduce* bug menggunakan agen AI internal (yang terkoneksi via webhook HTTP request ke Log Viewer, Horizon, dan database).
     - Melaporkan akar masalah teknis (file, baris kode, *broken data*) kepada tim pengembang.
  4. **Studi Kasus Proyek Spesifik:**
     - Pengujian komprehensif, regresi, dan penjaminan mutu pada ekosistem platform ERP multi-channel ("OlshopERP").
     - Investigasi dan penanganan insiden production, monitoring antrean background job (Horizon), dan issue triage.

---

## 2. Struktur Template & Batasan Modifikasi File

Template berada di subfolder `d:\progress-kp\buku-kp-pens-latex` mengacu pada **Pedoman Pelaksanaan Kerja Praktek PENS (BIMA.PENS.KP Rev.02, A5 Paper, Twoside)**.

### File yang BOLEH diedit:
1. `chapters/` (`bab1.tex`, `bab2.tex`, `bab3.tex`, `bab4.tex`, `bab5.tex`) — Tempat naskah utama buku.
2. `pages/` (`abstrak.tex`, `kata_pengantar.tex`, `daftar_lampiran.tex`, `lampiran.tex`, `sistematika_kp.tex`) — Halaman pelengkap/preliminari.
3. `config/variables.tex` — Data identitas mahasiswa, judul, pembimbing, dan perusahaan.
4. `refs/references.bib` — Basis data sitasi pustaka (menggunakan format BibTeX dan style apalike).
5. `assets/` — Gambar dokumentasi, logo perusahaan, tangkapan layar pengujian, dsb.

### File yang DILARANG diubah sembarangan:
- `config/formatting.tex`, `config/fonts.tex`, `config/packages.tex`, `config/toggles.tex`
- `formats/format_buku.tex`, `formats/cover_buku.tex`, `formats/halaman_judul.tex`, `formats/pengesahan_*.tex`
- `main_buku.tex` (runner utama, jangan diotak-atik kecuali toggle lampiran/pengesahan ttd).

---

## 3. Standar Penulisan & Gaya Bahasa

1. **Bahasa Baku Akademis PENS:**
   - Gunakan Bahasa Indonesia formal sesuai EYD/PUEBI.
   - Hindari kata ganti orang pertama ("saya", "penulis", "kami"). Gunakan kata **"penulis"** atau kalimat pasif yang objektif.
   - Istilah teknis asing ditulis miring (*italic*): `\textit{bug}`, `\textit{root cause}`, `\textit{test case}`, `\textit{deployment}`, `\textit{regression testing}`.
2. **Kaidah LaTeX & Formatting:**
   - **Tabel:** Gunakan environment `tblr` atau `longtblr` (`tabularray`) bawaan template, font `\small` (9pt), dengan judul tabel di atas menjorok 1 cm.
   - **Gambar:** Judul gambar (`\caption`) diletakkan di **bawah** gambar, menjorok 1 cm.
   - **Sitasi:** Gunakan `\cite{label_bib}`. Jangan menuliskan referensi manual tanpa entry di `refs/references.bib`.
   - **Cross-referencing:** Gunakan `\label{...}` dan `\ref{...}` untuk merujuk bab, sub-bab, tabel, atau gambar.

---

## 4. Environment Build & Kompilasi Lokal

Environment Windows di workspace ini telah dikonfigurasi dengan:
- **Compiler:** MiKTeX (`pdflatex` & `latexmk` di `C:\Users\p\AppData\Local\Programs\MiKTeX\miktex\bin\x64\`)
- **Perl:** Strawberry Perl (`C:\Strawberry\perl\bin\perl.exe`)
- **Output Build:** File intermediate berada di `build/` dan PDF output ada di `build/main_buku.pdf`.
- **Auto-build IDE:** Tekan `Ctrl + S` di VS Code untuk auto-compile, lalu `Ctrl + Alt + V` untuk membuka viewer PDF A5.

---

## 5. Sumber Data & Referensi QA (STRICTLY READ-ONLY)

Agen AI di workspace ini memiliki akses referensi ke sumber data eksternal berikut dengan aturan **MUTLAK**:
> [!CAUTION]
> **ATURAN KEAMANAN DATA REPO KANTOR (STRICTLY READ-ONLY):**
> 1. DILARANG KERAS melakukan perubahan/edit (`write_file`, `edit_file`), penghapusan (`delete`), eksekusi perintah perusak (seperti `git push`, `git commit`, `git checkout`, `npm install`, dll.) pada folder `D:\olshoperp-docs` dan `D:\olshoperp`.
> 2. Akses ke Jira dan repo kantor hanya bersifat **READ-ONLY** (membaca dokumen, log, kode sumber, atau mengambil informasi).
> 3. Seluruh hasil ekstrak, catatan, atau rekapitulasi data HARUS disimpan di folder lokal workspace ini: `D:\progress-kp\sumber-data-qa\`.

- **Repo Dokumentasi QA (qa-docs):** `D:\olshoperp-docs` *(READ-ONLY)*
  *(Termasuk konfigurasi `.env` integrasi webhook, log viewer, dan pedoman testing).*
- **Repo Coding / Source Code Perusahaan (repo-dev):** `D:\olshoperp` *(READ-ONLY)*
  - Backend (Laravel): `D:\olshoperp\olshoperp`
  - Frontend: `D:\olshoperp\olshoperp-frontend`
- **Jira & Logbook Kerja:** *(READ-ONLY)*
  - Riwayat pengujian spesifik milik Resty Setya Indrayani (OlshopERP) difilter berdasarkan nama/akun Jira sebagai *Reporter* atau *Executor*.
- **Aset Gambar / Diagram:** Simpan gambar pendukung (screenshot RCA, dashboard Horizon, tabel test result, diagram alur triage bug) di folder `buku-kp-pens-latex/assets/` sebelum di-include ke LaTeX.

---

## 6. Alur Automasi Sync Google Drive & Protokol Snapshot Bimbingan (Best Practice)

Workspace ini dilengkapi dengan GitHub Actions Workflow (`.github/workflows/build-and-sync-drive.yml`) yang otomatis mengompilasi LaTeX dan melakukan sinkronisasi ke folder Google Drive dosen: `Bimbingan KP - Resty` (`1K45Xex6l2DXjA2y-PBBgDXdXUvDBA8Cr`).

### Kapan File Ditimpa vs Kapan Dibuat Salinan Arsip?
1. **DITIMPA (`Buku_KP_LATEST.pdf` di root folder):**
   - **Kapan:** Setiap kali melakukan `git push` normal ke branch `main`.
   - **Tujuan:** Dosen pembimbing cukup memegang 1 link URL file ini untuk melihat hasil kompilasi buku versi terbaru kapan saja.
2. **DIBUAT ARSIP PERMANEN (`Arsip-Revisi/Buku_KP_<tag>.pdf`):**
   - **Kapan:** Setiap kali selesai bimbingan besar atau mencapai milestone penting dengan membuat Git Tag berawalan `v` (contoh: `git tag v1-bimbingan-bab1 && git push origin v1-bimbingan-bab1`).
   - **Tujuan:** Menjaga coretan, komentar, dan catatan revisi dosen dari bimbingan sebelumnya agar **100% aman dan tidak hilang/tertimpa**.

### DOs & DONTs bagi Agen AI & Pengembang
- **DO:**
  - Pastikan file LaTeX dapat di-compile tanpa error fatal sebelum melakukan commit dan push.
  - Saat praktikan menyatakan *"Bab 1 sudah selesai dan siap diserahkan ke dosen untuk bimbingan pertama"*, instruksikan atau bantu buatkan git tag versi milestone (misal: `v1-draft-bab1`).
- **DONT:**
  - DILARANG menghapus atau mereplace isi subfolder `Arsip-Revisi/` di Google Drive.
  - DILARANG mengubah konfigurasi ID Folder atau script `.github/scripts/upload_to_drive.py` tanpa persetujuan praktikan.
