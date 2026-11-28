# =====================================================
# SISTEM LAUNDRY SEDERHANA (VERSI 3) - PROYEK AKHIR
# Jalankan: python laundry_sederhana_v3.py
# Data tersimpan di file .json (satu folder dengan program ini)
# =====================================================
import json   # untuk menyimpan & membaca data dari file
import time   # untuk mengambil waktu sekarang

# =====================================================
# DATA DASAR
# =====================================================

# [Fitur 1] Dictionary: nomor menu -> [nama layanan, harga, satuan]
layanan = {
    "1": ["Cuci Kering Lipat", 6000, "kg"],
    "2": ["Cuci + Setrika", 8000, "kg"],
    "3": ["Setrika Saja", 5000, "kg"],
    "4": ["Selimut", 15000, "pcs"],
    "5": ["Bed Cover", 25000, "pcs"],
}

# [Fitur 5] Tuple: (nama paket, lama hari, pengali harga)
reguler = ("Reguler", 3, 1.0)
express = ("Express", 1, 1.5)

# Metode pembayaran (dictionary)
metode_bayar = {
    "1": "Tunai",
    "2": "QRIS",
    "3": "GoPay",
    "4": "Dana",
    "5": "ShopeePay",
    "6": "Transfer Bank",
}
daftar_bank = {"1": "BCA", "2": "BRI", "3": "BNI", "4": "Mandiri", "5": "BSI"}

# Aturan voucher (ubah di sini kalau aturan berubah)
GRATIS_KE = 10          # kunjungan ke-10 (member) cuci gratis
BATAS_DISKON = 100000   # pembelian di atas Rp100.000
PERSEN_DISKON = 10      # dapat diskon 10%

# PIN untuk login (ubah di sini kalau mau ganti PIN)
PIN_OWNER = "1234"
PIN_KASIR = "0000"


# =====================================================
# FUNGSI PENYIMPANAN FILE (JSON)
# =====================================================
def baca_file(nama_file, isi_kosong):
    # Mencoba membaca file. Kalau file belum ada, kembalikan isi_kosong
    try:
        file = open(nama_file, "r")
        data = json.load(file)
        file.close()
        return data
    except:
        return isi_kosong


def simpan_file(nama_file, data):
    # Menulis data ke file (file dibuat otomatis kalau belum ada)
    file = open(nama_file, "w")
    json.dump(data, file, indent=4)
    file.close()


# Muat harga layanan dari file (kalau owner pernah mengubah harga)
# Kalau file layanan.json belum ada, tetap pakai dictionary layanan di atas
layanan = baca_file("layanan.json", layanan)


# =====================================================
# FUNGSI BANTU
# =====================================================
def waktu_sekarang():
    # time.time() = jumlah detik sejak tahun 1970 (berupa angka biasa)
    return time.time()


def tampil_waktu(detik):
    # Mengubah angka detik menjadi tulisan: 26-11-2026 14:30
    return time.strftime("%d-%m-%Y %H:%M", time.localtime(detik))


def kunci_periode(detik, jenis):
    # Mengubah waktu menjadi kunci harian / bulanan / tahunan
    # harian -> 2026-11-26 | bulanan -> 2026-11 | tahunan -> 2026
    if jenis == "harian":
        bentuk = "%Y-%m-%d"
    elif jenis == "bulanan":
        bentuk = "%Y-%m"
    else:
        bentuk = "%Y"
    return time.strftime(bentuk, time.localtime(detik))


def rupiah(angka):
    return "Rp" + str(int(angka))


# [Fitur 6] Lambda untuk perhitungan harga
hitung_subtotal = lambda harga, jumlah: harga * jumlah
kali_pengali = lambda total, pengali: total * pengali
potong = lambda total, persen: total * persen / 100


# [Fitur 4] Validasi input dengan try except
def input_angka(teks):
    while True:
        try:
            angka = float(input(teks))
            if angka > 0:
                return angka
            print("  ! Harus lebih dari 0!")
        except ValueError:
            print("  ! Input harus berupa angka!")


