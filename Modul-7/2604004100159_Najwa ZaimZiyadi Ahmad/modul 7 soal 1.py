todo = {}

while True:
    print("\n=== MENU TO-DO LIST ===")
    print("1. Tambah tugas")
    print("2. Tampilkan semua tugas")
    print("3. Tandai tugas selesai")
    print("4. Hapus tugas")
    print("5. Tampilkan jumlah tugas selesai & belum selesai")
    print("6. Keluar")
    pilihan = input("Pilih menu (1-6): ").strip()

    if pilihan == "1":
        nama = input("Nama tugas: ").strip()
        if nama == "":
            print("Nama tugas tidak boleh kosong.")
        elif nama in todo:
            print(f"Tugas '{nama}' sudah ada.")
        else:
            todo[nama] = "Belum selesai"
            print(f"Tugas '{nama}' berhasil ditambahkan.")

    elif pilihan == "2":
        if not todo:
            print("Belum ada tugas.")
        else:
            print("\nDaftar tugas:")
            for no, (nama, status) in enumerate(todo.items(), start=1):
                print(f"{no}. {nama} - {status}")

    elif pilihan == "3":
        nama = input("Nama tugas yang selesai: ").strip()
        if nama in todo:
            todo[nama] = "Selesai"
            print(f"Tugas '{nama}' ditandai selesai.")
        else:
            print(f"Tugas '{nama}' tidak ditemukan.")

    elif pilihan == "4":
        nama = input("Nama tugas yang dihapus: ").strip()
        if nama in todo:
            del todo[nama]
            print(f"Tugas '{nama}' berhasil dihapus.")
        else:
            print(f"Tugas '{nama}' tidak ditemukan.")

    elif pilihan == "5":
        selesai = list(todo.values()).count("Selesai")
        belum = len(todo) - selesai
        print(f"Tugas selesai       : {selesai}")
        print(f"Tugas belum selesai : {belum}")

    elif pilihan == "6":
        print("terima kasih!")
        break

    else:
        print("pilihan tidak valid, coba lagi.")
