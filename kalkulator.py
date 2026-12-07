def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    if b == 0:
        raise ValueError("Tidak bisa membagi dengan nol")
    return a / b


if __name__ == "__main__":
    print("=== Kalkulator Sederhana ===")
    print("1. Tambah (+)")
    print("2. Kurang (-)")
    print("3. Kali (*)")
    print("4. Bagi (/)")

    pilihan = input("Pilih operasi (1/2/3/4): ")
    angka1 = float(input("Masukkan angka pertama: "))
    angka2 = float(input("Masukkan angka kedua: "))

    if pilihan == "1":
        print("Hasil:", tambah(angka1, angka2))
    elif pilihan == "2":
        print("Hasil:", kurang(angka1, angka2))
    elif pilihan == "3":
        print("Hasil:", kali(angka1, angka2))
    elif pilihan == "4":
        try:
            print("Hasil:", bagi(angka1, angka2))
        except ValueError as e:
            print("Error:", e)
    else:
        print("Pilihan tidak valid")