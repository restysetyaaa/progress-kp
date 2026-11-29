# Rangkuman Bahan Penyusunan Bab 1 (Pendahuluan) — OlshopERP
**Program Studi:** D4 Teknik Informatika, Departemen Teknik Informatika dan Komputer, PENS  
**Praktikan:** Resty Setya Indrayani (NRP: 3124500021)  
**Perusahaan:** PT. Solusi Mudah Satu Mitra Bersama (KOTAKIN GROUP)  
**Peran:** Software Quality Assurance (QA) Intern  
**Periode Pengamatan:** Juni 2026 – November 2026 (6 Bulan)  
**Tujuan Dokumen:** Bahan diskusi dan bimbingan perdana dengan dosen pembimbing untuk memetakan pokok 5W+1H sebelum dituangkan ke dalam naskah LaTeX `chapters/bab1.tex`.

---

## 1. Definisi & Konteks OlshopERP

### 1.1 Apa Itu OlshopERP?
**OlshopERP** adalah platform *Enterprise Resource Planning* (ERP) berbasis web yang dirancang khusus untuk memfasilitasi integrasi operasional bisnis retail, distributor, dan *merchant e-commerce* multikanal (*multi-channel/omnichannel*). Sistem ini mengonsolidasikan seluruh aktivitas bisnis—mulai dari penerimaan pesanan dari berbagai *marketplace*, pengelolaan persediaan gudang (*inventory & warehouse*), penetapan strategi harga, pengadaan barang (*procurement*), hingga pembukuan akuntansi keuangan otomatis—ke dalam satu ekosistem terpusat.

### 1.2 Target Pengguna (Audience)
1. **Merchant / Penjual E-Commerce (Multi-store & Multi-platform):** Mengelola puluhan toko online di berbagai kanal *marketplace* besar (Shopee, Tokopedia, TikTok Shop, Lazada, WooCommerce, dsb.) secara terintegrasi tanpa perlu mengoperasikan dasbor masing-masing toko secara manual.
2. **Operator Gudang & Tim Logistik (Warehouse Operations):** Bertanggung jawab atas penerimaan barang (*inbound*), mutasi stok, penyimpanan (*putaway*), proses pemilihan pesanan (*picking process/wave picking*), pengepakan (*packing*), hingga pembuatan surat jalan (*delivery order*).
3. **Staf Keuangan & Akuntansi (Finance & Accounting):** Memproses faktur tagihan (*customer & supplier invoice*), pencatatan pelunasan (*payment reconciliation*), pengakuan retur, hingga menghasilkan laporan neraca (*balance sheet*) dan laba rugi (*profit & loss*).
4. **Manajemen / Eksekutif Bisnis:** Memantau analitik penjualan, perputaran stok (*stock aging*), serta kesehatan finansial perusahaan secara waktu nyata (*real-time*).

### 1.3 Alur Bisnis Inti (Core Business Flow)
Sistem OlshopERP mencakup lebih dari 120 menu/fitur yang terbagi dalam modul-modul bisnis utama:
* **OmniChannel & Order Management:**
  * Pengikatan toko (*store binding*) dan sinkronisasi pesanan dari berbagai saluran penjualan (*sales platform*).
  * Manajemen pemrosesan order masif melalui *wave management*, pembuatan daftar ambil barang (*picking list*), *manual picking*, hingga *skip wave process*.
* **Supply Chain & Inventory Management:**
  * Pengelolaan master data produk (*system product*, varian, *random SKU*, dan *bundling/Bill of Material*).
  * Tata kelola struktur multi-gudang (*warehouse layout & location*).
  * Mutasi stok (internal, eksternal, scrap, transfer), stok opname, dan pengawasan stok akhir (*ending stock & real stock monitoring*).
  * Pengadaan barang melalui *Purchase Requisition* (PR), *Purchase Order* (PO), dan penerimaan barang (*goods receipt/inbound*).
* **Pricing & Commercial Strategy:**
  * Pengaturan daftar harga (*pricelist product*), penetapan margin kategori harga (*category price*), serta *benchmark price*.
