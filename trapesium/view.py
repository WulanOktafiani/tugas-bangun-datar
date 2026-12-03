import os

from trapesium.core import hitung_keliling, hitung_luas


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Trapesium")
        print("--------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        match pilihan:
            case 1:
                sisi_a: float = float(input("Masukkan nilai sisi sejajar atas: "))
                sisi_b: float = float(input("Masukkan nilai sisi sejajar bawah: "))
                kaki_1: float = float(input("Masukkan nilai kaki pertama: "))
                kaki_2: float = float(input("Masukkan nilai kaki kedua: "))
                print(f"Keliling Trapesium = {hitung_keliling(sisi_a, sisi_b, kaki_1, kaki_2)}")
            case 2:
                sisi_a: float = float(input("Masukkan nilai sisi sejajar atas: "))
                sisi_b: float = float(input("Masukkan nilai sisi sejajar bawah: "))
                tinggi: float = float(input("Masukkan nilai tinggi: "))
                print(f"Luas Trapesium = {hitung_luas(sisi_a, sisi_b, tinggi)}")
            case 0:
                os.system("cls")
                break
            case _:
                print("Pilihan tidak sesuai. Silakan ulangi lagi.")