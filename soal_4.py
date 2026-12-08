# NIM  : 22615101
# Nama : Rizky Amanda Humairah
# Soal 4 - Antrean Konsultasi Mahasiswa

def kelola_antrean(antrean, nama_baru, nama_prioritas):
    antrean.append(nama_baru)            # tambah di belakang
    antrean.insert(0, nama_prioritas)    # sisipkan di depan
    dilayani = antrean.pop(0)            # layani orang pertama

    print(f"Dilayani        : {dilayani}")
    print(f"Sisa antrean    : {antrean}")
    print(f"Jumlah tersisa  : {len(antrean)}")
    print(f"Dua terdepan    : {antrean[:2]}")
    print()


print("=== Uji A ===")
kelola_antrean(["Rudi", "Sinta", "Tia"], "Udin", "Vera")

print("=== Uji B ===")
kelola_antrean(["Wawan", "Xena", "Yani"], "Zaki", "Bayu")