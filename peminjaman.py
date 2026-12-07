import streamlit as st
import database as db
from datetime import date

def tampilkan():

    st.title("📥 Peminjaman Buku")

    buku = db.ambil_buku()

    if buku.empty:
        st.info("Belum ada buku. Tambahkan buku terlebih dahulu.")

    else:

        buku_tersedia = buku[buku["stok"] > 0]

        if buku_tersedia.empty:
            st.warning("Tidak ada buku yang tersedia.")

        else:

            with st.form("form_pinjam"):

                nama = st.text_input("Nama Peminjam")
                nim = st.text_input("NIM / Nomor Anggota")

                pilihan = st.selectbox(
                    "Pilih Buku",
                    buku_tersedia["id"].tolist(),
                    format_func=lambda x:
                    buku_tersedia.loc[
                        buku_tersedia["id"] == x, "judul"
                    ].iloc[0]
                )

                tanggal = st.date_input(
                    "Tanggal Peminjaman",
                    value=date.today()
                )

                pinjam = st.form_submit_button("Pinjam Buku")

                if pinjam:

                    if nama.strip() and nim.strip():

                        judul = buku_tersedia.loc[
                            buku_tersedia["id"] == pilihan,
                            "judul"
                        ].iloc[0]

                        berhasil = db.tambah_peminjaman(
                            nama.strip(),
                            nim.strip(),
                            int(pilihan),
                            judul,
                            str(tanggal)
                        )

                        if berhasil:
                            st.success("Buku berhasil dipinjam!")
                        else:
                            st.error("Stok buku tidak tersedia.")

                    else:
                        st.error("Nama dan NIM harus diisi.")