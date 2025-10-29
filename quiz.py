"""
TODO:
Anda diharuskan membuat program diskon untuk sebuah toko belanja dengan ketentuan berikut.
- Jika pelanggan berbelanja lebih dari 500.000 ribu, mereka akan mendapat potongan harga 10%.
- Seorang pelanggan bernama Dico telah berbelanja senilai 750.000 ribu.
- Buat operasi aritmetika untuk menghitung total harga belanja Dico setelah mendapatkan diskon, 
  dan simpan dalam variabel bernama "total_harga".

Tips:
- Ingat yang dicari adalah total harga belanja setelah diskon, bukan besaran potongan harga.
"""
# Jangan ubah kode ini
# dico = 750000

# # TODO: Silakan buat kode Anda di bawah ini.

# if dico > 500000: 
#     total_harga = dico - (dico * (10/100))
#     print(total_harga)

# harga = 10000

# if harga  == 10000 : 
# 	print('anda mendapatkan diskon 10%')
# elif harga < 10000 :
# 	print('anda tidak mendapatkan diskon apapun')
# else : 
# 	print('anda mendapatkan diskon 25%')
	

# dapet = False
# diskon = ('anda mendapatkan diskon spesial', 'anda tidak mendapat diskon')[dapet]
# print(diskon)

# for i in range(20) :
#     if i % 2 == 1 : 
# 	    print(i ** 4)


"""
TODO:
Sebuah variabel array diberikan dengan ketentuan berikut.
- Variabel array bernama "var_array" dengan nilai dari 0 hingga 100.
- Hitung nilai rata-rata dari elemen array tersebut.
- Simpan hasil perhitungan dalam variabel bernama "result".

Tips:
- Rumus menghitung rata-rata adalah jumlah seluruh elemen dibagi banyaknya elemen.
- Gunakan percabangan dan perulangan untuk mempermudah, 
  Anda tidak diperbolehkan memberikan nilai secara langsung.
"""
# Jangan ubah kode ini
var_array = [i for i in range(101)]

# TODO: Silakan buat kode Anda di bawah ini.
jumlah = var_array[0]
for i in range(1, len(var_array)):
	jumlah = jumlah + i
result = (jumlah/(len(var_array)))
print(result)
	

result = var_array[0]
for i in range(len(var_array)) : 
    result += i
    
print(result/len(var_array))
	
  