* **Accounting & Finance:**
  * Integrasi otomatisasi transaksi operasional ke dalam sistem akuntansi: penerbitan faktur penjualan (*sales invoice / customer invoice*), faktur pembelian (*purchase invoice*), pencatatan pembayaran piutang (*account receivable/customer payment*), *credit/debit note*, penjurnalan otomatis (*journal voucher*), buku besar (*general ledger*), hingga laporan laba rugi per pesanan dan per produk (*product profit & loss*).

---

## 2. Arsitektur Teknis Sistem & Kebutuhan Keandalan Tinggi

### 2.1 Gambaran Arsitektur Teknis
1. **Backend Layer (API & Business Logic):**
   * Dibangun menggunakan **Laravel Framework (v13)** dengan arsitektur modular (*nwidart/laravel-modules*) yang memisahkan batasan logika bisnis per modul (SupplyChain, Accounting, OmniChannel, Gate, GeneralSetting, AI).
   * Mengadopsi **Laravel Octane** untuk melayani *high-concurrency request execution* pada lingkungan produksi.
   * Dilengkapi mekanisme pencatatan riwayat perubahan (*audit trail*) menggunakan *laravel-auditing* guna memastikan *traceability* data transaksi.
2. **Queue & Background Job Layer:**
   * Memanfaatkan **Redis** yang dikelola dan dipantau menggunakan **Laravel Horizon**.
   * Menangani tugas-tugas *asynchronous* yang berat dan berulang, seperti:
     * Penarikan dan sinkronisasi pesanan dari *marketplace API* secara berkala.
     * Pemrosesan mutasi dan pembaruan stok ribuan SKU ke berbagai toko online.
     * Kompilasi dan *rendering* dokumen massal (PDF label pengiriman, *picking list*, dan *invoice* menggunakan *laravel-dompdf* dan *pdfmerger*).
     * Rekonsiliasi keuangan dan penjurnalan akuntansi di latar belakang.
3. **Database Layer:**
   * Menggunakan Relational Database Management System (RDBMS) dengan struktur relasi kompleks untuk integritas data transaksi tinggi.
4. **Frontend Layer:**
   * Dibangun menggunakan **Vue.js 3.5**, **Vite**, **Pinia** untuk manajemen *state* global, **PrimeVue 4**, Tailwind CSS, DataTables Vue, serta pustaka pemindai barcode/QR (*vue-barcode-reader*) untuk operasional gudang.
5. **Monitoring & Observability Infrastructure:**
   * **Laravel Log Monitoring:** Rotasi log harian (`laravel-YYYY-MM-DD.log`) yang menangkap *error level* (Exception, SQLSTATE errors, Fatal Crash).
   * **Alerting Bot Telegram:** Notifikasi instan ke saluran pengembang dan QA ketika terjadi lonjakan *failure* pada antrean job atau *unhandled server exceptions*.
   * **Agent Webhook Service:** Akses terisolasi (*read-only*) berbasis HTTP POST Webhook (n8n/n9n) untuk memudahkan inspeksi metrik Redis Horizon, log server, dan verifikasi konsistensi data di DB tanpa mengganggu operasional produksi.

### 2.2 Mengapa Arsitektur Ini Membutuhkan Keandalan Tinggi (*High Reliability*)?
* **Aktivitas Transaksi Non-Stop (24/7 Real-Time):** Penjualan di *marketplace* tidak pernah berhenti. Ketika terjadi kampanye belanja (*flash sale*, tanggal kembar), ribuan transaksi masuk dalam hitungan menit.
* **Keterikatan Finansial dan Fisik yang Kritis:** Satu kegagalan pada *background worker* dapat menyebabkan:
  * **Overselling:** Barang yang fisiknya sudah habis di gudang tetap terbeli di Shopee/Tokopedia karena antrean sinkronisasi stok macet, berakibat penalti toko, pembatalan sepihak, dan rusaknya reputasi toko merchant.
  * **Deadlock / Bottleneck Operasional:** Staf gudang tidak bisa mencetak *picking list* atau label pengiriman, menyebabkan paket terlambat diserahkan ke kurir (*late fulfillment penalty*).
  * **Discrepancy Finansial:** Kegagalan penjurnalan atau duplikasi kalkulasi pembayaran yang mengakibatkan ketidakcocokan saldo piutang (*account receivable*) bernilai jutaan rupiah.

