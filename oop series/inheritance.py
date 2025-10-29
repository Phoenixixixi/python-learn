class Mobil:
    def __init__(self, warna, merek, kecepatan):
        self.warna = warna
        self.merek = merek
        self.kecepatan = kecepatan

    def tambah_kecepatan(self):
        self.kecepatan += 10


mobil_1 = Mobil("Merah", "DicodingCar", 160)
print(mobil_1.kecepatan)


class MobilSport(Mobil):
    def turbo(self):
        self.kecepatan += 50


# mobil biasa
mobil_1 = Mobil("Hitam", "Toyota", 160)
print("kecepatan mobil biasa : ", mobil_1.kecepatan)

# mobil sport
mobil_1_sport = MobilSport("Merah", "Ferrari", 320)
print("mobil sport sebelum turbo : ", mobil_1_sport.kecepatan)
mobil_1_sport.turbo()
print("mobil sport setelah turbo : ", mobil_1_sport.kecepatan)
