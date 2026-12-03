import os

from persegi_panjang.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Persegi Panjang")
        print("--------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                panjang: float = float(input("Masukkan nilai panjang: "))
                lebar: float = float(input("Masukkan nilai lebar: "))
                print(f"Keliling Persegi Panjang = {hitung_keliling(panjang, lebar)}")
            case 2:
                panjang: float = float(input("Masukkan nilai panjang: "))
                lebar: float = float(input("Masukkan nilai lebar: "))
                print(f"Luas Persegi Panjang = {hitung_luas(panjang, lebar)}")
            case 0:
                os.system("cls")
                break
            case _:
                print("Pilihan tidak sesuai. Silakan ulangi lagi.")