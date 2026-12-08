# NIM  : 22615101
# Nama : Rizky Amanda Humairah
# Soal 2 - Nota Pembelian Paket Praktikum

def cetak_nota(produk, jumlah):
    nama, harga = produk          # unpacking tuple produk

    subtotal = harga * jumlah

    # Satu if-else sesuai flowchart
    if subtotal >= 150000:
        diskon = 0.10 * subtotal
    else:
        diskon = 0

    bayar = subtotal - diskon

    print(f"{'Nama Paket':<12}: {nama:<15}")
    print(f"{'Jumlah':<12}: {jumlah:>15}")
    print(f"{'Harga':<12}: Rp{harga:>13,.2f}")
    print(f"{'Subtotal':<12}: Rp{subtotal:>13,.2f}")
    print(f"{'Diskon':<12}: Rp{diskon:>13,.2f}")
    print(f"{'Bayar':<12}: Rp{bayar:>13,.2f}")
    print()

print("=== Uji A ===")
cetak_nota(("Paket Resistor", 15000), 4)

print("=== Uji B ===")
cetak_nota(("Paket Resistor", 15000), 10)

print("=== Uji C ===")
cetak_nota(("Paket Arduino", 82500.50), 3)