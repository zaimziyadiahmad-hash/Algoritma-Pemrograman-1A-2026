def cek_kelayakan(pc):
    status = pc[1]
    ram = pc[2]
    ram_cukup = ram >= 8
    if status == "normal" and ram_cukup:
        return "Layak"
    else:
        return "Tidak Layak"

jumlah = int(input("Masukkan jumlah PC: "))
inventaris = []
for n in range(jumlah):
    print("\nData PC ke-" + str(n + 1))
    nama = input("nama PC            : ")
    status = input("Status (normal/rusak): ")
    ram = input("Kapasitas RAM (GB)  : ")
    
    if ram.isdigit():
        ram = int(ram)
    inventaris.append([nama, status, ram])

print("\n=== Hasil Evaluasi ===")
i = 0
while i < len(inventaris):
    try:
        hasil = cek_kelayakan(inventaris[i])
    except TypeError:
        hasil = "Format RAM Kacau"

    print('{ "PC": "' + inventaris[i][0] + '", "Status": "' + hasil + '" }')
    i = i + 1