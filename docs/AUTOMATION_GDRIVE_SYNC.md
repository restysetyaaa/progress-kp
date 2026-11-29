# Fitur Automasi CI/CD: Auto-Compile LaTeX & Google Drive Sync

Dokumentasi ini menjelaskan arsitektur dan panduan setup fitur automasi **Continuous Integration / Continuous Delivery (CI/CD)** pada template Buku Kerja Praktik PENS. Fitur ini mengompilasi naskah LaTeX secara otomatis di cloud dan menyinkronkannya langsung ke Google Drive dosen pembimbing setiap kali mahasiswa melakukan `git push`.

---

## 1. Latar Belakang & Masalah

Pada alur pengerjaan laporan konvensional berbasis LaTeX:
1. **Kendala Monitoring Dosen:** Dosen pembimbing pada umumnya terbiasa membaca dokumen final (PDF/Docs) dan memberikan catatan revisi via komentar visual, bukan memeriksa kode sumber `.tex` di repository Git.
2. **Risiko Tertimpanya Catatan Revisi:** Jika mahasiswa menimpa file dokumen sembarangan di Google Drive, riwayat komentar atau catatan revisi dari bimbingan sebelumnya berisiko hilang atau bergeser.
3. **Beban Kompilasi Manual:** Mahasiswa harus mengompilasi PDF lokal secara manual, membuka browser, lalu mengunggahnya berulang-ulang setiap kali bimbingan.

---

## 2. Solusi: Sistem Dual-Sync (Latest vs Snapshot)

Pipeline ini mengadopsi standar industri pengiriman dokumen dengan membedakan dua jenis aksi:

```mermaid
flowchart TD
    A[Mahasiswa Commit & Push] --> B{Jenis Push?}
    B -->|Push Biasa ke main| C[GitHub Actions: Compile PDF]
    C --> D[Google Drive: TIMPA File Buku_KP_LATEST.pdf]
    D --> E[Dosen cukup simpan 1 link permanen]
    
    B -->|Push Git Tag v*| F[GitHub Actions: Compile PDF]
    F --> G[Google Drive: TIMPA Buku_KP_LATEST.pdf]
    G --> H[Google Drive: BUAT SALINAN BARU di Arsip-Revisi/]
    H --> I[Coretan & Komentar Bimbingan Sebelumnya AMAN 100%]
```

1. **Sinkronisasi Terkini (`Buku_KP_LATEST.pdf`):**
   - **Kapan:** Setiap kali melakukan `git push origin main`.
   - **Tujuan:** Dosen pembimbing cukup menyimpan 1 tautan URL file ini untuk melihat progres penulisan paling mutakhir kapan saja tanpa perlu dikirimi file baru.
2. **Snapshot Milestone Bimbingan (`Arsip-Revisi/Buku_KP_<tag>.pdf`):**
   - **Kapan:** Setiap kali mahasiswa selesai bimbingan besar atau mencapai milestone revisi dengan membuat Git Tag berawalan `v` (contoh: `git tag v1-bimbingan-bab1 && git push origin v1-bimbingan-bab1`).
   - **Tujuan:** Mengabadikan dokumen secara permanen. Catatan coretan dan komentar dosen dari bimbingan sebelumnya tidak akan pernah hilang atau tertimpa.

---

## 3. Komponen Teknis

Fitur ini terdiri dari dua komponen utama:

1. **GitHub Actions Workflow (`.github/workflows/build-and-sync-drive.yml`):**
   - Menggunakan runner `ubuntu-latest`.
   - Menginstal paket resmi `texlive-latex-extra`, `texlive-fonts-extra`, `texlive-lang-other`, dan `latexmk`.
   - Mengompilasi `buku-kp-pens-latex/main_buku.tex` ke format PDF A5.
   - Menjalankan skrip Python uploader dengan kredensial aman dari GitHub Secrets.
2. **Drive Sync Engine (`.github/scripts/upload_to_drive.py`):**
   - Berbasis Python 3 dan Google Drive API v3 resmi (`google-api-python-client`).
   - Melakukan update langsung via `fileId` (`GDRIVE_FILE_ID`) untuk melewati limit kuota penyimpanan Service Account pada Google Drive pribadi (*quota bypass*).
   - Mendeteksi tag versi (`GITHUB_REF_TYPE == 'tag'`) untuk otomatis membuat subfolder `Arsip-Revisi/` dan mengunggah snapshot permanen.

---

## 4. Panduan Setup untuk Pengguna Lain (Reusable Guide)

Bagi mahasiswa atau pengguna lain yang ingin mengaktifkan fitur automasi ini di repository masing-masing:

### Langkah 1: Persiapan Google Drive
1. Buat folder di Google Drive pribadi (misal: `Bimbingan KP - NamaMahasiswa - NRP`).
2. Buat subfolder di dalamnya bernama: `Arsip-Revisi`.
3. Upload sekali file PDF awal ke folder tersebut, beri nama persis: `Buku_KP_LATEST.pdf`.
4. Catat:
   - **Folder ID:** Diambil dari URL folder (`https://drive.google.com/drive/folders/<FOLDER_ID>`).
   - **File ID:** Diambil dari link share `Buku_KP_LATEST.pdf` (`https://drive.google.com/file/d/<FILE_ID>/view`).

### Langkah 2: Buat Service Account (Google Cloud Console)
1. Buka [Google Cloud Console](https://console.cloud.google.com/) $\to$ Buat Project baru.
2. Aktifkan **Google Drive API**.
3. Masuk ke **APIs & Services $\to$ Credentials $\to$ Create Credentials $\to$ Service Account**.
4. Di tab **Keys** pada Service Account tersebut, buat kunci baru bertipe **JSON** (file `.json` akan terunduh).
5. **PENTING:** Salin alamat email Service Account (contoh: `uploader@project.iam.gserviceaccount.com`), lalu **Bagikan (Share) folder dan file `Buku_KP_LATEST.pdf` di Google Drive kepada email tersebut dengan akses sebagai Editor**.

### Langkah 3: Konfigurasi GitHub Secrets
Buka repository GitHub $\to$ **Settings $\to$ Secrets and variables $\to$ Actions**, tambahkan 3 secret berikut:

| Nama Secret | Deskripsi / Nilai |
|---|---|
| `GDRIVE_FOLDER_ID` | ID folder utama bimbingan di Google Drive. |
| `GDRIVE_FILE_ID` | ID file `Buku_KP_LATEST.pdf` yang sudah dibuat di Google Drive. |
| `GDRIVE_CREDENTIALS` | Seluruh isi teks mentah dari file `.json` Service Account. |

---

## 5. Alur Penggunaan Sehari-hari

- **Pengerjaan Normal:**
  ```bash
  git add .
  git commit -m "update: menyelesaikan draf bab 1"
  git push origin main
  ```
  *(PDF di Google Drive otomatis ter-update dalam ±1-2 menit).*

- **Setelah Bimbingan / Arsip Milestone:**
  ```bash
  git tag v1-bimbingan-bab1
  git push origin v1-bimbingan-bab1
  ```
  *(Salinan permanen otomatis masuk ke subfolder `Arsip-Revisi/Buku_KP_v1-bimbingan-bab1.pdf`).*