def input_bulat(teks):
    while True:
        try:
            angka = int(input(teks))
            if angka > 0:
                return angka
            print("  ! Harus lebih dari 0!")
        except ValueError:
            print("  ! Input harus berupa bilangan bulat!")


def input_hp():
    while True:
        hp = input("No. HP : ")
        if hp.isdigit() and len(hp) >= 10:
            return hp
        print("  ! Nomor HP harus angka, minimal 10 digit!")


# =====================================================
# [Fitur 7] DISKON (nested if + def)
# Aturan:
#  - Member di kunjungan ke-10, 20, dst -> GRATIS (diskon 100%)
#  - Pembelian di atas Rp100.000 -> diskon 10% (member & bukan member)
# =====================================================
def hitung_diskon(total, member, kunjungan_ke):
    if member:
        if kunjungan_ke % GRATIS_KE == 0:
            return 100
        else:
            if total > BATAS_DISKON:
                return PERSEN_DISKON
            else:
                return 0
    else:
        if total > BATAS_DISKON:
            return PERSEN_DISKON
        else:
            return 0


# =====================================================
# TAMPILAN LAYANAN + VOUCHER (muncul di paling atas Transaksi Baru)
# =====================================================
def tampil_layanan_voucher():
    print("\n" + "=" * 60)
    print("               DAFTAR LAYANAN PENCUCIAN")
    print("=" * 60)
    for nomor in layanan:
        print(nomor + ".", layanan[nomor][0], "-", rupiah(layanan[nomor][1]), "per", layanan[nomor][2])
    print("-" * 60)
    print("Paket waktu :", reguler[0], "(" + str(reguler[1]) + " hari) harga normal")
    print("              ", express[0], "(" + str(express[1]) + " hari) harga x", express[2])
    print("=" * 60)
    print("                      INFO VOUCHER")
    print("=" * 60)
    print("1. Setiap pembelian di atas", rupiah(BATAS_DISKON), "-> DISKON", str(PERSEN_DISKON) + "%")
    print("2. Setiap customer datang", str(GRATIS_KE) + "x (member) -> CUCI GRATIS")
    print("   (gratis didapat pada kunjungan ke-" + str(GRATIS_KE) + ")")
    print("=" * 60)


# =====================================================
# IDENTIFIKASI PELANGGAN (peran kasir)
# =====================================================
def cek_pelanggan(pelanggan):
    print("\nKasir: 'Apakah Bapak/Ibu sudah pernah laundry di sini?'")
    jawab = input("Customer sudah pernah ke sini? (y/n): ").lower()

    if jawab == "y":
        hp = input_hp()
        if hp in pelanggan:
            print("  Ditemukan:", pelanggan[hp]["nama"])
            return hp
        else:
            print("  Data tidak ditemukan, silakan daftar dulu.")

    # Pelanggan baru -> kasir minta nama & HP
    print("Kasir: 'Boleh minta nama dan nomor HP-nya?'")
    nama = input("Nama   : ").title()
    hp = input_hp()
    if hp in pelanggan:
        print("  Nomor ini sudah terdaftar atas nama", pelanggan[hp]["nama"])
        return hp
    pelanggan[hp] = {"nama": nama, "kunjungan": 0}
    print("  Pelanggan baru terdaftar:", nama)
    return hp


# =====================================================
# [Fitur 3] INPUT PESANAN (input + list)
# =====================================================
def input_pesanan():
    keranjang = []   # list 2D, tiap isi = [nama, jumlah, harga, subtotal, satuan]
    while True:
        pilih = input("\nPilih nomor layanan (0 = selesai): ")

        if pilih == "0":
            if len(keranjang) == 0:
                print("  ! Pilih minimal 1 layanan!")
            else:
                return keranjang
        elif pilih in layanan:
            nama = layanan[pilih][0]
            harga = layanan[pilih][1]
            satuan = layanan[pilih][2]
            if satuan == "kg":
                jumlah = input_angka("Berat (kg)   : ")
            else:
                jumlah = input_bulat("Jumlah (pcs) : ")
            subtotal = hitung_subtotal(harga, jumlah)
            keranjang.append([nama, jumlah, harga, subtotal, satuan])
            print("  +", nama, jumlah, satuan, "=", rupiah(subtotal))
        else:
            print("  ! Pilihan tidak ada!")


