print('hello world')
"""
ini merupakan contoh dari dicoding
"""

name = 'Iguana'
print(f"saya adalah hewan {name}")
# name = input("masukan nama anda : ")
# print('nama anda', name)

#======================================+#

#penjelasan list tuple dan slicing
#list kaya array tapi nilai bisa diubah
#tupple kaya array tapi nilai didalamnya 
#tidak bisa diubah
#slcing buat nampilin array atau tuple dengan rumus
#seq[start:stop:step] contoh a[:3], a[1:]

a = [1, True, 'dicoding', 1.3]
b = (1, False, 'idcamp', 2.5)

a[2] = 'dbs_foundation' #ganti isi dalam list pada index-2
#b[2] = 'dbs_foundation' #ERROR karena tupple gk bisa ganti isian


print(a)
print(a[:3])
print(b[1::2])
print(type(a))
print(type(b))

#SET
#set kumpulan data tidak punya indexing, dan tidak ada duplikat
#set bisa digunakna untuk himpunan matematika speerti gabungan irisan dll

c = {1, 2, 3, 4, 4, 5, 6, 7, 7}
print(c)
print(type(c))

#DICTIONARY
#dictionary itu kaya object json

d = {'name' : 'dustin', 'age' : 22, 'city' : 'bandung'}
print(d['city'])
print(type(d))

#nambah data pada dictionary
d['Job'] = 'Technician'
print(d)
#hapus data pada dictionary
del d['city']
print(d)
#ubah data pada dictionary
d['Job'] = 'AI Engineer'
print(d)


#=================================================#
#konversi antar tipe data
#int => float
print(float(5))
#float => int
print(int(4.6))
#konversi ke string dan sebaliknya dengan str
print(str(2))
print(str(2.6))
print(int('4'))
#konversi kumpulan data 
print(set([1,2,3]))
print(tuple({4, 5, 6}))
print(list('hello'))
#konversi ke dictionary
print(dict([[1,2],[4,5]]))
print(dict([(3,4), (9,12)]))

firstname = 'Muhammad'
lastname = 'Dustin'
age = 22
isMarried = False

kalimat = 'dicoding'
print(kalimat.upper())



for i in range(1, 3):    
    for j in range(1, 3):    
        print(i,j) 

        lulus = True 
print("Dicoding Indonesia") if lulus else print("Python")