---

## 3. Urgensi Peran Software QA (Analisis 5W+1H)

### 3.1 What (Apa yang Dilakukan?)
Pelaksanaan penjaminan mutu perangkat lunak (*Software Quality Assurance*) yang holistik pada ekosistem OlshopERP, mencakup:
1. Perancangan skenario uji (*test case*) berbasis dokumen spesifikasi kebutuhan (*requirement* & *acceptance criteria*).
2. Eksekusi pengujian fungsional (*functional testing*) dan pengujian regresi (*regression testing*) pada lingkungan *staging*.
3. Penanganan dan validasi keluhan pengguna (*user issue triage*).
4. Investigasi dan analisis akar masalah (*Root Cause Analysis* / RCA) terhadap insiden pada sistem *production*.

### 3.2 Why (Mengapa Penjaminan Mutu Ketat Mutlak Diperlukan?)
* **Kompleksitas Ketergantungan Antar-Modul (High Coupling Dependencies):**
  Perubahan kode pada modul *SupplyChain* (misal: penyesuaian logika konversi satuan stok) dapat berdampak langsung pada modul *OmniChannel* (stok yang dialokasikan ke pesanan) dan modul *Accounting* (nilai Harga Pokok Penjualan / HPP pada jurnal otomatis).
* **Risiko Fatal pada Modul-Modul Inti:**
  * **Modul Product:** Kesalahan pemetaan varian atau *random SKU* menyebabkan salah kirim barang di gudang.
  * **Modul Order:** Kegagalan transisi status pesanan (*split order*, *cancel order*, *shipment*) mengakibatkan barang terkirim dua kali atau tidak terproses sama sekali.
  * **Modul Pricelist & Category Price:** *Bug* perhitungan diskon atau *tiering price* menyebabkan merchant menjual produk di bawah modal.
  * **Modul Invoice & Accounting:** Kesalahan agregasi PPN/PPH atau gagal posting jurnal menyebabkan laporan laba rugi tidak akurat.
* **Tingginya Angka Regresi (Fakta Empiris):**
  Dari total **875 tiket** yang ditangani praktikan selama 6 bulan:
  * Sebanyak **430 tiket (49.1%)** merupakan laporan **Error/Bug**.
  * Terdapat **130 tiket (14.9%)** berstatus **RE-OPEN**, yang mengindikasikan bahwa perbaikan fitur sering kali memicu regresi atau belum sepenuhnya memenuhi kriteria penerimaan (*Acceptance Criteria*). Hal ini membuktikan bahwa tanpa pengujian regresi yang ketat, bug lama akan terus muncul kembali ke lingkungan produksi.

### 3.3 Who (Siapa yang Terlibat?)
* **Praktikan (Resty Setya Indrayani):** Berperan sebagai Software QA Intern yang bertanggung jawab menyusun skenario uji, mengeksekusi pengujian, melakukan verifikasi regresi, memilah tiket kendala user, serta melakukan investigasi error produksi.
* **Tim Terkait:** QA Lead, Product Manager/System Analyst (pemilik spesifikasi kebutuhan), Tim Pengembang Backend (Laravel) & Frontend (Vue.js), serta Tim Support/Operasional Bisnis.

### 3.4 When (Kapan Dilakukan?)
Dilaksanakan secara berkesinambungan selama **6 bulan masa Kerja Praktik (Juni 2026 hingga Desember 2026)**. Pengujian fungsional dan regresi dilakukan sebelum setiap rilis (*pre-release verification*), sedangkan *monitoring* dan *issue triage* dilakukan setiap hari pada operasional sistem berjalan (*runtime production*).

