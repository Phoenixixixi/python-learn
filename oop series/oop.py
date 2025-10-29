# membuat method class yang dapat diakses langsung dengan nama class
# membuat dengan metode staticmethod
class Mobil:
    def __init__(self, merek):
        self.merek = merek

    @staticmethod
    def intro_mobil():
        print("Ini adalah metode dari kelas Mobil")


Mobil.intro_mobil()
mobil_1 = Mobil("DicodingCar")
mobil_1.intro_mobil()

"""
Output:
Ini adalah metode dari kelas Mobil
Ini adalah metode dari kelas Mobil
"""


# membuat dengan metode classmethod
class Motor:
    def __init__(self, merek):
        self.merek = merek

    @classmethod
    def intro_motor(cls):
        print("ini adalah metode dari kelas motor")


Motor.intro_motor()
