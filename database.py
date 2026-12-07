import sqlite3
import pandas as pd

# Menghubungkan aplikasi dengan database
conn = sqlite3.connect("pustakaku.db", check_same_thread=False)

# Membuat tabel buku
conn.execute("""
CREATE TABLE IF NOT EXISTS buku (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    judul TEXT NOT NULL,
    penulis TEXT NOT NULL,
    kategori TEXT NOT NULL,
    stok INTEGER NOT NULL
)
""")

# Membuat tabel peminjaman
conn.execute("""
CREATE TABLE IF NOT EXISTS peminjaman (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama TEXT NOT NULL,
    nim TEXT NOT NULL,
    buku_id INTEGER NOT NULL,
    judul_buku TEXT NOT NULL,
    tanggal_pinjam TEXT NOT NULL,
    tanggal_kembali TEXT,
    status TEXT NOT NULL
)
""")

conn.commit()


# Mengambil semua data buku
def ambil_buku():
    return pd.read_sql_query(
        "SELECT * FROM buku ORDER BY id DESC", conn
    )


# Menambahkan buku
def tambah_buku(judul, penulis, kategori, stok):
    conn.execute("""
    INSERT INTO buku (judul, penulis, kategori, stok)
    VALUES (?, ?, ?, ?)
    """, (judul, penulis, kategori, stok))

    conn.commit()


# Mengambil semua transaksi
def ambil_transaksi():
    return pd.read_sql_query(
        "SELECT * FROM peminjaman ORDER BY id DESC", conn
    )


# Menambahkan transaksi peminjaman
def tambah_peminjaman(nama, nim, buku_id, judul, tanggal):
    cursor = conn.cursor()

    cursor.execute(
        "SELECT stok FROM buku WHERE id = ?",
        (buku_id,)
    )

    data = cursor.fetchone()

    if data is None or data[0] <= 0:
        return False

    cursor.execute("""
    INSERT INTO peminjaman
    (nama, nim, buku_id, judul_buku, tanggal_pinjam, status)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (
        nama, nim, buku_id, judul, tanggal, "Dipinjam"
    ))

    cursor.execute("""
    UPDATE buku SET stok = stok - 1
    WHERE id = ?
    """, (buku_id,))

    conn.commit()
    return True


# Mengembalikan buku
def kembalikan_buku(id_transaksi, tanggal):
    cursor = conn.cursor()

    cursor.execute("""
    SELECT buku_id, status FROM peminjaman
    WHERE id = ?
    """, (id_transaksi,))

    data = cursor.fetchone()

    if data is None or data[1] != "Dipinjam":
        return False

    cursor.execute("""
    UPDATE peminjaman
    SET status = ?, tanggal_kembali = ?
    WHERE id = ?
    """, ("Dikembalikan", tanggal, id_transaksi))

    cursor.execute("""
    UPDATE buku SET stok = stok + 1
    WHERE id = ?
    """, (data[0],))

    conn.commit()
    return True

# Data buku awal
data_buku = [
    ("Python untuk Pemula", "Budi Raharjo", "Teknologi", 5),
    ("Belajar Pemrograman Python", "Abdul Kadir", "Teknologi", 4),
    ("Dasar-Dasar Sistem Informasi", "Tata Sutabri", "Pendidikan", 3),
    ("Pengantar Teknologi Informasi", "Sutarman", "Pendidikan", 5),
    ("Laskar Pelangi", "Andrea Hirata", "Novel", 4),
    ("Bumi", "Tere Liye", "Novel", 3),
    ("Negeri 5 Menara", "Ahmad Fuadi", "Novel", 4),
    ("Sejarah Indonesia", "M.C. Ricklefs", "Sejarah", 2),
    ("Komik Si Juki", "Faza Meonk", "Komik", 3),
    ("Belajar HTML dan CSS", "Jubilee Enterprise", "Teknologi", 5)
]

# Memasukkan buku awal tanpa menggandakan data
for buku in data_buku:

    judul = buku[0]

    cek_buku = conn.execute(
        "SELECT COUNT(*) FROM buku WHERE judul = ?",
        (judul,)
    ).fetchone()[0]

    if cek_buku == 0:
        conn.execute("""
        INSERT INTO buku (judul, penulis, kategori, stok)
        VALUES (?, ?, ?, ?)
        """, buku)

conn.commit()


    