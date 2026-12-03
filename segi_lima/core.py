from math import sqrt


def hitung_luas(sisi: float) -> float:
    return sqrt(5 * (5 + 2 * sqrt(5))) / 4 * pow(sisi, 2)


def hitung_keliling(sisi: float) -> float:
    return 5 * sisi