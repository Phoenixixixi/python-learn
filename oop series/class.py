class Mobil:
    warna = "merah"


mobil_1 = Mobil()
mobil_2 = Mobil()
mobil_2 = Mobil()
Mobil.warna = "purple"
print(mobil_2.warna)
print(mobil_1.warna)
print(mobil_1.warna)
print(mobil_2.warna)

# class constructor


class Motor:
    def __init__(self, merek, kecepatan, warna):
        self.warna = warna
        self.merek = merek
        self.kecepatan = kecepatan

    # tambah method pada class
    def tambah_kecepatan(self):
        self.kecepatan += 10


motor_1 = Motor("Yamaha", 300, "Hitam")
motor_1.cc = 250


print("warna motor: ", motor_1.warna)
print("merek motor: ", motor_1.merek)
print("kecepatan motor: ", motor_1.kecepatan)
print("CC Motor: ", motor_1.cc)

print("kecepatan sebelum ditambhakan : ", motor_1.kecepatan)
motor_1.tambah_kecepatan()
print("setelah ditambah kecepatan: ", motor_1.kecepatan)
# ===============================================


def my_decorator(func):
    def wrapper():
        print("awal mula akan dijalankan")
        func()
        print("sudah dijalankan")

    return wrapper


@my_decorator
def sayHello():
    print("hello world di tengah")


sayHello()
