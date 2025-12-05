import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
import matplotlib.pyplot as plt

# JUDUL HALAMAN
st.set_page_config(page_title="Dashboard Retail XYZ", layout="wide")

st.title("📊 Dashboard Segmentasi Pelanggan")
st.markdown("Dashboard ini memvisualisasikan data historis transaksi pelanggan yang **sudah melalui proses clustering berdasarkan analisis RFM**.")

# UPLOAD DATA
# Fitur Upload Data CSV
st.sidebar.header("📂 Upload Data")
uploaded_file = st.sidebar.file_uploader("Upload file CSV hasil clustering", type=["csv"])

# Dummy Data untuk Input Contoh Tampilan (Ketika belum upload file CSV)
def get_dummy_data():
    data = pd.DataFrame({
        'Customer': [101, 102, 103, 104, 105],
        'Recency': [326, 2, 75, 19, 310],
        'Frequency': [12, 8, 5, 4, 1],
        'Monetary': [77550, 4900, 2000, 4400, 300],
        'Segment Name': ['Champions/Loyal', 'Champions/Loyal', 'Potential Loyalist', 'New Customers', 'At Risk/Hibernating']
    })
    return data

# LOAD DATA
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.sidebar.success("✅ File berhasil diupload!")
else:
    try:
        default_file = 'rfm_final_segmented_data.csv' 
        
        df = pd.read_csv(default_file)
        st.info(f"ℹ️ Menampilkan data default dari file: {default_file}")
        
    except FileNotFoundError:
        st.warning("⚠️ File CSV default tidak ditemukan. Berikut merupakan contoh tampilan dashboard. Silahkan upload file CSV kamu.")
        df = get_dummy_data()

# PENGATURAN KOLOM
all_columns = df.columns.tolist()

# Mencari nama kolom untuk Segment Name
default_segment = 'Segment Name' if 'Segment Name' in all_columns else all_columns[-1]

st.sidebar.markdown("---")
st.sidebar.header("⚙️ Pengaturan Kolom")
segment_col = st.sidebar.selectbox("Pilih Kolom:", all_columns, index=all_columns.index(default_segment) if default_segment in all_columns else 0)

# Menggunakan kolom RFM untuk fitur analisis
numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns.tolist()
features_to_analyze = st.sidebar.multiselect(
    "Pilih Fitur Analisis (RFM):", 
    numeric_cols, 
    default=[c for c in numeric_cols if c in ['Recency', 'Frequency', 'Monetary']]
)