def pilih_paket():
    print("\nJenis layanan waktu:")
    print("1.", reguler[0], "(", reguler[1], "hari ) - harga normal")
    print("2.", express[0], "(", express[1], "hari ) - harga x", express[2])
    while True:
        p = input("Pilih: ")
        if p == "1":
            return reguler
        elif p == "2":
            return express
        print("  ! Pilih 1 atau 2!")


# =====================================================
# PEMBAYARAN
# =====================================================
def pilih_pembayaran():
    print("\nMetode pembayaran:")
    for nomor in metode_bayar:
        print(nomor + ".", metode_bayar[nomor])

    while True:
        p = input("Pilih metode: ")
        if p in metode_bayar:
            metode = metode_bayar[p]
            break
        print("  ! Pilihan tidak ada!")

    # Kalau transfer bank, tanya banknya apa
    if metode == "Transfer Bank":
        print("\nPilih bank:")
        for nomor in daftar_bank:
            print(nomor + ".", daftar_bank[nomor])
        while True:
            b = input("Pilih bank: ")
            if b in daftar_bank:
                metode = "Transfer Bank " + daftar_bank[b]
                break
            print("  ! Pilihan tidak ada!")
    return metode


# =====================================================
# [Fitur 9] STRUK (def + list 2D + for)
# =====================================================
def cetak_struk(t):
    print("\n" + "=" * 55)
    print("             LAUNDRY BERSIH CERIA")
    print("=" * 55)
    print("No. Transaksi :", t["id"])
    print("Tanggal       :", tampil_waktu(t["masuk"]))
    print("Pelanggan     :", t["nama"], "(" + t["hp"] + ")")
    print("Layanan       :", t["paket"])
    print("Pembayaran    :", t["metode"])
    print("-" * 55)
    for baris in t["items"]:    # baris = [nama, jumlah, harga, subtotal, satuan]
        print(baris[0], "|", baris[1], baris[4], "x", rupiah(baris[2]), "=", rupiah(baris[3]))
    print("-" * 55)
    print("Subtotal      :", rupiah(t["subtotal"]))
    if t["biaya_express"] > 0:
        print("Biaya Express :", rupiah(t["biaya_express"]))
    if t["diskon_persen"] == 100:
        print("GRATIS (kunjungan ke-" + str(t["kunjungan_ke"]) + ") : -" + rupiah(t["diskon"]))
    elif t["diskon_persen"] > 0:
        print("Diskon", t["diskon_persen"], "%     : -" + rupiah(t["diskon"]))
    print("TOTAL         :", rupiah(t["total"]))
    if t["total"] > 0:
        print("Bayar         :", rupiah(t["bayar"]))
        print("Kembalian     :", rupiah(t["kembalian"]))
    print("-" * 55)
    print("Estimasi selesai :", tampil_waktu(t["selesai"]))
    print("Kunjungan ke     :", t["kunjungan_ke"], "(gratis di kunjungan ke-" + str(GRATIS_KE) + ")")
    print("=" * 55)


