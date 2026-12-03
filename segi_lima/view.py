import os

from segi_lima.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Segi Lima Beraturan")
        print("------------------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                sisi: float = float(input("Masukkan nilai sisi: "))
                print(f"Keliling Segi Lima Beraturan = {hitung_keliling(sisi)}")
            case 2:
                sisi: float = float(input("Masukkan nilai sisi: "))
                print(f"Luas Segi Lima Beraturan = {hitung_luas(sisi)}")
            case 0:
                os.system("cls")
                break
            case _:
                print("Pilihan tidak sesuai. Silakan ulangi lagi.")