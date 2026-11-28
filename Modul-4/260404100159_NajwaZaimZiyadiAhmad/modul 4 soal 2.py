GAJI_POKOK = 100000
TAMBAHAN_MALAM = 50000
total_gaji = 0

for hari in range(1, 8):
    print(f"\n=== Hari ke-{hari} ===")

    while True:
        jam = int(input("Jam lembur (0-8): "))
        if jam < 0 or jam == 5 or jam == 7:
            print("Jam lembur tidak sesuai ketentuan, masukkan ulang!")
        else:
            break

    if jam == 0:
        upah_lembur = 0
    elif jam >= 1 and jam <= 3:
        upah_lembur = jam * 25000
    elif jam == 4:
        upah_lembur = 100000
    elif jam == 6:
        upah_lembur = 200000
    elif jam == 8:
        upah_lembur = 300000
    else:
        print("Jumlah lembur melebihi batas yang ditentukan, upah lembur tidak dihitung.")
        upah_lembur = 0

    while True:
        shift = input("Shift malam? (y/t): ")
        if shift == "y" or shift == "t":
            break
        print("Input tidak valid, masukkan y atau t!")

    tambahan = TAMBAHAN_MALAM if shift == "y" else 0
    gaji_hari = GAJI_POKOK + upah_lembur + tambahan
    print(f"Gaji hari ke-{hari}: Rp{gaji_hari:,}")
    total_gaji += gaji_hari

print(f"\nTotal gaji mingguan: Rp{total_gaji:,}")