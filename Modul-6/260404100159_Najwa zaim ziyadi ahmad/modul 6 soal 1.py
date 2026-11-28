calon = []
nama = input("Masukkan nama calon anggota (ketik 'selesai' untuk berhenti): ")
while nama.lower() != "selesai":
    calon.append(nama)
    nama = input("Masukkan nama calon anggota (ketik 'selesai' untuk berhenti): ")

print("\n=== Hasil Pemeriksaan ===")
i = 0
while i < len(calon):
    if calon[i] == "admin" or len(calon[i]) < 4:
        print("Nama", calon[i], "tidak valid")
    else:
        print("Nama", calon[i], "valid")
    i = i + 1

penyusup = input("\nMasukkan nama yang dicurigai sebagai penyusup: ")
try:
    calon.remove(penyusup)
    print("Nama", penyusup, "berhasil dihapus dari pendaftaran")
except ValueError:
    print("Nama", penyusup, "tidak ada di dalam pendaftaran")

print("\nDaftar calon anggota sekarang:", calon)