import streamlit as st
import database as db


def tampilkan():

    st.title("📚 Katalog Buku")

    menu = st.radio(
        "Pilih kegiatan",
        ["Lihat Buku", "Tambah Buku", "Hapus Buku"],
        horizontal=True
    )

    # MENU LIHAT BUKU
    if menu == "Lihat Buku":

        buku = db.ambil_buku()

        cari = st.text_input("Cari judul atau penulis buku")

        if cari:
            buku = buku[
                buku["judul"].str.contains(
                    cari, case=False, na=False
                ) |
                buku["penulis"].str.contains(
                    cari, case=False, na=False
                )
            ]

        if not buku.empty:
            st.dataframe(
                buku,
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info("Buku belum ditemukan.")

    # MENU TAMBAH BUKU
    elif menu == "Tambah Buku":

        st.subheader("Tambah Data Buku")

        with st.form("tambah_buku"):

            judul = st.text_input("Judul Buku")
            penulis = st.text_input("Nama Penulis")

            kategori = st.selectbox(
                "Kategori",
                [
                    "Pendidikan",
                    "Teknologi",
                    "Novel",
                    "Sejarah",
                    "Komik",
                    "Lainnya"
                ]
            )

            stok = st.number_input(
                "Jumlah Stok",
                min_value=1,
                step=1
            )

            simpan = st.form_submit_button("Simpan Buku")

            if simpan:

                if judul.strip() and penulis.strip():

                    db.tambah_buku(
                        judul.strip(),
                        penulis.strip(),
                        kategori,
                        int(stok)
                    )

                    st.success("Buku berhasil ditambahkan!")
                    st.rerun()

                else:
                    st.error("Judul dan penulis harus diisi.")

    # MENU HAPUS BUKU
    elif menu == "Hapus Buku":

        st.subheader("🗑️ Hapus Data Buku")

        buku = db.ambil_buku()

        if buku.empty:
            st.info("Belum ada buku.")

        else:

            pilihan = st.selectbox(
                "Pilih buku yang ingin dihapus",
                buku["id"].tolist(),
                format_func=lambda x:
                buku.loc[
                    buku["id"] == x, "judul"
                ].iloc[0]
            )

            st.warning(
                "Pastikan buku yang dipilih sudah benar."
            )

            if st.button("Hapus Buku"):

                cursor = db.conn.cursor()

                cursor.execute("""
                SELECT COUNT(*) FROM peminjaman
                WHERE buku_id = ? AND status = 'Dipinjam'
                """, (int(pilihan),))

                sedang_dipinjam = cursor.fetchone()[0]

                if sedang_dipinjam > 0:

                    st.error(
                        "Buku masih dipinjam dan tidak bisa dihapus."
                    )

                else:

                    cursor.execute(
                        "DELETE FROM buku WHERE id = ?",
                        (int(pilihan),)
                    )

                    db.conn.commit()

                    st.success("Buku berhasil dihapus!")
                    st.rerun()