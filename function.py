def luas(panjang, lebar):
    cari_luas = panjang * lebar
    return cari_luas


persegi_pertama = luas(4, 5)
print(persegi_pertama)


def minimal(a, b):
    if a < b:
        return a
    elif a > b:
        return b
    else:
        return a


print(minimal(5, 6))