# =====================================================
# MENU 1: TRANSAKSI BARU
# =====================================================
def transaksi_baru():
    print("\n===== TRANSAKSI BARU =====")
    pelanggan = baca_file("pelanggan.json", {})
    semua_trx = baca_file("transaksi.json", [])

    # 1. Tampilkan layanan & voucher (paling atas)
    tampil_layanan_voucher()

    # 2. Kasir cek identitas
    hp = cek_pelanggan(pelanggan)
    kunjungan_ke = pelanggan[hp]["kunjungan"] + 1
    member = pelanggan[hp]["kunjungan"] >= 1    # pernah laundry = member

    if member:
        print("  Status: MEMBER - kunjungan ke-" + str(kunjungan_ke))
    else:
        print("  Status: PELANGGAN BARU (belum member)")
    if member and kunjungan_ke % GRATIS_KE == 0:
        print("  SELAMAT! Kunjungan ke-" + str(kunjungan_ke) + ", laundry GRATIS!")

    # 3. Input pesanan & paket
    items = input_pesanan()
    paket = pilih_paket()

    # 4. Hitung harga, berat (kg) dan jumlah satuan (pcs)
    subtotal = 0
    total_kg = 0
    total_pcs = 0
    for baris in items:
        subtotal += baris[3]
        if baris[4] == "kg":
            total_kg += baris[1]
        else:
            total_pcs += baris[1]

    total_express = kali_pengali(subtotal, paket[2])
    biaya_express = total_express - subtotal
    persen = hitung_diskon(total_express, member, kunjungan_ke)
    diskon = potong(total_express, persen)
    total = total_express - diskon

    print("\nSubtotal      :", rupiah(subtotal))
    if biaya_express > 0:
        print("Biaya Express :", rupiah(biaya_express))
    if persen == 100:
        print("Voucher       : GRATIS kunjungan ke-" + str(kunjungan_ke))
    elif persen > 0:
        print("Voucher       : Diskon", persen, "% (pembelian di atas", rupiah(BATAS_DISKON) + ")")
    print("TOTAL BAYAR   :", rupiah(total))

    # 5. Pembayaran
    bayar = 0
    kembalian = 0
    if total == 0:
        metode = "Gratis (Voucher)"
    else:
        metode = pilih_pembayaran()
        if metode == "Tunai":
            # [Fitur 8] ulangi sampai uang cukup
            while bayar < total:
                uang = input_angka("Uang diterima : Rp")
                bayar += uang
                if bayar < total:
                    print("  ! Uang kurang", rupiah(total - bayar), "- mohon tambah.")
            kembalian = bayar - total
        else:
            # Non-tunai: dibayar pas sesuai total
            bayar = total
            print("  Pembayaran", metode, "sebesar", rupiah(total), "diterima.")

    # 6. Catat waktu masuk dan estimasi selesai
    masuk = waktu_sekarang()
    selesai = masuk + paket[1] * 24 * 60 * 60     # lama hari x detik per hari

    transaksi = {
        "id": "TRX-" + str(len(semua_trx) + 1),
        "nama": pelanggan[hp]["nama"],
        "hp": hp,
        "masuk": masuk,
        "selesai": selesai,
        "paket": paket[0],
        "items": items,
        "total_kg": round(total_kg, 2),
        "total_pcs": total_pcs,
        "subtotal": subtotal,
        "biaya_express": biaya_express,
        "diskon_persen": persen,
        "diskon": diskon,
        "total": total,
        "metode": metode,
        "bayar": bayar,
        "kembalian": kembalian,
        "kunjungan_ke": kunjungan_ke,
        "status": "proses",
    }

    # 7. Simpan ke file
    semua_trx.append(transaksi)
    pelanggan[hp]["kunjungan"] = kunjungan_ke
    simpan_file("transaksi.json", semua_trx)
    simpan_file("pelanggan.json", pelanggan)

    cetak_struk(transaksi)
    input("\nTekan ENTER untuk kembali...")


# =====================================================
# MENU 2: CEK KESIAPAN LAUNDRY
# =====================================================
def cek_kesiapan():
    print("\n===== CEK KESIAPAN LAUNDRY =====")
    semua_trx = baca_file("transaksi.json", [])
    sekarang = waktu_sekarang()
    print("Waktu sekarang:", tampil_waktu(sekarang))

    print("\n--- SIAP DIAMBIL ---")
    jumlah_siap = 0
    for t in semua_trx:
        if t["status"] == "proses" and sekarang >= t["selesai"]:
            print(t["id"], "|", t["nama"], "|", t["paket"], "| selesai", tampil_waktu(t["selesai"]))
            jumlah_siap += 1
    if jumlah_siap == 0:
        print("(kosong)")

    print("\n--- MASIH PROSES ---")
    jumlah_proses = 0
    for t in semua_trx:
        if t["status"] == "proses" and sekarang < t["selesai"]:
            sisa_jam = (t["selesai"] - sekarang) / 3600
            print(t["id"], "|", t["nama"], "|", t["paket"], "| selesai", tampil_waktu(t["selesai"]),
                  "| sisa", round(sisa_jam, 1), "jam")
            jumlah_proses += 1
    if jumlah_proses == 0:
        print("(kosong)")

    # Tandai cucian yang sudah diambil customer
    if jumlah_siap > 0:
        idt = input("\nKetik ID yang sudah diambil (kosongkan untuk kembali): ").upper()
        for t in semua_trx:
            if t["id"] == idt and t["status"] == "proses" and sekarang >= t["selesai"]:
                t["status"] = "diambil"
                t["diambil_pada"] = sekarang
                simpan_file("transaksi.json", semua_trx)
                print("  Cucian", idt, "atas nama", t["nama"], "sudah diambil.")
    input("\nTekan ENTER untuk kembali...")


