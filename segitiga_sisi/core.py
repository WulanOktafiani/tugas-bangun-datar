from math import sqrt


def hitung_luas(sisi: float) -> float:
    return sqrt(3) / 4 * pow(sisi, 2)


def hitung_keliling(sisi: float) -> float:
    return 3 * sisi
