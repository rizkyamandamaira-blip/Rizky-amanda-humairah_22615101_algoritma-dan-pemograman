# NIM  : 22615101
# Nama : Rizky Amanda Humairah
# Soal 3 - Rekap Nilai Praktikum

def rekap_nilai(data):
    total = 0

    print(f"{'Nama':<10}{'Tugas':>8}{'Kuis':>8}{'Akhir':>10}")
    print("-" * 36)

    for nama, tugas, kuis in data:
        akhir = 0.60 * tugas + 0.40 * kuis
        total = total + akhir
        print(f"{nama:<10}{tugas:>8.2f}{kuis:>8.2f}{akhir:>10.2f}")

    rata = total / len(data)
    print("-" * 36)
    print(f"{'Rata-rata nilai akhir kelas':<26}{rata:>10.2f}")
    print()


print("=== Uji A ===")
rekap_nilai([("Rina", 85, 92), ("Tono", 70, 80), ("Sari", 95, 89)])

print("=== Uji B ===")
rekap_nilai([("Yoga", 90, 85), ("Lina", 65, 75), ("Doni", 78, 82)])