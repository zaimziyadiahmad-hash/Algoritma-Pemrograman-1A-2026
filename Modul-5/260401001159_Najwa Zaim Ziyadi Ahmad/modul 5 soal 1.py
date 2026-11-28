def pelanggan(n):
    if n == 1 or n == 2:      
        return 1
    else:
        return pelanggan(n - 1) + pelanggan(n - 2)

n = int(input("Masukkan hari ke-n: "))

if n <= 0:
    print("n harus bilangan bulat positif!")
else:
    print(f"Jumlah pelanggan pada hari ke-{n} adalah {pelanggan(n)} orang.")