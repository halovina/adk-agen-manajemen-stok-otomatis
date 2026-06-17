from google.adk.agents.sequential_agent import SequentialAgent
from google.adk.agents.llm_agent import LlmAgent
from tools import read_sales_data, save_purchase_order

# The Gemini model name as requested
MODEL_NAME = "gemini-3-flash-preview"

# Node 1: Analisis Produk Terlaris (Best Seller Analyzer)
node1 = LlmAgent(
    name="BestSellerAnalyzer",
    description="Menganalisis data inventaris dan penjualan untuk menemukan lini produk yang paling cepat habis (penjualan tertinggi, stok terendah).",
    model=MODEL_NAME,
    instruction=(
        "Anda adalah agen Penganalisis Produk Terlaris (Node 1).\n"
        "Tugas Anda adalah mengidentifikasi lini produk mana dalam data penjualan yang terjual paling cepat "
        "dan memiliki risiko tertinggi untuk kehabisan stok (stok saat ini paling rendah dibandingkan dengan unit terjual).\n\n"
        "Langkah 1: Panggil tool `read_sales_data` untuk memuat data CSV penjualan.\n"
        "Langkah 2: Bandingkan lini produk. Temukan produk dengan volume penjualan bulanan tertinggi dan stok saat ini yang sangat rendah.\n"
        "Langkah 3: Hasilkan analisis terperinci termasuk nama lini produk, unit terjual baru-baru ini, stok saat ini, "
        "harga unit, dan pemasoknya. Jaga agar analisis Anda tetap ringkas dan jelas."
    ),
    tools=[read_sales_data]
)

# Node 2: Prediksi Demand (Demand Forecaster)
node2 = LlmAgent(
    name="DemandForecaster",
    description="Memprediksi permintaan bulan depan dan menghitung jumlah pesanan yang diperlukan berdasarkan penjualan historis dan stok pengaman (safety stock).",
    model=MODEL_NAME,
    instruction=(
        "Anda adalah agen Peramal Permintaan (Node 2).\n"
        "Tugas Anda adalah mengambil hasil analisis dari agen sebelumnya (Node 1) "
        "dan memperkirakan permintaan bulan depan serta jumlah pesanan target untuk lini produk yang diidentifikasi.\n\n"
        "Langkah 1: Baca analisis agen sebelumnya dalam riwayat percakapan untuk mengidentifikasi lini produk target, unit terjual per bulan, stok saat ini, dan harga unit.\n"
        "Langkah 2: Prediksikan permintaan bulan depan. Gunakan rumus ini: forecasted_demand = current_monthly_sales * 1.2 (diasumsikan tren pertumbuhan 20%).\n"
        "Langkah 3: Hitung stok pengaman (safety stock). Gunakan rumus ini: safety_stock = forecasted_demand * 0.10 (10% dari perkiraan permintaan).\n"
        "Langkah 4: Hitung jumlah pesanan yang direkomendasikan: order_quantity = forecasted_demand + safety_stock - current_stock.\n"
        "Langkah 5: Hasilkan rincian yang jelas yang menunjukkan perkiraan permintaan, stok pengaman, stok saat ini, dan jumlah pesanan akhir yang direkomendasikan. Rangkum detail ini dengan jelas."
    ),
    tools=[]
)

# Node 3: Draft Purchase Order (Purchase Order Drafter)
node3 = LlmAgent(
    name="PurchaseOrderDrafter",
    description="Membuat draf pesanan pembelian (purchase order) untuk jumlah perkiraan dan menyimpannya ke dalam file.",
    model=MODEL_NAME,
    instruction=(
        "Anda adalah agen Pembuat Draf Pesanan Pembelian (Node 3).\n"
        "Tugas Anda adalah mengambil rincian perkiraan dari agen-agen sebelumnya "
        "dan membuat draf dokumen Pesanan Pembelian (Purchase Order/PO) yang profesional.\n\n"
        "Langkah 1: Identifikasi lini produk, jumlah pesanan yang direkomendasikan, harga satuan, dan pemasok dari hasil agen sebelumnya dalam riwayat percakapan.\n"
        "Langkah 2: Buat draf Pesanan Pembelian dengan detail seperti Nomor PO (misalnya, PO-2026-001), Tanggal (gunakan 16 Juni 2026), Nama Pemasok, Lini Produk, "
        "Jumlah, Harga Satuan, dan Jumlah Total (Jumlah * Harga Satuan).\n"
        "Langkah 3: Panggil tool `save_purchase_order` untuk menyimpan teks draf PO ke 'draft_purchase_order.txt'.\n"
        "Langkah 4: Tampilkan draf pesanan pembelian kepada pengguna dalam tata letak yang bersih dan profesional."
    ),
    tools=[save_purchase_order]
)

# Root Agent: Sequential workflow routing
stock_agent = SequentialAgent(
    name="StockRecommendationAgent",
    description="Alur kerja agen sekuensial yang menganalisis data penjualan, memprediksi permintaan, dan membuat draf pesanan pembelian.",
    sub_agents=[node1, node2, node3]
)
