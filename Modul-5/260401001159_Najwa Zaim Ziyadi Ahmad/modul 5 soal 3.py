def hitung_nilai_akhir(nama, tugas, uts, uas):
    nilai_akhir = 0.3 * tugas + 0.3 * uts + 0.4 * uas

    if nilai_akhir >= 85:
        grade = "A"
    elif nilai_akhir >= 70:
        grade = "B"
    elif nilai_akhir >= 55:
        grade = "C"
    else:
        grade = "D"

    status = "lulus" if grade in ("A", "B", "C") else "tidak lulus"

    print("\n=== Hasil Penilaian ===")
    print(f"Nama Mahasiswa : {nama}")
    print(f"Nilai Tugas    : {tugas}")
    print(f"Nilai UTS      : {uts}")
    print(f"Nilai UAS      : {uas}")
    print(f"Nilai Akhir    : {nilai_akhir:.2f}")
    print(f"Grade          : {grade}")
    print(f"Status         : {status}")

nama = input("Nama mahasiswa: ")
tugas = float(input("Nilai tugas: "))
uts = float(input("Nilai UTS: "))
uas = float(input("Nilai UAS: "))

hitung_nilai_akhir(nama, tugas, uts, uas)