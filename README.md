# Agen Manajemen Stok Otomatis (Sequential Workflow)

Proyek ini adalah contoh implementasi alur kerja agen sekuensial (*sequential multi-agent workflow*) menggunakan **Google ADK (Agent Development Kit)** dan LLM Gemini. Sistem ini berfungsi untuk menganalisis data penjualan, meramalkan permintaan masa depan, serta menyusun draf Pesanan Pembelian (*Purchase Order* / PO) secara otomatis untuk lini produk yang kritis.

---

## 📈 Proses Bisnis

Sistem ini mensimulasikan alur kerja departemen pengadaan (*procurement*) dan inventaris perusahaan melalui tiga tahapan agen yang berurutan:

```mermaid
graph TD
    A[Mulai Alur Kerja] --> B(Node 1: BestSellerAnalyzer)
    B -->|Membaca CSV & Analisis Risiko Stok| C(Node 2: DemandForecaster)
    C -->|Forecasting Kebutuhan & Stok Pengaman| D(Node 3: PurchaseOrderDrafter)
    D -->|Menyimpan Teks PO| E[draft_purchase_order.txt]
    E --> F[Selesai]
```

1. **Analisis Produk Terlaris (**`BestSellerAnalyzer`**)**

   - **Tugas**: Membaca data historis penjualan dari file CSV (`sales_data.csv`) dan mengidentifikasi lini produk terlaris dengan tingkat stok saat ini paling rendah (paling kritis/risiko tinggi kehabisan stok).
   - **Output**: Nama lini produk kritis, jumlah penjualan bulanan terakhir, stok yang tersisa, harga satuan, dan nama pemasok.

2. **Forcasting Permintaan (**`DemandForecaster`**)**

   - **Tugas**: Mengambil hasil analisis produk kritis dari agen sebelumnya untuk menghitung kebutuhan pemesanan bulan depan.
   - **Rumus**:
     - Perkiraan Permintaan (*Forecasted Demand*) = Penjualan Bulanan Terakhir × 1,2 (asumsi kenaikan tren 20%).
     - Stok Pengaman (*Safety Stock*) = Perkiraan Permintaan × 10%.
     - Jumlah Pesanan Direkomendasikan (*Order Quantity*) = Perkiraan Permintaan + Stok Pengaman - Stok Saat Ini.
   - **Output**: Rincian jumlah unit yang perlu dipesan.

3. **Pembuat Pesanan Pembelian (**`PurchaseOrderDrafter`**)**

   - **Tugas**: Menyusun draf dokumen *Purchase Order* (PO) formal berdasarkan kalkulasi dari agen peramal kebutuhan dan menyimpannya.
   - **Output**: Berkas teks `draft_purchase_order.txt` berisi nomor PO, tanggal, detail pemasok, rincian produk, jumlah pesanan, dan total harga.

---

## 🏗️ Desain Arsitektur & Struktur File

Sistem ini didesain menggunakan arsitektur modular yang memisahkan definisi agen, fungsi perkakas (*tools*), dan modul eksekusi (*runner*):

- `agents.py`: Berisi konfigurasi model LLM Gemini (`gemini-3-flash-preview`), inisialisasi setiap agen (`LlmAgent`), pendefinisian instruksi agen dalam bahasa Indonesia, serta penentuan urutan alur kerja di `SequentialAgent`.
- `tools.py`: Menyediakan fungsi-fungsi Python (*tools*) yang bisa dipanggil oleh agen:
  - `read_sales_data`: Membaca dataset CSV.
  - `save_purchase_order`: Menyimpan hasil akhir ke file teks.
- `run.py`: Skrip eksekutor utama yang memuat variabel environment (`.env`), menginisialisasi `InMemoryRunner` untuk mengeksekusi `stock_agent`, mengirimkan instruksi awal pengguna, dan menampilkan log jalannya sistem secara berurutan.
- `sales_data.csv`: Database tiruan berisi histori penjualan bulanan, sisa stok, harga satuan, dan pemasok untuk setiap lini produk.

---

## 📦 Library yang Perlu Diinstal

Pastikan Anda menggunakan Python 3.10 atau versi terbaru. Berikut adalah pustaka yang dibutuhkan:

1. **Google ADK (Agent Development Kit)**: Untuk membangun dan menjalankan alur kerja multi-agen.
2. **Google GenAI**: Paket resmi Google untuk interaksi dengan Gemini API.
3. **Pandas**: Digunakan oleh perkakas analisis untuk membaca file CSV.
4. **Python-Dotenv**: Untuk memuat kunci API dari berkas konfigurasi `.env`.

### Perintah Instalasi

Jalankan perintah berikut di terminal Anda untuk menginstal semua library di atas:

```bash
pip install google-adk google-genai pandas python-dotenv
```

---

## 🚀 Cara Menjalankan Project

### 1. Konfigurasi API Key

Buat berkas bernama `.env` di direktori utama proyek (jika belum ada) dan tambahkan kunci API Gemini Anda:

```env
GEMINI_API_KEY=isi_dengan_gemini_api_key_anda
```

### 2. Jalankan Alur Kerja Agen

Eksekusi berkas `run.py` menggunakan Python:

```bash
python run.py
```

### 3. Verifikasi Output

Setelah proses selesai:

- Alur eksekusi setiap agen (dari analisis penjualan hingga pembuatan PO) akan tercetak di konsol.
- Dokumen draf PO yang dihasilkan akan tersimpan secara otomatis di berkas `draft_purchase_order.txt`.