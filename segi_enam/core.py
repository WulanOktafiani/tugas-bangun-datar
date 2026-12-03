from math import sqrt


def hitung_luas(sisi: float) -> float:
    return 3 * sqrt(3) / 2 * pow(sisi, 2)


def hitung_keliling(sisi: float) -> float:
    return 6 * sisi