# =====================================================
# MENU 3: DATA PELANGGAN (ringkasan + riwayat transaksi)
# =====================================================
def data_pelanggan():
    print("\n===== DATA PELANGGAN =====")
    pelanggan = baca_file("pelanggan.json", {})
    semua_trx = baca_file("transaksi.json", [])

    # [Fitur 10] Set: otomatis membuang data kembar (1 orang dihitung 1x)
    unik = set()
    total_kg = 0
    total_pcs = 0
    for t in semua_trx:
        unik.add(t["hp"])
        total_kg += t["total_kg"]
        total_pcs += t["total_pcs"]

    print("=" * 65)
    print("RINGKASAN LAUNDRY")
    print("=" * 65)
    print("Jumlah orang yang laundry :", len(unik), "orang")
    print("Total transaksi           :", len(semua_trx), "kali")
    print("Total cucian kiloan       :", round(total_kg, 2), "kg")
    print("Total cucian satuan       :", total_pcs, "pcs (selimut / bed cover)")
    print("=" * 65)
    print("DAFTAR PELANGGAN & RIWAYAT TRANSAKSI")
    print("=" * 65)

    if len(pelanggan) == 0:
        print("Belum ada pelanggan.")

    for hp in pelanggan:
        # hitung total kg milik pelanggan ini
        kg_pelanggan = 0
        for t in semua_trx:
            if t["hp"] == hp:
                kg_pelanggan += t["total_kg"]

        kunjungan = pelanggan[hp]["kunjungan"]
        sisa = GRATIS_KE - (kunjungan % GRATIS_KE)
        print("Nama       :", pelanggan[hp]["nama"])
        print("No. HP     :", hp)
        print("Kunjungan  :", kunjungan, "kali | total cucian", round(kg_pelanggan, 2), "kg")
        print("Gratis lagi:", sisa, "kunjungan")
        print("Riwayat transaksi:")
        for t in semua_trx:
            if t["hp"] == hp:
                if t["status"] == "diambil":
                    status = "Sudah diambil " + tampil_waktu(t["diambil_pada"])
                else:
                    status = "Dalam proses"
                print("  -", t["id"], "|", tampil_waktu(t["masuk"]), "|", t["paket"], "|",
                      t["total_kg"], "kg,", t["total_pcs"], "pcs |", rupiah(t["total"]), "|",
                      t["metode"], "|", status)
        print("-" * 65)
    input("\nTekan ENTER untuk kembali...")


# =====================================================
# MENU 4: REKAP KEUANGAN (harian / bulanan / tahunan)
# =====================================================
def hitung_per_periode(jenis):
    # Menjumlahkan income & expense, dikelompokkan per hari/bulan/tahun
    semua_trx = baca_file("transaksi.json", [])
    semua_keluar = baca_file("pengeluaran.json", [])

    pemasukan = {}
    jumlah_trx = {}
    for t in semua_trx:
        kunci = kunci_periode(t["masuk"], jenis)
        if kunci not in pemasukan:
            pemasukan[kunci] = 0
            jumlah_trx[kunci] = 0
        pemasukan[kunci] += t["total"]
        jumlah_trx[kunci] += 1

    pengeluaran = {}
    for e in semua_keluar:
        kunci = kunci_periode(e["tanggal"], jenis)
        if kunci not in pengeluaran:
            pengeluaran[kunci] = 0
        pengeluaran[kunci] += e["nominal"]

    return pemasukan, pengeluaran, jumlah_trx


