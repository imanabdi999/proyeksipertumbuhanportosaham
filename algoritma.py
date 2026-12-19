# Menghitung x pangkat n (n bilangan bulat >= 0). Operasi dasar: perkalian.


# Iteratif: kalikan x sebanyak n kali -> Theta(n)
def pangkat_iteratif(x, n):
    hasil = 1.0
    for i in range(n):
        hasil = hasil * x
    return hasil


# Rekursif (fast exponentiation): pangkat dibagi dua -> Theta(log n)
def pangkat_rekursif(x, n):
    if n == 0:
        return 1.0
    if n == 1:
        return x
    setengah = pangkat_rekursif(x, n // 2)
    if n % 2 == 0:
        return setengah * setengah
    return setengah * setengah * x
