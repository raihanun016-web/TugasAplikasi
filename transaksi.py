import streamlit as st
import database as db
from datetime import date

def pengembalian():

    st.title("📤 Pengembalian Buku")

    transaksi = db.ambil_transaksi()

    if transaksi.empty:
        st.info("Belum ada transaksi peminjaman.")

    else:

        belum_kembali = transaksi[
            transaksi["status"] == "Dipinjam"
        ]

        if belum_kembali.empty:
            st.info("Tidak ada buku yang perlu dikembalikan.")

        else:

            pilihan = st.selectbox(
                "Pilih Peminjaman",
                belum_kembali["id"].tolist(),
                format_func=lambda x:
                belum_kembali.loc[
                    belum_kembali["id"] == x, "nama"
                ].iloc[0] + " - " +
                belum_kembali.loc[
                    belum_kembali["id"] == x, "judul_buku"
                ].iloc[0]
            )

            tanggal = st.date_input(
                "Tanggal Pengembalian",
                value=date.today()
            )

            if st.button("Kembalikan Buku"):

                berhasil = db.kembalikan_buku(
                    int(pilihan),
                    str(tanggal)
                )

                if berhasil:
                    st.success("Buku berhasil dikembalikan!")
                else:
                    st.error("Pengembalian gagal.")



def riwayat():

    st.title("📋 Riwayat Transaksi")

    transaksi = db.ambil_transaksi()

    if transaksi.empty:
        st.info("Belum ada riwayat transaksi.")

    else:

        status = st.selectbox(
            "Pilih Status",
            ["Semua", "Dipinjam", "Dikembalikan"]
        )

        if status != "Semua":
            transaksi = transaksi[
                transaksi["status"] == status
            ]

        st.dataframe(
            transaksi,
            use_container_width=True,
            hide_index=True
        )

        st.write("Total Transaksi:", len(transaksi))                    