def tampil_satu_rekap(kunci, pemasukan, pengeluaran, jumlah_trx):
    masuk = 0
    keluar = 0
    banyak = 0
    if kunci in pemasukan:
        masuk = pemasukan[kunci]
        banyak = jumlah_trx[kunci]
    if kunci in pengeluaran:
        keluar = pengeluaran[kunci]
    print("Periode          :", kunci)
    print("Jumlah transaksi :", banyak)
    print("Income           :", rupiah(masuk))
    print("Expense          :", rupiah(keluar))
    print("Laba / Rugi      :", rupiah(masuk - keluar))


def input_periode(jenis):
    kunci_sekarang = kunci_periode(waktu_sekarang(), jenis)
    print("Contoh penulisan:", kunci_sekarang)
    while True:
        teks = input("Masukkan periode (ENTER = periode sekarang): ")
        if teks == "":
            return kunci_sekarang
        if len(teks) == len(kunci_sekarang):     # panjang harus sama dengan contoh
            return teks
        print("  ! Format salah! Contoh:", kunci_sekarang)


def rekap_keuangan():
    jenis_rekap = {"1": "harian", "2": "bulanan", "3": "tahunan"}

    while True:
        print("\n===== REKAP KEUANGAN =====")
        print("1. Periksa rekap harian")
        print("2. Periksa rekap bulanan")
        print("3. Periksa rekap tahunan")
        print("0. Kembali ke menu utama")
        pilih = input("Pilih: ")

        if pilih == "0":
            return
        elif pilih in jenis_rekap:
            jenis = jenis_rekap[pilih]
            pemasukan, pengeluaran, jumlah_trx = hitung_per_periode(jenis)
            diminta = input_periode(jenis)

            print("\n" + "=" * 50)
            print("REKAP", jenis.upper())
            print("=" * 50)

            if diminta in pemasukan or diminta in pengeluaran:
                # Data periode yang diminta ADA
                tampil_satu_rekap(diminta, pemasukan, pengeluaran, jumlah_trx)
            else:
                # Data periode yang diminta BELUM ADA -> tampilkan rekapan sebelumnya
                sebelumnya = ""
                for k in pemasukan:
                    if k < diminta and k > sebelumnya:
                        sebelumnya = k
                for k in pengeluaran:
                    if k < diminta and k > sebelumnya:
                        sebelumnya = k

                if sebelumnya == "":
                    print("(Belum ada rekapan sebelumnya)")
                else:
                    print("Rekapan sebelumnya yang tersedia:")
                    tampil_satu_rekap(sebelumnya, pemasukan, pengeluaran, jumlah_trx)
                print("-" * 50)
                print("Data Rekapan Yang Diminta Belum Sampai Pada Opsi Yang Anda Pilih----")
                print("MOHON PILIH KEMBALI")
            print("=" * 50)
            input("\nTekan ENTER untuk memilih lagi...")
        else:
            print("  ! Pilihan tidak ada!")


# =====================================================
# MENU 5: KELOLA HARGA LAYANAN (khusus owner)
# =====================================================
def tampil_daftar_layanan():
    print("-" * 55)
    for nomor in layanan:
        print(nomor + ".", layanan[nomor][0], "-", rupiah(layanan[nomor][1]), "per", layanan[nomor][2])
    print("-" * 55)


