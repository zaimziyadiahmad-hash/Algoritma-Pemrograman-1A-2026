undangan = set()
webinar_a = set()
webinar_b = set()

def isi_set(himpunan, label):
    data = input(f"Masukkan {label} (pisahkan dengan koma): ")
    for nama in data.split(","):
        nama = nama.strip()
        if nama != "":
            himpunan.add(nama)

isi_set(undangan, "daftar undangan")
isi_set(webinar_a, "peserta Webinar A")
isi_set(webinar_b, "peserta Webinar B")

def tampil(judul, himpunan):
    hasil = ", ".join(sorted(himpunan)) if himpunan else "(tidak ada)"
    print(f"{judul}: {hasil}")

print()
tampil("Semua peserta kedua webinar", webinar_a | webinar_b)       
tampil("Hadir hanya di salah satu webinar", webinar_a ^ webinar_b)  
tampil("Hadir di kedua webinar", webinar_a & webinar_b)             
tampil("Undangan tidak hadir di webinar mana pun", undangan - (webinar_a | webinar_b))