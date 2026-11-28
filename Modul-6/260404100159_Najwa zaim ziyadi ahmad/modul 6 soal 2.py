daftar_awal = []
nama = input("Masukkan nama asisten awal (ketik 'cukup' untuk berhenti): ")
while nama != "cukup":
    daftar_awal.append(nama)
    nama = input("Masukkan nama asisten awal (ketik 'cukup' untuk berhenti): ")

asisten_awal = tuple(daftar_awal)
tambahan = input("Masukkan nama asisten tambahan yang baru bergabung: ")
asisten_akhir = asisten_awal + (tambahan,)

daftar_hari = []
hari = input("Masukkan nama hari tugas (ketik 'cukup' untuk berhenti): ")
while hari != "cukup":
    daftar_hari.append(hari)
    hari = input("Masukkan nama hari tugas (ketik 'cukup' untuk berhenti): ")
hari_tugas = tuple(daftar_hari)

asisten_libur = input("Masukkan nama asisten pengecualian: ")
hari_libur = input("Masukkan hari pengecualian: ")

print("\n=== Kombinasi Shift ===")
for a in asisten_akhir:
    for h in hari_tugas:
        if a == asisten_libur and h == hari_libur:
            continue 
        print("Shift:", a, "-", h)