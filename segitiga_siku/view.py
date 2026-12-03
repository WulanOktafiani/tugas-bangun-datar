import os

from segitiga_siku.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Segitiga Siku-Siku")
        print("-----------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                alas: float = float(input("Masukkan nilai alas: "))
                tinggi: float = float(input("Masukkan nilai tinggi: "))
                print(f"Keliling Segitiga Siku-Siku = {hitung_keliling(alas, tinggi)}")
            case 2:
                alas: float = float(input("Masukkan nilai alas: "))
                tinggi: float = float(input("Masukkan nilai tinggi: "))
                print(f"Luas Segitiga Siku-Siku = {hitung_luas(alas, tinggi)}")
            case 0:
                os.system("cls")
                break
            case _:
                print("Pilihan tidak sesuai. Silakan ulangi lagi.")