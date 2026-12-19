import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Konfigurasi halaman
st.set_page_config(
    page_title="Hotel Booking Analysis",
    page_icon="🏨",
    layout="wide"
)

# Judul dashboard
st.title("🏨 Hotel Booking Demand Analysis")
st.write(
    "Dashboard analisis data pemesanan hotel "
    "untuk memahami pola pembatalan reservasi."
)

# Membaca dataset
@st.cache_data
def load_data():
    return pd.read_csv("dataset/hotel_bookings.csv")

try:
    df = load_data()

    # Informasi utama
    st.subheader("Ringkasan Dataset")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Pemesanan", f"{len(df):,}")
    col2.metric(
        "Pemesanan Dibatalkan",
        f"{(df['is_canceled'] == 1).sum():,}"
    )
    col3.metric(
        "Pemesanan Tidak Dibatalkan",
        f"{(df['is_canceled'] == 0).sum():,}"
    )

    # Tingkat pembatalan
    st.subheader("Analisis Pembatalan Reservasi")

    cancellation_rate = (
        df["is_canceled"].mean() * 100
    )

    st.metric(
        "Tingkat Pembatalan Keseluruhan",
        f"{cancellation_rate:.2f}%"
    )

    # Grafik status pembatalan
    st.subheader("1. Jumlah Pemesanan Berdasarkan Status")

    fig1, ax1 = plt.subplots(figsize=(8, 5))

    sns.countplot(
        data=df,
        x="is_canceled",
        ax=ax1
    )

    ax1.set_xticks([0, 1])
    ax1.set_xticklabels(["Tidak Dibatalkan", "Dibatalkan"])
    ax1.set_xlabel("Status Pemesanan")
    ax1.set_ylabel("Jumlah Pemesanan")
    ax1.set_title("Status Pembatalan Hotel")

    st.pyplot(fig1)
    plt.close(fig1)

    # Grafik pembatalan berdasarkan jenis hotel
    st.subheader("2. Tingkat Pembatalan Berdasarkan Jenis Hotel")

    cancellation_by_hotel = (
        df.groupby("hotel")["is_canceled"]
        .mean()
        .mul(100)
        .reset_index()
    )

    cancellation_by_hotel.columns = [
        "Jenis Hotel",
        "Tingkat Pembatalan (%)"
    ]

    fig2, ax2 = plt.subplots(figsize=(8, 5))

    sns.barplot(
        data=cancellation_by_hotel,
        x="Jenis Hotel",
        y="Tingkat Pembatalan (%)",
        ax=ax2
    )

    ax2.set_title("Tingkat Pembatalan Berdasarkan Jenis Hotel")
    ax2.set_ylabel("Tingkat Pembatalan (%)")

    st.pyplot(fig2)
    plt.close(fig2)

    # Tabel data
    st.subheader("Data Pemesanan Hotel")
    st.dataframe(df.head(100))

    # Insight
    st.subheader("Insight Analisis")

    highest_hotel = cancellation_by_hotel.loc[
        cancellation_by_hotel["Tingkat Pembatalan (%)"].idxmax()
    ]

    st.write(
        f"Jenis hotel dengan tingkat pembatalan lebih tinggi "
        f"adalah **{highest_hotel['Jenis Hotel']}** "
        f"dengan tingkat pembatalan "
        f"**{highest_hotel['Tingkat Pembatalan (%)']:.2f}%**."
    )

except FileNotFoundError:
    st.error(
        "Dataset tidak ditemukan. Pastikan file "
        "hotel_bookings.csv berada di folder dataset."
    )

except Exception as e:
    st.error(f"Terjadi kesalahan: {e}")