# HALAMAN DASHBOARD UTAMA
if features_to_analyze:
    # Ringkasan Dashboard
    st.subheader(f"📌 Hasil Analisis: {len(df['Segment Name'].unique())} Segmen Terdeteksi")
    
    # Menghitung rata-rata Recency, Frequency, Monetary untuk masing-masing segmen
    summary_mean = df.groupby(segment_col)[features_to_analyze].mean().reset_index()

    # Menghitung jumlah pelanggan per masing-masing segmen
    summary_count = df.groupby(segment_col).size().reset_index(name='Jumlah Pelanggan')

    # Menggabungkan kolom rata-rata dan jumlah pelanggan menjadi satu tabel
    summary = pd.merge(summary_mean, summary_count, on=segment_col)
    
    # Tampilkan Tabel dengan Highlight Warna
    st.write("Karakteristik masing-masing segmen:")
    st.dataframe(summary.style.background_gradient(cmap="Blues"), width='stretch')

    st.markdown("---")

    # Visualisasi Data
    segment_color = {
        "Champions/Loyal": "blue",
        "Potential Loyalist": "orange",
        "New Customers": "green",
        "At Risk/Hibernating": "red"
    }

    # Deskripsi Analisis dan Strategi Pemasaran Segmen
    segment_analysis = {
        "Champions/Loyal": {
            "deskripsi": "Segmen ini mencakup para pelanggan yang aktif dan loyal. Pelanggan dalam segmen ini sangat sering bertransaksi, mengeluarkan nominal transaksi terbesar, dan baru saja berbelanja akhir-akhir ini, kurang dari sebulan sejak transaksi terakhir. Dapat disimpulkan bahwa pelanggan dalam segmen ini sangat berharga bagi retail karena memberikan keuntungan yang paling tinggi dan menjadi pelanggan yang paling stabil dalam melakukan transaksi.",
            "strategi": [
                "✅ Strategi pemasaran harus didasari dengan prinsip eksklusifitas dan penuh apresiasi.", 
                "✅ Berikan kesempatan awal bagi para pelanggan setia untuk membeli produk yang baru diluncurkan.", 
                "✅ Berikan juga hadiah ulang tahun kepada pelanggan, seperti diskon atau voucher agar pelanggan merasa diperhatikan oleh kita sebagai penjual.",
                "✅ Pesan atau e-mail promosi dibuat secara terpersonalisasi untuk beberapa pelanggan teratas."
            ]
        },
        "Potential Loyalist": {
            "deskripsi": "Segmen ini mencakup para pelanggan berpotensi menjadi seorang loyalist atau pelanggan setia. Pelanggan dalam segmen ini memiliki statistik pembelian yang baik di masa lalu, namun belum bertransaksi lagi beberapa bulan ini. Pelanggan cukup sering bertransaksi, mengeluarkan nominal transaksi yang tidak terlalu rendah namun tidak terlalu tinggi juga, serta terakhir bertransaksi sekitar 7-8 bulan yang lalu. Dapat disimpulkan bahwa pelanggan dalam segmen ini perlu perhatian lebih agar bisa ditingkatkan menjadi seorang Loyalist dan tidak menurun ke segmen At Risk.",
            "strategi": [
                "✅ Berikan diskon yang lebih tinggi dari segmen lain namun berikan batas waktu yang singkat.", 
                "✅ Jika pelanggan masih belum bertransaksi, kirimkan diskon atau voucher berbeda yang lebih menarik.", 
                "✅ Ingatkan pelanggan terkait produk-produk yang pernah mereka beli sebelumnya."
            ]
        },
        "New Customers": {
            "deskripsi": "Segmen ini mencakup para pelanggan baru. Pelanggan di segmen ini baru menunjukkan minat awal terhadap retail ini. Pelanggan baru beberapa kali bertransaksi, belum melakukan transaksi dengan nominal yang besar, masih melakukan transaksi kecil, serta transaksi pembelian terjadi dalam satu bulan terakhir. Meskipun statistiknya terlihat baik, belum ada loyalitas yang terbentuk sehingga bisa dibilang masih berisiko.",
            "strategi": [
                "✅ Lakukan promosi secara bertahap. Misalnya, berikan pesan atau email ucapan terima kasih dalam rangka telah melakukan transaksi dan menjadi pelanggan baru di retail ini. Kemudian, beberapa hari setelahnya, coba kirimkan pesan atau e-mail lain terkait produk yang sebelumnya dibeli, misalnya seperti fun fact dari produk tersebut atau tips penggunaan atau juga promosi terkait produk lain yang sekiranya bisa menunjang atau melengkapi produk yang sebelumnya dibeli.",
                "✅ Setelahnya, baru kirimkan pesan atau e-mail bahwa pelanggan diberikan diskon atau voucher kecil yang berlaku untuk pembelian kedua dengan batas waktu 3-7 hari.",
                "✅ Jika dalam batas waktu tersebut pelanggan belum melakukan pembelian selanjutnya, coba kirimkan kembali diskon dan voucher kecil dengan batas waktu yang lebih lama."
            ]   
        },
        "At Risk/Hibernating": {
            "deskripsi": "Segmen ini mencakup para pelanggan yang dianggap paling mengkhawatirkan. Pelanggan dalam segmen ini tidak lagi menunjukkan minat dalam berbelanja, berisiko churn. Pelanggan sangat jarang bertransaksi, mengeluarkan nominal transaksi paling kecil, dan sudah lebih dari 1 tahun tidak melakukan transaksi. Sehingga dapat disimpulkan bahwa para pelanggan di segmen ini sudah tidak lagi mempertimbangkan untuk melakukan pembelian di retail ini.",
            "strategi": [
                "✅ Berikan diskon yang cukup tinggi dengan syarat minimal nominal transaksi atau produk tertentu untuk pelanggan dengan total monetary yang lebih tinggi dibandingkan rata-rata monetary segmen ini.", 
                "✅ Untuk pelanggan dengan monetary dibawah rata-rata monetary segmen ini, kirimkan saja e-mail atau pesan promosi setiap 6 bulan sekali.", 
                "✅ Kirimkan e-mail berisi survey feedback sehingga kita bisa mengetahui alasan pelanggan tidak lagi bertransaksi di retail ini.", 
                "✅ Jika setelah e-mail atau pesan promosi dikirimkan beberapa kali namun tidak juga ada perkembangan, maka promosi bisa dihentikan total."
            ]
        }
    }

    tab1, tab2, tab3, tab4 = st.tabs(["📋 Analisis dan Strategi Pemasaran Segmen", "📊 Perbandingan Bar Chart", "📍 Grafik 2D", "📈 Grafik 3D"])

    with tab1:
        segmen_yang_ada = df[segment_col].unique()
        
        for segmen in segmen_yang_ada:
            if segmen in segment_analysis:
                with st.expander(f"Analisis: {segmen}"):
                    info = segment_analysis[segmen]
                    st.write(f"**Karakteristik:** {info['deskripsi']}")
                    st.write("**Rekomendasi Strategi:**")
                    for tips in info['strategi']:
                        st.write(tips)
            else:
                st.warning(f"Belum ada deskripsi untuk segmen: {segmen}")

    with tab2:
        col_bar1, col_bar2 = st.columns([1, 3])
        with col_bar1:
            y_feature = st.radio("Pilih Metrik untuk Grafik Batang:", features_to_analyze)
        with col_bar2:
            fig_bar = px.bar(
                summary, 
                x=segment_col, 
                y=y_feature, 
                color=segment_col,
                text_auto='.2s',
                title=f"Rata-rata {y_feature} per Segmen",
                color_discrete_map=segment_color
            )
            st.plotly_chart(fig_bar, width='stretch')

    with tab3:
        c1, c2 = st.columns(2)
        x_axis = c1.selectbox("Sumbu X", features_to_analyze, index=0)
        # Error handling jika hanya 1 fitur yang dipilih
        y_idx = 1 if len(features_to_analyze) > 1 else 0
        y_axis = c2.selectbox("Sumbu Y", features_to_analyze, index=y_idx)
        
        fig_scatter = px.scatter(
            df, 
            x=x_axis, 
            y=y_axis, 
            color=segment_col,
            title=f"Hubungan {x_axis} vs {y_axis}",
            hover_data=df.columns,
            color_discrete_map=segment_color
        )
        st.plotly_chart(fig_scatter, width='stretch')

    with tab4:
        st.info("Visualisasi 3D ini menggunakan data yang sudah diskala logaritma. Hal ini untuk menghindari penumpukan data dan agar visualisasi terlihat lebih jelas.")
        
        # Melakukan pengecekan apakah sudah ada kolom yang diskala log atau belum
        # Cek dan buat Recency_Log
        if 'Recency_Log' not in df.columns:
            if 'Recency' in df.columns:
                df['Recency_Log'] = np.log1p(df['Recency'])
            else:
                st.error("Kolom 'Recency' tidak ditemukan untuk menghitung Log.")
        
        # Cek dan buat Frequency_Log
        if 'Frequency_Log' not in df.columns:
            if 'Frequency' in df.columns:
                df['Frequency_Log'] = np.log1p(df['Frequency'])
        
        # Cek dan buat Monetary_Log
        if 'Monetary_Log' not in df.columns:
            if 'Monetary' in df.columns:
                df['Monetary_Log'] = np.log1p(df['Monetary'])

        # Membuat Grafik 3D
        required_logs = ['Recency_Log', 'Frequency_Log', 'Monetary_Log']
        if all(col in df.columns for col in required_logs):
            
            fig_3d = px.scatter_3d(
                df,
                x='Recency_Log',      
                y='Frequency_Log',    
                z='Monetary_Log',     
                color=segment_col,
                title="Visualisasi 3D (Skala Logaritma)",
                opacity=0.7,
                color_discrete_map=segment_color, 
                hover_data=['Recency', 'Frequency', 'Monetary']
            )
            
            fig_3d.update_layout(
                margin=dict(l=0, r=0, b=0, t=0),
                scene=dict(
                    xaxis_title='Recency (Log)',
                    yaxis_title='Frequency (Log)',
                    zaxis_title='Monetary (Log)'
                )
            )
            st.plotly_chart(fig_3d, width='stretch')
            
        else:
            st.warning("⚠️ Gagal membuat grafik 3D. Pastikan kolom Recency, Frequency, dan Monetary ada di data kamu.")

else:
    st.warning("Silakan pilih fitur numerik di sidebar untuk memulai analisis.")