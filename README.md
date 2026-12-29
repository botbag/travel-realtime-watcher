# 🧭 AI Travel Agent Squad (5 Pax) — Sistem Otomatisasi Perjalanan

Sistem manajemen perjalanan keluarga (5 Pax: **PAPA, ABU, KAKA, ABANG, DEDE**) untuk rute lintas negara **CGK ➔ PVG (Shanghai) ➔ HRB (Harbin) ➔ CAN (Guangzhou) ➔ BKK (Bangkok) ➔ CGK (Jakarta)** pada **05 – 15 Januari 2027**, berbasis **Google Apps Script (GAS)**, **Google Sheets**, **Bot Telegram (`@AIYUKJALAN_BOT`)**, dan **Aplikasi PWA Offline (GitHub Pages)**.

---

## 🌐 Akses Cepat Peserta (5 Pax)

* **📱 Buka Dashboard PWA (Live Countdown, Itinerary 5 Kota & Checklist):**
  `botbag.github.io/travel-realtime-watcher/`
* **🤖 Buka Bot Telegram Keluarga:**
  `t.me/AIYUKJALAN_BOT` *(Tekan **START / MULAI**, lalu ketik `/menu`)*

---

## 📋 1. Arsitektur 10 File Paten (Google Apps Script)

Seluruh kode sistem dikunci ke dalam **10 file paten** dengan spesialisasi tunggal agar tidak saling tumpang tindih:

1. **`00_Config_Master.gs`** — Pusat konfigurasi global, cetakan 18 kolom induk (`H18_INDUK`), format tanggal (`HH:mm dd MMM yyyy`), format uang (`#,##0`), pembaca *Script Properties*, & pemanggil API Gemini (`panggilGeminiAPI()`).
2. **`01_Agen_Flight_ZED.gs` (Agen #1: Flight & ZED Hunter)** — Memantau kursi *standby* ZED, harga komersial *live*, kuota bagasi maskapai (`<= 20kg`), tarif *add-on* bagasi, tiket *Confirmed OK* 240H TWOV, & *AI Discovery Flight*.
3. **`02_Agen_Hotel.gs` (Agen #2: Hotel & Cutoff Scout)** — Berburu *Main Hotel* & *Backup Hotel* (`<= 15 mnt` Bandara / *Free Airport Shuttle*), serta memantau batas *free cancellation* + *AI Discovery Hotel*.
4. **`03_Agen_Tour_Halal.gs` (Agen #3: Tour & Halal Concierge)** — Mencari tiket wisata termurah (*Free Cancel*) dan restoran 100% Halal searah rute wisata (`rating >= 4.5`) + *AI Discovery Tour & Halal*.
5. **`04_Agen_Logistik.gs` (Agen #4: Agen Logistik)** — Mengatur kendaraan darat muat fisik (5 Org + 4 Koper `<= 20kg` + 4 Tas Kabin + 4 Daypack), penimbangan koper, *checklist* barang bawaan 7 kategori, *Timer Countdown* & *Alarm Pengingat* + *AI Discovery Transport*.
6. **`05_Agen_Skenario_Domino.gs` (Agen #5: Domino & Scenario Analyst)** — Simulator dampak lintas leg di tab `SKENARIO_AGEN_AI` untuk kondisi `PISAH0` s/d `PISAH6` (*Terangkut Semua / Split Sebagian / Offload Total*).
7. **`06_Agen_FX_Budget.gs` (Agen #6: FX & Budget Auditor)** — Kurs *live* `GOOGLEFINANCE` (USD, CNY, THB ke IDR), `SUMIFS` multi-valuta, & perbandingan anggaran di tab `FINANCE_FX`.
8. **`07_Agen_Document_Compliance.gs` (Agen #7: Agen Document)** — Mengawal paspor 5 Pax (`PAX_DATA`, syarat `> 6 bln` s/d `14 Jul 2027`), syarat 240H TWOV (`[ZED2OK]`), tautan imigrasi (NIA China, TDAC Thailand, e-CD CGK), 4 Map PNR, `MASTER_RULES`, struktur utama `TIMELINE_H14`, *checklist* interaktif 5 Pax, & *AI Discovery Regulasi Resmi & Berita Insiden Terkini Leg*.
9. **`08_Agen_Output.gs` (Agen #8: Agen Output)** — Mengawal warna tab & 3 lapisan data (Merah `#cc0000` = `LAYER_1_RT`, Biru `#0b5394` = `LAYER_2_DB`, Hitam `#000000` = `LAYER_3_US`), header Inggris `<= 10` karakter, trigger dinamis, & 3 jalur *output* (Telegram, Web App/PWA `doGet` dengan jadwal 5 kota `PVG/HRB/CAN/BKK/CGK`, & Excel `.xlsx` siap cetak).
10. **`09_Agen_Mitigasi_OnSpot.gs` (Agen #9: On-Spot Crisis & Risk Mitigation Officer)** — Protokol darurat lapangan 5 menit pertama (`/darurat`, `/titiktemu`) memakai **Amap/Gaode Maps** beraksara Mandarin untuk China (anti-pergeseran Google Maps) & Google Maps untuk Bangkok, proteksi mutlak Papa + Dede (13F) tidak dipisah, & instruksi klaim PIR.

---

## 📱 2. Daftar Perintah Bot Telegram (`@AIYUKJALAN_BOT`)

* `/menu` — Memunculkan panel tombol panduan interaktif (Itinerary 5 Kota, Checklist 5 Pax, Titik Temu, & Darurat).
* `/cek LEG 1` (s/d `LEG 5`) — Laporan lengkap Bahasa Indonesia: waktu lokal on-spot (CST/ICT/WIB), skenario aktif, mitigasi titik temu, protokol jika sampai duluan vs tertinggal, nomor darurat, frasa bahasa lokal singkat, & kuliner halal.
* `/checklist` — Mengecek & mencentang progres kesiapan barang bawaan 7 kategori untuk `ALL`, `PAPA`, `ABU`, `KAKA`, `ABANG`, & `DEDE`.
* `/split PISAH0` (s/d `PISAH6`) — Mengubah status pergerakan & skenario rombongan secara *real-time*.
* `/interval 5` (`10` / `15` / `30` / `60`) — Mengubah kecepatan *timer trigger* otomatis (menit).
* `/logistik` — Mengecek alarm batas *free cancellation* hotel & kesiapan barang bawaan.
* `/titiktemu PVG` (`HRB` / `CAN` / `BKK` / `CGK`) — Menampilkan titik temu bandara & hotel lengkap dengan aksara lokal dan tautan peta akurat (Amap/Google Maps).
* `/darurat offload` (`koper` / `hotel` / `twov` / `sakit`) — Panduan SOP tindakan cepat 5 menit pertama di lokasi kejadian.
* `/excel` — Membuat file `.xlsx` siap cetak di Google Drive dan mengirimkan tautannya.
* `/lock` — Menyinkronkan ulang seluruh tab database sekarang.

---

## 📲 3. Aplikasi & Portal Imigrasi Wajib (Instal Sebelum Terbang!)

> ⚠️ **PENTING:** Aplikasi VPN tidak bisa diunduh setelah mendarat di Cina. Unduh **Psiphon VPN** sebelum berangkat dan pilih mode **Basic-Free**.

* **VPN (Wajib di Cina):**
  * Psiphon VPN (Android): `https://google.com`
  * Psiphon VPN (iOS): `https://apple.com`
* **Pembayaran Digital Cina:**
  * Alipay: `https://google.com`
  * WeChat: `https://google.com` *(tautkan kartu Visa/Mastercard sebelum terbang)*
* **Navigasi & Transportasi Cina:**
  * Amap / Gaode Maps: `https://google.com`
  * MetroMan MRT Cina: `https://google.com`
  * Didi Taksi Cina: `https://google.com`
* **Penerjemah Offline:**
  * Youdao Translate: `https://google.com` *(unduh paket kamus offline Mandarin–Inggris)*
* **Transportasi Thailand:**
  * Grab: `https://google.com`
  * BKK Rail: `https://google.com`
* **Portal Imigrasi & Bea Cukai:**
  * 🇨🇳 **NIA China (240H TWOV Arrival Card):** `s.nia.gov.cn/ArrivalCardFillingPC/`
  * 🇹🇭 **TDAC (Thailand Digital Arrival Card):** `tdac.immigration.go.th`
  * 🇮🇩 **e-CD Bea Cukai RI:** `ecd.beacukai.go.id`

---

## 🛠️ 4. Aturan Wajib Revisi Kode di Masa Depan (Untuk AI)

Jika ingin merevisi atau menambah fitur pada salah satu file di masa depan, salin dan tempelkan aturan berikut ke chat AI baru bersama isi file terkait:
1. **2 Tahap Perbaikan Kode:** (1) **Tahap Inspeksi** (AI memeriksa kode lama terlebih dahulu sebelum memberi kode baru) ➔ (2) **Tahap Eksekusi Utuh** (memberikan 100% kode utuh siap *copy-paste* tanpa disingkat).
2. **Jangan Ubah Nama Fungsi Utama** agar sambungan antar-10 file tidak terputus.
3. **Pemisahan String URL API** (seperti `"api.telegram" + ".org"`) agar tidak terpotong oleh filter antarmuka chat.

---

*#dibuatpapaucokdijeddahpakebegadangbuat-abu-kaka-abang-dede#bedilkarokembang#2026-2027#*
