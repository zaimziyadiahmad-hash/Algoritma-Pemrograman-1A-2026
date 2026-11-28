playlist = {}

while True:
    print("\n=== MENU PLAYLIST MUSIK ===")
    print("1. Buat playlist")
    print("2. Tambah lagu ke playlist")
    print("3. Tampilkan semua playlist beserta lagunya")
    print("4. Cari lagu")
    print("5. Hapus lagu dari playlist")
    print("6. Hapus playlist")
    print("7. Keluar")
    pilihan = input("Pilih menu (1-7): ").strip()

    if pilihan == "1":
        nama = input("Nama playlist: ").strip()
        if nama == "":
            print("Nama playlist tidak boleh kosong.")
        elif nama in playlist:
            print(f"Playlist '{nama}' sudah ada.")
        else:
            playlist[nama] = {}
            print(f"Playlist '{nama}' berhasil dibuat.")

    elif pilihan == "2":
        nama = input("Nama playlist: ").strip()
        if nama not in playlist:
            print(f"Playlist '{nama}' tidak ditemukan.")
        else:
            judul = input("Judul lagu: ").strip()
            penyanyi = input("Penyanyi: ").strip()
            if judul == "" or penyanyi == "":
                print("Judul dan penyanyi tidak boleh kosong.")
            else:
                playlist[nama][judul] = penyanyi
                print(f"Lagu '{judul}' ditambahkan ke playlist '{nama}'.")

    elif pilihan == "3":
        if not playlist:
            print("Belum ada playlist.")
        else:
            for nama, lagu in playlist.items():
                print(f"\nPlaylist: {nama}")
                if not lagu:
                    print("  (kosong)")
                else:
                    for no, (judul, penyanyi) in enumerate(lagu.items(), start=1):
                        print(f"  {no}. {judul} - {penyanyi}")

    elif pilihan == "4":
        kata = input("Judul lagu yang dicari: ").strip().lower()
        ketemu = False
        for nama, lagu in playlist.items():
            for judul, penyanyi in lagu.items():
                if kata in judul.lower():
                    print(f"Ditemukan: '{judul}' - {penyanyi} (playlist: {nama})")
                    ketemu = True
        if not ketemu:
            print("Lagu tidak ditemukan.")

    elif pilihan == "5":
        nama = input("Nama playlist: ").strip()
        if nama not in playlist:
            print(f"Playlist '{nama}' tidak ditemukan.")
        else:
            judul = input("Judul lagu yang dihapus: ").strip()
            if judul in playlist[nama]:
                del playlist[nama][judul]
                print(f"Lagu '{judul}' dihapus dari playlist '{nama}'.")
            else:
                print(f"Lagu '{judul}' tidak ada di playlist '{nama}'.")

    elif pilihan == "6":
        nama = input("Nama playlist yang dihapus: ").strip()
        if nama in playlist:
            del playlist[nama]
            print(f"Playlist '{nama}' berhasil dihapus.")
        else:
            print(f"Playlist '{nama}' tidak ditemukan.")

    elif pilihan == "7":
        print("Terima kasih!")
        break

    else:
        print("Pilihan tidak valid, coba lagi.")