def kelola_harga():
    while True:
        print("\n===== KELOLA HARGA LAYANAN (OWNER) =====")
        tampil_daftar_layanan()
        print("1. Ubah harga layanan")
        print("2. Tambah layanan baru")
        print("3. Hapus layanan")
        print("0. Kembali ke menu utama")
        pilih = input("Pilih: ")

        if pilih == "1":
            nomor = input("Nomor layanan yang diubah: ")
            if nomor in layanan:
                print("Harga lama :", rupiah(layanan[nomor][1]))
                harga_baru = input_bulat("Harga baru : Rp")
                layanan[nomor][1] = harga_baru
                simpan_file("layanan.json", layanan)
                print("  Harga", layanan[nomor][0], "sekarang", rupiah(harga_baru))
                print("  (berlaku untuk transaksi berikutnya)")
            else:
                print("  ! Nomor layanan tidak ada!")

        elif pilih == "2":
            nama = input("Nama layanan baru: ").title()
            if nama == "":
                print("  ! Nama tidak boleh kosong!")
            else:
                harga = input_bulat("Harga : Rp")
                print("Satuan: 1. kg   2. pcs")
                satuan = ""
                while satuan == "":
                    s = input("Pilih satuan: ")
                    if s == "1":
                        satuan = "kg"
                    elif s == "2":
                        satuan = "pcs"
                    else:
                        print("  ! Pilih 1 atau 2!")

                # nomor baru = nomor terbesar yang ada + 1
                terbesar = 0
                for k in layanan:
                    if int(k) > terbesar:
                        terbesar = int(k)
                nomor_baru = str(terbesar + 1)

                layanan[nomor_baru] = [nama, harga, satuan]
                simpan_file("layanan.json", layanan)
                print("  Layanan", nama, "ditambahkan dengan nomor", nomor_baru)

        elif pilih == "3":
            nomor = input("Nomor layanan yang dihapus: ")
            if nomor not in layanan:
                print("  ! Nomor layanan tidak ada!")
            elif len(layanan) == 1:
                print("  ! Minimal harus ada 1 layanan!")
            else:
                yakin = input("Yakin hapus " + layanan[nomor][0] + "? (y/n): ").lower()
                if yakin == "y":
                    print("  Layanan", layanan[nomor][0], "dihapus.")
                    del layanan[nomor]
                    simpan_file("layanan.json", layanan)
                else:
                    print("  Batal dihapus.")

        elif pilih == "0":
            return
        else:
            print("  ! Pilihan tidak ada!")


# =====================================================
# LOGIN PIN (owner / kasir)
# =====================================================
def login():
    while True:
        print("\n" + "=" * 40)
        print("      LAUNDRY BERSIH CERIA - LOGIN")
        print("=" * 40)
        print("1. Login sebagai Owner")
        print("2. Login sebagai Kasir")
        print("0. Keluar program")
        pilih = input("Pilih: ")

        if pilih == "0":
            return "keluar"
        elif pilih == "1" or pilih == "2":
            kesempatan = 3
            while kesempatan > 0:
                pin = input("Masukkan PIN: ")
                if pilih == "1" and pin == PIN_OWNER:
                    return "owner"
                elif pilih == "2" and pin == PIN_KASIR:
                    return "kasir"
                kesempatan -= 1
                print("  ! PIN salah! Sisa kesempatan:", kesempatan)
            print("  ! Terlalu banyak salah. Kembali ke menu login.")
        else:
            print("  ! Pilihan tidak ada!")


# =====================================================
# [Fitur 2] MENU UTAMA (while)
# Owner : menu 1-5   |   Kasir : menu 1-3
# =====================================================
while True:
    role = login()
    if role == "keluar":
        print("Terima kasih! Data sudah tersimpan.")
        break

    while True:
        print("\n" + "=" * 40)
        print("   LAUNDRY BERSIH CERIA -", role.upper(), "PANEL")
        print("=" * 40)
        print("Waktu:", tampil_waktu(waktu_sekarang()))
        print("1. Transaksi Baru (Kasir)")
        print("2. Cek Kesiapan Laundry")
        print("3. Data Pelanggan")
        if role == "owner":
            print("4. Rekap Keuangan (harian/bulanan/tahunan)")
            print("5. Kelola Harga Layanan")
        print("0. Logout")
        pilih = input("Pilih menu: ")

        if pilih == "1":
            transaksi_baru()
        elif pilih == "2":
            cek_kesiapan()
        elif pilih == "3":
            data_pelanggan()
        elif pilih == "4" and role == "owner":
            rekap_keuangan()
        elif pilih == "5" and role == "owner":
            kelola_harga()
        elif pilih == "0":
            print("Logout berhasil.")
            break
        else:
            print("  ! Menu tidak ada atau khusus owner!")
