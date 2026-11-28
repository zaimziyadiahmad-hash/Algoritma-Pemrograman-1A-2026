n = int(input("Masukkan bilangan bulat positif: "))

while n <= 0:
    print("Bilangan harus lebih dari 0!")
    n = int(input("Masukkan bilangan bulat positif: "))

for i in range(1, n + 1):

    # Piramida pertama
    for j in range(1, i + 1):
        print(j, end=" ")

    # Spasi pemisah antarpiramida
    for spasi in range(2 * (n - i) + 1):
        print(" ", end=" ")

    # Piramida kedua yang bercermin
    for j in range(i, 0, -1):
        print(j, end=" ")

    print()