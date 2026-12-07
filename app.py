import streamlit as st
import database
import katalog
import peminjaman
import transaksi

st.set_page_config(
    page_title="PustakaKu",
    page_icon="📚",
    layout="wide"
)

# CSS PustakaKu - Cream Brown
st.markdown("""
<style>

/* Background utama */
.stApp {
    background-color: #FFFDF9;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #F5E6D3;
}

/* Judul */
h1, h2, h3 {
    color: #65452F;
}

/* Tulisan */
p, label {
    color: #6B5543;
}

/* Tombol */
.stButton > button {
    background-color: #A87952;
    color: white;
    border-radius: 10px;
    border: none;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #805735;
    color: white;
}

/* Input */
.stTextInput input,
.stNumberInput input,
.stDateInput input {
    border-radius: 8px;
    border: 1px solid #D8BFA5;
}

/* Kartu Dashboard */
[data-testid="stMetric"] {
    background-color: #F5E6D3;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E5D0B8;
}

/* Garis pemisah */
hr {
    border-color: #D8BFA5;
}

</style>
""", unsafe_allow_html=True)

# Tampilan Sidebar
st.sidebar.title("📚 PustakaKu")
st.sidebar.write("Perpustakaan Digital")

menu = st.sidebar.radio(
    "Menu Utama",
    [
        "Dashboard",
        "Katalog Buku",
        "Peminjaman",
        "Pengembalian",
        "Riwayat Transaksi"
    ]
)


# Fungsi Dashboard
def tampilkan_dashboard():

    st.title("🏠 Dashboard")
    st.write("Selamat datang di PustakaKu!")

    buku = database.ambil_buku()
    data_transaksi = database.ambil_transaksi()

    jumlah_judul = len(buku)

    total_stok = (
        int(buku["stok"].sum())
        if not buku.empty else 0
    )

    sedang_dipinjam = (
        len(data_transaksi[
            data_transaksi["status"] == "Dipinjam"
        ])
        if not data_transaksi.empty else 0
    )

    total_transaksi = len(data_transaksi)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Judul Buku", jumlah_judul)
    col2.metric("Total Stok", total_stok)
    col3.metric("Sedang Dipinjam", sedang_dipinjam)
    col4.metric("Total Transaksi", total_transaksi)

    st.divider()

    st.subheader("Daftar Buku")

    if not buku.empty:
        st.dataframe(buku, use_container_width=True)
    else:
        st.info("Belum ada buku.")


# Pemanggilan Menu
if menu == "Dashboard":
    tampilkan_dashboard()

elif menu == "Katalog Buku":
    katalog.tampilkan()

elif menu == "Peminjaman":
    peminjaman.tampilkan()

elif menu == "Pengembalian":
    transaksi.pengembalian()

elif menu == "Riwayat Transaksi":
    transaksi.riwayat()