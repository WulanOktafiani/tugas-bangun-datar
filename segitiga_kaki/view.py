import os

from segitiga_kaki.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Segitiga Sama Kaki")
        print("-----------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                alas: float = float(input("Masukkan nilai alas: "))
                kaki: float = float(input("Masukkan nilai sisi kaki: "))
                print(f"Keliling Segitiga Sama Kaki = {hitung_keliling(alas, kaki)}")
            case 2:
                alas: float = float(input("Masukkan nilai alas: "))
                tinggi: float = float(input("Masukkan nilai tinggi: "))
                print(f"Luas Segitiga Sama Kaki = {hitung_luas(alas, tinggi)}")
            case 0:
                os.system("cls")
                break
            case _:
                print("Pilihan tidak sesuai. Silakan ulangi lagi.")