### 3.5 Where (Di Mana Pengujian Dilakukan?)
* **Lingkungan Staging (`staging.olshoperp.com`):** Digunakan untuk verifikasi implementasi kode baru, eksekusi *test suite*, dan validasi skenario regresi.
* **Lingkungan Production (Server Tyas & Merdian):** Area pemantauan operasional nyata tempat terjadinya insiden, diakses secara *read-only* melalui dasbor Laravel Horizon, bot notifikasi Telegram, dan log server.

### 3.6 How (Bagaimana Peran QA Menangani User Triage & RCA Production?)
1. **User Feedback & Issue Triage:**
   * Menampung laporan komplain atau kebingungan dari *merchant* dan operator gudang.
   * Melakukan validasi awal: apakah kendala merupakan **penolakan validasi sistem yang sah** (misal: user mencoba mengirim pesanan yang stok gudangnya belum di-mapping) atau **bug teknis riil** (misal: tombol klik tidak merespons, atau muncul notifikasi HTTP 500).
   * Bila kendala adalah *system validation*: QA menyusun penjelasan dengan bahasa non-teknis yang komunikatif dan edukatif mengenai tata cara kerja sistem kepada user.
   * Bila kendala terbukti bug: QA membuat tiket Jira terstandarisasi yang memuat *steps to reproduce*, *expected vs actual result*, serta *environment* pengujian.
2. **Monitoring & Root Cause Analysis (RCA) Error Production:**
   * Menerima sinyal insiden dari bot notifikasi Telegram (yang terhubung ke sistem pemantau antrean Laravel Horizon dan Log Viewer).
   * Melakukan investigasi dua arah (*two-way diagnosis*):
     1. **Pemeriksaan Log Server:** Menelusuri file `laravel-YYYY-MM-DD.log` untuk menemukan *stack trace*, kelas eksepsi (*Exception class*), nama file `.php`, dan nomor baris pemicu galat (misal: *Allowed Memory Size Exhausted*, *Maximum Execution Time 30s Exceeded*, *SQLSTATE Integrity Constraint Violation*).
     2. **Verifikasi Database:** Melakukan pengecekan kondisi data aktual (*record integrity*) pada tabel terkait (misal: mendeteksi adanya status `NULL` pada relasi *foreign key*, atau transaksi gantung).
   * Melaporkan kesimpulan akar masalah (*root cause*) secara presisi ke tim pengembang sehingga waktu pemulihan sistem (*Mean Time to Resolution* / MTTR) menjadi jauh lebih cepat.

---

## 4. Draft Rumusan Masalah & Batasan Masalah

### 4.1 Rumusan Masalah
Berdasarkan latar belakang di atas, rumusan masalah dalam laporan Kerja Praktik ini adalah:
1. Bagaimana merancang dan mengeksekusi strategi pengujian perangkat lunak (*functional testing* dan *regression testing*) pada platform OlshopERP untuk memastikan modul-modul kritis (Product, Order, Pricelist, Invoice, dan Inventory) berjalan stabil dan sesuai dengan spesifikasi kebutuhan?
2. Bagaimana merancang dan menerapkan mekanisme penanganan keluhan pengguna (*user issue triage*) yang efektif untuk memvalidasi kendala operasional serta membedakan antara batasan validasi sistem dengan *defect/bug* riil?
3. Bagaimana melakukan alur investigasi dan analisis akar masalah (*Root Cause Analysis* / RCA) terhadap galat pada lingkungan produksi dengan memanfaatkan log server, pemantauan antrean *background job* (Laravel Horizon), dan verifikasi konsistensi data database?

### 4.2 Batasan Masalah
Untuk menjaga fokus pembahasan, ditetapkan batasan masalah sebagai berikut:
1. **Objek Penelitian & Sistem:** Pembahasan difokuskan murni pada ekosistem platform **OlshopERP** yang dikembangkan oleh **PT. Solusi Mudah Satu Mitra Bersama (KOTAKIN GROUP)**.
2. **Periode Pelaksanaan:** Pengamatan dan pengumpulan data dilakukan selama 6 bulan masa kerja praktik, yaitu dari **Juni 2026 hingga November 2026**, mencakup rekapitulasi penanganan **875 tiket** pengujian di Jira.
3. **Ruang Lingkup Pengujian:** Pengujian difokuskan pada pengujian fungsional (*functional testing*), pengujian regresi (*regression testing*), penanganan *issue triage*, dan investigasi *root cause* insiden produksi. Laporan ini tidak mencakup pengujian keamanan mendalam (*penetration testing*), audit infrastruktur server tingkat rendah, maupun pengujian performa beban ekstrem (*stress testing* berskala besar).
4. **Hak Akses & Integritas Data:** Penelusuran data produksi dan log server dilakukan secara terbatas melalui antarmuka dan protokol *read-only* sesuai dengan standar keamanan dan privasi data perusahaan.

