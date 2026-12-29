# ==========================================
# PROGRAM KASIR SWALAYAN
# ==========================================

produk = {
    1: {"nama": "Beras 5kg", "harga": 75000},
    2: {"nama": "Minyak Goreng 1L", "harga": 18000},
    3: {"nama": "Gula 1kg", "harga": 17000},
    4: {"nama": "Indomie", "harga": 3500},
    5: {"nama": "Teh Botol", "harga": 5000}
}

keranjang = []

print("===================================")
print("       SELAMAT DATANG DI KASIR")
print("===================================")

while True:
    print("\nDAFTAR PRODUK")
    print("-----------------------------------")

    for nomor, barang in produk.items():
        print(f"{nomor}. {barang['nama']} - Rp{barang['harga']:,}")

    print("0. Selesai memilih")

    pilihan = int(input("\nPilih nomor produk: "))

    if pilihan == 0:
        break

    if pilihan not in produk:
        print("❌ Produk tidak ditemukan!")
        continue

    jumlah = int(input("Jumlah yang dibeli: "))

    barang = produk[pilihan]

    item = {
        "nama": barang["nama"],
        "harga": barang["harga"],
        "jumlah": jumlah
    }

    keranjang.append(item)

    print(f"✅ {barang['nama']} ditambahkan ke keranjang.")


# ==========================================
# HITUNG TOTAL
# ==========================================

print("\n===================================")
print("              STRUK")
print("===================================")

total = 0

for item in keranjang:
    subtotal = item["harga"] * item["jumlah"]
    total += subtotal

    print(
        f"{item['nama']} x{item['jumlah']} "
        f"= Rp{subtotal:,}"
    )

print("-----------------------------------")
print(f"TOTAL: Rp{total:,}")


# ==========================================
# PEMBAYARAN
# ==========================================

while True:
    bayar = int(input("Uang pembayaran: Rp"))

    if bayar < total:
        print("❌ Uang kurang!")
        print(f"Masih kurang: Rp{total - bayar:,}")
    else:
        kembalian = bayar - total
        break


# ==========================================
# HASIL PEMBAYARAN
# ==========================================

print("-----------------------------------")
print(f"Bayar     : Rp{bayar:,}")
print(f"Kembalian : Rp{kembalian:,}")
print("===================================")
print("     TERIMA KASIH TELAH BELANJA")
print("===================================")

































































































