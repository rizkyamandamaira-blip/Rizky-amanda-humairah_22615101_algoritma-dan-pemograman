# NIM  : 22615101
# Nama : Rizky Amanda Humairah
# Soal 1 - Kartu Peserta Praktikum

def buat_kartu(nama, nim, kelas):
    nama = nama.strip().title()
    kelas = kelas.strip().upper()

    kode = kelas + "-" + nim[-3:]

    print(f"{'Nama':<8}: {nama}")
    print(f"{'NIM':<8}: {nim}")
    print(f"{'Kelas':<8}: {kelas}")
    print(f"{'Kode':<8}: {kode}")
    print()


# Data identitas sendiri
print("=== Data Mahasiswa ===")
buat_kartu(" Rizky amanda humairah ", "22615101", " C ")

# Data uji
print("=== Uji A ===")
buat_kartu(" dewi lestari ", "22615102", " c ")

print("=== Uji B ===")
buat_kartu(" aGUS prasetyo ", "22615103", " d ")