---

## 5. Draft Tujuan & Manfaat Kerja Praktik

### 5.1 Tujuan Kerja Praktik
1. **Menjamin Kualitas & Stabilitas Sistem OlshopERP:** Memastikan seluruh fitur baru dan fungsionalitas yang telah ada pada modul kritis (Product, Order, Pricelist, Invoice, Warehouse) terbebas dari galat regresi melalui eksekusi skenario uji terstruktur.
2. **Mengoptimalkan Proses Penanganan Kendala Pengguna (*Issue Triage*):** Mengurangi eskalasi tiket yang tidak perlu ke tim pengembang dengan memvalidasi dan memberikan panduan solutif atas kendala validasi pengguna secara cepat dan tepat.
3. **Mempercepat Resolusi Galat Produksi (*Root Cause Analysis*):** Mengidentifikasi sumber penyebab kegagalan transaksi di lingkungan produksi secara akurat melalui korelasi antara *stack trace* log server, metrik antrean Redis Horizon, dan integritas data database.

### 5.2 Manfaat Kerja Praktik

#### a. Bagi Mahasiswa (Praktikan)
* **Peningkatan Kompetensi Teknis QA:** Memperoleh pengalaman langsung dalam menerapkan metodologi pengujian perangkat lunak tingkat industri pada sistem ERP skala besar dengan arsitektur modern (Laravel 13, Vue.js 3, Redis Horizon).
* **Pengalaman Diagnostik Riil:** Mengembangkan kemampuan investigasi teknis (*troubleshooting* & *root cause analysis*) dalam mengurai galat sistem produksi yang kompleks dan bervolume tinggi.
* **Keterampilan Komunikasi & Triage:** Melatih kemampuan menjembatani bahasa bisnis pengguna akhir (*merchant/operator*) dengan bahasa teknis pengembang perangkat lunak.

#### b. Bagi Perusahaan (PT. Solusi Mudah Satu Mitra Bersama)
* **Peningkatan Stabilitas Rilis Produk:** Meminimalkan risiko lolosnya *bug* fatal ke lingkungan produksi, terbukti dari penanganan dan penemuan 430 tiket *error* serta penyelesaian 130 tiket *re-open* sebelum merugikan merchant.
* **Efisiensi Beban Kerja Tim Developer:** Tim pengembang dapat fokus melakukan perbaikan kode karena laporan tiket yang masuk dari QA telah dilengkapi *steps to reproduce* yang teruji dan identifikasi baris kode akar masalah.
* **Perlindungan Reputasi & Kepuasan Merchant:** Mencegah terjadinya kegagalan operasional gudang, *overselling* stok di *marketplace*, dan kesalahan pembukuan finansial merchant.

#### c. Bagi Institusi (Politeknik Elektronika Negeri Surabaya / PENS)
* **Penyelarasan Kurikulum Akademik dengan Industri:** Memberikan gambaran nyata mengenai penerapan teknologi *enterprise*, alur kerja QA modern, dan manajemen *incident response* di dunia industri perangkat lunak.
* **Penguatan Hubungan Kemitraan:** Mempererat hubungan kerja sama antara Departemen Teknik Informatika dan Komputer PENS dengan PT. Solusi Mudah Satu Mitra Bersama sebagai mitra industri.
* **Referensi Pembelajaran bagi Mahasiswa Lain:** Menyediakan studi kasus empiris mengenai penjaminan mutu pada sistem terdistribusi dan *multi-channel ERP*.
